# Threat Model (STRIDE)

Threat model for `bordersquirrel-websites` (`*.bordersquirrel.io`), covering the static generator, shared `BloodHeroUI v0.2.0` theme package, Cloudflare Workers Static Assets edge layer, and `wasmshark.bordersquirrel.io` loopback Ollama integration.

## 1. Assets & Trust Boundaries

### Protected Assets

1. **Integrity of published HTML, CSS, JS, and WASM** served under `*.bordersquirrel.io`.
2. **User PCAP/PCAPNG captures and `SSLKEYLOGFILE` secrets** opened locally in `wasmshark.bordersquirrel.io`.
3. **User loopback Ollama daemon** (`http://127.0.0.1:11434`).
4. **Canonical design-system tokens and brand identity** (domain reputation, HSTS preload, Nano Banana 3 hero assets).
5. **Build and deployment pipeline** (lockfile digests, `MediaAssetWarrant`, Cloudflare credentials).

### Trust Boundaries

```mermaid
flowchart LR
    subgraph Local["Developer / CI Machine"]
        Src["Blood Sources & Assets"] --> Gen["bsq.web.main\n(caps: Fs, Stdio, Clock)"]
        Gen --> Out["dist/<slug>/"]
    end
    subgraph Edge["Cloudflare Edge (Free Tier)"]
        Out --> Workers["Workers Static Assets\n(_headers, HSTS, CSP, COOP/CORP)"]
    end
    subgraph Browser["Visitor Browser"]
        Workers --> Page["Origin: *.bordersquirrel.io"]
        Page -->|"wasmshark ONLY"| Ollama["Loopback Ollama\n127.0.0.1:11434"]
    end
```

## 2. STRIDE Threat Catalogue

