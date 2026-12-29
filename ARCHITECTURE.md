# BorderSquirrel Websites Architecture

Architecture reference for the `bordersquirrel-websites` repository (`*.bordersquirrel.io`). All five public sites and the shared design system run on pure **Blood 0.0.25** with zero React, Next.js, Vite, or npm dependencies, deployed to **Cloudflare Workers Static Assets** (Free Tier).

## 1. System Overview

```mermaid
flowchart LR
    Tokens["src/design/tokens.blood\n(OKLCH + sRGB + WCAG AAA)"] --> Css["src/design/css.blood\n(CSS vars, JSON, HeroTheme)"]
    Tokens --> ThemePkg["packages/bsq_hero_theme\n(BloodHeroUI v0.2.0)"]
    Css --> Shell["src/design/layout.blood\nand components.blood"]
    Shell --> Sites["src/sites/*.blood\n(hub, jugular, pacemaker,\nwasmshark, demo)"]
    Assets["assets/hero/*.jpg\n(Nano Banana 3)"] --> Builder["src/main.blood\n(bsq.web.main)"]
    Sites --> Builder
    Headers["deploy/cloudflare/_headers\n(per-site target profiles)"] --> Builder
    Builder --> Dist["dist/<slug>/\n(index.html, robots.txt,\nsitemap.xml, _headers, assets)"]
    Dist --> CF["Cloudflare Workers Static Assets\n(*.bordersquirrel.io)"]
    ThemePkg --> Consumers["WASM Islands, Jugular WebUI,\nWASMShark, Pacemaker WebUI"]
```

### Properties Hosted

| Slug | Hostname | Worker Name | Wrangler Config | Purpose |
| --- | --- | --- | --- | --- |
| `hub` | `bordersquirrel.io` | `bordersquirrel-hub` | `deploy/cloudflare/wrangler.hub.jsonc` | Studio hub, design system gallery, and WorldBuilder entry |
| `jugular` | `jugular.bordersquirrel.io` | `bordersquirrel-jugular` | `deploy/cloudflare/wrangler.jugular.jsonc` | Autonomous Blood software factory |
| `pacemaker` | `pacemaker.bordersquirrel.io` | `bordersquirrel-pacemaker` | `deploy/cloudflare/wrangler.pacemaker.jsonc` | AI-first metrics engine in Blood |
| `wasmshark` | `wasmshark.bordersquirrel.io` | `bordersquirrel-wasmshark` | `deploy/cloudflare/wrangler.wasmshark.jsonc` | Pure-Blood WASM packet analyser with local Ollama triage |
| `demo` | `demo.bordersquirrel.io` | `bordersquirrel-demo` | `deploy/cloudflare/wrangler.demo.jsonc` | `blood.demo` video and capture studio |

## 2. Package & Dependency Topology

Two Blood packages live in this repository, both pinned with BLAKE3 hashes in lockfiles:

1. **Root static generator (`package.blood`):**
   - Package name: `bordersquirrel_websites`, entry `bsq.web.main`, toolchain `0.0.25`.
   - Declared capabilities: `[.Fs, .Stdio, .Clock]`.
   - Single dependency: `html` (`pkg/html` from `anomalyco/blood@v0.0.25`, commit `427981f4d5a53da52eaa1f70b75170bd23c2de46`).
2. **Shared interactive theme package (`packages/bsq_hero_theme/package.blood`):**
   - Package name: `bsq.hero_theme`, version `0.1.0`, capabilities `[]` (pure library).
   - Runtime dependencies: `ui`, `ui.web`, `color` (Blood `0.0.25`), plus `hero.core`, `hero.theme`, and `hero` (`Porabuild/BloodHeroUI@v0.2.0`, commit `9ba142db506c52d034abbe92f3d2b79d4418cfe3`).
   - FFI boundary: `ui` explicitly declares `allow_ffi: true` and `allow_callbacks: ["blood_ui_live_relayout_cb"]`.
   - Test-only dependency: `hero.scene`.

## 3. Repository Layout

| Path | Responsibility |
| --- | --- |
| `src/main.blood` | Static site generator CLI (`bsq.web`), `SiteBuildSpec` registry, OpenGraph injection, `robots.txt`, `sitemap.xml`, asset copy, and `_headers` emit |
| `src/design/tokens.blood` | Canonical OKLCH + sRGB colour tokens, contrast maths (`contrast_ratio`, `audit_contrast_ok`), fluid type, spacing, motion, brand motifs, and `PortableTheme` |
| `src/design/css.blood` | Deterministic CSS variable sheet, base/motif/reduced-motion CSS, JSON exporter, and `HeroTheme` snippet exporter |
| `src/design/layout.blood` | AAA HTML5 page shell (`<html lang="en-AU">`), skip links, sticky header, live ecosystem switcher, footer, and View Transitions meta |
| `src/design/components.blood` | Shared UI builders: video hero stage, terminal card, copy-prompt card, benchmark strip (`role="meter"`), bento grid, and ECG pulse line |
| `src/sites/*.blood` | Site-specific content modules (`hub`, `jugular`, `pacemaker`, `wasmshark`, `demo`) with paired `*_tests.blood` |
| `src/verify/site_qa.blood` | Automated QA auditor for landmarks, heading hierarchy, `alt`/dimensions, `<track kind="captions">`, reduced motion, CSP script hygiene, SEO, and payload budget |
| `packages/bsq_hero_theme/src/` | BloodHeroUI v0.2.0 `ThemeDocument` mapping (`theme.blood`) and reusable cockpit widgets (`widgets.blood`) |
| `assets/hero/` | Staged Nano Banana 3 hero JPEGs (`hub_hero.jpg`, `design_system_specimen.jpg`, `jugular_poster.jpg`, `pacemaker_poster.jpg`, `wasmshark_poster.jpg`, `demo_studio_hero.jpg`) |
| `deploy/cloudflare/` | Wrangler v4-compatible Static Assets configs (`.jsonc`) and edge `_headers` |

