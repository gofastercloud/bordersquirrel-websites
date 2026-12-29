# Brand Positioning Brief: WASMShark

- **Property:** `wasmshark.bordersquirrel.io` (`wasmshark`)
- **Role:** Product site for the private browser packet analyser
- **Primary Action:** Try the filter syntax playground
- **Secondary Action:** Review the privacy design
- **Voice:** Crisp, security-minded, grounded Australian English built for incident responders and network engineers

## 1. Product Summary and Best-Fit Reader

WASMShark lets engineers inspect packet captures directly inside a browser tab without uploading raw traffic or session keys to a remote collector. Optional plain-English triage talks strictly to a model running on the reader's own machine.

- **Best-fit reader:** Network engineers, incident responders, and security analysts handling confidential customer captures, regulated traffic, or production debugging traces who cannot send raw packet files to cloud tools.
- **Trigger moment:** You need to check a suspicious handshake or retransmission burst quickly, yet policy forbids dragging the capture file into a third-party web viewer or cloud AI prompt.
- **Not for:** Organisations needing central multi-terabyte archival packet retention or shared team storage hosted in the cloud.

## 2. April Dunford Positioning Chain

| Link | Positioning Statement |
| --- | --- |
| **Alternative** | Cloud packet viewers that ingest sensitive captures onto someone else's storage, bloated desktop installs when you only need a quick tab check, or pasting headers into cloud LLM chat boxes. |
| **Attribute** | In-tab binary dissection with volatile memory buffers, tab-scoped session-key decryption, strict browser egress policy, and loopback-only local model triage. |
| **Capability** | Open a capture, unwrap encrypted sessions using your own key log, filter and inspect client fingerprints immediately, and ask a local model for help while offline. |
| **Outcome** | Faster root-cause answers on sensitive captures with zero risk of raw traffic or decryption keys leaving the workstation. |
| **Category** | Zero-upload browser packet analyser. |

## 3. Hormozi and Haines Offer Framing

**Core Offer:** Inspect confidential packet captures, decode TLS client fingerprints, and run display filters inside your tab while keeping every byte and session key strictly on your own machine.

| Value Equation Lever | How WASMShark Moves It |
| --- | --- |
| **Dream Outcome** | Fast answers from sensitive traffic traces without triggering a data-handling incident or leaking keys. |
| **Perceived Likelihood** | Client-side tokenising works offline inside the page right away, backed by published Content-Security-Policy and loopback-isolation rules. |
| **Time Delay** | Paste a filter or tap one of five presets to test expression syntax and decode fingerprint fields immediately with zero file upload. |
| **Effort & Sacrifice** | Skip accounts, collector agents, and cloud retention reviews; closing the tab clears volatile buffers. |

- **Honest caveats:** Local model triage is optional and requires a user-managed Ollama daemon listening on loopback with explicit origin permissions (never wildcard `*`). HTTP headers cannot defend against a compromised endpoint or malicious browser extensions holding broad host permissions.
- **Low-friction first step:** Tap one preset inside the filter playground to watch live tokenising and fingerprint field decoding without network traffic.

## 4. Headline Gate (`Now you can...`)

- **Gate draft:** `Now you can inspect private packet captures in your browser without uploading traffic or keys to a cloud server.`
- **Rejected draft 1:** `Dissect packets locally. Upload nothing.` (Punchy, yet slightly abrupt; omits the clear `"Now you can..."` capability framing for first-time visitors.)
- **Rejected draft 2:** `Pure-Blood 0.0.25 WebAssembly PCAP analyser with SSLKEYLOGFILE.` (Piles runtime acronyms and file-format identifiers into the hero headline.)
- **Approved Zone A headline:** `Now you can inspect private captures without uploading a single byte.`

## 5. Page-Zone Copy Spec

### Zone A: Above the Fold

Zone A keeps technical acronyms out of hero prose. Zero raw latency figures, memory sizes, `pure-Blood`, `zero-npm`, standalone `WASM` or `WebAssembly`, and zero struct/format/config identifiers (`SSLKEYLOGFILE`, `127.0.0.1:11434`, `VideoHeroSpec`). Keep the wordmark in the navigation chrome only.

- **Eyebrow:** `Private packet forensics`
- **Headline (H1):** `Now you can inspect private captures without uploading a single byte.`
- **Subtitle:** `Open sensitive traffic logs locally from your own machine, filter conversations with familiar syntax, decrypt encrypted sessions in memory, and keep optional assistant help strictly offline. Close the tab and every buffer clears.`
- **Primary CTA:** `Try the filter playground`
- **Secondary CTA:** `Review the privacy design`
- **Hero figure caption:** `Twenty-four-second walkthrough poster illustrating local packet inspection inside a dark obsidian workspace.`

