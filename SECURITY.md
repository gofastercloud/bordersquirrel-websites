# Security Policy & Baseline

Security posture, HTTP edge headers, supply-chain controls, and vulnerability reporting for `bordersquirrel-websites` (all nine `*.bordersquirrel.io` properties).

## 1. Security Model

BorderSquirrel websites are static-first documents served from Cloudflare Workers Static Assets with zero server-side runtime state, zero user accounts, zero cookies, and zero third-party analytics or ad scripts.

Three boundaries govern risk:

1. **Build-time generator (`src/main.blood`):** Root `package.blood` (Blood `0.0.28`) holds `[.Fs, .Stdio, .Clock]` only, with zero network capability. Standalone `packages/bordersquirrel_design/package.blood` (still pinned to Blood `0.0.26`) declares `caps: []`.
2. **Browser execution boundary (`_headers`):** Enforced per site before page code runs. Note that two header emitters exist during migration: **PulpCMS** (`sites/<slug>/_headers`, nine sites) and the **Blood generator** (`render_site_headers()` in `src/main.blood`, seven sites).
3. **Supply chain (`package.lock`, `packages/bordersquirrel_design/package.lock`):** Pins every Blood dependency by Git tag, commit SHA, and `blake3:` digest.

## 2. HTTP Security Headers: PulpCMS Fleet vs Blood Generator

| Header | PulpCMS `sites/*/_headers` (9 sites) | Blood `render_site_headers()` (7 sites) | Status |
| --- | --- | --- | --- |
| `CSP script-src` | `'self'` on 8 sites; `'self' 'wasm-unsafe-eval'` on `wireglass` | `'self'` on all 7 sites (zero `'unsafe-inline'`, zero `'unsafe-eval'`) | **Shipped (wired)** |
| `CSP style-src` | `'self'` (zero `'unsafe-inline'`) | `'self' 'unsafe-inline'` | **Shipped (wired)** in PulpCMS; **Staged (unwired)** in `src/main.blood` and `deploy/cloudflare/_headers` |
| `CSP connect-src` | `'self'` on 8 sites; `'self' http://127.0.0.1:11434` on `wireglass` only | `'self'` on 6 sites; `'self' http://127.0.0.1:11434` on `wireglass` only | **Shipped (wired)** |
| `CSP img-src` / `media-src` / `font-src` | `'self' https://*.bordersquirrel.io` / `'self' https://cutaway.bordersquirrel.io` / `'self'` | Same | **Shipped (wired)** |
| `CSP object-src` / `base-uri` / `frame-ancestors` / `form-action` | `'none'` / `'self'` / `'none'` / `'self'` | Same | **Shipped (wired)** |
| `CSP upgrade-insecure-requests` | Enabled on 8 sites; omitted on `wireglass` | Enabled on 6 sites; omitted on `wireglass` | **Shipped (wired)** |
| `Strict-Transport-Security` | `max-age=63072000; includeSubDomains; preload` | Same | **Shipped (wired)** |
| `X-Content-Type-Options` / `X-Frame-Options` | `nosniff` / `DENY` | Same | **Shipped (wired)** |
| `Referrer-Policy` | `strict-origin-when-cross-origin` | Same | **Shipped (wired)** |
| `Permissions-Policy` | Disables `accelerometer`, `camera`, `geolocation`, `gyroscope`, `magnetometer`, `microphone`, `payment`, `usb` | Same | **Shipped (wired)** |
| `Cross-Origin-Opener-Policy` | `same-origin` | `same-origin` | **Shipped (wired)** |
| `Cross-Origin-Resource-Policy` | `same-origin` (`cross-origin` + `ACAO: https://bordersquirrel.io` on `cutaway` `.webm`/`.mp4`/`.vtt`) | `same-origin` (`cross-origin` + `ACAO: *` on `cutaway` `.webm`/`.mp4`/`.vtt`) | **Shipped (wired)** (scoped origin in PulpCMS) |
| `Cross-Origin-Embedder-Policy` | Not set | Not set | **Staged (unwired)** (planned `require-corp` on `wireglass` when `SharedArrayBuffer` threads ship) |

## 3. Control Inventory: Shipped (wired) vs Staged (unwired)

