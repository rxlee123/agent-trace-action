# Agent Trace Loop & Latency Gate
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
[![CI](https://github.com/rxlee123/agent-trace-action/actions/workflows/ci.yml/badge.svg)](https://github.com/rxlee123/agent-trace-action/actions/workflows/ci.yml)
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
[![Release](https://img.shields.io/github/v/release/rxlee123/agent-trace-action)](https://github.com/rxlee123/agent-trace-action/releases)
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
[![License: MIT](https://img.shields.io/badge/License-MIT-teal.svg)](LICENSE)
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
Fail a pull request when an AI agent starts looping on a tool, gets slower, nests too deep or emits error spans. This MIT GitHub Action reads a local JSON or JSONL trace written by your test suite. The Python 3.12 analyzer uses only the standard library, makes no network calls and needs no API keys.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
## What it checks
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
- **Span structure**: duplicate `span_id`s, orphans (parent missing) and parent cycles.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
- **Depth**: span tree depth, with the root at depth 1.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
- **Latency**: summed duration of root spans, plus self time (duration minus children) for every span.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
- **Tool loops**: the same tool called more than `max-repeated-tool-calls` times under one parent, either back to back (`consecutive`) or interleaved with other steps (`excessive`).
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
- **Errors**: spans whose status is `error`, `failed`, `fail`, `exception` or `timeout`.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
## Try it
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
Copy [the example trace](examples/agent-trace.jsonl) into your repository, or point `trace-file` at a trace your tests produce. Save this as `.github/workflows/agent-trace.yml`:
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
```yaml
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
name: Agent trace budget
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
on: [push, pull_request]
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
permissions:
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
  contents: read
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
jobs:
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
  trace:
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
    runs-on: ubuntu-latest
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
    steps:
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
      - uses: actions/checkout@v5
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
      - uses: rxlee123/agent-trace-action@v1
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
        id: trace
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
        with:
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
          trace-file: examples/agent-trace.jsonl
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
          max-total-duration-ms: '5000'
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
          max-span-depth: '12'
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
          max-repeated-tool-calls: '4'
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
          max-error-spans: '0'
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
      - uses: actions/upload-artifact@v4
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
        if: always() && steps.trace.outputs.report-path != ''
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
        with:
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
          name: agent-trace-report
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
          path: ${{ steps.trace.outputs.report-path }}
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
```
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
## Trace format
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
One span per line (JSONL), a JSON array, or `{"spans": [...]}`:
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
```json
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
{"span_id": "s1", "parent_id": "root", "name": "search_docs", "kind": "tool", "duration_ms": 300, "tokens": 0, "status": "ok", "start_ms": 820}
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
```
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| Field | Required | Notes |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| --- | --- | --- |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `span_id` | yes | string or integer, unique |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `parent_id` | no | `null` or empty for roots; `parent_span_id` also accepted |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `name` | yes | tool or step name; tool loops group by this |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `kind` | yes | `llm`, `tool` or `agent` |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `duration_ms` | yes | number >= 0 |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `tokens` | no | integer, default 0 |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `status` | no | default `ok` |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `start_ms` | no | orders siblings; file order is used otherwise |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
## Inputs
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| Input | Default | Description |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| --- | --- | --- |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `trace-file` | required | JSON or JSONL span file |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `max-total-duration-ms` | blank (off) | Maximum summed root-span duration |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `max-span-depth` | `12` | Maximum tree depth |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `max-repeated-tool-calls` | `4` | Maximum calls to one tool under one parent |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `max-error-spans` | `0` | Maximum error spans |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `fail-on-breach` | `true` | Set `false` to report breaches as warnings only |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
## Outputs
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
`status` (`pass` or `fail`), `span-count`, `total-duration-ms`, `max-depth`, `loop-warnings` and `report-path` (absolute path to the JSON report).
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
Exit codes: 0 pass, 1 enforced breach, 2 invalid trace or input.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
## Example Job Summary
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
Run against the bundled sample with `max-repeated-tool-calls: '2'`:
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
## ❌ Agent Trace Gate: FAIL
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
9 spans · 4200 ms total · depth 3 · 2000 tokens · 1 loop warnings
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| Budget | Value | Limit | Result |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| --- | ---: | ---: | :---: |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `span-structure` | 0 | 0 | ✅ ok |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `max-total-duration-ms` | 4200 | 5000 | ✅ ok |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `max-span-depth` | 3 | 12 | ✅ ok |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `max-repeated-tool-calls` | 3 | 2 | ❌ breach |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| `max-error-spans` | 0 | 0 | ✅ ok |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| Span | Kind | Depth | Self ms | Total ms | Tokens | Status |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| --- | --- | ---: | ---: | ---: | ---: | --- |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| compose_answer | llm | 2 | 1000 | 1000 | 540 | ok |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| decide_refund | llm | 3 | 900 | 900 | 820 | ok |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| plan | llm | 2 | 800 | 800 | 640 | ok |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| Tool | Type | Calls | Limit | Parent |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| --- | --- | ---: | ---: | --- |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
| search_docs | consecutive | 3 | 2 | root |
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
## Local run
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
```bash
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
TRACE_FILE=examples/agent-trace.jsonl MAX_TOTAL_DURATION_MS=5000 python src/agent_trace_action.py
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
python -m pip install pytest && python -m pytest -q
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
```
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
## Related
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
- For OpenTelemetry JSON exports, use [`otel_agent_trace_audit.py`](https://gist.github.com/rxlee123/be57248c9ad90f9885aee3e291ab5961) to investigate slow spans locally. This standalone script uses a different input format from the gate.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
- [agent-trace-core](https://github.com/rxlee123/agent-trace-core): MIT Python library for agent trace analysis.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
- More free tools: [rxlee123.github.io](https://rxlee123.github.io/).
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
- This action is free. To investigate a failed latency check, get the [AgentTrace Pro Kit — $19](https://rxlee3.gumroad.com/l/bnngl) for offline flamegraphs and trace comparisons.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
- The [7-in-1 All-Access Suite — $49](https://rxlee3.gumroad.com/l/memccg) includes AgentTrace and PromptDiff alongside the five kits in the [$39 5-in-1 Pro Suite](https://rxlee3.gumroad.com/l/qklfjg).
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
## License
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
MIT. See [LICENSE](LICENSE).
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
## RannyX tools, servers & services
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
Try the interactive [Agent Trace Waterfall](https://rxlee123.github.io/tools/agent-trace-waterfall.html) or browse the [full seven-tool directory](https://rxlee123.github.io/tools/) — free browser tools with no CDN dependencies.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
Paired MCP server: [agent-trace-mcp-server](https://github.com/rxlee123/agent-trace-mcp-server) · Official MCP Registry ID: `io.github.rxlee123/agent-trace-mcp-server`.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
Related live Official MCP Registry / GHCR Docker servers: [agent-ci-mcp-server](https://github.com/rxlee123/agent-ci-mcp-server) (`io.github.rxlee123/agent-ci-mcp-server`, `ghcr.io/rxlee123/agent-ci-mcp-server`), [mcp-guard-mcp-server](https://github.com/rxlee123/mcp-guard-mcp-server) (`io.github.rxlee123/mcp-guard-mcp-server`, `ghcr.io/rxlee123/mcp-guard-mcp-server`), and [rag-eval-mcp-server](https://github.com/rxlee123/rag-eval-mcp-server) (`io.github.rxlee123/rag-eval-mcp-server`, `ghcr.io/rxlee123/rag-eval-mcp-server`).
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
[RannyX Engineering Studio fixed-scope services](https://rxlee123.github.io/#services).
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
<!-- RannyX ecosystem links -->
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
