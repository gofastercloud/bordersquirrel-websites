# Brand Positioning Brief v2: Pacemaker

- **Property:** `pacemaker.bordersquirrel.io` (`pacemaker`)
- **Role:** Product site for the MIT open-source lightweight metrics and anomaly engine
- **Licence:** MIT open source
- **Routes:** `/` (What and Why), `/docs` (How), `/trust` (Receipts and Launch Readiness)
- **Voice:** Calm, candid, measurement-first Australian English with zero hype

## 1. Product Summary and Best-Fit Reader

Pacemaker is an MIT open-source metrics and anomaly engine that watches service pulse, drift, and anomalies inside a fixed memory ceiling without requiring a heavyweight database cluster. Warm-up stays quiet while normal traffic settles, then coding agents receive clear, structured answers when metrics genuinely pull away from baseline.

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

| Value Equation Lever | How Pacemaker Moves It |
| --- | --- |
| **Dream Outcome** | Reliable early warning for real drift with quiet nights during normal deploys and a tiny footprint. |
| **Perceived Likelihood** | Reproducible replay figures paired directly with candid in-process versus socket caveats on `/trust`, plus MIT open-source code you can inspect. |
| **Time Delay** | Copy one setup prompt from `/docs` to configure buffering, Learning Mode, and health checks in a single pass. |
| **Effort & Sacrifice** | Drop cluster setup, vendor lock-in, tuning spreadsheets, and manual alert resets after routine releases. |

- **Honest caveats:** Raw ring-write speed reflects an embedded in-process hot path, never a networked daemon. Crossing a Unix Domain Socket adds framing, syscalls, and scheduler jitter, so always batch writes over IPC and never quote an in-process figure as a socket rate.
- **Low-friction first step:** Review the benchmark scope table on `/trust`, then copy the setup prompt from `/docs`.

## 4. Headline Gate (`Now you can...`)

- **Gate draft:** `Now you can catch real service drift and stop false alerts without running a heavy metrics cluster.`
- **Rejected draft 1:** `Keep your metrics beating inside 1.45 MiB.` (Places raw memory specs in the headline instead of the operational outcome.)
- **Rejected draft 2:** `High-speed ring buffer with eleven MCP tools.` (Leads with internal plumbing and tool counts rather than relief.)
- **Approved `/` H1 (8 words):** `Catch real service drift without heavy metrics clusters.`

## 5. Three-Surface Content Boundary

Each route carries one distinct job. Material must stay inside its assigned surface.

### Surface 1: `/` (What and Why Only)

Plain operational relief, unboxed ledger figures, clear MIT open-source attribution, and calm verb-first CTAs. Zero socket addresses, zero protocol internals, zero setup prompts, zero visible prompt captions, and zero trailing arrow characters on CTAs.

- **Eyebrow (3 words, budget `<= 4`):** `Agent-ready metrics engine`
- **H1 (8 words, budget `5-9`):** `Catch real service drift without heavy metrics clusters.`
- **Subtitle (22 words, budget `18-28`):** `Track service health inside a steady memory footprint. Warm-up stays quiet until traffic settles, giving your coding agent plain answers on drift.`
- **Primary CTA (3 words, verb-first):** `Inspect benchmark receipts`
- **Secondary CTA (3 words, verb-first):** `Copy setup prompt`
- **Quiet route link:** `Read setup docs` (`/docs`)
- **Hero artwork note:** Screen-reader `alt` description only (`Pacemaker pulse visual showing steady baseline tracking.`). Keep visible prompt captions and raw asset paths off the rendered page.

#### Unboxed Ledger Figures (4 items, budget `3-4`)

Render as a clean typographic ledger separated by thin hairlines, never inside bordered cards or boxes.

| Figure | Label | Plain Scope |
| --- | --- | --- |
| `1.45 MiB` | Peak resident RAM | Fixed ring ceiling overwriting older slots in place |
| `1.1B` | Records replayed | Sustained replay run confirming flat memory |
| `1.68M/s` | Anomaly ingest | In-process scoring with mean and variance |
| `11 tools` | MCP interface | Ingest, query, anomaly, and health calls |

#### `/` Section Scope

- **Operational pain and outcome:** Why heavy monitoring stacks and noisy warm-up thresholds wear teams down, and how quiet baseline tracking solves both.
- **Open-source posture:** State clearly that Pacemaker is MIT open source.
- **Launch film link:** Point visitors to the Pacemaker cut on `demo.bordersquirrel.io`. Do not duplicate `blood.demo` or `bdd` docs here.

### Surface 2: `/docs` (How)

Configuration prompts, Learning Mode steps, pulse simulation controls, and the full MCP tool reference live here.

