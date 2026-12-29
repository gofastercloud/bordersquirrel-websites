# SDR-001: Strict CSP, Zero `'unsafe-inline'` JS, Per-Site `connect-src`, and COOP/CORP Isolation

- **Status:** Accepted (`script-src 'self'`, per-site `connect-src`, and COOP/CORP active in `src/main.blood`; `style-src` migration tracked below)
- **Date:** 2026-12-29
- **Scope:** `deploy/cloudflare/_headers`, `src/main.blood`, `src/design/layout.blood`, `src/sites/*.blood`, `src/verify/site_qa.blood`

## Security Context

All five `*.bordersquirrel.io` properties (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`) require strict HTTP response headers emitted per site by `render_site_headers()` in `src/main.blood`.

Earlier baseline policies carried three gaps:

1. **`'unsafe-inline'` in `script-src`:** allowed any injected inline script to execute, weakening XSS defence in depth. **Closed:** executable `<script>` blocks are extracted into external BLAKE3-hashed `.js` bundles and `script-src` is locked to `'self'`.
2. **Global `connect-src` loopback grant:** exposed `http://127.0.0.1:11434` (local Ollama) on sites that never contact loopback Ollama. **Closed:** `render_site_headers()` isolates loopback Ollama strictly to `wireglass`.
3. **Missing cross-origin isolation headers:** `Cross-Origin-Opener-Policy` (COOP) and `Cross-Origin-Resource-Policy` (CORP) were absent. **Closed:** both headers emit `same-origin` across all five sites (`CORP: cross-origin` scoped to public media on `cutaway`).

One migration item remains: `style-src` still permits `'unsafe-inline'` while remaining inline style rules move into hashed external stylesheets.

## Decision

1. **Zero `'unsafe-inline'` in `script-src` and zero `'unsafe-eval'`:**
   - `extract_script_bundles()` in `src/main.blood` extracts executable inline scripts into external BLAKE3-hashed bundles (`./assets/<slug>.<blake3-12>.js`) loaded via `<script defer src="...">`.
   - `application/ld+json` blocks remain passive structured data (not executed under `script-src`).
   - Target `style-src 'self'` once all inline `<style>` tags and `style="..."` attributes migrate to external BLAKE3-hashed `.css` files.
2. **Per-site `_headers` generation with isolated `connect-src`:**
   - `build_site()` emits a distinct `dist/<slug>/_headers` file per property.
   - Loopback Ollama (`http://127.0.0.1:11434`) and omission of `upgrade-insecure-requests` apply strictly to `wireglass`:

| Site Slug | Hostname | `connect-src` | `upgrade-insecure-requests` | `COEP` | `CORP` (HTML/JS/WASM) |
| --- | --- | --- | --- | --- | --- |
| `hub` | `bordersquirrel.io` | `'self'` | Enabled | none | `same-origin` |
| `jugular` | `jugular.bordersquirrel.io` | `'self'` | Enabled | none | `same-origin` |
| `telltale` | `telltale.bordersquirrel.io` | `'self'` | Enabled | none | `same-origin` |
| `wireglass` | `wireglass.bordersquirrel.io` | `'self' http://127.0.0.1:11434` | Omitted (loopback HTTP) | `require-corp` (when `SharedArrayBuffer` enabled) | `same-origin` |
| `cutaway` | `cutaway.bordersquirrel.io` | `'self'` | Enabled | none | `same-origin` (`cross-origin` + `ACAO: *` on `.webm`/`.mp4`/`.vtt` only) |

3. **Standard hardened profile (`hub`, `jugular`, `telltale`, `cutaway` target):**

```text
/*
  Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' https://*.bordersquirrel.io; media-src 'self' https://cutaway.bordersquirrel.io; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'self'; upgrade-insecure-requests
  Strict-Transport-Security: max-age=63072000; includeSubDomains; preload
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: accelerometer=(), camera=(), geolocation=(), gyroscope=(), magnetometer=(), microphone=(), payment=(), usb=()
  Cross-Origin-Opener-Policy: same-origin
  Cross-Origin-Resource-Policy: same-origin
```

4. **Wireglass isolated profile (target):**

```text
/*
  Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' https://*.bordersquirrel.io; media-src 'self' https://cutaway.bordersquirrel.io; font-src 'self'; connect-src 'self' http://127.0.0.1:11434; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'self'
  Strict-Transport-Security: max-age=63072000; includeSubDomains; preload
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: accelerometer=(), camera=(), geolocation=(), gyroscope=(), magnetometer=(), microphone=(), payment=(), usb=()
  Cross-Origin-Opener-Policy: same-origin
  Cross-Origin-Resource-Policy: same-origin
```

   When WASM threads (`SharedArrayBuffer`) ship on `wireglass.bordersquirrel.io`, add `Cross-Origin-Embedder-Policy: require-corp` and confirm every cross-origin media stream on `cutaway.bordersquirrel.io` serves `Cross-Origin-Resource-Policy: cross-origin`.
5. **Loopback specificity:**
   - Never widen `http://127.0.0.1:11434` to `http://localhost:*`, `http://127.0.0.1:*`, or `http:`.
   - When users enable local Ollama triage, document pinning `OLLAMA_ORIGINS=https://wireglass.bordersquirrel.io` (never `*`).
6. **Note on `wasm-unsafe-eval`:**
   - Pure-Blood WASM islands may add `'wasm-unsafe-eval'` to `script-src` on `wireglass.bordersquirrel.io` (or any site compiling/instantiating `.wasm`) **only** when required by browser WebAssembly instantiation. `'unsafe-eval'` remains strictly forbidden everywhere.

## Verification & Rollout Criteria

1. `audit_headers_policy()` in `src/verify/site_qa.blood` verifies strict `script-src 'self'`, COOP/CORP `same-origin`, loopback Ollama isolation strictly to `wireglass`, and `CORP: cross-origin` on `cutaway` media routes.
2. Complete removal of `'unsafe-inline'` from `style-src` once all inline styles migrate into BLAKE3-hashed external CSS bundles per [ADR-002](../adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md).
3. Verify zero CSP violation reports across all five sites in headless Chromium (including video playback from `cutaway.bordersquirrel.io` and keyboard/island interactions).

## Consequences

- **Positive:** Eliminates inline script execution surface; isolates loopback Ollama access and `upgrade-insecure-requests` omission strictly to `wireglass.bordersquirrel.io`; enables COOP/CORP cross-origin protection; prepares `wireglass` for `SharedArrayBuffer` WASM threads.
- **Negative:** Requires one external CSS request and one external JS request per site (mitigated by HTTP/2 multiplexing, `< 100 KiB` total budget, and immutable BLAKE3 caching) plus per-site `_headers` emission.
