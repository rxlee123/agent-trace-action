"""Agent trace CI gate: span DAG checks, depth, latency, tool loops and error budgets.

Zero dependencies. Reads configuration from environment variables set by action.yml.
Exit codes: 0 = pass (or breach with fail-on-breach=false), 1 = enforced breach, 2 = bad input.
"""

from __future__ import annotations

import json
import math
import os
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

KINDS = ("llm", "tool", "agent")
ERROR_STATUSES = {"error", "failed", "fail", "exception", "timeout"}
TOP_SLOW = 5


class TraceError(ValueError):
    """Invalid trace file or configuration."""


@dataclass
class Span:
    span_id: str
    parent_id: str | None
    name: str
    kind: str
    duration_ms: float
    tokens: int
    status: str
    order: float
    index: int
    children: list["Span"] = field(default_factory=list)
    depth: int = 0

    @property
    def is_error(self) -> bool:
        return self.status.lower() in ERROR_STATUSES

    @property
    def self_ms(self) -> float:
        return max(0.0, self.duration_ms - sum(c.duration_ms for c in self.children))


# ---------------------------------------------------------------- loading


def _number(value: Any, what: str, where: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TraceError(f"{where}: {what} must be a number")
    if not math.isfinite(value) or value < 0:
        raise TraceError(f"{where}: {what} must be finite and >= 0")
    return float(value)


def _ident(value: Any, what: str, where: str) -> str:
    if isinstance(value, bool) or not isinstance(value, (str, int)) or str(value) == "":
        raise TraceError(f"{where}: {what} must be a non-empty string or integer")
    return str(value)


def parse_span(raw: Any, index: int) -> Span:
    where = f"span #{index + 1}"
    if not isinstance(raw, dict):
        raise TraceError(f"{where}: must be an object")
    span_id = _ident(raw.get("span_id"), "span_id", where)
    parent = raw.get("parent_id", raw.get("parent_span_id"))
    parent_id = None if parent in (None, "") else _ident(parent, "parent_id", where)
    name = raw.get("name")
    if not isinstance(name, str) or not name.strip():
        raise TraceError(f"{where}: name must be a non-empty string")
    kind = raw.get("kind")
    if kind not in KINDS:
        raise TraceError(f"{where}: kind must be one of {', '.join(KINDS)}")
    duration = _number(raw.get("duration_ms"), "duration_ms", where)
    tokens_raw = raw.get("tokens", 0)
    if tokens_raw is None:
        tokens_raw = 0
    if isinstance(tokens_raw, bool) or not isinstance(tokens_raw, int) or tokens_raw < 0:
        raise TraceError(f"{where}: tokens must be a non-negative integer")
    status = raw.get("status", "ok")
    if status is None:
        status = "ok"
    if not isinstance(status, str):
        raise TraceError(f"{where}: status must be a string")
    start = raw.get("start_ms")
    order = float(index) if start is None else _number(start, "start_ms", where)
    return Span(span_id, parent_id, name.strip(), kind, duration, tokens_raw, status, order, index)


def load_spans(path: str | Path) -> list[Span]:
    p = Path(path)
    if not p.is_file():
        raise TraceError(f"trace file not found: {path}")
    text = p.read_text(encoding="utf-8").strip()
    if not text:
        raise TraceError("trace file is empty")
    records: list[Any]
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        data = None
        records = []
        for n, line in enumerate(text.splitlines(), 1):
            if not line.strip():
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise TraceError(f"line {n}: invalid JSON ({exc.msg})") from None
    if data is not None:
        if isinstance(data, dict) and isinstance(data.get("spans"), list):
            records = data["spans"]
        elif isinstance(data, list):
            records = data
        elif isinstance(data, dict):
            records = [data]
        else:
            raise TraceError("trace must be a JSON array, {\"spans\": [...]}, or JSONL")
    if not records:
        raise TraceError("trace contains no spans")
    return [parse_span(r, i) for i, r in enumerate(records)]


# ---------------------------------------------------------------- analysis


def build_tree(spans: list[Span]) -> dict[str, Any]:
    """Link children, detect duplicates, orphans and cycles, assign depths (root = 1)."""
    by_id: dict[str, Span] = {}
    duplicates: list[str] = []
    for s in spans:
        if s.span_id in by_id:
            duplicates.append(s.span_id)
        else:
            by_id[s.span_id] = s
    unique = list(by_id.values())
    orphans = [s.span_id for s in unique if s.parent_id is not None and s.parent_id not in by_id]
    self_parent = [s.span_id for s in unique if s.parent_id == s.span_id]

    # Cycle detection: follow parent pointers with colouring.
    in_cycle: set[str] = set()
    state: dict[str, int] = {}  # 1 = visiting, 2 = done
    for start in unique:
        path: list[str] = []
        cur: str | None = start.span_id
        while cur is not None and cur in by_id and state.get(cur) != 2:
            if state.get(cur) == 1:
                in_cycle.update(path[path.index(cur):])
                break
            state[cur] = 1
            path.append(cur)
            cur = by_id[cur].parent_id
        for sid in path:
            state[sid] = 2

    roots: list[Span] = []
    for s in unique:
        if s.span_id in in_cycle:
            continue
        if s.parent_id is None or s.parent_id not in by_id:
            roots.append(s)
        else:
            by_id[s.parent_id].children.append(s)
    for s in unique:
        s.children.sort(key=lambda c: (c.order, c.index))

    stack = [(r, 1) for r in roots]
    while stack:
        node, d = stack.pop()
        node.depth = d
        stack.extend((c, d + 1) for c in node.children)

    return {
        "spans": unique,
        "roots": roots,
        "duplicates": duplicates,
        "orphans": orphans,
        "cycles": sorted(in_cycle),
        "self_parent": self_parent,
    }


def max_tool_repeats(spans: list[Span]) -> int:
    """Highest number of calls to one tool under a single parent (roots share one group)."""
    counts: dict[tuple[str | None, str], int] = {}
    for s in spans:
        if s.kind == "tool" and s.depth > 0:
            key = (s.parent_id if s.depth > 1 else None, s.name)
            counts[key] = counts.get(key, 0) + 1
    return max(counts.values(), default=0)


def find_tool_loops(roots: list[Span], limit: int) -> list[dict[str, Any]]:
    """Flag sibling tool calls to the same tool: consecutive runs or total count above limit."""
    warnings: list[dict[str, Any]] = []
    groups: list[tuple[str | None, list[Span]]] = [(None, sorted(roots, key=lambda c: (c.order, c.index)))]
    stack = list(roots)
    while stack:
        node = stack.pop()
        groups.append((node.span_id, node.children))
        stack.extend(node.children)
    for parent, kids in groups:
        tools = [k for k in kids if k.kind == "tool"]
        if not tools:
            continue
        flagged: set[str] = set()
        run_name, run = None, 0
        best: dict[str, int] = {}
        for k in kids:
            if k.kind == "tool" and k.name == run_name:
                run += 1
            elif k.kind == "tool":
                run_name, run = k.name, 1
            else:
                run_name, run = None, 0
            if run_name is not None:
                best[run_name] = max(best.get(run_name, 0), run)
        for name, length in best.items():
            if length > limit:
                flagged.add(name)
                warnings.append({"type": "consecutive", "tool": name, "parent_id": parent, "count": length, "limit": limit})
        counts: dict[str, int] = {}
        for t in tools:
            counts[t.name] = counts.get(t.name, 0) + 1
        for name, total in counts.items():
            if name not in flagged and total > limit:
                warnings.append({"type": "excessive", "tool": name, "parent_id": parent, "count": total, "limit": limit})
    warnings.sort(key=lambda w: (-w["count"], w["tool"], str(w["parent_id"])))
    return warnings


@dataclass
class Limits:
    max_total_duration_ms: float | None = None
    max_span_depth: int = 12
    max_repeated_tool_calls: int = 4
    max_error_spans: int = 0


def analyze(spans: list[Span], limits: Limits) -> dict[str, Any]:
    tree = build_tree(spans)
    unique: list[Span] = tree["spans"]
    roots: list[Span] = tree["roots"]
    total = sum(r.duration_ms for r in roots)
    max_depth = max((s.depth for s in unique), default=0)
    errors = [s for s in unique if s.is_error]
    loops = find_tool_loops(roots, limits.max_repeated_tool_calls)
    by_kind = {k: {"count": 0, "duration_ms": 0.0, "self_ms": 0.0, "tokens": 0} for k in KINDS}
    for s in unique:
        b = by_kind[s.kind]
        b["count"] += 1
        b["duration_ms"] += s.duration_ms
        b["self_ms"] += s.self_ms
        b["tokens"] += s.tokens
    slow = sorted(unique, key=lambda s: (-s.self_ms, -s.duration_ms, s.index))[:TOP_SLOW]

    structure = bool(tree["duplicates"] or tree["orphans"] or tree["cycles"])
    checks = [
        {
            "name": "span-structure",
            "value": len(tree["duplicates"]) + len(tree["orphans"]) + len(tree["cycles"]),
            "limit": 0,
            "breached": structure,
        },
        {
            "name": "max-total-duration-ms",
            "value": _clean(total),
            "limit": None if limits.max_total_duration_ms is None else _clean(limits.max_total_duration_ms),
            "breached": limits.max_total_duration_ms is not None and total > limits.max_total_duration_ms,
        },
        {"name": "max-span-depth", "value": max_depth, "limit": limits.max_span_depth, "breached": max_depth > limits.max_span_depth},
        {
            "name": "max-repeated-tool-calls",
            "value": max_tool_repeats(unique),
            "limit": limits.max_repeated_tool_calls,
            "breached": bool(loops),
        },
        {"name": "max-error-spans", "value": len(errors), "limit": limits.max_error_spans, "breached": len(errors) > limits.max_error_spans},
    ]
    status = "fail" if any(c["breached"] for c in checks) else "pass"
    return {
        "status": status,
        "span_count": len(unique),
        "root_count": len(roots),
        "total_duration_ms": _clean(total),
        "max_depth": max_depth,
        "total_tokens": sum(s.tokens for s in unique),
        "error_spans": [{"span_id": s.span_id, "name": s.name, "status": s.status} for s in errors],
        "loop_warnings": loops,
        "structure": {k: tree[k] for k in ("duplicates", "orphans", "cycles", "self_parent")},
        "by_kind": {k: {kk: _clean(vv) for kk, vv in v.items()} for k, v in by_kind.items()},
        "top_slow_spans": [
            {
                "span_id": s.span_id,
                "name": s.name,
                "kind": s.kind,
                "depth": s.depth,
                "duration_ms": _clean(s.duration_ms),
                "self_ms": _clean(s.self_ms),
                "tokens": s.tokens,
                "status": s.status,
            }
            for s in slow
        ],
        "checks": checks,
    }


def _clean(v: Any) -> Any:
    if isinstance(v, float) and v.is_integer():
        return int(v)
    if isinstance(v, float):
        return round(v, 3)
    return v


def _md(text: Any) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def render_markdown(report: dict[str, Any]) -> str:
    icon = "✅" if report["status"] == "pass" else "❌"
    lines = [
        f"## {icon} Agent Trace Gate: {report['status'].upper()}",
        "",
        f"{report['span_count']} spans · {report['total_duration_ms']} ms total · depth {report['max_depth']} · "
        f"{report['total_tokens']} tokens · {len(report['loop_warnings'])} loop warnings",
        "",
        "| Budget | Value | Limit | Result |",
        "| --- | ---: | ---: | :---: |",
    ]
    for c in report["checks"]:
        limit = "off" if c["limit"] is None else c["limit"]
        lines.append(f"| `{c['name']}` | {c['value']} | {limit} | {'❌ breach' if c['breached'] else '✅ ok'} |")
    lines += ["", "### Top slow spans (by self time)", "", "| Span | Kind | Depth | Self ms | Total ms | Tokens | Status |",
              "| --- | --- | ---: | ---: | ---: | ---: | --- |"]
    for s in report["top_slow_spans"]:
        lines.append(
            f"| {_md(s['name'])} | {s['kind']} | {s['depth']} | {s['self_ms']} | {s['duration_ms']} | {s['tokens']} | {_md(s['status'])} |"
        )
    if report["loop_warnings"]:
        lines += ["", "### Tool-loop warnings", "", "| Tool | Type | Calls | Limit | Parent |", "| --- | --- | ---: | ---: | --- |"]
        for w in report["loop_warnings"]:
            lines.append(f"| {_md(w['tool'])} | {w['type']} | {w['count']} | {w['limit']} | {_md(w['parent_id'] or '(root)')} |")
    st = report["structure"]
    if st["duplicates"] or st["orphans"] or st["cycles"]:
        lines += ["", "### Span structure problems", ""]
        for key in ("duplicates", "orphans", "cycles"):
            if st[key]:
                lines.append(f"- **{key}**: {', '.join(f'`{_md(x)}`' for x in st[key])}")
    lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------- CLI / action glue


def _env_int(name: str, default: int) -> int:
    raw = os.environ.get(name, "").strip()
    if raw == "":
        return default
    try:
        value = int(raw)
    except ValueError:
        raise TraceError(f"{name} must be a non-negative integer, got {raw!r}") from None
    if value < 0:
        raise TraceError(f"{name} must be a non-negative integer, got {raw!r}")
    return value


def _env_bool(name: str, default: bool) -> bool:
    raw = os.environ.get(name, "").strip().lower()
    if raw == "":
        return default
    if raw in ("true", "1", "yes"):
        return True
    if raw in ("false", "0", "no"):
        return False
    raise TraceError(f"{name} must be true or false, got {raw!r}")


def limits_from_env() -> Limits:
    raw = os.environ.get("MAX_TOTAL_DURATION_MS", "").strip()
    total: float | None = None
    if raw:
        try:
            total = float(raw)
        except ValueError:
            raise TraceError(f"MAX_TOTAL_DURATION_MS must be a number, got {raw!r}") from None
        if not math.isfinite(total) or total < 0:
            raise TraceError(f"MAX_TOTAL_DURATION_MS must be finite and >= 0, got {raw!r}")
    return Limits(
        max_total_duration_ms=total,
        max_span_depth=_env_int("MAX_SPAN_DEPTH", 12),
        max_repeated_tool_calls=_env_int("MAX_REPEATED_TOOL_CALLS", 4),
        max_error_spans=_env_int("MAX_ERROR_SPANS", 0),
    )


def _append(env_name: str, text: str) -> None:
    target = os.environ.get(env_name)
    if target:
        with open(target, "a", encoding="utf-8") as fh:
            fh.write(text)


def main() -> int:
    try:
        trace = os.environ.get("TRACE_FILE", "").strip()
        if not trace:
            raise TraceError("TRACE_FILE (input trace-file) is required")
        limits = limits_from_env()
        enforce = _env_bool("FAIL_ON_BREACH", True)
        report = analyze(load_spans(trace), limits)
    except TraceError as exc:
        print(f"::error title=agent-trace-action::{exc}")
        return 2

    out_path = os.environ.get("REPORT_PATH", "").strip()
    if not out_path:
        out_path = str(Path(os.environ.get("RUNNER_TEMP") or ".") / "agent-trace-report.json")
    out = Path(out_path).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    outputs = {
        "status": report["status"],
        "span-count": report["span_count"],
        "total-duration-ms": report["total_duration_ms"],
        "max-depth": report["max_depth"],
        "loop-warnings": len(report["loop_warnings"]),
        "report-path": str(out),
    }
    _append("GITHUB_OUTPUT", "".join(f"{k}={v}\n" for k, v in outputs.items()))
    markdown = render_markdown(report)
    _append("GITHUB_STEP_SUMMARY", markdown)
    print(markdown)

    breached = [c["name"] for c in report["checks"] if c["breached"]]
    if breached:
        level = "error" if enforce else "warning"
        print(f"::{level} title=agent-trace-action::budget breached: {', '.join(breached)}")
        return 1 if enforce else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
