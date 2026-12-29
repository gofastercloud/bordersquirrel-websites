# BorderSquirrel Websites Architecture

Architecture reference for the `bordersquirrel-websites` repository (`*.bordersquirrel.io`). All five public sites and the shared design system run on pure **Blood 0.0.25** with zero React, Next.js, Vite, or npm dependencies, deployed to **Cloudflare Workers Static Assets** (Free Tier).

## 1. System Overview

```mermaid
flowchart LR
    Tokens["src/design/tokens.blood\n(OKLCH + sRGB + WCAG AAA)"] --> Css["src/design/css.blood\n(CSS vars, JSON, HeroTheme)"]
    Tokens --> DesignPkg["packages/bordersquirrel_design\n(1P BDS, caps: [])"]
    Css --> Shell["src/design/layout.blood\nand components.blood"]
    Shell --> Sites["src/sites/*.blood\n(hub, jugular, telltale,\nwireglass, cutaway)"]
    Assets["assets/hero/*.jpg\nassets/fonts/*.woff2"] --> Builder["src/main.blood"]
    Sites --> Builder
    Headers["render_site_headers()\n(per-site CSP, COOP/CORP)"] --> Builder
    Builder --> Dist["dist/<slug>/\n(index.html, trust/, 404.html,\nrobots.txt, sitemap.xml, llms.txt,\n_headers, manifest, assets/)"]
    Dist --> CF["Cloudflare Workers Static Assets\n(*.bordersquirrel.io)"]
    DesignPkg --> Consumers["WASM Islands, Jugular WebUI,\nWireglass, Telltale WebUI"]
```

### Properties Hosted

| Slug | Hostname | Worker Name | Wrangler Config | Purpose |
| --- | --- | --- | --- | --- |
| `hub` | `bordersquirrel.io` | `bordersquirrel-hub` | `deploy/cloudflare/wrangler.hub.jsonc` | Studio hub, design system gallery, and WorldBuilder entry |
| `jugular` | `jugular.bordersquirrel.io` | `bordersquirrel-jugular` | `deploy/cloudflare/wrangler.jugular.jsonc` | Autonomous Blood software factory (`Jugular by Bordersquirrel`, private beta) |
| `telltale` | `telltale.bordersquirrel.io` | `bordersquirrel-telltale` | `deploy/cloudflare/wrangler.telltale.jsonc` | AI-first metrics engine in pure Blood |
| `wireglass` | `wireglass.bordersquirrel.io` | `bordersquirrel-wireglass` | `deploy/cloudflare/wrangler.wireglass.jsonc` | Pure-Blood WASM packet analyser with optional local Ollama triage |
| `cutaway` | `cutaway.bordersquirrel.io` | `bordersquirrel-cutaway` | `deploy/cloudflare/wrangler.cutaway.jsonc` | Scripted product film and capture studio |

## 2. Package & Dependency Topology

Pure-Blood packages live in this repository, pinned with BLAKE3 hashes in lockfiles:

1. **Root static generator (`package.blood`):**
   - Package name: `bordersquirrel_websites`, toolchain `0.0.25`.
   - Declared capabilities: `[.Fs, .Stdio, .Clock]`.
   - Single dependency: `html` (`pkg/html` from `anomalyco/blood@v0.0.25`, commit `427981f4d5a53da52eaa1f70b75170bd23c2de46`).
2. **Canonical 1P design package (`packages/bordersquirrel_design/package.blood`):**
   - Package name: `bordersquirrel_design`, version `0.1.0`, capabilities `[]` (pure zero-FFI library).
   - Dependencies: `color`, `html`, `ui.tokens` (Blood `0.0.25`).
   - Exports `bds.*` tokens, motifs, and primitives across Ironbark (light) and Obsidian (dark) polarities.
3. **Interactive `BloodHeroUI v0.2.0` theme package:**
   - Consumes `Porabuild/BloodHeroUI@v0.2.0` (`hero.core`, `hero.theme`, `hero`, commit `9ba142db506c52d034abbe92f3d2b79d4418cfe3`) plus `ui`, `ui.web`, and `color` (Blood `0.0.25`).
   - FFI boundary: `ui` declares `allow_ffi: true` and `allow_callbacks: ["blood_ui_live_relayout_cb"]`.

