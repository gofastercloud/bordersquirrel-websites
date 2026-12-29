# Security Policy & Baseline

Security posture, edge header contract, supply-chain rules, and vulnerability reporting for `bordersquirrel-websites` (`*.bordersquirrel.io`).

## 1. Security Model

BorderSquirrel websites are static-first documents generated in pure Blood `0.0.25` and served from Cloudflare Workers Static Assets with zero server-side runtime state, zero user accounts, zero cookies, and zero third-party analytics or ad scripts.

Three boundaries govern risk:

1. **Build-time generator (`src/main.blood`):** holds `[.Fs, .Stdio, .Clock]` capabilities only. No network capability is declared in `package.blood` or `packages/bsq_hero_theme/package.blood`.
2. **Browser execution boundary (`deploy/cloudflare/_headers`):** restricts script, style, media, font, framing, and network egress via HTTP response headers enforced before page code runs.
3. **Supply chain (`package.lock`, `packages/bsq_hero_theme/package.lock`):** pins every Blood and `BloodHeroUI v0.2.0` dependency by Git commit and BLAKE3 content hash.

## 2. HTTP Security Headers: Current Baseline vs Target Hardening

This table documents both what `deploy/cloudflare/_headers` currently emits and the mandatory hardened target codified in [SDR-001](docs/sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md).

| Header | Current Baseline (`deploy/cloudflare/_headers`) | Target Hardened Contract (SDR-001) |
| --- | --- | --- |
| `Content-Security-Policy` `script-src` | `'self' 'unsafe-inline'` | `'self'` (or explicit SHA-256 hash during migration only); zero `'unsafe-inline'`, zero `'unsafe-eval'` |
| `Content-Security-Policy` `style-src` | `'self' 'unsafe-inline'` | `'self'`; move inline `<style>` and `style="..."` rules into hashed external CSS |
| `Content-Security-Policy` `connect-src` | `'self' http://127.0.0.1:11434` (global across all 5 sites) | Per-site isolation: `'self'` on `hub`, `jugular`, `pacemaker`, and `demo`; `'self' http://127.0.0.1:11434` on `wasmshark` only |
| `Content-Security-Policy` `img-src` | `'self' https://*.bordersquirrel.io data:` | `'self' https://*.bordersquirrel.io` (drop `data:` once inline data URIs are unnecessary) |
| `Content-Security-Policy` `media-src` | `'self' https://demo.bordersquirrel.io` | `'self' https://demo.bordersquirrel.io` |
| `Content-Security-Policy` `font-src` | `'self'` | `'self'` |
| `Content-Security-Policy` `object-src` | `'none'` | `'none'` |
| `Content-Security-Policy` `base-uri` | `'self'` | `'self'` |
| `Content-Security-Policy` `frame-ancestors` | `'none'` | `'none'` |
| `Content-Security-Policy` `form-action` | `'self'` | `'self'` |
| `Content-Security-Policy` `upgrade-insecure-requests` | Enabled | Enabled |
| `Strict-Transport-Security` | `max-age=63072000; includeSubDomains; preload` | `max-age=63072000; includeSubDomains; preload` |
| `X-Content-Type-Options` | `nosniff` | `nosniff` |
| `X-Frame-Options` | `DENY` | `DENY` |
| `Referrer-Policy` | `strict-origin-when-cross-origin` | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | `accelerometer=(), camera=(), geolocation=(), gyroscope=(), magnetometer=(), microphone=(), payment=(), usb=()` | Same, plus keep any new browser sensor APIs disabled by default |
| `Cross-Origin-Opener-Policy` (COOP) | Not yet set | `same-origin` |
| `Cross-Origin-Resource-Policy` (CORP) | Not yet set | `same-origin` on HTML/JS/WASM (`cross-origin` only on public media/posters served from `demo.bordersquirrel.io`) |
| `Cross-Origin-Embedder-Policy` (COEP) | Not yet set | `require-corp` on `wasmshark.bordersquirrel.io` when WASM threads (`SharedArrayBuffer`) are enabled |

