import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import agent_trace_action as gate  # noqa: E402

EXAMPLE = ROOT / "examples" / "agent-trace.jsonl"
ENV_KEYS = (
    "TRACE_FILE",
    "MAX_TOTAL_DURATION_MS",
    "MAX_SPAN_DEPTH",
    "MAX_REPEATED_TOOL_CALLS",
    "MAX_ERROR_SPANS",
    "FAIL_ON_BREACH",
    "REPORT_PATH",
)


def span(sid, parent=None, name=None, kind="tool", dur=10, tokens=0, status="ok", **extra):
    d = {"span_id": sid, "parent_id": parent, "name": name or sid, "kind": kind,
         "duration_ms": dur, "tokens": tokens, "status": status}
    d.update(extra)
    return d


def spans_of(*raws):
    return [gate.parse_span(r, i) for i, r in enumerate(raws)]


def run(*raws, **limits):
    return gate.analyze(spans_of(*raws), gate.Limits(**limits))


def check(report, name):
    return next(c for c in report["checks"] if c["name"] == name)


@pytest.fixture
def cli(tmp_path, monkeypatch):
    for k in ENV_KEYS:
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setenv("GITHUB_OUTPUT", str(tmp_path / "outputs"))
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(tmp_path / "summary"))
    monkeypatch.setenv("RUNNER_TEMP", str(tmp_path))
    monkeypatch.setenv("TRACE_FILE", str(EXAMPLE))
    return tmp_path


def outputs(cli):
    return dict(line.split("=", 1) for line in (cli / "outputs").read_text().splitlines())


# ------------------------------------------------------------ loading


def test_load_example_jsonl():
    spans = gate.load_spans(EXAMPLE)
    assert len(spans) == 9
    assert spans[0].kind == "agent"


def test_load_json_array(tmp_path):
    p = tmp_path / "t.json"
    p.write_text(json.dumps([span("a"), span("b", "a")]))
    assert [s.span_id for s in gate.load_spans(p)] == ["a", "b"]


def test_load_spans_object(tmp_path):
    p = tmp_path / "t.json"
    p.write_text(json.dumps({"spans": [span("a")]}))
    assert len(gate.load_spans(p)) == 1


def test_load_single_object(tmp_path):
    p = tmp_path / "t.json"
    p.write_text(json.dumps(span("a")))
    assert len(gate.load_spans(p)) == 1


def test_jsonl_blank_lines(tmp_path):
    p = tmp_path / "t.jsonl"
    p.write_text(json.dumps(span("a")) + "\n\n" + json.dumps(span("b")) + "\n")
    assert len(gate.load_spans(p)) == 2


def test_missing_file(tmp_path):
    with pytest.raises(gate.TraceError, match="not found"):
        gate.load_spans(tmp_path / "nope.json")


def test_empty_file(tmp_path):
    p = tmp_path / "t.json"
    p.write_text("  \n")
    with pytest.raises(gate.TraceError, match="empty"):
        gate.load_spans(p)


def test_empty_array(tmp_path):
    p = tmp_path / "t.json"
    p.write_text("[]")
    with pytest.raises(gate.TraceError, match="no spans"):
        gate.load_spans(p)


def test_bad_jsonl_line(tmp_path):
    p = tmp_path / "t.jsonl"
    p.write_text(json.dumps(span("a")) + "\n{oops\n")
    with pytest.raises(gate.TraceError, match="line 2"):
        gate.load_spans(p)


def test_scalar_json_rejected(tmp_path):
    p = tmp_path / "t.json"
    p.write_text("42")
    with pytest.raises(gate.TraceError):
        gate.load_spans(p)


@pytest.mark.parametrize(
    "field,value",
    [
        ("span_id", None),
        ("span_id", ""),
        ("span_id", True),
        ("name", ""),
        ("name", 5),
        ("kind", "chain"),
        ("kind", None),
        ("duration_ms", -1),
        ("duration_ms", "10"),
        ("duration_ms", float("nan")),
        ("duration_ms", True),
        ("tokens", -3),
        ("tokens", 1.5),
        ("status", 7),
        ("start_ms", -5),
    ],
)
def test_invalid_fields(field, value):
    raw = span("a")
    raw[field] = value
    with pytest.raises(gate.TraceError, match="span #1"):
        gate.parse_span(raw, 0)


