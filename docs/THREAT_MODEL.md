# Threat Model (STRIDE)

Threat model for `bordersquirrel-websites` (all nine `*.bordersquirrel.io` properties), covering the PulpCMS workspace (`pulp.toml`), the seven-site pure-Blood generator (`src/main.blood`), `packages/bordersquirrel_design/`, Cloudflare Workers Static Assets edge headers, and `wireglass.bordersquirrel.io` loopback Ollama triage.

## 1. Assets & Trust Boundaries

### Protected Assets

1. Integrity of published HTML, CSS, JS, fonts, and WASM served under `*.bordersquirrel.io`.
2. Visitor PCAP/PCAPNG captures and `SSLKEYLOGFILE` session keys opened locally in `wireglass.bordersquirrel.io`.
3. Visitor loopback Ollama daemon (`http://127.0.0.1:11434`).
4. Canonical design tokens, domain reputation, HSTS preload status, and staged hero artwork.
5. Build and release supply chain (Blood lockfiles, PulpCMS release config, Cloudflare credentials).

### Trust Boundaries

```mermaid
flowchart LR
    subgraph Local["Developer / Release Machine"]
        PulpSrc["sites/<slug>/ + pulp.toml"] --> Pulp["PulpCMS CLI (9 sites)"]
        BloodSrc["src/ + assets/"] --> Gen["src/main.blood (7 sites)\ncaps: Fs, Stdio, Clock"]
        Pulp --> Out["dist/<slug>/"]
        Gen --> Out
    end
    subgraph Edge["Cloudflare Edge (Free Tier)"]
        Out --> Workers["Workers Static Assets\n(_headers, HSTS, CSP, COOP/CORP)"]
    end
    subgraph Browser["Visitor Browser"]
        Workers --> Page["Origin: *.bordersquirrel.io"]
        Page -->|"wireglass ONLY"| Ollama["Loopback Ollama\n127.0.0.1:11434"]
    end
```

## 2. STRIDE Threat Catalogue

Every mitigation is labelled **Shipped (wired)** when verified inside this repository, or **Staged (unwired)** when planned or external to `src/`.