## 3. Content & Scripting Hygiene

`src/verify/site_qa.blood` enforces these rules on every rendered page during `blood test`:

- Zero inline event handlers (`onclick=`, `onload=`, `onerror=`, `onmouseover=`, and siblings).
- Zero `javascript:` URIs in `href`, `src`, or `action`.
- Zero dynamic code execution (`eval(`, `new Function(`, `document.write(`).
- Zero third-party `<script src>` origins (only same-origin `/` paths or `https://*.bordersquirrel.io/`; `application/ld+json` is exempt).
- All HTML interpolation goes through `pkg/html` (`html.Buffer`), which escapes attribute and text content. `raw_trusted` is reserved for static internal SVG motifs and audited stylesheet output.

### Current Migration Backlog for Zero `'unsafe-inline'`

Inline `<script>` blocks currently reside in:

- `src/design/components.blood` (`render_island_script`, called at `src/design/layout.blood:196`)
- `src/sites/hub.blood` (`render_hub_script`)
- `src/sites/jugular.blood` (`render_jugular_script`)
- `src/sites/pacemaker.blood` (`render_pacemaker_script`)
- `src/sites/wasmshark.blood` (`render_wasmshark_script`)

Inline `<style>` and `style="..."` attributes reside in `src/design/layout.blood` and site templates. Removing these and emitting BLAKE3-hashed `.js` and `.css` files closes the migration gap to SDR-001.

## 4. Per-Site Local Ollama Isolation

Only `wasmshark.bordersquirrel.io` legitimately communicates with a user's loopback Ollama daemon (`http://127.0.0.1:11434`) for local packet-summary triage. `hub`, `jugular`, `pacemaker`, and `demo` must not receive `http://127.0.0.1:11434` in `connect-src`, reducing blast radius if a content defect or XSS ever appears on a marketing page.

Loopback rules for `wasmshark`:

- Use `http://127.0.0.1:11434` explicitly, never `http://localhost:*` wildcards or `0.0.0.0`.
- Keep all PCAP/PCAPNG bytes and `SSLKEYLOGFILE` material in volatile WASM/tab memory; never write them to `localStorage`, `sessionStorage`, or IndexedDB.
- Fail gracefully offline when Ollama is not running.

## 5. Supply-Chain & Capability Controls

- **Zero npm / Node toolchain:** Eliminates `node_modules`, post-install scripts, and transitive npm audit risk.
- **Lockfile integrity:** Every dependency in `package.lock` and `packages/bsq_hero_theme/package.lock` carries a `blake3:` digest and exact Git commit SHA. Unpinned tags or mutable branches are rejected.
- **FFI allow-list:** Only `ui` may declare `allow_ffi: true`, restricted to `allow_callbacks: ["blood_ui_live_relayout_cb"]`.
- **Media provenance:** Hero imagery in `assets/hero/` is staged Nano Banana 3 output governed by signed `MediaAssetWarrant` checks in the Jugular factory before landing.
- **Secrets:** No API keys, tokens, private keys, or credentials belong in this repository, Wrangler configs, or static assets.

## 6. Supported Versions & Vulnerability Reporting

Only the latest commit on the default branch deployed to `*.bordersquirrel.io` receives security updates.

To report a security issue:

1. Do **not** open a public issue with exploit details, PCAP samples containing secrets, or live payloads.
2. Provide a concise private report containing the affected hostname or file path, reproduction steps, expected versus observed headers or behaviour, and impact.
3. Maintainers acknowledge reports within 48 hours and prioritise critical CSP bypasses, supply-chain hash mismatches, or credential exposure ahead of feature work.

See [docs/THREAT_MODEL.md](docs/THREAT_MODEL.md) for the STRIDE threat catalogue and [docs/sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md](docs/sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md) for the binding security decision.
