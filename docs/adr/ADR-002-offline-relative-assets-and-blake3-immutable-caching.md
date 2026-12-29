# ADR-002: Offline Relative Assets and BLAKE3 Immutable Caching

- **Status:** Accepted and implemented (`src/main.blood`, `src/design/assets.blood`, `assets/hero/`, `assets/fonts/`)
- **Date:** 2026-12-29
- **Scope:** `src/main.blood`, `src/design/assets.blood`, `src/sites/*.blood`, `deploy/cloudflare/_headers`, `assets/hero/`, `assets/fonts/`

## Context

`deploy/cloudflare/_headers` applies long-lived immutable caching to static assets:

```text
/assets/*
  Cache-Control: public, max-age=31536000, immutable
```

Without content-addressed filenames and document-relative paths, two concrete problems arise:

1. **Stale immutable cache hazard:** replacing a hero image in place leaves returning browsers pinned to the previous bytes for up to one year because the URL did not change.
2. **Offline / local-directory preview breakage:** root-relative paths (`/assets/...`) fail when a generated `dist/<slug>/index.html` is opened from a nested preview prefix or local filesystem (`file://`), even though static builds have zero runtime server requirements.

Blood already uses **BLAKE3** content hashing across `package.lock` and `packages/bordersquirrel_design/package.lock`.

## Decision

1. **BLAKE3 content-addressed filenames for cacheable assets:**
   - Every copied or extracted static asset in `dist/<slug>/assets/` (hero images, WOFF2 fonts, external CSS, and external JS bundles) receives a truncated 12-hex-character (48-bit) lowercase BLAKE3 content digest in its filename:
     `<stem>.<blake3-12>.<ext>` (for example, `hub_hero.9f4a21c8b30e.jpg`, `hub.41d9c08a22f1.css`, `hub.7b3e05f11a9c.js`).
   - Full 256-bit `blake3:<64-hex>` digests are recorded in a per-site build manifest (`dist/<slug>/asset-manifest.json`) for integrity audits, provenance checks, and Jugular `MediaAssetWarrant` verification.
2. **Relative URLs for same-site assets:**
   - Same-site HTML references use document-relative paths (`./assets/hero/hub_hero.<hash>.jpg`, `./assets/fonts/<font>.<hash>.woff2`, `./assets/<slug>.<hash>.css`, `./assets/<slug>.<hash>.js`) rather than root-relative `/assets/...` paths.
   - Exceptions that require absolute URLs remain explicit: `<link rel="canonical">`, OpenGraph `og:image` / `og:url`, `twitter:image`, `sitemap.xml`, and cross-origin video streams hosted on `https://cutaway.bordersquirrel.io/`.
3. **Immutable caching only on hashed outputs:**
   - `Cache-Control: public, max-age=31536000, immutable` applies to content-addressed paths under `/assets/*` (and media routes on `cutaway`).
   - `index.html`, `404.html`, and `asset-manifest.json` serve `Cache-Control: public, max-age=300, must-revalidate` so new deploys propagate updated asset hashes within five minutes.
   - `favicon.svg` serves `Cache-Control: public, max-age=86400, must-revalidate`.
   - `robots.txt`, `sitemap.xml`, `llms.txt`, and `.well-known/security.txt` serve `Cache-Control: public, max-age=3600, must-revalidate`.
4. **Offline-first self-contained builds:**
   - Each `dist/<slug>/` directory contains every CSS, JS, WOFF2 font, hero image, and poster needed to render the initial page locally with zero CDN calls and zero external font requests blocking LCP.
   - `wireglass.bordersquirrel.io` follows the same rule for offline air-gapped PCAP inspection.
5. **Atomic deploy ordering:**
   - Cloudflare Workers Static Assets uploads the full `dist/<slug>/` asset bundle atomically per deploy version, ensuring HTML never references an asset hash absent from that version.

## Collision & Integrity Notes

- A 12-hex-character (48-bit) BLAKE3 suffix yields a negligible collision probability across a static site with dozens of assets (`< 10^-11` for 100 files). If two distinct files ever produce the same truncated suffix, `copy_hero_assets` fails hard rather than silently overwriting.
- Using BLAKE3 aligns static-asset naming with Blood's existing lockfile hash format (`blake3:...`), avoiding a second hash family in the toolchain.

## Consequences

- **Positive:** Safe one-year immutable caching on Cloudflare Free Tier; instant cache invalidation on every byte change; working offline/nested previews; auditable `asset-manifest.json` linking every emitted file to its full BLAKE3 digest.
- **Negative:** External direct links to unhashed `/assets/hero/<name>.jpg` URLs require updated OpenGraph metadata or short-TTL alias copies during transition.
