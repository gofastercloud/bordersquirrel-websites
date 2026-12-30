# BorderSquirrel Websites Architecture

Architecture reference for `bordersquirrel-websites` (`*.bordersquirrel.io`). All nine public properties deploy to **Cloudflare Workers Static Assets** (Free Tier) with zero React, Next.js, Vite, or npm dependencies.

## 1. System Overview

This repository has two coexisting build layers reflecting the transition from the standalone pure-Blood generator (`src/main.blood`) to the PulpCMS nine-site workspace (`pulp.toml`):

```mermaid
flowchart LR
    Content["sites/<slug>/content/index.md\nsites/<slug>/_headers\ndesign/tokens.toml + custom.css"] --> Pulp["PulpCMS CLI\n(pulp.toml: 9 sites)"]
    BloodSrc["src/design/*.blood\nsrc/sites/*.blood\nassets/hero + assets/fonts"] --> Gen["src/main.blood\n(Blood 0.0.28: 7 sites)"]
    Pulp --> Dist["dist/<slug>/"]
    Gen --> Dist7["dist/<slug>/ (7 sites)\n+ asset-manifest.json + trust/"]
    Dist --> CF["Cloudflare Workers Static Assets\n(9 wrangler.*.jsonc configs)"]
    Dist7 --> Audit["src/verify/site_qa_audit.blood\n(dist/, docs/, skills/, README.md)"]
    DesignPkg["packages/bordersquirrel_design\n(caps: [], Blood 0.0.26 lock)"] --> Consumers["Sibling WebUIs & WASM islands"]
```

### Properties Hosted (Nine-Site Fleet)

