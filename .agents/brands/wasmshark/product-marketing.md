# Brand Positioning Brief v2: WASMShark

- **Property:** `wasmshark.bordersquirrel.io` (`wasmshark`)
- **Role:** Product site for the MIT open-source private browser packet analyser
- **Licence:** MIT open source
- **Routes:** `/` (What and Why), `/docs` (How), `/trust` (Receipts and Launch Readiness)
- **Voice:** Crisp, security-minded, grounded Australian English built for incident responders and network engineers

## 1. Product Summary and Best-Fit Reader

WASMShark is an MIT open-source packet analyser that runs inside a browser tab without uploading raw traffic or session keys to a remote collector. Optional plain-English triage talks strictly to a model running on the reader's own machine.

- **Best-fit reader:** Network engineers, incident responders, and security analysts handling confidential customer captures, regulated traffic, or debugging traces who cannot send raw packet files to cloud tools.
- **Trigger moment:** You need to check a suspicious handshake or retransmission burst fast, yet policy forbids dragging the capture file into a third-party viewer or cloud prompt.
- **Not for:** Organisations needing central multi-terabyte archival packet retention or shared team storage hosted in the cloud.

## 2. April Dunford Positioning Chain

| Link | Positioning Statement |
| --- | --- |
| **Alternative** | Cloud packet viewers that ingest sensitive captures onto external storage, bloated desktop installs when you need a quick tab check, or pasting headers into cloud LLM chats. |
| **Attribute** | MIT open-source in-tab binary dissection inside volatile memory buffers, tab-scoped session-key decryption, strict per-site browser egress rules, and loopback-only local model triage. |
| **Capability** | Open a capture, unwrap encrypted sessions using your own key log, filter and inspect client fingerprints immediately, and ask a local model for help offline. |
| **Outcome** | Faster root-cause answers on sensitive captures with lower risk of raw traffic or decryption keys leaving the workstation. |
| **Category** | MIT open-source, zero-upload browser packet analyser. |

## 3. Hormozi and Haines Offer Framing

**Core Offer:** Inspect confidential packet captures, decode TLS client fingerprints, and test display filters inside one tab while keeping bytes and session keys on your own machine, backed by MIT open-source code.

| Value Equation Lever | How WASMShark Moves It |
| --- | --- |
| **Dream Outcome** | Fast answers from sensitive traffic traces without triggering a data-handling incident or leaking session keys. |
| **Perceived Likelihood** | Client-side tokenising runs offline inside the playground, paired with published per-site header rules, loopback limits, and MIT open-source code on `/trust`. |
| **Time Delay** | Tap a filter preset to inspect syntax highlighting and decoded fingerprint fields without uploading any file. |
| **Effort & Sacrifice** | Skip accounts, collector agents, licence hurdles, and cloud retention reviews; closing the tab clears volatile memory buffers. |

- **Honest caveats:** Local model triage is optional and requires a user-managed Ollama daemon on loopback with an explicit origin allow-list (never wildcard `*`). HTTP headers cannot defend against a compromised endpoint or malicious browser extensions holding broad host permissions.
- **Low-friction first step:** Tap one preset inside the filter playground on `/docs` to watch offline tokenising and field decoding.

## 4. Headline Gate (`Now you can...`)

- **Gate draft:** `Now you can inspect private packet captures in your browser without uploading traffic or keys to a cloud server.`
- **Rejected draft 1:** `Dissect packets locally. Upload nothing.` (Abrupt fragments that omit the clear capability framing.)
- **Rejected draft 2:** `Browser packet analyser with loopback model hooks.` (Stacks implementation details instead of stating the promise.)
- **Approved `/` H1 (7 words):** `Inspect private captures without uploading a byte.`

## 5. Three-Surface Content Boundary

Each route carries one distinct job. Material must stay inside its assigned surface.

### Surface 1: `/` (What and Why Only)

Plain human promise, privacy relief, clear MIT open-source attribution, unboxed ledger figures, and verb-first CTAs. Zero file-format acronyms, zero loopback IP addresses, zero visible prompt captions, and zero trailing arrow characters on CTAs.

- **Eyebrow (3 words, budget `<= 4`):** `Private packet forensics`
- **H1 (7 words, budget `5-9`):** `Inspect private captures without uploading a byte.`
- **Subtitle (21 words, budget `18-28`):** `Open sensitive traffic logs on your own machine, filter conversations cleanly, decrypt sessions in memory, and keep optional assistant help offline.`
- **Primary CTA (3 words, verb-first):** `Try filter playground`
- **Secondary CTA (3 words, verb-first):** `Review privacy receipts`
- **Quiet route link:** `Open usage docs` (`/docs`)
- **Hero artwork note:** Screen-reader `alt` description only (`WASMShark packet inspection visual highlighting local analysis.`). Keep visible prompt captions and raw asset paths off the rendered page.

#### Unboxed Ledger Figures (4 items, budget `3-4`)

Render as a clean typographic ledger separated by thin hairlines, never inside bordered cards or boxes.

| Figure | Label | Plain Scope |
| --- | --- | --- |
| `0 bytes` | Packet egress | Captures stay inside volatile browser memory |
| `0 deps` | npm packages | Static delivery without heavy client frameworks |
| `Tab RAM` | Session keys | Cleared when the browser tab closes |
| `Loopback` | Optional triage | Local model only, fails cleanly offline |

#### `/` Section Scope

- **Why local inspection matters:** Short problem-and-relief statement for engineers handling confidential captures under strict data-handling rules.
- **Open-source posture:** State clearly that WASMShark is MIT open source.
- **Launch film link:** Link out to the WASMShark cut on `demo.bordersquirrel.io`. Do not duplicate `blood.demo` or `bdd` docs here.