## 3. Repository Layout

| Path | Responsibility |
| --- | --- |
| `src/main.blood` | Static site generator CLI, `SiteBuildSpec` registry, script/style extraction, OpenGraph & favicon injection, `404.html`, `robots.txt`, `sitemap.xml`, `asset-manifest.json`, and per-site `_headers` emit |
| `src/site_meta.blood` | Emitters for `llms.txt` (`llmstxt.org`) and RFC 9116 `.well-known/security.txt` |
| `src/design/tokens.blood` | Canonical OKLCH + sRGB colour tokens (Ironbark & Obsidian), contrast maths (`audit_contrast_ok`, `ironbark_contrast_ok`, `obsidian_contrast_ok`), fluid type, spacing, motion, brand motifs, and `PortableTheme` |
| `src/design/assets.blood` | BLAKE3 content hashing, external CSS bundle extraction, and self-hosted WOFF2 font staging |
| `src/design/css.blood` | Deterministic CSS variable sheet (`--bds-*`), base/motif/reduced-motion CSS, JSON exporter, and `HeroTheme` snippet exporter |
| `src/design/layout.blood` | AAA HTML5 page shell (`<html lang="en-AU">`), skip links, sticky header, live ecosystem switcher (`hub · jugular · wireglass · telltale · cutaway`), footer, and View Transitions meta |
| `src/design/components.blood` | Shared UI builders: terminal card, copy-prompt card, benchmark strip (`role="meter"`), bento grid, and waveform line |
| `src/design/media_stage.blood` | Progressive media stage with lazy poster, explicit `1280x720`, `<track kind="captions">`, and keyboard controls |
| `src/sites/*.blood` | Site-specific content modules (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `trust_pages`) with paired `*_tests.blood` |
| `src/verify/site_qa.blood` | Automated QA auditor for landmarks, heading hierarchy, `alt`/dimensions, `<track kind="captions">`, reduced motion, CSP script hygiene, Page-Zone budget, headers policy, SEO, and payload budget |
| `packages/bordersquirrel_design/src/` | Pure 1P Blood `0.0.25` design tokens (`tokens.blood`), motifs (`motifs.blood`), and primitives (`primitives.blood`) |
| `assets/hero/` | Staged Nano Banana 3 hero JPEGs (`hub_hero.jpg`, `design_system_specimen.jpg`, `jugular_poster.jpg`, `telltale_poster.jpg`, `wireglass_poster.jpg`, `cutaway_hero.jpg`) |
| `assets/fonts/` | Self-hosted WOFF2 fonts (`bricolage-grotesque-latin.woff2`, `instrument-sans-latin.woff2`, `commit-mono-400-latin.woff2`, `commit-mono-500-latin.woff2`, `newsreader-italic-latin.woff2`) |
| `deploy/cloudflare/` | Wrangler v4-compatible Static Assets configs (`.jsonc`) and baseline `_headers` |

## 4. Build & Rendering Pipeline

The generator uses a static-first model with progressive WASM islands:

1. **Pre-rendered semantic HTML5:** `render_site_artifacts` calls each site module to produce complete semantic markup via `pkg/html` (`html.Buffer`), which escapes untrusted strings by default.
2. **Metadata guarantee:** `ensure_opengraph_meta` and `ensure_favicon_link` inject OpenGraph (`en_AU` locale), Twitter Card, and standalone SVG favicon links when absent. Site modules also embed `application/ld+json` structured data.
3. **External bundle extraction & hashing:** `extract_script_bundles()` and `extract_style_bundles()` write BLAKE3-hashed `.js` and `.css` bundles into `dist/<slug>/assets/`, paired with BLAKE3-hashed hero JPEGs (`./assets/hero/`) and WOFF2 fonts (`./assets/fonts/`). Full 256-bit digests are recorded in `asset-manifest.json`.
4. **Trust, error, and crawler artefacts:** `build_site` emits `trust/index.html`, `404.html`, `favicon.svg`, `robots.txt`, `sitemap.xml`, `llms.txt`, and `.well-known/security.txt`.
5. **Per-site edge headers:** `render_site_headers()` writes strict per-site `_headers` into each `dist/<slug>/` output directory, isolating loopback Ollama `connect-src` and `upgrade-insecure-requests` omission strictly to `wireglass`. See [SDR-001](docs/sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md) and [ADR-002](docs/adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md).