| Control | Status | Evidence in Repository |
| --- | --- | --- |
| Zero npm / Node runtime dependencies | **Shipped (wired)** | Root `package.blood`, `packages/bordersquirrel_design/package.blood`, no `package.json` |
| Commit SHA + `blake3:` lockfile pinning | **Shipped (wired)** | `package.lock` (`v0.0.28`), `packages/bordersquirrel_design/package.lock` (`v0.0.26`) |
| Build capability confinement (no `.Net`) | **Shipped (wired)** | `package.blood` (`[.Fs, .Stdio, .Clock]`), `bordersquirrel_design` (`caps: []`) |
| `pkg/html` default escaping & JSON-LD breakout neutralisation | **Shipped (wired)** | `encode_json_ld_string()`, `escape_json_ld_script()` in `src/sites/trust_pages.blood` |
| Script hygiene, zero inline executable `<script>`, legacy-token & neutrality checks | **Shipped (wired)** | `src/verify/site_qa.blood`, `src/verify/site_qa_audit.blood` |
| `find_jugular_ip_leaks()` string guard on `dist/jugular/**` | **Shipped (wired)** | `src/verify/site_qa_audit.blood` (invoked by `bds.web.main`) |
| Live 9-site header, WOFF2, CSP, and 390px Chromium check | **Shipped (wired)** | `scripts/verify_live_fleet.py` (stdlib + headless Chromium CDP) |
| Unauthenticated allowlist check in GitHub release sync | **Shipped (wired)** | `scripts/sync_github_releases.py` (5 MIT repos only; rejects private or non-MIT repos) |
| `style-src 'self'` across Blood generator & fallback `_headers` | **Staged (unwired)** | Shipped in `sites/*/_headers`; `src/main.blood` and `deploy/cloudflare/_headers` still emit `'unsafe-inline'` |
| `COEP: require-corp` for `wireglass` WASM threads | **Staged (unwired)** | Neither `sites/wireglass/_headers` nor `src/main.blood` emits COEP |
| Ed25519 attestation verification (`.bsq/attestation-keys.pub`) | **Staged (unwired)** | Public key file exists on disk; no verifier in `src/` or `scripts/` reads it |
| Jugular factory-side `MediaAssetWarrant`, Seatbelt, and Landlock sandboxes | **Staged (unwired)** | External to this static-site repository; not implemented or invoked by `src/` |
| Automated CI workflow & hosted Lighthouse CI | **Staged (unwired)** | No `.github/` directory exists in this repository |
| Blood `0.0.28` bump for `packages/bordersquirrel_design/` | **Staged (unwired)** | Still pinned to `v0.0.26` |
| `pulpcms` / `historybuff` integration into `src/` & `sync_github_releases.py` | **Staged (unwired)** | Built via PulpCMS; absent from `bds.web.all_sites()` and `PUBLIC_MIT_REPOS` |

## 4. Per-Site Local Ollama Isolation (`wireglass` Only)

Only `wireglass.bordersquirrel.io` may communicate with a visitor's loopback Ollama daemon (`http://127.0.0.1:11434`). The other eight properties never receive `127.0.0.1:11434` in `connect-src`.

- Pin `OLLAMA_ORIGINS=https://wireglass.bordersquirrel.io` explicitly (never `*`, `http://localhost:*`, or `0.0.0.0`).
- Keep PCAP/PCAPNG bytes and `SSLKEYLOGFILE` material in volatile WASM/tab memory only.
- Fail cleanly offline when Ollama is unavailable.

## 5. Supported Versions & Vulnerability Reporting

Only the latest commit on the default branch deployed to `*.bordersquirrel.io` receives security updates. RFC 9116 metadata is published at `/.well-known/security.txt` (`mailto:security@bordersquirrel.io`, expiry `2027-12-31T23:59:59Z`).

1. Do **not** open a public issue with exploit details, sensitive captures, or live payloads.
2. Email a concise private report stating the affected hostname or file path, reproduction steps, expected versus observed headers or behaviour, and impact.
3. Maintainers acknowledge reports within 48 hours and prioritise CSP bypasses, lockfile hash mismatches, and credential exposure ahead of feature work.

See [docs/THREAT_MODEL.md](docs/THREAT_MODEL.md) for the STRIDE catalogue and [docs/sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md](docs/sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md) for the header decision record.