| ID | Category | Threat | Affected Surface | Severity | Mitigation / Status |
| --- | --- | --- | --- | --- | --- |
| T-01 | Spoofing | Homograph or subdomain spoofing, or framing inside an attacker page (clickjacking) | All 5 sites | Medium | `X-Frame-Options: DENY`, CSP `frame-ancestors 'none'`, HSTS `max-age=63072000; includeSubDomains; preload`, explicit canonical URLs. **Active.** |
| T-02 | Tampering | Stored/reflected DOM XSS or inline script injection executing arbitrary JS in a visitor's tab | All 5 sites | High | Default HTML escaping in `pkg/html`; `site_qa.blood` bans inline handlers, `javascript:` URIs, `eval(`, `new Function(`, `document.write(`, and foreign `<script src>`. **Gap:** `_headers` still permits `'unsafe-inline'`; closed by [SDR-001](sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md). |
| T-03 | Tampering | Supply-chain compromise via mutable dependency tag or malicious npm post-install script | Build pipeline | High | Zero npm/Node dependencies. Every Git dep in `package.lock` and `packages/bsq_hero_theme/package.lock` is pinned by commit SHA and `blake3:` digest; FFI limited to `ui` with one callback (`blood_ui_live_relayout_cb`). **Active.** |
| T-04 | Tampering | Stale or mismatched cached asset served after a security fix or design update (cache poisoning / version skew) | Cloudflare edge + browsers | Medium | Current `/assets/*` uses `immutable` without hashed filenames. Move to BLAKE3 content-addressed asset filenames per [ADR-002](adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md). **Planned.** |
| T-05 | Tampering | Unapproved or tampered hero artwork injected into `assets/hero/` | Repo & static build | Low | Staged Nano Banana 3 JPEGs only; Jugular `MediaAssetWarrant` checks hash, origin, and target path before merge. **Active.** |
| T-06 | Repudiation | Undetected build drift between design tokens, HTML output, and deployed headers | Release pipeline | Low | Deterministic pure-Blood generator, lockfiles, `blood check`, `blood test`, `bandage audit`, and ADR/SDR governance records. **Active.** |
| T-07 | Information Disclosure | Accidental egress of user PCAP/PCAPNG bytes or `SSLKEYLOGFILE` session keys from `wasmshark` | `wasmshark.bordersquirrel.io` | High | Dissection runs in browser WASM memory; zero analytics/trackers; no `localStorage`/IndexedDB persistence; CSP `connect-src` restricts network calls to `'self'` and `http://127.0.0.1:11434`. **Active; isolate further per SDR-001.** |
| T-08 | Information Disclosure | Unnecessary loopback probing or SSRF-style requests to local Ollama from non-WASMShark sites | `hub`, `jugular`, `pacemaker`, `demo` | Medium | Current shared `_headers` exposes `http://127.0.0.1:11434` on all five sites. Split `_headers` per site so only `wasmshark` permits loopback Ollama. **Gap; tracked in SDR-001.** |
| T-09 | Information Disclosure | Cross-origin side-channel leaks (Spectre / window handle access / cross-site resource embedding) | All 5 sites, especially WASM tabs | Medium | Add `Cross-Origin-Opener-Policy: same-origin` and `Cross-Origin-Resource-Policy: same-origin` (with `cross-origin` scoped to public media on `demo.bordersquirrel.io`), plus `COEP: require-corp` when `wasmshark` uses `SharedArrayBuffer`. **Gap; tracked in SDR-001.** |
| T-10 | Information Disclosure | Browser sensor/device fingerprinting or unauthorised hardware access | All 5 sites | Low | `Permissions-Policy` disables `accelerometer`, `camera`, `geolocation`, `gyroscope`, `magnetometer`, `microphone`, `payment`, and `usb`. **Active.** |
| T-11 | Denial of Service | Bloated HTML/CSS/media causing mobile stall, slow LCP, or exceeding Cloudflare Free Tier limits | All 5 sites | Medium | `< 100 KiB` initial HTML+CSS budget enforced by `site_qa.blood`, lazy `<video preload="none">`, immutable caching for hashed media, and zero heavy JS bundles. **Active.** |
| T-12 | Denial of Service | Rapid-fire or oversized local prompts locking up a visitor's Ollama instance | `wasmshark.bordersquirrel.io` | Low | User-initiated triage only; send bounded packet summaries rather than raw full captures; handle offline/timeout errors cleanly. **Active design rule.** |
| T-13 | Elevation of Privilege | Build generator writing outside `dist/` or performing unintended network access | `bsq.web.main` | Medium | Blood capability system restricts `package.blood` to `[.Fs, .Stdio, .Clock]` (no `.Net`); `bsq.hero_theme` declares `caps: []`. Jugular Seatbelt/Landlock sandboxes isolate build workers. **Active.** |
| T-14 | Elevation of Privilege | Malicious or malformed media/JSON-LD breaking out of script context or `<base>` hijacking | All 5 sites | Medium | `base-uri 'self'`, `object-src 'none'`, `form-action 'self'`, `X-Content-Type-Options: nosniff`, and escaping via `pkg/html`. **Active.** |

## 3. Residual Risks & Accepted Trade-offs

1. **Inline `<script>` and `<style>` migration window:** Until progressive-enhancement scripts and stylesheets move to external BLAKE3-hashed files, `deploy/cloudflare/_headers` carries `'unsafe-inline'`. Risk is mitigated by zero user-generated input, zero query-param DOM sinks, and `site_qa.blood` static checks.
2. **Loopback Ollama CORS:** Users enabling `wasmshark` local triage must configure Ollama's `OLLAMA_ORIGINS` to allow `https://wasmshark.bordersquirrel.io` (never `*`). That configuration lives outside this repository; docs warn users not to use wildcard origins.
3. **Browser extensions and compromised client OS:** HTTP headers cannot protect PCAPs or keys from a compromised endpoint or malicious browser extension with host permissions.
4. **Cloudflare Free Tier availability:** Static sites inherit Cloudflare's DDoS protection and edge SLA; no paid failover origin exists.

## 4. Review Triggers

Revisit this threat model whenever any of the following change:

- Adding a new `*.bordersquirrel.io` property or third-party origin.
- Introducing any new `connect-src`, `script-src`, or `allow_ffi` entry.
- Shipping compiled `.wasm` islands with `SharedArrayBuffer` / multithreading.
- Adding user input forms, query-parameter parsing, or persistent browser storage.