## 5. Shared Design System & BloodHeroUI Contract

Static pages (`src/design/`), `packages/bordersquirrel_design/`, and interactive `BloodHeroUI v0.2.0` islands share one OKLCH design system (`--bds-*` / `.bds-*`):

- **Obsidian Noir surfaces:** `#07080B` (void), `#0B0D12` (base), `#11141C` (surface), `#171B26` (elevated), `#1E2331` (overlay).
- **Ironbark editorial surfaces:** `#F5F1E8` (paper), `#FAF7F0` (cream), `#ECE5D6` (card), `#E2D8C4` (elevated), `#181410` (primary ink).
- **Brand accents:** Arterial Crimson (`#E11D48` core, `#BE123C` action, `#F43F5E` UI, `#FF8FA3` AAA text) and Cherenkov Cyan (`#22D3EE` core, `#67E8F9` bright, `#0891B2` deep).
- **Target secondary accent:** `Telltale` uses telemetry pacing green (`#34D399`); `Hub`, `Jugular`, `Wireglass`, and `Playground` use Cherenkov Cyan (`#22D3EE`).
- **Brand motifs:** Minimal geometric Border-Spiral monogram (`64x64`), single-curve tail divider (`240x16`), and 4% obsidian watermark texture. Hero artwork uses staged Nano Banana 3 JPEGs rather than hand-crafted SVGs.

Detailed parity rules, drift prevention, and contrast checks live in [ADR-001](docs/adr/ADR-001-shared-oklch-design-system-and-bloodheroui-contract.md) and [docs/DESIGN_SYSTEM.md](docs/DESIGN_SYSTEM.md).

## 6. Deployment & Caching Topology

All five properties deploy independently to Cloudflare Workers Static Assets with `"compatibility_date": "2025-12-01"`, `"html_handling": "auto-trailing-slash"`, and `"not_found_handling": "404-page"`.

| Resource Class | Cache-Control | Rationale |
| --- | --- | --- |
| `/assets/*` (plus `/*.webm`, `/*.mp4`, `/*.vtt` on `cutaway`) | `public, max-age=31536000, immutable` | Long-lived edge caching backed by 12-hex BLAKE3 content hashes per [ADR-002](docs/adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md) |
| `/index.html`, `/404.html`, `/asset-manifest.json` | `public, max-age=300, must-revalidate` | Fast HTML and manifest rollover on new deploys |
| `/favicon.svg` | `public, max-age=86400, must-revalidate` | One-day caching for the standalone SVG icon |
| `/robots.txt`, `/sitemap.xml`, `/llms.txt`, `/.well-known/security.txt` | `public, max-age=3600, must-revalidate` | Bounded staleness for crawlers and security contacts |

## 7. Verification & Mechanical Gates

Every change passes three mechanical gates before merge:

- `blood check`: type-checks packages under Blood `0.0.25`.
- `BLOOD_DB=/tmp/bt-30 blood test`: executes unit tests for tokens, contrast, components, sites, build output, and `src/verify/site_qa.blood`.
- `bandage audit`: enforces `bandage.toml` rules (`unused-variant = "error"`, `duplicate-function = "error"`, `new-access = "error"`, `[complexity] max = 25`).

Related governance documents:

- [SECURITY.md](SECURITY.md)
- [docs/REQUIREMENTS.md](docs/REQUIREMENTS.md)
- [docs/THREAT_MODEL.md](docs/THREAT_MODEL.md)
- [docs/adr/ADR-001-shared-oklch-design-system-and-bloodheroui-contract.md](docs/adr/ADR-001-shared-oklch-design-system-and-bloodheroui-contract.md)
- [docs/adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md](docs/adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md)
- [docs/sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md](docs/sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md)