- **One-click setup prompt:** Copyable prompt configuring the bounded `1.45 MiB` ring, enabling Learning Mode, attaching the `11`-tool MCP server over UDS, and checking `pm_health`.
- **Learning Mode guide:** `Observe` (quiet warm-up via `pm_learning_status`), `Lock` (freeze expected band, adjust via `pm_set_policy`), `Guard` (log z-score, expected range, observed delta; deliberate reset via `pm_baseline_reset`).
- **11-tool MCP explorer:** Interactive filterable reference covering `pm_ingest`, `pm_ring_status`, `pm_query_series`, `pm_summary`, `pm_list_metrics`, `pm_anomalies`, `pm_explain_anomaly`, `pm_learning_status`, `pm_baseline_reset`, `pm_set_policy`, and `pm_health`.
- **Pulse simulator:** Optional interactive rhythm bar (`Sinus 72 BPM`, `Load Burst 128 BPM`, `Anomaly Spike 164 BPM`, `Pause pulse`) obeying `prefers-reduced-motion`.
- **Licence note:** Confirm Pacemaker is MIT open source and suitable for commercial or personal deployments.

### Surface 3: `/trust` (Receipts and Launch Readiness)

Benchmark scopes, in-process versus UDS caveats, security headers, licence posture, and launch-readiness status live here.

#### Verified Receipts

| Metric | Receipt | Scope / Caveat |
| --- | --- | --- |
| **Licence** | MIT open source | Permissive licence for inspection, modification, and deployment. |
| **Ring buffer write** | `348M /s` | Embedded in-process hot path only; excludes parsing, socket hops, and context switches. |
| **Full anomaly ingest** | `1.68M /s` | In-process rolling mean, variance, drift check, and scoring per record. |
| **Peak resident RAM** | `1.45 MiB` | Fixed ring ceiling; older slots overwrite in place with bounded memory. |
| **Records replayed** | `1.1B total` | Sustained replay run confirming stable memory footprint. |
| **Agent interface** | `11` MCP tools | Grouped across ingest (`2`), query (`3`), anomalies and learning (`4`), and ops (`2`). |
| **Static site policy** | `script-src 'self'`, `style-src 'self'` | External BLAKE3-hashed JS bundles, extracted CSS, and `connect-src 'self'`. |

#### Launch Readiness and Planned Items

| Capability | Status | Scope |
| --- | --- | --- |
| Bounded `1.45 MiB` ring and rolling anomaly scorer | **Launch ready** | Verified across `1.1B` replayed records in-process. |
| Three-phase Learning Mode (`Observe`, `Lock`, `Guard`) | **Launch ready** | Suppresses warm-up alerts until variance settles. |
| Eleven-tool MCP surface and `pm_health` check | **Launch ready** | Documented on `/docs` with input and return shapes. |
| Dedicated `/docs` and `/trust` routes with `script-src 'self'`, `style-src 'self'`, and COOP/CORP headers | **Launch ready** | Per-site `_headers` omit loopback Ollama grants on Pacemaker. |
| MIT open-source release licensing | **Launch ready** | Stated across hub index, product pages, and `/trust`. |
| Published UDS batched daemon benchmarks | **Planned** | In-process numbers are verified for launch; daemon socket benchmarks are a post-sprint addition. |

## 6. Migration Notes (`src/sites/pacemaker.blood`)

- **Eyebrow & H1:** Keep `Agent-ready metrics engine` and `Catch real service drift without heavy metrics clusters.` (`8` words).
- **Subtitle:** Trim to the approved `22`-word sentence above.
- **CTAs:** Remove any trailing arrow characters; use `Inspect benchmark receipts` and `Copy setup prompt`.
- **Licence clarity:** Explicitly label Pacemaker as MIT open source across hero metadata, `/docs`, and `/trust`.
- **Unboxed ledger:** Render the four ledger figures (`1.45 MiB`, `1.1B`, `1.68M/s`, `11 tools`) in a hairline-separated unboxed strip instead of bordered cards.
- **ECG pulse bar:** Keep inside `/docs` so the hero stays clean on `390px` viewports.
- **Hero caption:** Remove visible caption text and raw asset paths from the hero figure; keep clean screen-reader `alt` text only.
- **Route split:** Keep the setup prompt, Learning Mode steps, and MCP explorer in `/docs`; keep the `348M /s` in-process-vs-UDS caveats and launch-readiness status in `/trust`.

## 7. Pre-Publish Gate Checklist

- [x] Three-Surface Content Boundary enforced (`/` What & Why, `/docs` How, `/trust` Receipts & Launch Readiness).
- [x] Hard word budgets verified: eyebrow `3` (`<= 4`), H1 `8` (`5-9`), subtitle `22` (`18-28`), `4` unboxed ledger items (`3-4`), CTAs `3` words verb-first with zero trailing arrows.
- [x] Pacemaker explicitly labelled MIT open source.
- [x] In-process vs UDS caveat stated candidly on `/trust`, with only unqueued daemon socket benchmarks marked `Planned`.
- [x] Zero compiler versions, zero internal jargon, zero visible prompt captions, and demo links point to `demo.bordersquirrel.io`.
- [x] Free of exclamation marks, em-dashes, clichés, filler hedges, and negative parallelism.
- [x] Australian English verified (`behaviour`, `visualiser`, `organisation`, `stabilise`, `licence`).
