# SDR-001: Strict CSP, Zero `'unsafe-inline'`, Per-Site `connect-src`, and COOP/CORP Isolation

- **Status:** Accepted (baseline `_headers` migration tracked below)
- **Date:** 2026-12-29
- **Scope:** `deploy/cloudflare/_headers`, `src/main.blood`, `src/design/layout.blood`, `src/sites/*.blood`, `src/verify/site_qa.blood`

## Security Context

All five `*.bordersquirrel.io` properties currently copy one shared `deploy/cloudflare/_headers` file containing:

```text
Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' https://*.bordersquirrel.io data:; media-src 'self' https://demo.bordersquirrel.io; font-src 'self'; connect-src 'self' http://127.0.0.1:11434; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'self'; upgrade-insecure-requests
```

Three gaps exist in that baseline:

1. **`'unsafe-inline'` in `script-src` and `style-src`:** permits any injected inline script or style attribute to execute, weakening XSS defence in depth.
2. **Global `connect-src` loopback grant:** grants `http://127.0.0.1:11434` (local Ollama) to `hub`, `jugular`, `pacemaker`, and `demo`, even though only `wasmshark.bordersquirrel.io` talks to loopback Ollama.
3. **Missing cross-origin isolation headers:** `Cross-Origin-Opener-Policy` (COOP) and `Cross-Origin-Resource-Policy` (CORP) are not yet emitted, leaving tabs without explicit Spectre/opener isolation.

## Decision

1. **Zero `'unsafe-inline'` and zero `'unsafe-eval'`:**
   - Remove `'unsafe-inline'` from both `script-src` and `style-src`.
   - Extract `render_island_script()`, `render_hub_script()`, `render_jugular_script()`, `render_pacemaker_script()`, and `render_wasmshark_script()` into external BLAKE3-hashed `.js` files referenced via `<script defer src="./assets/...js"></script>`.
   - Extract `render_full_stylesheet()` into an external BLAKE3-hashed `.css` file and replace inline `style="..."` attributes with utility classes in `src/design/css.blood`.
   - Keep `application/ld+json` blocks as passive data (not executed under `script-src`).
2. **Per-site `_headers` generation with isolated `connect-src`:**
   - Generate a distinct `_headers` file per site (`dist/<slug>/_headers`) rather than copying one global file verbatim.
   - Restrict `connect-src` strictly by site:

| Site Slug | Hostname | `connect-src` | `COEP` | `CORP` (HTML/JS/WASM) |
| --- | --- | --- | --- | --- |
| `hub` | `bordersquirrel.io` | `'self'` | none | `same-origin` |
| `jugular` | `jugular.bordersquirrel.io` | `'self'` | none | `same-origin` |
| `pacemaker` | `pacemaker.bordersquirrel.io` | `'self'` | none | `same-origin` |
| `wasmshark` | `wasmshark.bordersquirrel.io` | `'self' http://127.0.0.1:11434` | `require-corp` (when `SharedArrayBuffer` enabled) | `same-origin` |
| `demo` | `demo.bordersquirrel.io` | `'self'` | none | `same-origin` (`cross-origin` on public media/VTT assets only) |

3. **Standard hardened baseline for non-WASMShark sites:**

```text
/*
  Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' https://*.bordersquirrel.io; media-src 'self' https://demo.bordersquirrel.io; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'self'; upgrade-insecure-requests
  Strict-Transport-Security: max-age=63072000; includeSubDomains; preload
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: accelerometer=(), camera=(), geolocation=(), gyroscope=(), magnetometer=(), microphone=(), payment=(), usb=()
  Cross-Origin-Opener-Policy: same-origin
  Cross-Origin-Resource-Policy: same-origin
```

4. **WASMShark isolated profile:**

```text
/*
  Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' https://*.bordersquirrel.io; media-src 'self' https://demo.bordersquirrel.io; font-src 'self'; connect-src 'self' http://127.0.0.1:11434; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'self'; upgrade-insecure-requests
  Strict-Transport-Security: max-age=63072000; includeSubDomains; preload
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: accelerometer=(), camera=(), geolocation=(), gyroscope=(), magnetometer=(), microphone=(), payment=(), usb=()
  Cross-Origin-Opener-Policy: same-origin
  Cross-Origin-Resource-Policy: same-origin
```

   When WASM threads (`SharedArrayBuffer`) ship on `wasmshark.bordersquirrel.io`, add `Cross-Origin-Embedder-Policy: require-corp` and confirm every cross-origin media stream on `demo.bordersquirrel.io` serves `Cross-Origin-Resource-Policy: cross-origin`.
5. **Loopback specificity:**
   - Never widen `http://127.0.0.1:11434` to `http://localhost:*`, `http://127.0.0.1:*`, or `http:`.
   - When users enable local Ollama triage, document pinning `OLLAMA_ORIGINS=https://wasmshark.bordersquirrel.io` (never `*`).
6. **Note on `wasm-unsafe-eval`:**
   - Pure-Blood WASM islands may add `'wasm-unsafe-eval'` to `script-src` on `wasmshark.bordersquirrel.io` (or any site compiling/instantiating `.wasm`) **only** when required by browser WebAssembly instantiation. `'unsafe-eval'` remains strictly forbidden everywhere.

## Verification & Rollout Criteria

Before switching Cloudflare `_headers` to the target policy:

1. Extract inline `<script>` and `<style>` blocks (and `style="..."` attributes) into BLAKE3-hashed external files per [ADR-002](../adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md).
2. Update `src/verify/site_qa.blood` to fail when `inline_script_blocks > 0`, inline `<style>` tags exist, or any non-`wasmshark` `_headers` file contains `127.0.0.1:11434`.
3. Verify zero CSP violation reports across all five sites in headless Chromium (including video playback from `demo.bordersquirrel.io` and keyboard/island interactions).
4. Confirm `COOP` and `CORP` headers appear on HTML, JS, CSS, and WASM responses, and `CORP: cross-origin` appears only on public media paths served by `demo.bordersquirrel.io`.

## Consequences

- **Positive:** Eliminates inline script/style execution surface; isolates loopback Ollama access strictly to `wasmshark.bordersquirrel.io`; adds modern COOP/CORP cross-origin protection; prepares `wasmshark` for `SharedArrayBuffer` WASM threads.
- **Negative:** Adds one render-blocking external CSS request (mitigated by HTTP/2 multiplexing, `< 100 KiB` total budget, and immutable BLAKE3 caching) and requires per-site `_headers` emission in `src/main.blood`.
