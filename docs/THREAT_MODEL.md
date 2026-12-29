# Threat Model (STRIDE)

Threat model for `bordersquirrel-websites` (`*.bordersquirrel.io`), covering the static generator, shared `BorderSquirrel Design System` (`bds`) and `BloodHeroUI v0.2.0` theme packages, Cloudflare Workers Static Assets edge layer, and `wireglass.bordersquirrel.io` loopback Ollama integration.

## 1. Assets & Trust Boundaries

### Protected Assets

1. **Integrity of published HTML, CSS, JS, fonts, and WASM** served under `*.bordersquirrel.io`.
2. **User PCAP/PCAPNG captures and `SSLKEYLOGFILE` secrets** opened locally in `wireglass.bordersquirrel.io`.
3. **User loopback Ollama daemon** (`http://127.0.0.1:11434`).
4. **Canonical design-system tokens and brand identity** (domain reputation, HSTS preload, Nano Banana 3 hero assets).
5. **Build and deployment pipeline** (lockfile digests, `MediaAssetWarrant`, Cloudflare credentials).

### Trust Boundaries

```mermaid
flowchart LR
    subgraph Local["Developer / CI Machine"]
        Src["Blood Sources & Assets"] --> Gen["src/main.blood\n(caps: Fs, Stdio, Clock)"]
        Gen --> Out["dist/<slug>/"]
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

| ID | Category | Threat | Affected Surface | Severity | Mitigation / Status |
| --- | --- | --- | --- | --- | --- |
| T-01 | Spoofing | Homograph or subdomain spoofing, or framing inside an attacker page (clickjacking) | All 5 sites | Medium | `X-Frame-Options: DENY`, CSP `frame-ancestors 'none'`, HSTS `max-age=63072000; includeSubDomains; preload`, explicit canonical URLs. **Active.** |
| T-02 | Tampering | Stored/reflected DOM XSS or inline script injection executing arbitrary JS in a visitor's tab | All 5 sites | High | Default HTML escaping in `pkg/html`; `site_qa.blood` bans inline handlers, `javascript:` URIs, `eval(`, `new Function(`, `document.write(`, inline executable `<script>` blocks, and foreign `<script src>`; per-site `_headers` enforces `script-src 'self'`. **Active for scripts; `style-src` `'unsafe-inline'` tracked in [SDR-001](sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md).** |
| T-03 | Tampering | Supply-chain compromise via mutable dependency tag or malicious npm post-install script | Build pipeline | High | Zero npm/Node dependencies. Every Git dep in `package.lock`, `packages/bordersquirrel_design/package.lock`, and the `BloodHeroUI v0.2.0` theme lockfile is pinned by commit SHA and `blake3:` digest. **Active.** |
| T-04 | Tampering | Stale or mismatched cached asset served after a security fix or design update (cache poisoning / version skew) | Cloudflare edge + browsers | Medium | Static assets in `./assets/` are emitted with 12-hex BLAKE3 content-addressed filenames and full `blake3:` digests in `asset-manifest.json` per [ADR-002](adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md). **Active.** |
| T-05 | Tampering | Unapproved or tampered hero artwork injected into `assets/hero/` | Repo & static build | Low | Staged Nano Banana 3 JPEGs only; Jugular `MediaAssetWarrant` checks hash, origin, and target path before merge. **Active.** |
| T-06 | Repudiation | Undetected build drift between design tokens, HTML output, and deployed headers | Release pipeline | Low | Deterministic pure-Blood generator, lockfiles, `blood check`, `blood test`, `bandage audit`, and ADR/SDR governance records. **Active.** |
| T-07 | Information Disclosure | Accidental egress of user PCAP/PCAPNG bytes or `SSLKEYLOGFILE` session keys from `wireglass` | `wireglass.bordersquirrel.io` | High | Dissection runs in browser WASM memory; zero analytics/trackers; no `localStorage`/IndexedDB persistence; CSP `connect-src` restricts network calls to `'self'` and `http://127.0.0.1:11434`. **Active.** |
| T-08 | Information Disclosure | Unnecessary loopback probing or SSRF-style requests to local Ollama from non-Wireglass sites | `hub`, `jugular`, `telltale`, `cutaway` | Medium | `render_site_headers()` isolates `http://127.0.0.1:11434` (and `upgrade-insecure-requests` omission) strictly to `wireglass`, enforced by `audit_headers_policy()`. **Active.** |
| T-09 | Information Disclosure | Cross-origin side-channel leaks (Spectre / window handle access / cross-site resource embedding) | All 5 sites, especially WASM tabs | Medium | `Cross-Origin-Opener-Policy: same-origin` and `Cross-Origin-Resource-Policy: same-origin` are active on all five sites (`CORP: cross-origin` + `Access-Control-Allow-Origin: *` scoped to public `.webm`/`.mp4`/`.vtt` routes on `cutaway`). `COEP: require-corp` planned when `wireglass` enables `SharedArrayBuffer`. **Active (COEP planned).** |
| T-10 | Information Disclosure | Browser sensor/device fingerprinting or unauthorised hardware access | All 5 sites | Low | `Permissions-Policy` disables `accelerometer`, `camera`, `geolocation`, `gyroscope`, `magnetometer`, `microphone`, `payment`, and `usb`. **Active.** |
| T-11 | Denial of Service | Bloated HTML/CSS/media causing mobile stall, slow LCP, or exceeding Cloudflare Free Tier limits | All 5 sites | Medium | `< 100 KiB` initial HTML+CSS budget enforced by `site_qa.blood`, lazy `<video preload="none">`, immutable caching for hashed media, and zero heavy JS bundles. **Active.** |
| T-12 | Denial of Service | Rapid-fire or oversized local prompts locking up a visitor's Ollama instance | `wireglass.bordersquirrel.io` | Low | User-initiated triage only; send bounded packet summaries rather than raw full captures; handle offline/timeout errors cleanly. **Active design rule.** |
| T-13 | Elevation of Privilege | Build generator writing outside `dist/` or performing unintended network access | `src/main.blood` | Medium | Blood capability system restricts `package.blood` to `[.Fs, .Stdio, .Clock]` (no `.Net`); `bordersquirrel_design` declares `caps: []`. Jugular Seatbelt/Landlock sandboxes isolate build workers. **Active.** |
| T-14 | Elevation of Privilege | Malicious or malformed media/JSON-LD breaking out of script context or `<base>` hijacking | All 5 sites | Medium | `base-uri 'self'`, `object-src 'none'`, `form-action 'self'`, `X-Content-Type-Options: nosniff`, and escaping via `pkg/html`. **Active.** |

## 3. Residual Risks & Accepted Trade-offs

1. **Inline `style-src` migration window:** Script execution is locked to `script-src 'self'` with external BLAKE3-hashed `.js` bundles, while `style-src` retains `'unsafe-inline'` until remaining inline style rules migrate fully. Risk is mitigated by zero user-generated input, zero query-param DOM sinks, and `site_qa.blood` static checks.
2. **Loopback Ollama CORS:** Users enabling `wireglass` local triage must configure Ollama's `OLLAMA_ORIGINS` to allow `https://wireglass.bordersquirrel.io` (never `*`). That configuration lives outside this repository; docs warn users not to use wildcard origins.
3. **Browser extensions and compromised client OS:** HTTP headers cannot protect PCAPs or keys from a compromised endpoint or malicious browser extension with host permissions.
4. **Cloudflare Free Tier availability:** Static sites inherit Cloudflare's DDoS protection and edge SLA; no paid failover origin exists.

## 4. Review Triggers

Revisit this threat model whenever any of the following change:

- Adding a new `*.bordersquirrel.io` property or third-party origin.
- Introducing any new `connect-src`, `script-src`, or `allow_ffi` entry.
- Shipping compiled `.wasm` islands with `SharedArrayBuffer` / multithreading.
- Adding user input forms, query-parameter parsing, or persistent browser storage.