### Surface 2: `/docs` (How)

Filter syntax playground, data flow steps, key-log setup, and loopback model configuration live here.

- **JA4 and Wireshark filter playground:** Five presets (`JA4 TLS 1.3`, `TLS ClientHello SNI`, `TCP SYN scan`, `HTTP/DNS errors`, `JA4 QUIC / HTTP3`) with live tokenising and decoded fields (`Proto`, `SNI`, `Ciphers / Ext`, `ALPN`, hashes).
- **Four-step local data flow:** `01 Capture` (File API into volatile linear memory) -> `02 Decrypt` (`SSLKEYLOGFILE` match on `CLIENT_RANDOM` for TLS 1.2/1.3) -> `03 Fingerprint` (JA4 and display filters) -> `04 Triage` (optional POST to `127.0.0.1:11434`).
- **Loopback Ollama setup:** Pin `OLLAMA_ORIGINS` strictly to `https://wasmshark.bordersquirrel.io` (never `*`), and explain graceful offline fallback.
- **Stack comparison:** Plain comparison between MIT open-source local dissection and cloud or npm-heavy web viewers.

### Surface 3: `/trust` (Receipts and Launch Readiness)

Egress boundaries, browser security headers, known limits, licence posture, and launch-readiness status live here.

#### Verified Receipts

| Check | Receipt | Scope / Caveat |
| --- | --- | --- |
| **Licence** | MIT open source | Permissive licence for audit, modification, and internal deployment. |
| **Packet egress** | `0 bytes` | PCAP and PCAPNG bytes stay in volatile tab memory; no backend collector exists. |
| **Session keys** | Tab RAM only | `SSLKEYLOGFILE` material is never serialised to `localStorage`, `sessionStorage`, or IndexedDB. |
| **Script and style policy** | `script-src 'self'`, `style-src 'self'` | External BLAKE3-hashed JS bundles and extracted stylesheets; zero inline scripts or styles. |
| **Per-site `connect-src`** | `127.0.0.1:11434` | Loopback Ollama permission is isolated exclusively to `wasmshark.bordersquirrel.io`. |
| **Cross-origin headers** | `same-origin` | `COOP` and `CORP` headers emitted on HTML and script assets. |
| **npm dependencies** | `0` | Static build with zero `node_modules` tree. |

#### Launch Readiness and Planned Items

| Capability | Status | Scope |
| --- | --- | --- |
| Volatile in-tab capture parsing and zero remote collector | **Launch ready** | Captures and keys stay on the user's machine. |
| External BLAKE3-hashed JS bundles and stylesheet policy (`script-src 'self'`, `style-src 'self'`) | **Launch ready** | Inline scripts and inline style attributes removed from generated HTML. |
| Per-site `connect-src` loopback isolation | **Launch ready** | Only `wasmshark.bordersquirrel.io` permits `http://127.0.0.1:11434`. |
| Dedicated `/docs` and `/trust` routes with `COOP` and `CORP` `same-origin` headers | **Launch ready** | Emitted per site in Cloudflare `_headers`. |
| MIT open-source release licensing | **Launch ready** | Stated across hub index, product pages, and `/trust`. |
| `COEP: require-corp` for threaded WASM | **Planned** | Post-sprint addition paired with future `SharedArrayBuffer` worker threads. |

## 6. Migration Notes (`src/sites/wasmshark.blood`)

- **Eyebrow & H1:** Keep `Private packet forensics` and `Inspect private captures without uploading a byte.` (`7` words).
- **Subtitle:** Trim to the approved `21`-word sentence above.
- **CTAs:** Remove any trailing arrow characters; use `Try filter playground` and `Review privacy receipts`.
- **Licence clarity:** Explicitly label WASMShark as MIT open source across hero metadata, `/docs`, and `/trust`.
- **Unboxed ledger:** Swap boxed metric cards for an unboxed four-item hairline ledger (`0 bytes`, `0 deps`, `Tab RAM`, `Loopback`).
- **Header honesty:** Show `script-src 'self'`, `style-src 'self'`, per-site `connect-src` isolation, and `COOP`/`CORP` as launch ready; mark `COEP: require-corp` for threaded WASM strictly as `Planned`.
- **Hero caption:** Remove visible caption text and raw asset paths from the hero figure; keep clean screen-reader `alt` text only.
- **Route split:** Keep the filter playground, four-step flow, and `OLLAMA_ORIGINS` guide in `/docs`; keep CSP receipts, residual endpoint risks, licence statement, and launch-readiness status in `/trust`.

## 7. Pre-Publish Gate Checklist

- [x] Three-Surface Content Boundary enforced (`/` What & Why, `/docs` How, `/trust` Receipts & Launch Readiness).
- [x] Hard word budgets verified: eyebrow `3` (`<= 4`), H1 `7` (`5-9`), subtitle `21` (`18-28`), `4` unboxed ledger items (`3-4`), CTAs `3` words verb-first with zero trailing arrows.
- [x] WASMShark explicitly labelled MIT open source.
- [x] Written for end-of-sprint launch readiness with only genuinely post-sprint work (`COEP: require-corp` threaded WASM) marked `Planned`.
- [x] Zero compiler versions, zero internal jargon, zero visible prompt captions, and demo links point to `demo.bordersquirrel.io`.
- [x] Free of exclamation marks, em-dashes, clichés, filler hedges, and negative parallelism.
- [x] Australian English verified (`analyser`, `organisation`, `tokenising`, `serialised`, `summarise`, `licence`).