| Slug | Hostname | Worker Name | Wrangler Config | Build Layer | Purpose |
| --- | --- | --- | --- | --- | --- |
| `hub` | `bordersquirrel.io` | `bordersquirrel-hub` | `deploy/cloudflare/wrangler.hub.jsonc` | PulpCMS + `src/` | Studio hub, design system gallery, and HistoryBuff entry |
| `jugular` | `jugular.bordersquirrel.io` | `bordersquirrel-jugular` | `deploy/cloudflare/wrangler.jugular.jsonc` | PulpCMS + `src/` | Autonomous software factory (`Jugular by Bordersquirrel`, proprietary private beta) |
| `telltale` | `telltale.bordersquirrel.io` | `bordersquirrel-telltale` | `deploy/cloudflare/wrangler.telltale.jsonc` | PulpCMS + `src/` | MIT AI-first metrics engine with Learning Mode and 11 MCP tools |
| `wireglass` | `wireglass.bordersquirrel.io` | `bordersquirrel-wireglass` | `deploy/cloudflare/wrangler.wireglass.jsonc` | PulpCMS + `src/` | MIT pure-Blood WASM packet analyser with optional loopback Ollama triage |
| `cutaway` | `cutaway.bordersquirrel.io` | `bordersquirrel-cutaway` | `deploy/cloudflare/wrangler.cutaway.jsonc` | PulpCMS + `src/` | MIT scripted product film studio (poster plates live; films in production) |
| `sightline` | `sightline.bordersquirrel.io` | `bordersquirrel-sightline` | `deploy/cloudflare/wrangler.sightline.jsonc` | PulpCMS + `src/` | MIT polyglot AST symbol-graph, scope closure, capsule, and ChangeContract verifier |
| `bloodpool` | `bloodpool.bordersquirrel.io` | `bordersquirrel-bloodpool` | `deploy/cloudflare/wrangler.bloodpool.jsonc` | PulpCMS + `src/` | MIT warm multi-provider agent and LLM multiplexer with Layer-1 DLP, SSRF, and residency guards |
| `pulpcms` | `pulpcms.bordersquirrel.io` | `bordersquirrel-pulpcms` | `deploy/cloudflare/wrangler.pulpcms.jsonc` | PulpCMS only | MIT Git-native static CMS ([`gofastercloud/pulpcms`](https://github.com/gofastercloud/pulpcms)) powering `pulp.toml` |
| `historybuff` | `historybuff.bordersquirrel.io` | `bordersquirrel-historybuff` | `deploy/cloudflare/wrangler.historybuff.jsonc` | PulpCMS only | MIT offline-first causal worldbuilding engine ([`gofastercloud/historybuff`](https://github.com/gofastercloud/historybuff)) |

> **Source reconciliation note:** `src/main.blood`, `src/site_meta.blood`, `src/sites/hub.blood`, and `src/sites/trust_pages.blood` still reference the seven-site Blood generator list, `0.0.26` comments, and the older worldbuilding name because `.blood` edits are out of scope for this documentation pass. PulpCMS content under `sites/hub/content/index.md` and `sites/historybuff/content/index.md` already uses **HistoryBuff** and **PulpCMS**.

## 2. Package & Dependency Topology

1. **Root static generator (`package.blood`, `package.lock`):**
   - Package name: `bordersquirrel_websites`, entry `bds.web.main`, toolchain `0.0.28`.
   - Installed CLI: `blood 0.0.28 (#43475fb3, store vintage #b6a0044a)`.
   - Declared capabilities: `[.Fs, .Stdio, .Clock]` (no network capability).
   - Dependency: `html` (`pkg/html` from `anomalyco/blood`, tag `refs/tags/v0.0.28`, commit `c3b7430d145ebedb7248e0b92a86780d14c8c211`, `blake3:7b44134901587554e30a2448af4589fe8e8bf7d1c7ee732c5e4f19dc48d4404c`).
2. **Standalone 1P design package (`packages/bordersquirrel_design/`):**
   - Package name: `bordersquirrel_design`, version `0.1.0`, capabilities `[]` (zero FFI).
   - Manifest & lockfile status: still declares `toolchain: "0.0.26"` and pins `color`, `html`, and `ui.tokens` to `refs/tags/v0.0.26` (commit `5e39bf1df33b6f948a10ad29dc8060682bf0233d`). Upgrade to `0.0.28` is **Staged (unwired)**.
3. **PulpCMS workspace (`pulp.toml`):**
   - Installed binary: `pulpcms --version` prints `0.1.0`. (`pulp.toml` header comment notes schema `v0.1.3`; `design/tokens.toml` notes `v0.1.2`.)
   - Workspace settings: `release_mode = "yolo"`, `[gates] a11y = true, seo = true, lighthouse_min = 90, slop_max = 20`, `[robots] ai_policy = "search_only"`, `[security] contact = "mailto:security@bordersquirrel.io"`.
4. **External `BloodHeroUI v0.2.0` consumer contract:**
   - `src/design/css.blood` exports `hero.theme.ThemeDocument` snippets for sibling `BloodHeroUI v0.2.0` consumers. No `hero.*` package dependency is declared in this repository's `package.blood` or `packages/bordersquirrel_design/package.blood` (**Staged / external**).

## 3. Repository Layout

| Path | Responsibility |
| --- | --- |
| `pulp.toml` | Nine-site PulpCMS workspace definition, design pointer, quality gates, and security contact |
| `sites/<slug>/` | Content Markdown (`content/index.md`), per-site `_headers`, media manifests, and staged assets for all nine sites (plus `sites/hub/_redirects` and `sites/hub/content/blog/`) |
| `design/` | PulpCMS theme subset (`tokens.toml`, `custom.css`, `DESIGN.md`) with `#991136` crimson action accent |
| `src/main.blood` | Seven-site pure-Blood generator CLI, BLAKE3 asset/bundle extraction, OpenGraph/favicon injection, `404.html`, `robots.txt`, `sitemap.xml`, `asset-manifest.json`, and `_headers` emit |
| `src/site_meta.blood` | Seven-site `llms.txt` and RFC 9116 `.well-known/security.txt` emitters |
| `src/design/` | `tokens.blood`, `assets.blood`, `css.blood`, `layout.blood`, `components.blood`, `media_stage.blood` |
| `src/sites/` | Seven site modules (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`), `trust_pages.blood`, `github_releases_gen.blood`, and paired `*_tests.blood` |
| `src/verify/site_qa.blood` | Automated QA checks for landmarks, single `<h1>`, `alt`/dimensions, captions, reduced motion, CSP script hygiene, Page-Zone budget, headers policy, SEO, and `< 100 KiB` payload |
| `src/verify/site_qa_audit.blood` | Recursive post-build scanner (`dist/`, `docs/`, `skills/`, `README.md`) plus static CWV, contrast/focus, responsive CSS, and undefined `--bds-*` variable checks |
| `packages/bordersquirrel_design/src/` | Zero-FFI 1P design tokens, motifs, primitives, `web_kit.blood`, and `native_kit.blood` (Blood `0.0.26` lockfile) |
| `scripts/verify_live_fleet.py` | Fail-closed stdlib + headless Chromium CDP verifier covering all nine live domains |
| `scripts/sync_github_releases.py` | Unauthenticated GitHub release sync for five allowlisted public MIT repos (`telltale`, `sightline`, `bloodpool`, `wireglass`, `cutaway`) |
| `assets/hero/` | Ten staged hero JPEGs (`hub_hero.jpg`, `design_system_specimen.jpg`, `jugular_poster.jpg`, `telltale_poster.jpg`, `wireglass_poster.jpg`, `cutaway_hero.jpg`, `sightline_poster.jpg`, `bloodpool_poster.jpg`, `pulpcms_hero.jpg`, `historybuff_hero.jpg`) |
| `assets/fonts/` | Five self-hosted WOFF2 fonts (`bricolage-grotesque-latin.woff2`, `instrument-sans-latin.woff2`, `commit-mono-400-latin.woff2`, `commit-mono-500-latin.woff2`, `newsreader-italic-latin.woff2`) |
| `deploy/cloudflare/` | Nine Wrangler Static Assets configs (`wrangler.<slug>.jsonc`) and baseline `_headers` fallback template |

## 4. Build, Key Trade-offs & Wiring Status

### Dual-Layer Trade-offs

- **PulpCMS workspace (`pulp.toml`) vs Blood generator (`src/main.blood`):** PulpCMS covers all nine sites with simpler Markdown authoring and strict `style-src 'self'` headers, while `src/main.blood` retains richer pure-Blood HTML components, `trust/index.html` dossiers, `asset-manifest.json`, and `audit_dist_and_docs()`. Maintaining both creates temporary drift in headers, site count (`9` vs `7`), and crimson action hex (`#991136` vs `#BE123C`).
- **Static-first HTML vs runtime frameworks:** Eliminating React, Next.js, Vite, and npm keeps payloads small and eliminates `node_modules` supply-chain risk at the cost of hand-authoring interactive islands in plain JS/WASM.
- **BLAKE3 content-addressed assets:** Safe one-year immutable caching and offline relative previews come at the cost of re-emitting HTML whenever an asset hash changes.

### Shipped (wired) vs Staged (unwired) Architecture Controls

| Area | Status | Notes |
| --- | --- | --- |
| Nine-site PulpCMS config and Wrangler fleet | **Shipped (wired)** | `pulp.toml` and all nine `deploy/cloudflare/wrangler.<slug>.jsonc` files exist |
| Seven-site Blood generator + BLAKE3 hashing | **Shipped (wired)** | `src/main.blood` emits hashed CSS/JS/WOFF2/hero assets and `asset-manifest.json` |
| `audit_dist_and_docs()` on `blood run` | **Shipped (wired)** | Scans `dist/`, `docs/`, `skills/`, `README.md` (`25.0` avg / `35.0` peak SlopTotal) |
| Static CWV, contrast/focus, responsive, and undefined `--bds-*` checks | **Shipped (wired in `blood test`)** | Executed via `verify_all_sites_full_qa()` in `src/verify/site_qa_tests.blood`, not called in `bds.web.main` |
| Live nine-domain verification (`scripts/verify_live_fleet.py`) | **Shipped (wired)** | HTTP 200, CSP/HSTS/COOP/CORP, `wOF2` integrity, `390x844` overflow, single `<h1>`, console/CSP errors |
| `pulpcms` and `historybuff` in `src/main.blood` & `sync_github_releases.py` | **Staged (unwired)** | Not yet listed in `bds.web.all_sites()`, `trust_pages.blood`, or `PUBLIC_MIT_REPOS` |
| Rendered Cutaway launch films (`.webm`, `.mp4`, `.en-AU.vtt`) | **Staged (unwired)** | `is_unrendered_cutaway_film()` in `src/design/media_stage.blood` marks all three cuts `in-production` |
| `packages/bordersquirrel_design/` Blood `0.0.28` bump | **Staged (unwired)** | Manifest and lockfile remain pinned at `0.0.26` |
| `BloodHeroUI v0.2.0` package integration | **Staged (unwired)** | Exporter snippet exists in `src/design/css.blood`; no `hero.*` dependency in this repo |
| Hosted CI workflows and Lighthouse CI reporting | **Staged (unwired)** | No `.github/` directory exists in this repository |

## 5. Benchmarks & Evidence Discipline

Benchmarks stay strictly below the fold (`data-zone="proof"` / `#benchmarks`) with zero synthetic or estimated numbers:

| Property | Status | Figures or Planned Workloads | Scope Caveats |
| --- | --- | --- | --- |
| `telltale` | **Verified** (in `src/sites/telltale.blood` / `trust_pages.blood`) | Replay summary (1.1B records, 1.45 MiB peak ring ceiling, 348M/s in-process ring write, 1.68M/s full anomaly ingest). Apple Silicon receipts at commit `2209af5` (`--iters 512`, 0 dropped) are documented on the site. | Toggle separates in-process rates (no socket framing) from Unix Domain Socket daemon traffic. |
| `sightline` | **Pending run** | Cold polyglot AST index, incremental scope closure, `< 2 KiB` signature capsule packing, AST ChangeContract checks. Zero timings published. | Workstation vs shared CI runner caveats shown beside planned workloads. |
| `bloodpool` | **Pending run** | Layer-1 DLP/SSRF inspection, prefix-cache pinning, adaptive pacing, residency-safe failover. Zero latency figures published. | Local daemon vs live provider caveats shown beside planned workloads. |

## 6. Cutaway `MediaStage` Slots

All seven Blood-generator properties share `bds.media.render_media_stage` (`src/design/media_stage.blood`). In live code, `is_unrendered_cutaway_film()` returns `true` for all three `launch-*` URLs, rendering poster plates with disabled controls and `data-film-status="in-production"` until final video files publish:

| Site | Slot ID | Current Mode | Assets / Poster | Dimensions |
| --- | --- | --- | --- | --- |
| `cutaway` | `#launch-films` | Poster preview (`in-production` slate, 74s planned) | `jugular/launch-30s`, `telltale/launch-20s`, `wireglass/launch-24s` | `1280x720` |
| `jugular` | `#jugular-hero` | Poster preview (`in-production`) | `./assets/hero/jugular_poster.jpg` + queued Cutaway URLs | `1280x720` |
| `telltale` | `#telltale-hero` | Poster preview (`in-production`) | `./assets/hero/telltale_poster.jpg` + queued Cutaway URLs | `1280x720` |
| `wireglass` | `#wireglass-hero` | Poster preview (`in-production`) | `./assets/hero/wireglass_poster.jpg` + queued Cutaway URLs | `1280x720` |
| `sightline` | `#sightline-hero` | Poster-only slot | `./assets/hero/sightline_poster.jpg` | `1344x756` |
| `bloodpool` | `#bloodpool-hero` | Poster-only slot | `./assets/hero/bloodpool_poster.jpg` | `1344x756` |
| `hub` | Hero + gallery | Static studio plates | `./assets/hero/hub_hero.jpg`, `./assets/hero/design_system_specimen.jpg` | `1344x756` / `1280x720` |
| `pulpcms` | Hero plate | PulpCMS static plate | `hero/pulpcms_hero.jpg` | `1200x676` |
| `historybuff` | Hero plate | PulpCMS static plate | `hero/historybuff_hero.jpg` | `1200x676` |

## 7. Ecosystem Neutrality & Deployment Caching

- **Neutrality:** `src/sites/sightline.blood` and `src/sites/bloodpool.blood` omit `jugular` from their switchers, enforced by `src/build_tests.blood` and `src/verify/site_qa_audit.blood`. `render_bds_header()` in `src/sites/trust_pages.blood` currently lists the seven Blood-generator slugs only.
- **Cloudflare Workers Static Assets:** All nine `deploy/cloudflare/wrangler.<slug>.jsonc` files pin `"compatibility_date": "2025-12-01"`, `"html_handling": "auto-trailing-slash"`, and `"not_found_handling": "404-page"`.

| Resource Class | Cache-Control | Extra Headers |
| --- | --- | --- |
| `/assets/*`, `/fonts/*` (PulpCMS `sites/*/_headers`) | `public, max-age=31536000, immutable` | Same-origin CORP |
| `/*.webm`, `/*.mp4`, `/*.vtt` on `cutaway` | `public, max-age=31536000, immutable` | `CORP: cross-origin`; `ACAO: https://bordersquirrel.io` in `sites/cutaway/_headers` (`ACAO: *` in `src/main.blood`) |
| `/index.html`, `/404.html`, `/asset-manifest.json` | `public, max-age=300, must-revalidate` | HTML rollover within 5 minutes |
| `/favicon.svg` | `public, max-age=86400, must-revalidate` | Standalone SVG icon |
| `/robots.txt`, `/sitemap.xml`, `/feed.xml`, `/llms.txt`, `/.well-known/security.txt` | `public, max-age=3600, must-revalidate` | Bounded crawler staleness (`/feed.xml` emitted by PulpCMS) |

## 8. Related Governance Documents

- [SECURITY.md](SECURITY.md)
- [QUICKSTART.md](QUICKSTART.md)
- [CONTRIBUTING.md](CONTRIBUTING.md)
- [AGENTS.md](AGENTS.md)
- [docs/REQUIREMENTS.md](docs/REQUIREMENTS.md)
- [docs/THREAT_MODEL.md](docs/THREAT_MODEL.md)
- [docs/DESIGN_SYSTEM.md](docs/DESIGN_SYSTEM.md)
- [docs/SLOPTOTAL_REPORT.md](docs/SLOPTOTAL_REPORT.md)
- [docs/adr/ADR-001-shared-oklch-design-system-and-bloodheroui-contract.md](docs/adr/ADR-001-shared-oklch-design-system-and-bloodheroui-contract.md)
- [docs/adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md](docs/adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md)
- [docs/sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md](docs/sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md)
