# Brand Positioning Brief v3: Telltale

- **Property:** `telltale.bordersquirrel.io` (`telltale`)
- **Role:** Product site for the MIT open-source lightweight metrics and anomaly engine
- **Licence:** MIT open source (`https://github.com/gofastercloud/telltale`)
- **Routes:** `/` (What and Why), `/trust` (Receipts and Launch Readiness)
- **Voice:** Calm, candid, measurement-first Australian English with zero hype

> **Directory note:** This brief remains in its existing directory for path continuity; the canonical brand, domain, and repository are **Telltale** (`telltale.bordersquirrel.io`).

## 1. Product Summary and Best-Fit Reader

Telltale is an MIT open-source metrics and anomaly engine that watches service pulse, drift, and anomalies inside a fixed memory ceiling without requiring a heavyweight database cluster. Warm-up stays quiet while normal traffic settles, then coding agents receive clear, structured answers when metrics genuinely pull away from baseline.

- **Best-fit reader:** Backend engineers, solo operators, and agent teams who want honest anomaly alerts without running sprawling time-series infrastructure or waking up to false positives on fresh deploys.
- **Trigger moment:** An observability stack consumed more memory than the app it watched, or noisy static thresholds trained the team to mute alerts altogether.
- **Not for:** Organisations needing multi-year distributed cold storage, petabyte ad-hoc SQL joins across regions, or a commercial dashboard suite with built-in billing.

## 2. April Dunford Positioning Chain

| Link | Positioning Statement |
| --- | --- |
| **Alternative** | Heavyweight time-series clusters that consume gigabytes of RAM just to idle, paired with static thresholds that page humans during every deploy warm-up. |
| **Attribute** | An MIT open-source fixed-ceiling ring buffer with built-in rolling statistics, a three-phase Learning Mode warm-up, and an eleven-tool Model Context Protocol interface. |
| **Capability** | Hold monitoring memory strictly flat, keep alerts quiet until baseline variance settles, and let coding agents query deviations and expected ranges directly. |
| **Outcome** | Spot real service drift early without paying the infrastructure tax or suffering false-alarm fatigue at 2 am. |
| **Category** | MIT open-source, lightweight, agent-ready metrics and anomaly engine. |

## 3. Hormozi and Haines Offer Framing

**Core Offer:** Track service health and real drift inside a fixed memory ceiling, quiet warm-up window, and direct agent tooling configured from one copyable prompt, released as MIT open source.

| Value Equation Lever | How Telltale Moves It |
| --- | --- |
| **Dream Outcome** | Reliable early warning for real drift with quiet nights during normal deploys and a tiny footprint. |
| **Perceived Likelihood** | Reproducible replay and Apple Silicon benchmark receipts paired directly with candid in-process versus socket caveats, plus MIT open-source code you can inspect. |
| **Time Delay** | Copy one setup prompt from `#agent-setup` to configure buffering, Learning Mode, and health checks in a single pass. |
| **Effort and Sacrifice** | Drop cluster setup, vendor lock-in, tuning spreadsheets, and manual alert resets after routine releases. |

- **Honest caveats:** Raw ring-write speed reflects an embedded in-process hot path, never a networked daemon. Crossing a Unix Domain Socket adds framing, syscalls, and scheduler jitter, so always batch writes over IPC and never quote an in-process figure as a socket rate. Apple Silicon receipts at commit `2209af5` are single-host readings, not cross-platform guarantees.
- **Low-friction first step:** Review the benchmark scope table and copy the setup prompt inside `#agent-setup`.

## 4. Headline Gate (`Now you can...`)

- **Gate draft:** `Now you can catch real service drift and stop false alerts without running a heavy metrics cluster.`
- **Rejected draft 1:** `Keep your metrics beating inside 1.45 MiB.` (Places raw memory specs in the headline instead of the operational outcome.)
- **Rejected draft 2:** `High-speed ring buffer with eleven MCP tools.` (Leads with internal plumbing and tool counts rather than relief.)
- **Approved `/` H1 (8 words):** `Catch real service drift without heavy metrics clusters.`

## 5. Page-Zone Spec Budget

Each zone carries one distinct job. Copy keeps engineering metrics strictly below the hero fold inside `data-zone="proof"`.

### Zone A: Hero (`data-zone="hero"`, What and Why Only)

Plain operational relief, clear MIT open-source attribution, and calm verb-first CTAs. Zero socket addresses, zero protocol internals, zero setup prompts, zero visible prompt captions, and zero trailing arrow characters on CTAs.

- **Eyebrow (3 words, budget `<= 4`):** `Agent-ready metrics engine`
- **H1 (8 words, budget `5-9`):** `Catch real service drift without heavy metrics clusters.`
- **Subtitle (22 words, budget `18-28`):** `Track service health inside a steady memory footprint. Warm-up stays quiet until traffic settles, giving your coding agent plain answers on drift.`
- **Primary CTA (3 words, verb-first):** `Inspect benchmark receipts`
- **Secondary CTA (3 words, verb-first):** `Copy setup prompt`
- **Quiet route links:** `MIT source on GitHub` (`https://github.com/gofastercloud/telltale`), `Read trust receipts` (`./trust/index.html`), `Watch launch film` (`https://cutaway.bordersquirrel.io/#film-telltale`)
- **Hero artwork note:** Screen-reader `alt` description only (`Telltale pulse visual showing steady baseline tracking.`). Keep visible prompt captions and raw asset paths off the rendered page.

