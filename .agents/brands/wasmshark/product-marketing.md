# Brand Positioning Brief v3: Wireglass

- **Property:** `wireglass.bordersquirrel.io` (`wireglass`)
- **Role:** Product site for the MIT open-source private browser packet analyser
- **Licence:** MIT open source (`https://github.com/gofastercloud/wireglass`)
- **Routes:** `/` (What and Why), `/trust` (Receipts and Launch Readiness)
- **Voice:** Crisp, security-minded, grounded Australian English built for incident responders and network engineers

> **Directory note:** This brief remains in its existing directory for path continuity; the canonical brand, domain, and repository are **Wireglass** (`wireglass.bordersquirrel.io`).

## 1. Product Summary and Best-Fit Reader

Wireglass is an MIT open-source packet analyser that runs inside a browser tab without uploading raw traffic or session keys to a remote collector. Optional plain-English triage talks strictly to a model running on the reader's own machine.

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
| **Category** | MIT open-source zero-upload browser packet analyser. |

## 3. Hormozi and Haines Offer Framing

**Core Offer:** Inspect confidential packet captures, decode TLS client fingerprints, and test display filters inside one tab while keeping bytes and session keys on your own machine, backed by MIT open-source code.

| Value Equation Lever | How Wireglass Moves It |
| --- | --- |
| **Dream Outcome** | Fast answers from sensitive traffic traces without triggering a data-handling incident or leaking session keys. |
| **Perceived Likelihood** | Client-side tokenising runs offline inside the playground, paired with published per-site header rules, loopback limits, and MIT open-source code. |
| **Time Delay** | Tap a filter preset to inspect syntax highlighting and decoded fingerprint fields without uploading any file. |
| **Effort and Sacrifice** | Skip accounts, collector agents, licence hurdles, and cloud retention reviews; closing the tab clears volatile memory buffers. |

- **Honest caveats:** Local model triage is optional and requires a user-managed Ollama daemon on loopback with `OLLAMA_ORIGINS` pinned strictly to `https://wireglass.bordersquirrel.io` (never wildcard `*`). HTTP headers cannot defend against a compromised endpoint or malicious browser extensions holding broad host permissions.
- **Low-friction first step:** Tap one preset inside `#filter-playground` to watch offline tokenising and field decoding.

## 4. Headline Gate (`Now you can...`)

- **Gate draft:** `Now you can inspect private packet captures in your browser without uploading traffic or keys to a cloud server.`
- **Rejected draft 1:** `Dissect packets locally. Upload nothing.` (Abrupt fragments that omit the clear capability framing.)
- **Rejected draft 2:** `Browser packet analyser with loopback model hooks.` (Stacks implementation details instead of stating the promise.)
- **Approved `/` H1 (7 words):** `Inspect private captures without uploading a byte.`

## 5. Page-Zone Spec Budget

Each zone carries one distinct job. Copy keeps technical egress invariants and loopback rules below the hero fold.

### Zone A: Hero (`data-zone="hero"`, What and Why Only)

Plain human promise, privacy relief, clear MIT open-source attribution, and verb-first CTAs. Zero file-format acronyms, zero loopback IP addresses, zero visible prompt captions, and zero trailing arrow characters on CTAs.

- **Eyebrow (3 words, budget `<= 4`):** `Private packet forensics`
- **H1 (7 words, budget `5-9`):** `Inspect private captures without uploading a byte.`
- **Subtitle (21 words, budget `18-28`):** `Open sensitive traffic logs on your own machine, filter conversations cleanly, decrypt sessions in memory, and keep optional assistant help offline.`
- **Primary CTA (3 words, verb-first):** `Try filter playground`
- **Secondary CTA (3 words, verb-first):** `Review trust receipts`
- **Quiet route links:** `Open usage docs` (`#docs`), `MIT source on GitHub` (`https://github.com/gofastercloud/wireglass`), `Watch launch film` (`https://cutaway.bordersquirrel.io/#film-wireglass`)
- **Hero artwork note:** Screen-reader `alt` description only (`Wireglass packet inspection visual highlighting local analysis.`). Keep visible prompt captions and raw asset paths off the rendered page.

### Zone B: Unboxed Proof Ledger (`data-zone="proof"`, 4 items, budget `3-4`)