## 4. Build & Rendering Pipeline

The generator uses a static-first model with progressive WASM islands:

1. **Pre-rendered semantic HTML5:** `render_site_html` calls each site module to produce complete semantic markup via `pkg/html` (`html.Buffer`), which escapes untrusted strings by default.
2. **Metadata guarantee:** `ensure_opengraph_meta` injects OpenGraph (`en_AU` locale) and Twitter Card metadata when absent. Site modules also embed `application/ld+json` structured data.
3. **Crawler artefacts:** `render_robots_txt` and `render_sitemap_xml` emit canonical per-host directives pointing to `https://<hostname>/sitemap.xml`.
4. **Hero media staging:** `copy_hero_assets` copies only the hero JPEGs declared in `SiteBuildSpec.hero_assets` into `dist/<slug>/assets/hero/`. Videos remain lazy-loaded (`preload="none"`) from `demo.bordersquirrel.io` with explicit `1280x720` dimensions and `<track kind="captions">`.
5. **Edge headers:** `copy_headers_file` writes `_headers` into each `dist/<slug>/` output directory. Per-site header profiles are specified in [SDR-001](docs/sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md).
6. **Asset hashing and relative paths:** Target caching and offline-safe relative URL resolution are defined in [ADR-002](docs/adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md).

## 5. Shared Design System & BloodHeroUI Contract

Both static pages (`src/design/`) and interactive pure-Blood WASM islands (`packages/bsq_hero_theme/`) share one OKLCH Obsidian Noir palette:

- **Obsidian Noir surfaces:** `#07080B` (void), `#0B0D12` (base), `#11141C` (surface), `#171B26` (elevated), `#1E2331` (overlay).
- **Brand accents:** Arterial Crimson (`#E11D48` core, `#BE123C` action, `#F43F5E` UI, `#FF8FA3` AAA text) and Cherenkov Cyan (`#22D3EE` core, `#67E8F9` bright, `#0891B2` deep).
- **Target secondary accent:** `Pacemaker` uses telemetry pacing green (`#34D399`); `Hub`, `Jugular`, `WASMShark`, and `Playground` use Cherenkov Cyan (`#22D3EE`).
- **Brand motifs:** Minimal geometric squirrel monogram (`24x24`), single-curve tail divider (`240x16`), and 4% obsidian watermark texture. Hero artwork uses staged Nano Banana 3 JPEGs rather than hand-crafted SVGs.

Detailed parity rules, drift prevention, and contrast checks live in [ADR-001](docs/adr/ADR-001-shared-oklch-design-system-and-bloodheroui-contract.md) and [docs/DESIGN_SYSTEM.md](docs/DESIGN_SYSTEM.md).

## 6. Deployment & Caching Topology

All five properties deploy independently to Cloudflare Workers Static Assets with `"compatibility_date": "2025-12-01"`, `"html_handling": "auto-trailing-slash"`, and `"not_found_handling": "404-page"`.

| Resource Class | Cache-Control | Rationale |
| --- | --- | --- |
| `/assets/*`, `/*.jpg`, `/*.webm`, `/*.mp4`, `/*.vtt`, `/*.wasm` | `public, max-age=31536000, immutable` | Long-lived edge caching; requires BLAKE3 content hashing per [ADR-002](docs/adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md) before mutating bytes in place |
| `/index.html` | `public, max-age=300, must-revalidate` | Fast HTML rollover for new deploys and updated asset hashes |
| `/robots.txt`, `/sitemap.xml` | `public, max-age=3600, must-revalidate` | Bounded staleness for crawlers |

## 7. Verification & Mechanical Gates

Every change passes three mechanical gates before merge:

- `blood check`: type-checks root and `bsq_hero_theme` packages under Blood `0.0.25`.
- `BLOOD_DB=/tmp/bt-17 blood test`: executes unit tests for tokens, contrast, components, sites, build output, and `src/verify/site_qa.blood`.
- `bandage audit`: enforces `bandage.toml` rules (`unused-variant = "error"`, `duplicate-function = "error"`, `new-access = "error"`, plus complexity checks).

Related governance documents:

- [SECURITY.md](SECURITY.md)
- [docs/REQUIREMENTS.md](docs/REQUIREMENTS.md)
- [docs/THREAT_MODEL.md](docs/THREAT_MODEL.md)
- [docs/adr/ADR-001-shared-oklch-design-system-and-bloodheroui-contract.md](docs/adr/ADR-001-shared-oklch-design-system-and-bloodheroui-contract.md)
- [docs/adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md](docs/adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md)
- [docs/sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md](docs/sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md)
