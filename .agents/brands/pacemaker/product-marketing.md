# Brand Positioning Brief: Pacemaker

- **Property:** `pacemaker.bordersquirrel.io` (`pacemaker`)
- **Role:** Product site for the lightweight metrics and anomaly engine
- **Primary Action:** Inspect the benchmark breakdown
- **Secondary Action:** Copy the agent setup prompt
- **Voice:** Calm, candid, measurement-first Australian English with zero hype

## 1. Product Summary and Best-Fit Reader

Pacemaker watches service pulse, drift, and anomalies inside a fixed memory footprint without requiring a sprawling database cluster. It stays quiet during warm-up while learning normal traffic, then hands coding agents clear, structured explanations when metrics genuinely move off baseline.

- **Best-fit reader:** Backend engineers, solo operators, and AI-agent teams who want honest anomaly alerts without running heavy time-series infrastructure or waking up to false positives on fresh deploys.
- **Trigger moment:** A heavyweight observability stack ate more memory than the app it watched, or noisy static thresholds trained the team to mute alerts altogether.
- **Not for:** Organisations needing multi-year distributed cold storage, petabyte ad-hoc SQL joins across regions, or a commercial dashboard suite with built-in billing.

## 2. April Dunford Positioning Chain

| Link | Positioning Statement |
| --- | --- |
| **Alternative** | Heavyweight time-series clusters that consume gigabytes of RAM just to idle, paired with static alert thresholds that page humans during every deploy warm-up. |
| **Attribute** | A fixed-ceiling ring buffer with built-in rolling statistics, a three-phase Learning Mode warm-up, and an eleven-tool Model Context Protocol interface. |
| **Capability** | Keep monitoring memory strictly flat, hold alerts quiet until baseline variance settles, and let coding agents query deviations and expected ranges directly. |
| **Outcome** | Spot real service drift fast without paying the infrastructure tax or suffering false-alarm fatigue at 2 am. |
| **Category** | Lightweight, agent-ready metrics and anomaly engine. |

## 3. Hormozi and Haines Offer Framing

**Core Offer:** Track service health and real drift with a fixed memory ceiling, quiet baseline warm-up, and direct agent tooling you can wire up from a single copyable prompt.

| Value Equation Lever | How Pacemaker Moves It |
| --- | --- |
| **Dream Outcome** | Reliable early warning for real drift with quiet nights during normal deploys and minimal resource footprint. |
| **Perceived Likelihood** | Reproducible replay benchmarks posted alongside candid in-process versus socket caveats, so nothing feels cherry-picked. |
| **Time Delay** | Copy the single setup prompt into your coding agent to configure buffering, Learning Mode, and health verification in one pass. |
| **Effort & Sacrifice** | Drop the cluster setup, tuning spreadsheets, and manual alert resets after planned releases. |

- **Honest caveats:** Raw ring-write throughput measures an embedded in-process hot path, not a networked daemon. Crossing a Unix Domain Socket adds framing, syscalls, and scheduler jitter, so always batch writes over IPC and never quote the in-process figure as a socket rate.
- **Low-friction first step:** Toggle between the in-process and UDS caveat tabs in the benchmark visualiser, then inspect the tool list your agent will call.

## 4. Headline Gate (`Now you can...`)

- **Gate draft:** `Now you can catch real service drift and stop false 2 am alerts without running a heavy metrics cluster.`
- **Rejected draft 1:** `Keep your metrics beating inside 1.45 MiB.` (Places raw `MiB` hardware specs above the fold instead of the human outcome.)
- **Rejected draft 2:** `348M/s pure Blood 0.0.25 ring buffer with 11-tool MCP.` (Leads with uncontextualised benchmark numbers, stack branding, and protocol jargon.)
- **Approved Zone A headline:** `Now you can catch real service drift without running a heavy metrics cluster.`

## 5. Page-Zone Copy Spec

### Zone A: Above the Fold

Zone A covers plain operational relief only. Zero `MiB`, zero record counts, zero raw throughput or latency figures, zero `pure-Blood`, zero `zero-npm`, zero `WASM`, and zero struct/protocol names.

- **Eyebrow:** `Agent-ready metrics engine`
- **Headline (H1):** `Now you can catch real service drift without running a heavy metrics cluster.`
- **Subtitle:** `Watch service health inside a steady footprint that refuses to grow out of control. Warm-up stays quiet until normal traffic settles, and your coding agent gets clear answers whenever live behaviour pulls away from baseline.`
- **Primary CTA:** `See the benchmark receipts`
- **Secondary CTA:** `Copy agent setup prompt`
- **Hero figure caption:** `Twenty-second product walkthrough poster depicting live pulse tracking and steady baseline scoring.`

