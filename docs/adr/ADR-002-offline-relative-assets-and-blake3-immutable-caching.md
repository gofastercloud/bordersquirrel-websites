# ADR-002: Offline Relative Assets and BLAKE3 Immutable Caching

- **Status:** Accepted (migration in progress for `src/main.blood` and site modules)
- **Date:** 2026-12-29
- **Scope:** `src/main.blood`, `src/sites/*.blood`, `deploy/cloudflare/_headers`, `assets/hero/`

## Context

`deploy/cloudflare/_headers` currently applies:

```text
/assets/*
  Cache-Control: public, max-age=31536000, immutable
```

However, `src/main.blood` copies hero artwork to unhashed filenames (`dist/<slug>/assets/hero/<name>.jpg`) and site templates reference root-relative paths (`/assets/hero/hub_hero.jpg`). That creates two concrete problems:

1. **Stale immutable cache hazard:** replacing `hub_hero.jpg` in place leaves returning browsers pinned to the previous image for up to one year because the URL did not change.
2. **Offline / local-directory preview breakage:** root-relative paths (`/assets/...`) fail when a generated `dist/<slug>/index.html` is opened from a nested preview prefix or local filesystem (`file://`), even though static builds have zero runtime server requirements.

At the same time, Blood already uses **BLAKE3** content hashing across `package.lock` and `packages/bsq_hero_theme/package.lock`.

## Decision

1. **BLAKE3 content-addressed filenames for cacheable assets:**
   - Every copied static asset in `dist/<slug>/assets/` (images, external CSS, external JS, WebVTT captions, WASM bundles, and media sidecars) receives a truncated 12-hex-character (48-bit) lowercase BLAKE3 content digest in its filename:
     `<stem>.<blake3-12>.<ext>` (for example, `hub_hero.9f4a21c8b30e.jpg`, `site.41d9c08a22f1.css`, `island.7b3e05f11a9c.js`).
   - Full 256-bit `blake3:<64-hex>` digests are recorded in a per-site build manifest (`dist/<slug>/asset-manifest.json`) for integrity audits, SRI/provenance checks, and Jugular `MediaAssetWarrant` verification.
2. **Relative URLs for same-site assets:**
   - Same-site HTML references use document-relative paths (`./assets/hero/hub_hero.<hash>.jpg`, `./assets/site.<hash>.css`, `./assets/island.<hash>.js`) rather than root-relative `/assets/...` paths.
   - Exceptions that require absolute URLs remain explicit: `<link rel="canonical">`, OpenGraph `og:image` / `og:url`, `twitter:image`, `sitemap.xml`, and cross-origin video streams hosted on `https://demo.bordersquirrel.io/`.
3. **Immutable caching only on hashed outputs:**
   - `Cache-Control: public, max-age=31536000, immutable` applies only to content-addressed paths under `./assets/` (matching the `<stem>.<hash>.<ext>` scheme).
   - `index.html` keeps `Cache-Control: public, max-age=300, must-revalidate` so new deploys propagate updated asset hashes within five minutes.
   - `robots.txt` and `sitemap.xml` keep `Cache-Control: public, max-age=3600, must-revalidate`.
   - Unhashed fallback routes (if ever retained for legacy OG links) must serve `max-age=3600, must-revalidate`, never `immutable`.
4. **Offline-first self-contained builds:**
   - Each `dist/<slug>/` directory contains every CSS, JS, hero image, and poster needed to render the initial page locally with zero CDN calls and zero external font requests blocking LCP.
   - `wasmshark.bordersquirrel.io` follows the same rule for offline air-gapped PCAP inspection.
5. **Atomic deploy ordering:**
   - Cloudflare Workers Static Assets uploads the full `dist/<slug>/` asset bundle atomically per deploy version, ensuring HTML never references an asset hash absent from that version.

## Collision & Integrity Notes

- A 12-hex-character (48-bit) BLAKE3 suffix yields a negligible collision probability across a static site with dozens of assets (`< 10^-11` for 100 files). If two distinct files ever produce the same truncated suffix, the build must fail hard rather than silently overwrite.
- Using BLAKE3 aligns static-asset naming with Blood's existing lockfile hash format (`blake3:...`), avoiding a second hash family in the toolchain.

## Consequences

- **Positive:** Safe one-year immutable caching on Cloudflare Free Tier; instant cache invalidation on every byte change; working offline/nested previews; auditable `asset-manifest.json` linking every emitted file to its full BLAKE3 digest.
- **Negative:** External direct links to unhashed `/assets/hero/<name>.jpg` URLs (including older cached social previews) need either updated OG tags or short-TTL alias copies during transition.
- **Implementation Plan:**
  1. Add a BLAKE3 hashing helper and `asset-manifest.json` writer in `src/main.blood`.
  2. Emit hashed filenames and rewrite HTML asset attributes to `./assets/...`.
  3. Update `deploy/cloudflare/_headers` and `src/verify/site_qa.blood` to verify no `immutable` route serves unhashed assets.
