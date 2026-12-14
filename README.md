# Agent Trace Loop & Latency Gate

[![CI](https://github.com/rxlee123/agent-trace-action/actions/workflows/ci.yml/badge.svg)](https://github.com/rxlee123/agent-trace-action/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/rxlee123/agent-trace-action)](https://github.com/rxlee123/agent-trace-action/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-teal.svg)](LICENSE)

Fail a pull request when an AI agent starts looping on a tool, gets slower, nests too deep or emits error spans. This MIT GitHub Action reads a local JSON or JSONL trace written by your test suite. The Python 3.12 analyzer uses only the standard library, makes no network calls and needs no API keys.

## What it checks

- **Span structure**: duplicate `span_id`s, orphans (parent missing) and parent cycles.
- **Depth**: span tree depth, with the root at depth 1.
- **Latency**: summed duration of root spans, plus self time (duration minus children) for every span.
- **Tool loops**: the same tool called more than `max-repeated-tool-calls` times under one parent, either back to back (`consecutive`) or interleaved with other steps (`excessive`).
- **Errors**: spans whose status is `error`, `failed`, `fail`, `exception` or `timeout`.

## Try it

Copy [the example trace](examples/agent-trace.jsonl) into your repository, or point `trace-file` at a trace your tests produce. Save this as `.github/workflows/agent-trace.yml`:

```yaml
name: Agent trace budget
on: [push, pull_request]
permissions:
  contents: read
jobs:
  trace:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - uses: rxlee123/agent-trace-action@v1
        id: trace
        with:
          trace-file: examples/agent-trace.jsonl
          max-total-duration-ms: '5000'
          max-span-depth: '12'
          max-repeated-tool-calls: '4'
          max-error-spans: '0'
      - uses: actions/upload-artifact@v4
        if: always() && steps.trace.outputs.report-path != ''
        with:
          name: agent-trace-report
          path: ${{ steps.trace.outputs.report-path }}
```

## Trace format

One span per line (JSONL), a JSON array, or `{"spans": [...]}`:

```json
{"span_id": "s1", "parent_id": "root", "name": "search_docs", "kind": "tool", "duration_ms": 300, "tokens": 0, "status": "ok", "start_ms": 820}
```

| Field | Required | Notes |
| --- | --- | --- |
| `span_id` | yes | string or integer, unique |
| `parent_id` | no | `null` or empty for roots; `parent_span_id` also accepted |
| `name` | yes | tool or step name; tool loops group by this |
| `kind` | yes | `llm`, `tool` or `agent` |
| `duration_ms` | yes | number >= 0 |
| `tokens` | no | integer, default 0 |
| `status` | no | default `ok` |
| `start_ms` | no | orders siblings; file order is used otherwise |

## Inputs

| Input | Default | Description |
| --- | --- | --- |
| `trace-file` | required | JSON or JSONL span file |
| `max-total-duration-ms` | blank (off) | Maximum summed root-span duration |
| `max-span-depth` | `12` | Maximum tree depth |
| `max-repeated-tool-calls` | `4` | Maximum calls to one tool under one parent |
| `max-error-spans` | `0` | Maximum error spans |
| `fail-on-breach` | `true` | Set `false` to report breaches as warnings only |

## Outputs

`status` (`pass` or `fail`), `span-count`, `total-duration-ms`, `max-depth`, `loop-warnings` and `report-path` (absolute path to the JSON report).

Exit codes: 0 pass, 1 enforced breach, 2 invalid trace or input.

## Example Job Summary

Run against the bundled sample with `max-repeated-tool-calls: '2'`:

## ❌ Agent Trace Gate: FAIL

9 spans · 4200 ms total · depth 3 · 2000 tokens · 1 loop warnings

| Budget | Value | Limit | Result |
| --- | ---: | ---: | :---: |
| `span-structure` | 0 | 0 | ✅ ok |
| `max-total-duration-ms` | 4200 | 5000 | ✅ ok |
| `max-span-depth` | 3 | 12 | ✅ ok |
| `max-repeated-tool-calls` | 3 | 2 | ❌ breach |
| `max-error-spans` | 0 | 0 | ✅ ok |

| Span | Kind | Depth | Self ms | Total ms | Tokens | Status |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| compose_answer | llm | 2 | 1000 | 1000 | 540 | ok |
| decide_refund | llm | 3 | 900 | 900 | 820 | ok |
| plan | llm | 2 | 800 | 800 | 640 | ok |

| Tool | Type | Calls | Limit | Parent |
| --- | --- | ---: | ---: | --- |
| search_docs | consecutive | 3 | 2 | root |

## Local run

```bash
TRACE_FILE=examples/agent-trace.jsonl MAX_TOTAL_DURATION_MS=5000 python src/agent_trace_action.py
python -m pip install pytest && python -m pytest -q
```

## Related

- For OpenTelemetry JSON exports, use [`otel_agent_trace_audit.py`](https://gist.github.com/rxlee123/be57248c9ad90f9885aee3e291ab5961) to investigate slow spans locally. This standalone script uses a different input format from the gate.
- Estimate how many runs can fail with the [AI Agent SLO & Error-Budget Calculator](https://rxlee123.github.io/tools/agent-slo-error-budget.html).
- Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

- [agent-trace-core](https://github.com/rxlee123/agent-trace-core): MIT Python library for agent trace analysis.
- More free tools: [rxlee123.github.io](https://rxlee123.github.io/).
- This action is free. To investigate a failed latency check, get the [AgentTrace Pro Kit — $19](https://rxlee3.gumroad.com/l/bnngl) for offline flamegraphs and trace comparisons.
- The [7-in-1 All-Access Suite — $49](https://rxlee3.gumroad.com/l/memccg) includes AgentTrace and PromptDiff alongside the five kits in the [$39 5-in-1 Pro Suite](https://rxlee3.gumroad.com/l/qklfjg).

## License

MIT. See [LICENSE](LICENSE).

## RannyX tools, servers & services

Try the interactive [Agent Trace Waterfall](https://rxlee123.github.io/tools/agent-trace-waterfall.html) or browse the [full seven-tool directory](https://rxlee123.github.io/tools/) — free browser tools with no CDN dependencies.

Paired MCP server: [agent-trace-mcp-server](https://github.com/rxlee123/agent-trace-mcp-server) · Official MCP Registry ID: `io.github.rxlee123/agent-trace-mcp-server`.

Related live Official MCP Registry / GHCR Docker servers: [agent-ci-mcp-server](https://github.com/rxlee123/agent-ci-mcp-server) (`io.github.rxlee123/agent-ci-mcp-server`, `ghcr.io/rxlee123/agent-ci-mcp-server`), [mcp-guard-mcp-server](https://github.com/rxlee123/mcp-guard-mcp-server) (`io.github.rxlee123/mcp-guard-mcp-server`, `ghcr.io/rxlee123/mcp-guard-mcp-server`), and [rag-eval-mcp-server](https://github.com/rxlee123/rag-eval-mcp-server) (`io.github.rxlee123/rag-eval-mcp-server`, `ghcr.io/rxlee123/rag-eval-mcp-server`).

[RannyX Engineering Studio fixed-scope services](https://rxlee123.github.io/#services).

<!-- RannyX ecosystem links -->