### Zone B: Below-the-Fold Proof Strip

Every number appears here for the first time, paired directly with its exact measurement condition.

| Metric | Receipt | Scope / Caveat |
| --- | --- | --- |
| **Ring buffer write** | `348M /s` | Embedded in-process hot path without parsing, socket hops, or kernel context switches. |
| **Full anomaly ingest** | `1.68M /s` | Includes rolling mean, variance, drift check, and anomaly scoring per record. |
| **Peak resident RAM** | `1.45 MiB` | Fixed ring ceiling; older slots overwrite in place with zero unbounded growth. |
| **Records replayed** | `1.1B total` | Sustained replay run confirming stable bounded memory across high volume. |
| **Agent interface** | `11` MCP tools | Grouped across ingest (`2`), query (`3`), anomalies and learning (`4`), and ops (`2`). |
| **Launch capture** | `20s` video | Lazy `WebM` and `MP4` streams with `en-AU` captions from `demo.bordersquirrel.io`. |

### Zone C: Mechanism and Deep-Dive Sections

- **Interactive ECG Pulse Header (move below Zone A or keep subtle):** Simulation controls for `Sinus · 72 BPM`, `Load Burst · 128 BPM`, `Anomaly Spike · 164 BPM`, and `Pause pulse` respecting `prefers-reduced-motion`.
- **Honest Benchmark Visualiser:** Bar meters with explicit toggle tabs comparing **In-process caveats** versus **UDS caveats** (`Unix Domain Socket` adds framing, syscalls, and OS scheduler jitter; batch writes recommended).
- **One-Click Agent Prompt Card:** Copyable prompt instructing a coding agent to set up the bounded `1.45 MiB` ring, enable Learning Mode, attach the `11`-tool MCP server over UDS, and verify `pm_health`.
- **Learning Mode Phases:** `Observe` (quiet warm-up via `pm_learning_status`), `Lock` (freeze expected band, adjust via `pm_set_policy`), `Guard` (log z-score, expected range, observed delta; reset deliberately via `pm_baseline_reset`).
- **11-Tool MCP Explorer:** Interactive filterable list covering `pm_ingest`, `pm_ring_status`, `pm_query_series`, `pm_summary`, `pm_list_metrics`, `pm_anomalies`, `pm_explain_anomaly`, `pm_learning_status`, `pm_baseline_reset`, `pm_set_policy`, and `pm_health`.
- **Stack note:** Document pure Blood `0.0.25` implementation here in Zone C.

### Zone D: Close and Verification Action

- **Primary close CTA:** `Copy the setup prompt`
- **Fit reminder:** Check the in-process versus UDS caveat before sizing a daemon deployment, and run `pm_health` before arming alerts.

## 6. Current Site Migration Notes (`src/sites/pacemaker.blood`)

- **Eyebrow:** Replace `Pacemaker · AI-First Metrics Engine · Pure Blood 0.0.25` with `Agent-ready metrics engine`.
- **H1:** Replace `Keep your metrics beating inside 1.45 MiB.` with the approved `"Now you can..."` headline above. Move `1.45 MiB` strictly to Zone B.
- **Hero subtitle:** Remove `pure Blood 0.0.25`, `1.1B`, and `11-tool MCP server` from Zone A; place all three in Zone B/C.
- **Hero note bar:** Remove raw `/assets/hero/pacemaker_poster.jpg` path and tool references from the Zone A strip.
- **ECG simulation bar:** Confirm on mobile `390px` that the interactive rhythm strip never pushes the H1 below the fold; consider placing it directly inside Zone C or keeping it collapsed to one slim line.

## 7. Pre-Publish Gate Checklist

- [x] Dunford chain complete (`Alternative -> Attribute -> Capability -> Outcome -> Category`).
- [x] Hormozi/Haines offer covers all four Value Equation levers and honest caveats.
- [x] Headline passes `"Now you can..."` gate with rejected drafts recorded.
- [x] Zone A free of raw latency, `MiB`/`KiB`, `pure-Blood`, `zero-npm`, `WASM`, and struct nouns.
- [x] Receipts placed strictly in Zone B/C with in-process vs UDS caveat intact.
- [x] Zero exclamation marks and zero em-dashes.
- [x] Australian English verified (`behaviour`, `visualiser`, `organisation`, `stabilise`).
