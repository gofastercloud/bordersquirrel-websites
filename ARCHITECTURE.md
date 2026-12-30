# BorderSquirrel Websites Architecture

Architecture reference for the `bordersquirrel-websites` repository (`*.bordersquirrel.io`). All seven public sites and the shared design system run on pure **Blood 0.0.27** with zero React, Next.js, Vite, or npm dependencies, deployed to **Cloudflare Workers Static Assets** (Free Tier).

## 1. System Overview

```mermaid
flowchart LR
    Tokens["src/design/tokens.blood\n(OKLCH + sRGB + WCAG AAA)"] --> Css["src/design/css.blood\n(CSS vars, JSON, HeroTheme)"]
    Tokens --> DesignPkg["packages/bordersquirrel_design\n(1P BDS, caps: [])"]
    Css --> Shell["src/design/layout.blood,\ncomponents.blood, media_stage.blood"]
    Shell --> Sites["src/sites/*.blood\n(hub, jugular, telltale, wireglass,\ncutaway, sightline, bloodpool)"]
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
| `jugular` | `jugular.bordersquirrel.io` | `bordersquirrel-jugular` | `deploy/cloudflare/wrangler.jugular.jsonc` | Autonomous Blood software factory (`Jugular by Bordersquirrel`, proprietary private beta) |
| `telltale` | `telltale.bordersquirrel.io` | `bordersquirrel-telltale` | `deploy/cloudflare/wrangler.telltale.jsonc` | MIT AI-first metrics engine in pure Blood with Learning Mode and 11 MCP tools |
| `wireglass` | `wireglass.bordersquirrel.io` | `bordersquirrel-wireglass` | `deploy/cloudflare/wrangler.wireglass.jsonc` | MIT pure-Blood WASM packet analyser with optional local Ollama triage |
| `cutaway` | `cutaway.bordersquirrel.io` | `bordersquirrel-cutaway` | `deploy/cloudflare/wrangler.cutaway.jsonc` | MIT scripted product film and capture studio |
| `sightline` | `sightline.bordersquirrel.io` | `bordersquirrel-sightline` | `deploy/cloudflare/wrangler.sightline.jsonc` | MIT polyglot AST symbol-graph, change-scope closure, sub-2 KiB signature capsule, and AST ChangeContract verifier |
| `bloodpool` | `bloodpool.bordersquirrel.io` | `bordersquirrel-bloodpool` | `deploy/cloudflare/wrangler.bloodpool.jsonc` | MIT warm multi-provider agent and LLM multiplexer daemon with Layer-1 DLP, SSRF, and residency guards |

## 2. Package & Dependency Topology

Pure-Blood packages live in this repository, pinned with BLAKE3 hashes in lockfiles:

1. **Root static generator (`package.blood`):**
   - Package name: `bordersquirrel_websites`, toolchain `0.0.27`.
   - Declared capabilities: `[.Fs, .Stdio, .Clock]`.
   - Single dependency: `html` (`pkg/html` from `anomalyco/blood@v0.0.27`, commit `5e39bf1df33b6f948a10ad29dc8060682bf0233d`).
2. **Canonical 1P design package (`packages/bordersquirrel_design/package.blood`):**
   - Package name: `bordersquirrel_design`, version `0.1.0`, capabilities `[]` (pure zero-FFI library).
   - Dependencies: `color`, `html`, `ui.tokens` (Blood `0.0.27`, commit `5e39bf1df33b6f948a10ad29dc8060682bf0233d`).
   - Exports `bds.*` tokens, motifs, primitives, `web_kit`, and `native_kit` across Ironbark (light) and Obsidian (dark) polarities.
3. **Interactive `BloodHeroUI v0.2.0` theme package:**
   - Consumes `Porabuild/BloodHeroUI@v0.2.0` (`hero.core`, `hero.theme`, `hero`, commit `9ba142db506c52d034abbe92f3d2b79d4418cfe3`) plus `ui`, `ui.web`, and `color` (Blood `0.0.27`).
   - FFI boundary: `ui` declares `allow_ffi: true` and `allow_callbacks: ["blood_ui_live_relayout_cb"]`.

## 3. Repository Layout

| Path | Responsibility |
| --- | --- |
| `src/main.blood` | Static site generator CLI, `SiteBuildSpec` registry (7 sites), script/style extraction, OpenGraph and favicon injection, `404.html`, `robots.txt`, `sitemap.xml`, `asset-manifest.json`, and per-site `_headers` emit |
| `src/site_meta.blood` | Emitters for `llms.txt` (`llmstxt.org`) and RFC 9116 `.well-known/security.txt` across all seven properties |
| `src/design/tokens.blood` | Canonical OKLCH + sRGB colour tokens (Ironbark and Obsidian), contrast maths (`audit_contrast_ok`, `ironbark_contrast_ok`, `obsidian_contrast_ok`), fluid type, spacing, motion, brand motifs, and `PortableTheme` |
| `src/design/assets.blood` | BLAKE3 content hashing, external CSS bundle extraction, and self-hosted WOFF2 font staging |
| `src/design/css.blood` | Deterministic CSS variable sheet (`--bds-*`), base/motif/reduced-motion CSS, JSON exporter, and `HeroTheme` snippet exporter |
| `src/design/layout.blood` | AAA HTML5 page shell (`<html lang="en-AU">`), skip links, sticky header, ecosystem switcher, footer, and View Transitions meta |
| `src/design/components.blood` | Shared UI builders: terminal card, copy-prompt card, benchmark strip (`role="meter"`), bento grid, video hero stage, and waveform line |
| `src/design/media_stage.blood` | Shared `MediaStage` renderer with lazy WebM/MP4 video, explicit dimensions, `<track kind="captions">`, keyboard controls (`Space`, `M`, `C`), static poster fallback, and `cutaway_media_url()` helper |
| `src/sites/*.blood` | Site modules (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`, `trust_pages`) with paired `*_tests.blood` |
| `src/verify/site_qa.blood` | Automated QA auditor for landmarks, heading hierarchy, `alt`/dimensions, `<track kind="captions">`, reduced motion, CSP script hygiene, Page-Zone budget, headers policy, zero legacy names, SEO, and payload budget |
| `src/verify/site_qa_audit.blood` | Recursive post-build scanner over `dist/**`, `docs/**`, and `README.md` enforcing zero legacy tokens, Jugular IP isolation, Sightline/Bloodpool neutrality, and SlopTotal thresholds (`<= 25.0` avg, `<= 35.0` peak) |
| `packages/bordersquirrel_design/src/` | Pure 1P Blood `0.0.27` design tokens (`tokens.blood`), motifs (`motifs.blood`), primitives (`primitives.blood`), web adapter (`web_kit.blood`), and zero-FFI native adapter (`native_kit.blood`) |
| `assets/hero/` | Staged Nano Banana 3 hero JPEGs (`hub_hero.jpg`, `design_system_specimen.jpg`, `jugular_poster.jpg`, `telltale_poster.jpg`, `wireglass_poster.jpg`, `cutaway_hero.jpg`, `sightline_poster.jpg`, `bloodpool_poster.jpg`) |
| `assets/fonts/` | Self-hosted WOFF2 fonts (`bricolage-grotesque-latin.woff2`, `instrument-sans-latin.woff2`, `commit-mono-400-latin.woff2`, `commit-mono-500-latin.woff2`, `newsreader-italic-latin.woff2`) |
| `deploy/cloudflare/` | Wrangler v4-compatible Static Assets configs (`.jsonc`) for all seven properties and baseline `_headers` |

## 4. Build & Rendering Pipeline

The generator uses a static-first model with progressive WASM islands:

1. **Pre-rendered semantic HTML5:** `render_site_artifacts` calls each site module to produce complete semantic markup via `pkg/html` (`html.Buffer`), which escapes untrusted strings by default.
2. **Metadata guarantee:** `ensure_opengraph_meta` and `ensure_favicon_link` inject OpenGraph (`en_AU` locale), Twitter Card, and standalone SVG favicon links when absent. Site modules also embed `application/ld+json` structured data.
3. **External bundle extraction & hashing:** `extract_script_bundles()` and `extract_style_bundles()` write BLAKE3-hashed `.js` and `.css` bundles into `dist/<slug>/assets/`, paired with BLAKE3-hashed hero JPEGs (`./assets/hero/`) and WOFF2 fonts (`./assets/fonts/`). Full 256-bit digests are recorded in `asset-manifest.json`.
4. **Trust, error, and crawler artefacts:** `build_site` emits `trust/index.html`, `404.html`, `favicon.svg`, `robots.txt`, `sitemap.xml`, `llms.txt`, and `.well-known/security.txt`.
5. **Per-site edge headers:** `render_site_headers()` writes strict per-site `_headers` into each `dist/<slug>/` output directory, isolating loopback Ollama `connect-src` and `upgrade-insecure-requests` omission strictly to `wireglass`. See [SDR-001](docs/sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md) and [ADR-002](docs/adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md).
6. **Recursive post-build audit:** `audit_dist_and_docs()` scans generated output, `docs/**`, and `README.md`, failing the build on any legacy token, Jugular internal-mechanism leak, Sightline/Bloodpool neutrality breach, or SlopTotal threshold violation.

## 5. Benchmark Sections & Evidence Discipline

Benchmark data stays strictly below the fold (`data-zone="proof"` / `#benchmarks`) and separates verified runs from planned workloads. Zero estimated or synthetic numbers appear on public pages.

| Property | Section & Status | Verified Figures or Planned Workloads | Scope Caveats |
| --- | --- | --- | --- |
| `telltale` | `#benchmarks` + proof ledger (**Verified**) | Replay run (1.1B records, 1.45 MiB peak ring ceiling, 348M/s in-process ring write, 1.68M/s full anomaly ingest). Apple Silicon receipts at commit `2209af5` (zero-fork native probes, `--iters 512` under active load, 0 dropped): 1.85 MB release binary, 4.03 MiB live peak RSS, 35.3M ops/s Welford/EWMA, 18.1M ops/s ring push, 5.27M ops/s 256-series record, 1.11M ops/s full ingest+MAD (p99 1.2us), 54,301 req/s live `0700` UDS `POST /v1/ingest` (p50 17.7us / p99 27.9us), 29.2ms p50 host probe + `/metrics` scrape. | Toggle separates in-process rates (no socket framing) from live UDS daemon traffic and single-host Apple Silicon readings. |
| `sightline` | `#benchmarks` (**Pending run**) | Four planned workloads: cold polyglot AST index, incremental change-scope closure, canonical signature capsule packing (2 KiB ceiling), and AST ChangeContract verification. Zero throughput or timing figures published yet. | Interactive toggle contrasts workstation caveats (dedicated cores, warm cache, NVMe) with shared CI runner caveats (noisy neighbours, cold clones, disk throttling, median + p95 + core count). |
| `bloodpool` | `#benchmarks` (**Pending run**) | Four planned workloads: Layer-1 DLP and SSRF inspection, canonical prefix-cache pinning, adaptive pacing under throttling (additive-increase, multiplicative-decrease), and residency-safe failover with optional Telltale export. Zero throughput or latency figures published yet. | Interactive toggle contrasts local daemon caveats (no remote TLS or queueing) with live provider caveats (regional latency, rate limits, prompt cache expiry, p50/p95/p99 and fallback counts). |

## 6. Cutaway Product Demo Video Player Slots

All seven properties share `bds.media.render_media_stage` (`src/design/media_stage.blood`) and the canonical URL helper `bds.media.cutaway_media_url(product_slug, filename)`. Every site header grants `media-src 'self' https://cutaway.bordersquirrel.io`. Only `cutaway` sets `Cross-Origin-Resource-Policy: cross-origin` and `Access-Control-Allow-Origin: *` on `/*.webm`, `/*.mp4`, and `/*.vtt`.

| Site | Slot ID | Mode | Media Assets / Poster | Dimensions |
| --- | --- | --- | --- | --- |
| `cutaway` | `#launch-films` | Host gallery (3 lazy videos) | `jugular/launch-30s`, `telltale/launch-20s`, `wireglass/launch-24s` (`.webm`, `.mp4`, `.en-AU.vtt`; 74s total) | `1280x720` |
| `jugular` | `#jugular-hero` | Lazy captioned video | `https://cutaway.bordersquirrel.io/jugular/launch-30s.{webm,mp4,en-AU.vtt}` + `./assets/hero/jugular_poster.jpg` | `1280x720` |
| `telltale` | `#telltale-hero` | Lazy captioned video | `https://cutaway.bordersquirrel.io/telltale/launch-20s.{webm,mp4,en-AU.vtt}` + `./assets/hero/telltale_poster.jpg` | `1280x720` |
| `wireglass` | `#wireglass-hero` | Lazy captioned video | `https://cutaway.bordersquirrel.io/wireglass/launch-24s.{webm,mp4,en-AU.vtt}` + `./assets/hero/wireglass_poster.jpg` | `1280x720` |
| `sightline` | `#sightline-hero` | Poster slot (video-ready) | `./assets/hero/sightline_poster.jpg` (`fetchpriority="high"`); upgrades in place once `webm_url`, `mp4_url`, and `captions_url` are populated | `1344x756` |
| `bloodpool` | `#bloodpool-hero` | Poster slot (video-ready) | `./assets/hero/bloodpool_poster.jpg` (`fetchpriority="high"`); upgrades in place once `webm_url`, `mp4_url`, and `captions_url` are populated | `1344x756` |
| `hub` | Hero + gallery plates | Static studio plates | `./assets/hero/hub_hero.jpg` and `./assets/hero/design_system_specimen.jpg` | `1344x756` / `1280x720` |

## 7. Shared Design System & BloodHeroUI Contract

Static pages (`src/design/`), `packages/bordersquirrel_design/`, and interactive `BloodHeroUI v0.2.0` islands share one OKLCH design system (`--bds-*` / `.bds-*`):

- **Obsidian Noir surfaces:** `#07080B` (void), `#0B0D12` (base), `#11141C` (surface), `#171B26` (elevated), `#1E2331` (overlay).
- **Ironbark editorial surfaces:** `#F5F1E8` (paper), `#FAF7F0` (cream), `#ECE5D6` (card), `#E2D8C4` (elevated), `#181410` (primary ink).
- **Brand accents:** Arterial Crimson (`#E11D48` core, `#BE123C` action, `#F43F5E` UI, `#FF8FA3` AAA text) and Cherenkov Cyan (`#22D3EE` core, `#67E8F9` bright, `#0891B2` deep).
- **Ecosystem switcher & neutrality:** `render_bds_header` (`src/sites/trust_pages.blood`) links all seven properties (`hub`, `jugular`, `wireglass`, `telltale`, `cutaway`, `sightline`, `bloodpool`). `sightline` and `bloodpool` intentionally omit `jugular` from their switchers to maintain strict open-source neutrality, enforced by `src/verify/site_qa_audit.blood`.
- **Target secondary accent:** `Telltale` uses telemetry pacing green (`#34D399`); `Hub`, `Jugular`, `Wireglass`, and `Playground` use Cherenkov Cyan (`#22D3EE`).
- **Brand motifs:** Minimal geometric Border-Spiral monogram (`64x64`), single-curve tail divider (`240x16`), and 4% obsidian watermark texture. Hero artwork uses staged Nano Banana 3 JPEGs rather than hand-crafted SVGs.

Detailed parity rules, drift prevention, and contrast checks live in [ADR-001](docs/adr/ADR-001-shared-oklch-design-system-and-bloodheroui-contract.md) and [docs/DESIGN_SYSTEM.md](docs/DESIGN_SYSTEM.md).

## 8. Deployment & Caching Topology

All seven properties deploy independently to Cloudflare Workers Static Assets with `"compatibility_date": "2025-12-01"`, `"html_handling": "auto-trailing-slash"`, and `"not_found_handling": "404-page"`.

| Resource Class | Cache-Control | Rationale |
| --- | --- | --- |
| `/assets/*` (plus `/*.webm`, `/*.mp4`, `/*.vtt` on `cutaway`) | `public, max-age=31536000, immutable` | Long-lived edge caching backed by 12-hex BLAKE3 content hashes per [ADR-002](docs/adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md) |
| `/index.html`, `/404.html`, `/asset-manifest.json` | `public, max-age=300, must-revalidate` | Fast HTML and manifest rollover on new deploys |
| `/favicon.svg` | `public, max-age=86400, must-revalidate` | One-day caching for the standalone SVG icon |
| `/robots.txt`, `/sitemap.xml`, `/llms.txt`, `/.well-known/security.txt` | `public, max-age=3600, must-revalidate` | Bounded staleness for crawlers and security contacts |

## 9. Verification & Mechanical Gates

Every change passes three mechanical gates before merge:

- `blood check`: type-checks packages under Blood `0.0.27`.
- `BLOOD_DB=/tmp/bt-38 blood test`: executes unit tests for tokens, contrast, components, all seven sites, build output, `src/verify/site_qa.blood`, and `src/verify/site_qa_audit.blood`.
- `bandage audit`: enforces `bandage.toml` rules (`unused-variant = "error"`, `duplicate-function = "error"`, `new-access = "error"`, `[complexity] max = 25`).

Related governance documents:

- [SECURITY.md](SECURITY.md)
- [docs/REQUIREMENTS.md](docs/REQUIREMENTS.md)
- [docs/THREAT_MODEL.md](docs/THREAT_MODEL.md)
- [docs/SLOPTOTAL_REPORT.md](docs/SLOPTOTAL_REPORT.md)
- [docs/adr/ADR-001-shared-oklch-design-system-and-bloodheroui-contract.md](docs/adr/ADR-001-shared-oklch-design-system-and-bloodheroui-contract.md)
- [docs/adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md](docs/adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md)
- [docs/sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md](docs/sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md)