def test_non_object_span():
    with pytest.raises(gate.TraceError, match="object"):
        gate.parse_span([1, 2], 0)


def test_defaults_for_optional_fields():
    s = gate.parse_span({"span_id": 7, "name": "x", "kind": "llm", "duration_ms": 1, "tokens": None, "status": None}, 0)
    assert (s.span_id, s.parent_id, s.tokens, s.status) == ("7", None, 0, "ok")


def test_parent_span_id_alias_and_empty_parent():
    a = gate.parse_span({"span_id": "c", "parent_span_id": "p", "name": "x", "kind": "tool", "duration_ms": 1}, 0)
    b = gate.parse_span({"span_id": "d", "parent_id": "", "name": "x", "kind": "tool", "duration_ms": 1}, 1)
    assert a.parent_id == "p" and b.parent_id is None


# ------------------------------------------------------------ tree


def test_example_tree_metrics():
    r = run(*[json.loads(x) for x in EXAMPLE.read_text().splitlines()])
    assert r["status"] == "pass"
    assert r["span_count"] == 9
    assert r["total_duration_ms"] == 4200
    assert r["max_depth"] == 3
    assert r["total_tokens"] == 2000
    assert r["loop_warnings"] == []


def test_depth_chain():
    r = run(span("a", kind="agent"), span("b", "a"), span("c", "b"), span("d", "c"))
    assert r["max_depth"] == 4


def test_depth_breach():
    r = run(span("a", kind="agent"), span("b", "a"), span("c", "b"), max_span_depth=2)
    assert check(r, "max-span-depth")["breached"] and r["status"] == "fail"


def test_depth_at_limit_passes():
    r = run(span("a", kind="agent"), span("b", "a"), max_span_depth=2)
    assert r["status"] == "pass"


def test_orphan_detected():
    r = run(span("a"), span("b", "ghost"))
    assert r["structure"]["orphans"] == ["b"]
    assert check(r, "span-structure")["breached"]
    assert r["root_count"] == 2


def test_cycle_detected():
    r = run(span("a", "c"), span("b", "a"), span("c", "b"), span("root"))
    assert r["structure"]["cycles"] == ["a", "b", "c"]
    assert r["status"] == "fail"
    assert r["root_count"] == 1


def test_self_parent_is_cycle():
    r = run(span("a", "a"))
    assert r["structure"]["cycles"] == ["a"]
    assert r["structure"]["self_parent"] == ["a"]


def test_child_of_cycle_not_root():
    r = run(span("a", "b"), span("b", "a"), span("x", "a"))
    assert r["structure"]["cycles"] == ["a", "b"]
    assert "x" not in r["structure"]["cycles"]


def test_duplicate_ids():
    r = run(span("a"), span("a"))
    assert r["structure"]["duplicates"] == ["a"]
    assert r["span_count"] == 1
    assert r["status"] == "fail"


def test_multiple_roots_total():
    r = run(span("a", dur=100), span("b", dur=50), span("c", "a", dur=30))
    assert r["total_duration_ms"] == 150


def test_self_time():
    spans = spans_of(span("a", kind="agent", dur=100), span("b", "a", dur=30), span("c", "a", dur=50))
    gate.build_tree(spans)
    assert spans[0].self_ms == 20


def test_self_time_clamped():
    spans = spans_of(span("a", kind="agent", dur=10), span("b", "a", dur=30))
    gate.build_tree(spans)
    assert spans[0].self_ms == 0


def test_top_slow_by_self_time():
    r = run(*[json.loads(x) for x in EXAMPLE.read_text().splitlines()])
    names = [s["name"] for s in r["top_slow_spans"]]
    assert names[:3] == ["compose_answer", "decide_refund", "plan"]
    assert len(names) == gate.TOP_SLOW


def test_children_ordered_by_start():
    spans = spans_of(span("p", kind="agent"), span("b", "p", start_ms=20), span("a", "p", start_ms=5))
    gate.build_tree(spans)
    assert [c.span_id for c in spans[0].children] == ["a", "b"]