Rendered as a clean typographic ledger separated by thin hairlines, never inside bordered cards or boxes.

| Figure | Label | Plain Scope |
| --- | --- | --- |
| `0 bytes` | Packet egress | Captures stay inside volatile browser memory |
| `0 deps` | External packages | Static delivery without heavy client frameworks |
| `Tab RAM` | Session keys | Cleared when the browser tab closes |
| `Loopback` | Optional triage | Local model only, fails cleanly offline |

### Zone C: Filter Playground, Local Data Flow, and Trust Dossier

- **JA4 and Wireshark display filter playground (`#filter-playground`):** Five presets (`JA4 TLS 1.3`, `TLS ClientHello SNI`, `TCP SYN scan`, `HTTP/DNS errors`, `JA4 QUIC / HTTP3`) with offline tokenising and decoded fingerprint fields.
- **Usage documentation (`#docs`):** Four-step local flow (capture in volatile memory, `SSLKEYLOGFILE` decrypt, JA4 fingerprint, optional loopback triage) and explicit `OLLAMA_ORIGINS=https://wireglass.bordersquirrel.io` setup guidance with clean offline fallback.
- **Trust dossier (`#trust` and `/trust/index.html`):** Zero-egress receipts, per-site `connect-src` isolation, residual endpoint caveats, MIT licence, and launch readiness.
- **Launch film link:** Points strictly out to `https://cutaway.bordersquirrel.io/#film-wireglass`.

## 6. Verified Receipts and Launch Readiness

| Check | Receipt | Scope / Caveat |
| --- | --- | --- |
| **Licence** | MIT open source | Permissive licence at `github.com/gofastercloud/wireglass` for audit and internal deployment. |
| **Packet egress** | `0 bytes` | PCAP and PCAPNG bytes stay in volatile tab memory with zero remote collector. |
| **Session keys** | Tab RAM only | `SSLKEYLOGFILE` secrets are never serialised to `localStorage`, `sessionStorage`, or IndexedDB. |
| **Script policy** | `script-src 'self'` | External BLAKE3-hashed JS bundles and extracted stylesheets; zero inline script execution. |
| **Per-site `connect-src`** | `127.0.0.1:11434` | Loopback Ollama access is isolated exclusively to `wireglass.bordersquirrel.io`. |
| **Cross-origin headers** | `same-origin` | COOP and CORP headers emitted on HTML documents and script assets. |
| **External packages** | `0 packages` | Static delivery with zero `node_modules` tree or third-party tracker scripts. |

| Capability | Status | Scope |
| --- | --- | --- |
| Volatile in-tab capture parsing with zero remote collector | **Launch ready** | Captures and session keys remain inside the local browser tab. |
| External BLAKE3-hashed JS bundles and strict `script-src` policy | **Launch ready** | Executable scripts load from same-origin hashed bundles. |
| Per-site `connect-src` loopback isolation for local triage | **Launch ready** | Only `wireglass.bordersquirrel.io` allows `http://127.0.0.1:11434`. |
| COOP and CORP same-origin response headers | **Launch ready** | Configured per site inside Cloudflare static asset headers. |
| MIT open-source release licensing | **Launch ready** | Published on GitHub at `gofastercloud/wireglass`. |
| `COEP: require-corp` for threaded worker memory | **Planned** | Post-sprint addition paired with future shared worker threads. |

## 7. Pre-Publish Gate Checklist

- [x] Page-Zone Spec Budget verified: eyebrow `3` (`<= 4`), H1 `7` (`5-9`), subtitle `21` (`18-28`), `4` unboxed ledger items (`3-4`), CTAs `3` words verb-first with zero trailing arrows.
- [x] Canonical `Wireglass` (`wireglass.bordersquirrel.io`) naming enforced with zero legacy identifiers.
- [x] MIT open-source licence stated clearly; `COEP: require-corp` marked `Planned`.
- [x] Launch film links strictly to `cutaway.bordersquirrel.io`.
- [x] Free of exclamation marks, em-dashes, middots, AI clichés, filler hedges, and negative parallelism.
- [x] Australian English verified (`analyser`, `organisation`, `tokenising`, `serialised`, `licence`).