| ID | Category | Threat | Affected Surface | Severity | Mitigation & Status |
| --- | --- | --- | --- | --- | --- |
| T-01 | Spoofing | Homograph/subdomain spoofing or framing clickjacking | All 9 sites | Medium | `X-Frame-Options: DENY`, CSP `frame-ancestors 'none'`, HSTS `max-age=63072000; includeSubDomains; preload`, explicit canonical URLs. **Shipped (wired)** in both `sites/*/_headers` and `src/main.blood`, checked by `scripts/verify_live_fleet.py`. |
| T-02 | Tampering | Stored/reflected DOM XSS or inline script injection | All 9 sites | High | `pkg/html` default escaping; `site_qa.blood` bans inline handlers, `javascript:` URIs, `eval(`, `new Function(`, `document.write(`, inline executable `<script>`, and foreign `<script src>`; `script-src 'self'` (plus `'wasm-unsafe-eval'` on `wireglass` in PulpCMS). **Shipped (wired)** for scripts and for `style-src 'self'` in `sites/*/_headers`. Removing `'unsafe-inline'` from `style-src` in `src/main.blood` and `deploy/cloudflare/_headers` is **Staged (unwired)**. |
| T-03 | Tampering | Supply-chain compromise via mutable tags or npm post-install scripts | Build pipeline | High | Zero npm/Node dependencies. Root `package.lock` pins `html` to `v0.0.28` by SHA and `blake3:`; `packages/bordersquirrel_design/package.lock` pins `color`, `html`, `ui.tokens` to `v0.0.26` by SHA and `blake3:`. **Shipped (wired)**. Upgrading the design package lockfile to `v0.0.28` is **Staged (unwired)**. |
| T-04 | Tampering | Stale cached asset after a fix or design update | Cloudflare edge & browsers | Medium | `src/main.blood` emits 12-hex BLAKE3 content-addressed filenames and full digests in `asset-manifest.json` per [ADR-002](adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md). **Shipped (wired)** in `src/main.blood` and `src/design/assets.blood`. |
| T-05 | Tampering | Unapproved or tampered hero artwork in `assets/hero/` | Repo & build | Low | Hero JPEGs staged statically; zero inline hero SVGs. Factory-side `MediaAssetWarrant` checks and Ed25519 verification against `.bsq/attestation-keys.pub` are not wired in `src/`. **Staged (unwired)** inside this repo. |
| T-06 | Repudiation | Undetected drift between source, HTML, and live headers | Release pipeline | Low | `blood check`, `blood test`, `bandage audit`, `pulpcms --repo . gate`, `pulpcms --repo . verify-live`, and `scripts/verify_live_fleet.py` are **Shipped (wired)**. Automated `.github/` CI workflows are **Staged (unwired)**. |
| T-07 | Information Disclosure | Accidental egress of PCAP/PCAPNG bytes or `SSLKEYLOGFILE` keys | `wireglass.bordersquirrel.io` | High | Dissection design targets volatile browser WASM memory with zero remote collector; CSP `connect-src` limits calls to `'self'` and `http://127.0.0.1:11434`. Header constraint is **Shipped (wired)**; client WASM runtime lives in the external `gofastercloud/wireglass` repo. |
| T-08 | Information Disclosure | Loopback Ollama probing from non-Wireglass properties | Other 8 sites | Medium | `127.0.0.1:11434` and `upgrade-insecure-requests` omission exist exclusively on `wireglass` in both `sites/*/_headers` and `src/main.blood`, enforced by `audit_headers_policy()` and `scripts/verify_live_fleet.py`. **Shipped (wired)**. |
| T-09 | Information Disclosure | Cross-origin side-channel leaks or unintended embedding | All 9 sites | Medium | `COOP: same-origin` and `CORP: same-origin` on HTML/JS/WASM (`CORP: cross-origin` scoped to `.webm`/`.mp4`/`.vtt` on `cutaway`; `ACAO: https://bordersquirrel.io` in PulpCMS, `*` in `src/main.blood`). **Shipped (wired)**. `COEP: require-corp` for `wireglass` WASM threads is **Staged (unwired)**. |
| T-10 | Information Disclosure | Browser sensor fingerprinting or hardware access | All 9 sites | Low | `Permissions-Policy` disables `accelerometer`, `camera`, `geolocation`, `gyroscope`, `magnetometer`, `microphone`, `payment`, and `usb`. **Shipped (wired)**. |
| T-11 | Denial of Service | Bloated HTML/CSS/media stalling mobile loads | All 9 sites | Medium | `< 100 KiB` HTML+CSS budget enforced by `site_qa.blood`, lazy `preload="none"` video markup, immutable caching for hashed assets, zero SPA frameworks. **Shipped (wired)**. |
| T-12 | Denial of Service | Oversized local prompts stalling a visitor's Ollama daemon | `wireglass.bordersquirrel.io` | Low | User-initiated bounded summaries and offline error handling are product-level rules in `wireglass` (external repo). **Staged (unwired)** in this static-site repo. |
| T-13 | Elevation of Privilege | Build generator accessing network or escaping scope | `src/main.blood` | Medium | Blood capability system restricts `package.blood` to `[.Fs, .Stdio, .Clock]` (no `.Net`) and `bordersquirrel_design` to `caps: []`. **Shipped (wired)**. OS-level Seatbelt/Landlock worker sandboxes are external factory controls and **Staged (unwired)** inside this repo. |
| T-14 | Elevation of Privilege | Script breakout in JSON-LD or `<base>` hijacking | All 9 sites | Medium | `base-uri 'self'`, `object-src 'none'`, `form-action 'self'`, `nosniff`, `encode_json_ld_string()`, and `escape_json_ld_script()`. **Shipped (wired)**. |
| T-15 | Information Disclosure | Private repo metadata or Jugular internal details leaking into public output | `hub`, `jugular`, `sightline`, `bloodpool` | High | `find_jugular_ip_leaks()` and neutrality checks in `src/verify/site_qa_audit.blood` plus public-only MIT allowlist in `scripts/sync_github_releases.py`. **Shipped (wired)**. Automated legacy worldbuilding name blocking is **Staged (unwired)**. |

## 3. Residual Risks & Accepted Trade-offs

1. **Dual-layer header drift:** `sites/*/_headers` already enforces `style-src 'self'` across all nine properties, whereas `src/main.blood` and `deploy/cloudflare/_headers` still emit `style-src 'self' 'unsafe-inline'`. Always deploy PulpCMS output when shipping the nine-site fleet.
2. **Loopback Ollama CORS:** Visitors enabling local triage on `wireglass` must configure `OLLAMA_ORIGINS=https://wireglass.bordersquirrel.io` (never `*`). That setting lives outside this repository.
3. **Compromised client endpoints:** HTTP headers cannot protect local captures or keys from a compromised OS or malicious browser extension.
4. **Cloudflare Free Tier availability:** Static properties rely on Cloudflare's edge and DDoS layer with no paid failover origin.

## 4. Review Triggers

Update this threat model whenever:

- Adding a new `*.bordersquirrel.io` hostname or third-party origin.
- Changing `connect-src`, `script-src`, `style-src`, or FFI allow-lists.
- Enabling `SharedArrayBuffer` / WASM threads on `wireglass`.
- Wiring `.bsq/attestation-keys.pub` verification or CI automation into this repo.
- Adding forms, query-parameter sinks, or persistent browser storage.