def test_by_kind_breakdown():
    r = run(span("a", kind="agent", dur=100), span("b", "a", kind="llm", dur=60, tokens=10), span("c", "a", dur=20))
    assert r["by_kind"]["llm"] == {"count": 1, "duration_ms": 60, "self_ms": 60, "tokens": 10}
    assert r["by_kind"]["agent"]["self_ms"] == 20


# ------------------------------------------------------------ loops


def test_consecutive_loop():
    r = run(span("p", kind="agent"), *[span(f"t{i}", "p", name="search") for i in range(5)])
    assert r["loop_warnings"] == [{"type": "consecutive", "tool": "search", "parent_id": "p", "count": 5, "limit": 4}]
    assert r["status"] == "fail"


def test_loop_at_limit_ok():
    r = run(span("p", kind="agent"), *[span(f"t{i}", "p", name="search") for i in range(4)])
    assert r["loop_warnings"] == []


def test_excessive_interleaved():
    kids = []
    for i in range(5):
        kids += [span(f"s{i}", "p", name="search"), span(f"l{i}", "p", kind="llm", name="think")]
    r = run(span("p", kind="agent"), *kids)
    assert [w["type"] for w in r["loop_warnings"]] == ["excessive"]
    assert r["loop_warnings"][0]["count"] == 5


def test_llm_breaks_consecutive_run():
    kids = [span("a1", "p", name="t"), span("a2", "p", name="t"), span("x", "p", kind="llm"), span("a3", "p", name="t")]
    r = run(span("p", kind="agent"), *kids, max_repeated_tool_calls=2)
    assert r["loop_warnings"][0]["type"] == "excessive"
    assert r["loop_warnings"][0]["count"] == 3


def test_different_tools_not_loop():
    r = run(span("p", kind="agent"), *[span(f"t{i}", "p", name=f"tool{i % 3}") for i in range(9)])
    assert r["loop_warnings"] == []


def test_same_tool_different_parents_not_combined():
    kids = [span("p1", kind="agent"), span("p2", kind="agent")]
    kids += [span(f"a{i}", "p1", name="t") for i in range(3)]
    kids += [span(f"b{i}", "p2", name="t") for i in range(3)]
    assert run(*kids)["loop_warnings"] == []


def test_root_level_loop():
    r = run(*[span(f"t{i}", name="fetch") for i in range(3)], max_repeated_tool_calls=2)
    assert r["loop_warnings"][0]["parent_id"] is None


def test_repeat_check_value_is_max_calls():
    r = run(*[json.loads(x) for x in EXAMPLE.read_text().splitlines()])
    assert check(r, "max-repeated-tool-calls")["value"] == 3


def test_llm_repeats_not_tool_loop():
    r = run(span("p", kind="agent"), *[span(f"l{i}", "p", kind="llm", name="think") for i in range(8)])
    assert r["loop_warnings"] == []


def test_zero_limit_flags_any_tool():
    r = run(span("p", kind="agent"), span("t", "p"), max_repeated_tool_calls=0)
    assert len(r["loop_warnings"]) == 1


def test_sample_loop_with_lower_limit():
    r = run(*[json.loads(x) for x in EXAMPLE.read_text().splitlines()], max_repeated_tool_calls=2)
    assert r["loop_warnings"] == [{"type": "consecutive", "tool": "search_docs", "parent_id": "root", "count": 3, "limit": 2}]


# ------------------------------------------------------------ budgets


def test_duration_breach():
    r = run(span("a", dur=500), max_total_duration_ms=499)
    assert check(r, "max-total-duration-ms")["breached"]


def test_duration_disabled_by_default():
    r = run(span("a", dur=10**9))
    assert check(r, "max-total-duration-ms")["limit"] is None
    assert r["status"] == "pass"


@pytest.mark.parametrize("status", ["error", "ERROR", "failed", "timeout", "exception"])
def test_error_statuses(status):
    r = run(span("a", status=status))
    assert len(r["error_spans"]) == 1 and r["status"] == "fail"


def test_error_budget_allows():
    r = run(span("a", status="error"), span("b", status="ok"), max_error_spans=1)
    assert r["status"] == "pass"


def test_ok_status_variants_pass():
    r = run(span("a", status="ok"), span("b", status="success"), span("c", status="unset"))
    assert r["error_spans"] == []


# ------------------------------------------------------------ markdown