### Zone B: Unboxed Proof Ledger (`data-zone="proof"`, 4 items, budget `3-4`)

Rendered as a clean typographic ledger separated by thin hairlines, followed by the verified Apple Silicon benchmark receipts grid (commit `2209af5`).

| Figure | Label | Plain Scope |
| --- | --- | --- |
| `1.45 MiB` | Peak resident RAM | Fixed ring ceiling overwriting older slots in place |
| `1.1B` | Records replayed | Sustained replay run confirming flat memory |
| `1.68M/s` | Anomaly ingest | In-process scoring with mean and variance |
| `11 tools` | MCP interface | Ingest, query, anomaly, and health calls |

### Zone C: Replay Visualiser, Setup Prompt, MCP Explorer, and Trust Dossier

- **Benchmark caveats (`#benchmarks`):** Interactive toggle separating `In-process caveats` from `UDS caveats`. Verified Apple Silicon readings (commit `2209af5`, `--iters 512`, `0 dropped`): `1.85 MB` release binary, `4.03 MiB` live peak RSS, `35.3M ops/s` Welford/EWMA, `18.1M ops/s` ring push, `5.27M ops/s` 256-series record, `1.11M ops/s` full ingest+MAD (`p99 1.2us`), `54,301 req/s` live `0700` UDS `POST /v1/ingest` (`p50 17.7us / p99 27.9us`), and `29.2ms p50` host probe + `/metrics` scrape.
- **One-click setup prompt and Learning Mode (`#agent-setup`):** Copyable prompt configuring the bounded `1.45 MiB` ring, Learning Mode (`Observe`, `Lock`, `Guard`), and the 11-tool MCP server over UDS with `tt_health`.
- **11-tool MCP explorer (`#mcp-explorer`):** Filterable keyboard-accessible listbox covering `tt_ingest`, `tt_ring_status`, `tt_query_series`, `tt_summary`, `tt_list_metrics`, `tt_anomalies`, `tt_explain_anomaly`, `tt_learning_status`, `tt_baseline_reset`, `tt_set_policy`, and `tt_health`.
- **Trust dossier (`#trust` and `/trust/index.html`):** Benchmark scopes, caveats, MIT licence, and launch-readiness status.
- **Launch film link:** Points strictly out to `https://cutaway.bordersquirrel.io/#film-telltale`.

## 6. Verified Receipts and Launch Readiness

| Metric | Receipt | Scope / Caveat |
| --- | --- | --- |
| **Licence** | MIT open source | Permissive licence at `github.com/gofastercloud/telltale` for inspection and deployment. |
| **Ring buffer write** | `348M /s` | Embedded in-process hot path only; excludes parsing, socket hops, and context switches. |
| **Full anomaly ingest** | `1.68M /s` | In-process rolling mean, variance, drift check, and scoring per record. |
| **Peak resident RAM** | `1.45 MiB` | Fixed ring ceiling; older slots overwrite in place across `1.1B` replayed records. |
| **Agent interface** | `11 MCP tools` | Grouped across ingest (`2`), query (`3`), anomalies and learning (`4`), and ops (`2`). |
| **Site policy** | `script-src 'self'` | External hashed bundles, same-origin COOP/CORP, and `connect-src 'self'`. |

| Capability | Status | Scope |
| --- | --- | --- |
| Bounded `1.45 MiB` ring and rolling anomaly scorer | **Launch ready** | Verified across `1.1B` replayed records in-process. |
| Three-phase Learning Mode (`Observe`, `Lock`, `Guard`) | **Launch ready** | Holds warm-up alerts quiet until baseline variance settles. |
| Eleven-tool MCP surface and `tt_health` check | **Launch ready** | Filterable reference with input and return shapes. |
| MIT open-source release licensing | **Launch ready** | Published at `github.com/gofastercloud/telltale`. |
| Published UDS batched daemon benchmarks | **Planned** | Single-host Apple Silicon readings exist; cross-platform socket benchmarks are a post-sprint addition. |

## 7. Pre-Publish Gate Checklist

- [x] Page-Zone Spec Budget verified: eyebrow `3` (`<= 4`), H1 `8` (`5-9`), subtitle `22` (`18-28`), `4` unboxed ledger items (`3-4`), CTAs `3` words verb-first with zero trailing arrows.
- [x] Canonical `Telltale` (`telltale.bordersquirrel.io`) and `tt_*` tool names enforced with zero legacy identifiers.
- [x] In-process versus UDS caveats stated candidly alongside commit `2209af5` Apple Silicon receipts.
- [x] Launch film links strictly to `cutaway.bordersquirrel.io`.
- [x] Free of exclamation marks, em-dashes, middots, AI clichés, filler hedges, and negative parallelism.
- [x] Australian English verified (`behaviour`, `visualiser`, `organisation`, `stabilises`, `virtualised`, `licence`).
