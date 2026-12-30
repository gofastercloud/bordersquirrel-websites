+++
title = "Telltale: Lightweight Metrics Engine | BorderSquirrel"
slug = "index"
date = "2026-12-30"
status = "published"
author = "Dave Barton"
locale = "en-AU"
template = "home"
eyebrow = "Agent-ready metrics engine"
og_image = "https://telltale.bordersquirrel.io/hero/telltale_poster.jpg"
canonical_url = "https://telltale.bordersquirrel.io/"
tags = ["metrics", "telemetry", "mcp", "open-source"]
description = "MIT open-source metrics engine (v0.1.2): 1.45 MiB peak RAM across 1.1B records, 1.68M/s anomaly ingest, Learning Mode, and 11 MCP tools."
+++

# Catch real service drift without heavy metrics clusters.

Track service health inside a steady memory footprint. Warm-up stays quiet until traffic settles, giving your coding agent plain answers on drift.

[Inspect benchmark receipts](#benchmarks)
[Copy setup prompt](#agent-setup)
[MIT source on GitHub](https://github.com/gofastercloud/telltale)

![Telltale pulse visual showing steady baseline tracking.](hero/telltale_poster.jpg)

## Replay Proof Strip

- **v0.1.2 current release:** MIT open source at `github.com/gofastercloud/telltale`.
- **1.45 MiB peak resident RAM:** Fixed ring ceiling overwriting older slots in place.
- **1.1B records replayed:** Sustained replay run confirming flat memory growth.
- **1.68M/s anomaly ingest:** In-process scoring with rolling mean and variance.
- **11 MCP tools:** Ingest, query, anomaly, learning, and health calls.

## What the Numbers Actually Measure {#benchmarks}

Telltale v0.1.2 is MIT open source under [gofastercloud/telltale](https://github.com/gofastercloud/telltale). Every throughput figure depends on transport scope, so in-process and Unix Domain Socket caveats sit right beside the readings.

- **Ring buffer write (in-process), 348M /s:** Pre-warmed ring write inside the same process without parsing, socket hops, or context switches.
- **Full anomaly ingest (stats + drift), 1.68M /s:** In-process rolling mean, variance, drift checks, and scoring per record.
- **Peak resident memory ceiling, 1.45 MiB:** Isolated replay ring ceiling across 1.1B records.

### Apple Silicon Benchmark Receipts (commit `2209af5`)

Verified run: zero-fork native probes, `--iters 512` under active load, 0 dropped. Single-host readings, not cross-platform guarantees.

- **Release binary:** 1.85 MB (Apple Silicon build at commit `2209af5`).
- **Peak RSS (live):** 4.03 MiB (full process with native probes, 0 dropped).
- **Welford/EWMA:** 35.3M ops/s (in-process online stats kernel, `--iters 512`).
- **Ring push:** 18.1M ops/s (in-process bounded ring write, `--iters 512`).
- **256-series record:** 5.27M ops/s (in-process multi-series fan-out, `--iters 512`).
- **Full ingest+MAD:** 1.11M ops/s (in-process scoring and drift check, p99 1.2us).
- **Live 0700 UDS ingest:** 54,301 req/s (`POST /v1/ingest`, p50 17.7us, p99 27.9us).
- **Host probe + scrape:** 29.2ms p50 (zero-fork native probes and `/metrics` scrape).

**Measurement caveats:** In-process rates exclude socket framing, HTTP parsing, and context switches. Compare live daemon traffic using 0700 UDS `POST /v1/ingest` (54,301 req/s) and host probe plus `/metrics` scrape (29.2ms p50). Crossing a Unix Domain Socket adds framing, syscalls, and scheduler jitter; always batch writes over IPC. Results on Apple Silicon will vary on Linux, virtualised hosts, or busy remote links.

## Tell Your Agent to Set Up Telltale {#agent-setup}

Copy this prompt into your coding agent. Telltale is not suited for multi-year cold storage or petabyte SQL joins.

```text
Set up Telltale in this repo: configure a bounded 1.45 MiB ring buffer, start Learning Mode on our core latency and error metrics, register the 11-tool Telltale MCP server over UDS, and confirm tt_health reports ok with zero dropped samples.
```

### 60-Second Human CLI Quickstart

Start `telltaled` over a private Unix Domain Socket, ingest one sample, and run a quick `/metrics` smoke test before registering your agent. See [gofastercloud/telltale](https://github.com/gofastercloud/telltale) for build steps and release artefacts.

```sh
telltaled --socket /tmp/telltale.sock &
curl -sf --unix-socket /tmp/telltale.sock \
  -H "content-type: application/json" \
  -d '{"metric":"http_latency_ms","value":12.4}' \
  http://localhost/v1/ingest
curl -sf --unix-socket /tmp/telltale.sock \
  http://localhost/metrics | head -n 5
```

**OS support matrix:**

- **macOS (Apple Silicon, arm64):** Validated. Benchmark receipts above (commit `2209af5`) cover zero-fork native probes, bounded ring storage, and live `0700` UDS ingest.
- **Linux:** Supported target. Run the `telltaled` smoke test on your host kernel and virtualisation layer before quoting throughput or RSS readings.

### Three-Phase Learning Mode

- **Phase 1, Observe:** Records latency, error rate, and queue depth quietly while `tt_learning_status` tracks progress toward the baseline target.
- **Phase 2, Lock:** Once variance stabilises, the expected band locks in. Adjust cooldowns via `tt_set_policy` before arming notifications.
- **Phase 3, Guard:** When a sample jumps outside the band, Telltale logs the z-score, expected range, and observed delta. Reset cleanly with `tt_baseline_reset`.

## 11-Tool MCP Server Reference

### Ingest (2)

- **`tt_ingest`:** Append a single sample or batch into the ring buffer and anomaly scorer (`metric, value, ts_ns, tags?` -> `accepted, dropped, anomaly_flag`).
- **`tt_ring_status`:** Inspect ring occupancy, wrap count, overwritten slots, and active capacity (`ring_id?` -> `capacity, used, wraps, drops`).

### Query (3)

- **`tt_query_series`:** Read raw time-window samples for a metric key and optional tag filter (`metric, since_ns, limit` -> `samples[], truncated`).
- **`tt_summary`:** Compute min, max, mean, p50, p95, and p99 across a rolling window (`metric, window_ms` -> `count, min, max, p50, p95, p99`).
- **`tt_list_metrics`:** List tracked metric names with sample counts and last-seen timestamps (`prefix?` -> `metrics[{name, count, last_ns}]`).

### Anomalies and Learning (4)

- **`tt_anomalies`:** Return flagged deviations ordered by severity and recency (`since_ns?, min_zscore?` -> `events[{metric, zscore, band}]`).
- **`tt_explain_anomaly`:** Show expected baseline band, observed reading, and drift delta (`event_id` -> `expected, observed, delta, cause`).
- **`tt_learning_status`:** Check Learning Mode warm-up progress, sample count, and lock state (`metric?` -> `phase, samples, required, locked`).
- **`tt_baseline_reset`:** Reset learned baseline statistics after a known deploy or hardware swap (`metric, reason` -> `reset_ok, new_phase`).

### Operations (2)

- **`tt_set_policy`:** Set alert thresholds, quiet cooldowns, and escalation rules (`metric, z_thresh, cooldown_s` -> `policy_version, active`).
- **`tt_health`:** Report process uptime, UDS socket readiness, peak RSS, and ingest lag (`none` -> `ok, rss_bytes, uds_ready, lag_ms`).

## Trust Dossier and Launch Readiness

- **Licence:** MIT open source at `github.com/gofastercloud/telltale` (release v0.1.2).
- **Ring buffer vs live daemon:** 348M /s is in-process only. Live process RSS with native probes is 4.03 MiB, whereas 1.45 MiB is the isolated replay ring ceiling.
- **Site policy:** `script-src 'self'`, HSTS, same-origin COOP/CORP, and `connect-src 'self'`.
- **Analytics beacon:** Strict CSP blocks external analytics beacons, keeping pages free of visitor tracking.
- **Launch ready:** Bounded 1.45 MiB ring, three-phase Learning Mode, 11-tool MCP interface, and MIT release v0.1.2.
- **Planned:** Broader multi-host UDS batched daemon benchmark suites.

[MIT Source](https://github.com/gofastercloud/telltale)
[BorderSquirrel Hub](https://bordersquirrel.io/)