def test_markdown_pass_contents():
    r = run(*[json.loads(x) for x in EXAMPLE.read_text().splitlines()])
    md = gate.render_markdown(r)
    for item in ("Agent Trace Gate: PASS", "Top slow spans", "compose_answer", "max-span-depth", "| off |"):
        assert item in md
    assert "Tool-loop warnings" not in md


def test_markdown_fail_sections():
    r = run(span("a", "ghost"), *[span(f"t{i}", name="x|y") for i in range(6)])
    md = gate.render_markdown(r)
    assert "FAIL" in md and "Tool-loop warnings" in md and "orphans" in md
    assert "x\\|y" in md


# ------------------------------------------------------------ CLI


def test_main_pass(cli):
    assert gate.main() == 0
    out = outputs(cli)
    assert out["status"] == "pass"
    assert out["span-count"] == "9"
    assert out["total-duration-ms"] == "4200"
    assert out["max-depth"] == "3"
    assert out["loop-warnings"] == "0"
    report = json.loads(Path(out["report-path"]).read_text())
    assert report["status"] == "pass"
    assert "Agent Trace Gate" in (cli / "summary").read_text()


def test_main_breach_enforced(cli, monkeypatch):
    monkeypatch.setenv("MAX_REPEATED_TOOL_CALLS", "2")
    assert gate.main() == 1
    assert outputs(cli)["status"] == "fail"
    assert outputs(cli)["loop-warnings"] == "1"


def test_main_breach_warn_only(cli, monkeypatch, capsys):
    monkeypatch.setenv("MAX_TOTAL_DURATION_MS", "1000")
    monkeypatch.setenv("FAIL_ON_BREACH", "false")
    assert gate.main() == 0
    assert outputs(cli)["status"] == "fail"
    assert "::warning" in capsys.readouterr().out


def test_main_custom_report_path(cli, monkeypatch):
    target = cli / "nested" / "r.json"
    monkeypatch.setenv("REPORT_PATH", str(target))
    assert gate.main() == 0
    assert target.is_file()
    assert outputs(cli)["report-path"] == str(target)


def test_main_without_github_env(cli, monkeypatch):
    monkeypatch.delenv("GITHUB_OUTPUT")
    monkeypatch.delenv("GITHUB_STEP_SUMMARY")
    assert gate.main() == 0
    assert not (cli / "outputs").exists()


@pytest.mark.parametrize(
    "key,value",
    [
        ("TRACE_FILE", ""),
        ("TRACE_FILE", "absent.jsonl"),
        ("MAX_TOTAL_DURATION_MS", "abc"),
        ("MAX_TOTAL_DURATION_MS", "-1"),
        ("MAX_TOTAL_DURATION_MS", "inf"),
        ("MAX_SPAN_DEPTH", "1.5"),
        ("MAX_SPAN_DEPTH", "-2"),
        ("MAX_REPEATED_TOOL_CALLS", "x"),
        ("MAX_ERROR_SPANS", "-1"),
        ("FAIL_ON_BREACH", "maybe"),
    ],
)
def test_main_config_errors(cli, monkeypatch, key, value, capsys):
    monkeypatch.setenv(key, value)
    assert gate.main() == 2
    assert not (cli / "outputs").exists()
    assert "::error" in capsys.readouterr().out


@pytest.mark.parametrize("value,expected", [("true", True), ("TRUE", True), ("1", True), ("no", False), ("", True)])
def test_env_bool(monkeypatch, value, expected):
    monkeypatch.setenv("FAIL_ON_BREACH", value)
    assert gate._env_bool("FAIL_ON_BREACH", True) is expected


def test_limits_defaults(monkeypatch):
    for k in ENV_KEYS:
        monkeypatch.delenv(k, raising=False)
    assert gate.limits_from_env() == gate.Limits(None, 12, 4, 0)


def test_action_yml_contract():
    text = (ROOT / "action.yml").read_text()
    for item in ("icon: activity", "color: teal", "trace-file:", "max-total-duration-ms:", "max-span-depth:",
                 "max-repeated-tool-calls:", "max-error-spans:", "fail-on-breach:", "span-count:",
                 "total-duration-ms:", "max-depth:", "loop-warnings:", "report-path:", "agent_trace_action.py"):
        assert item in text