### Zone B: Below-the-Fold Proof Strip

Verified receipts and engineering constraints live here with clear scope.

| Metric | Receipt | Scope / Caveat |
| --- | --- | --- |
| **Packet egress** | `0 bytes` | PCAP and PCAPNG bytes stay in volatile browser WASM memory; zero backend collector exists. |
| **npm dependencies** | `0` | Pure Blood `0.0.25` WebAssembly and `BloodHeroUI v0.2.0`; zero `node_modules` tree. |
| **Local AI endpoint** | `127.0.0.1:11434` | Loopback Ollama only; optional and fails cleanly when offline. |
| **Session keys** | Tab-scoped RAM | Local `SSLKEYLOGFILE` matching `CLIENT_RANDOM` (TLS 1.2/1.3); never persisted to `localStorage`, `sessionStorage`, or IndexedDB. |
| **Launch capture** | `24s` video | Lazy `WebM` and `MP4` streams with `en-AU` captions from `demo.bordersquirrel.io`. |

### Zone C: Mechanism and Deep-Dive Sections

- **Interactive JA4 and Wireshark Display Filter Playground:** Five presets (`JA4 TLS 1.3`, `TLS ClientHello SNI`, `TCP SYN scan`, `HTTP/DNS errors`, `JA4 QUIC / HTTP3`), live token stream highlighting fields, operators, and values, plus decoded JA4 fields (`Proto`, `SNI`, `Ciphers / Ext`, `ALPN`, hashes).
- **Four-Step Local Data Flow:** `01 Capture` (File API to linear Blood WASM memory) -> `02 Decrypt` (`SSLKEYLOGFILE` join in RAM) -> `03 Fingerprint` (`JA4` and display filters) -> `04 Triage` (optional POST to loopback Ollama `127.0.0.1:11434`).
- **Privacy Bento and Honest Security Status:** Reference `SECURITY.md` and `SDR-001` candidly: explain that strict `connect-src` isolation (exposing `http://127.0.0.1:11434` on `wasmshark.bordersquirrel.io` only) and removing `'unsafe-inline'` are target hardening steps tracked in `SDR-001`, rather than pretending the shared baseline already dropped them.
- **Pure-Blood WASM vs Legacy npm/JS Table:** Compare runtime, dependency tree, packet privacy, AI triage path, first paint/a11y, and supply-chain audits (`blood check`, `blood test`, `bandage audit`).

### Zone D: Close and Verification Action

- **Command card:** `blood check && blood test && bandage audit`
- **Fit reminder:** Configure `OLLAMA_ORIGINS` strictly to `https://wasmshark.bordersquirrel.io` (never `*`) when turning on optional local triage.

## 6. Current Site Migration Notes (`src/sites/wasmshark.blood`)

- **Eyebrow:** Replace `WASMShark · Local Packet Forensics · Pure Blood 0.0.25` with `Private packet forensics`.
- **H1:** Replace `Dissect packets locally. Upload nothing.` with the approved `"Now you can..."` headline above.
- **Hero subtitle:** Move `pure Blood WebAssembly`, `PCAP`, `PCAPNG`, `SSLKEYLOGFILE`, `JA4`, and `Ollama` into Zone B/C.
- **Nav label:** Consider renaming `WASM vs npm` to `Compare` if keeping above-the-fold chrome free of acronyms.
- **Hero note bar:** Remove `/assets/hero/wasmshark_poster.jpg` and `blood.demo`/`bloodshot` tags from the Zone A strip.
- **Inline JS status string:** Replace the remaining em-dash in the inline JS `Syntax OK` status string with a colon (`Syntax OK: ready for local WASM scan`).

## 7. Pre-Publish Gate Checklist

- [x] Dunford chain complete (`Alternative -> Attribute -> Capability -> Outcome -> Category`).
- [x] Hormozi/Haines offer covers all four Value Equation levers and honest caveats.
- [x] Headline passes `"Now you can..."` gate with rejected drafts recorded.
- [x] Zone A free of raw latency, `MiB`/`KiB`, `pure-Blood`, `zero-npm`, standalone `WASM`/`WebAssembly`, and struct nouns.
- [x] Receipts placed strictly in Zone B/C with `SDR-001` baseline-versus-target honesty.
- [x] Zero exclamation marks and zero em-dashes.
- [x] Australian English verified (`analyser`, `organisation`, `tokenising`, `serialised`, `summarise`).
