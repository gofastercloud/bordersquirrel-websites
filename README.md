<p><img src="docs/assets/bordersquirrel-monogram.svg" alt="BorderSquirrel crimson monogram" width="48" height="48"></p>

# BorderSquirrel Websites (`*.bordersquirrel.io`)

Pure **Blood 0.0.26** shared design system and static product sites for the BorderSquirrel ecosystem, hosted on **Cloudflare Free Tier**:

- **`bordersquirrel.io`**: BorderSquirrel studio hub, live Ironbark and Obsidian design system gallery, and WorldBuilder.
- **`jugular.bordersquirrel.io`**: Jugular by Bordersquirrel, a proprietary private-beta autonomous software factory.
- **`telltale.bordersquirrel.io`**: AI-first metrics engine written in Blood with Learning Mode and an 11-tool MCP server.
- **`wireglass.bordersquirrel.io`**: Pure-Blood WebAssembly local packet analyser with zero upload egress.
- **`cutaway.bordersquirrel.io`**: Scripted product demo studio delivering captioned launch films.
- **`sightline.bordersquirrel.io`**: Polyglot AST symbol-graph, change-scope closure, sub-2 KiB signature capsule, and AST ChangeContract verifier with zero language lock-in.
- **`bloodpool.bordersquirrel.io`**: Warm multi-provider agent and LLM multiplexer daemon with Layer-1 DLP, SSRF, and residency guards, prefix-cache pinning, failover, optional Telltale telemetry, and zero Blood lock-in.

Built with Blood `0.0.26`, `BloodHeroUI v0.2.0`, and staged studio artwork.

## Design System Package

The shared BorderSquirrel Design System lives in `packages/bordersquirrel_design/` and exports canonical `bds.*` modules with `--bds-*` CSS custom properties and `.bds-*` classes:

- `src/tokens.blood`: Dual Ironbark (light editorial AAA) and Obsidian (dark telemetry AAA) OKLCH palettes with 1P `pkg/color` contrast checks and `pkg/ui.tokens` polarity mapping.
- `src/primitives.blood`: Semantic HTML and CSS primitives with `prefers-reduced-motion: reduce` safety rules.
- `src/motifs.blood`: Geometric Border-Spiral brand marks with strict attribute escaping.
- `src/web_kit.blood`: Pure 1P web adapter (`color`, `html`, `ui.tokens`) for accessible landmarks, meta tags, navigation, hero zones, and theme sheets.
- `src/native_kit.blood`: Zero-FFI native/desktop adapter (`color`, `ui.tokens`) exporting resolved `color.Rgba` palettes, packed `0xRRGGBBAA` colours, window chrome, and widget styles for `pkg/ui` and `pkg/ui.desktop` hosts.

## Properties, Benchmarks, and Media Slots

Each site builds to `dist/<slug>/` with pre-rendered semantic HTML5, BLAKE3-hashed CSS/JS/font/poster assets, `asset-manifest.json`, `robots.txt`, `sitemap.xml`, `llms.txt`, `.well-known/security.txt`, `404.html`, `favicon.svg`, `trust/index.html`, and strict per-site Cloudflare `_headers`.

- `bordersquirrel.io` presents the studio hub, design system specimen, and WorldBuilder overview.
- `jugular.bordersquirrel.io` presents Jugular by Bordersquirrel with early-access workflow previews, strict public boundaries, and its lazy-hydrated 30-second Cutaway launch film.
- `telltale.bordersquirrel.io` presents Telltale verified replay and Apple Silicon commit `2209af5` benchmark receipts below the fold, agent setup guidance, Learning Mode, the 11-tool MCP Explorer, and its lazy-hydrated 20-second Cutaway launch film.
- `wireglass.bordersquirrel.io` presents Wireglass packet forensics, the JA4 filter playground, explicit loopback Ollama isolation, and its lazy-hydrated 24-second Cutaway launch film.
- `cutaway.bordersquirrel.io` hosts all three rendered launch films (`jugular`, `telltale`, `wireglass`, 74 seconds total) with Australian-English WebVTT captions and cross-origin media headers.
- `sightline.bordersquirrel.io` presents Sightline AST symbol-graph profiles, neutrality receipts, a pending below-the-fold benchmark matrix (workstation and CI runner caveats, zero unverified timings), and a poster-only `MediaStage` slot ready to upgrade when a Cutaway film ships.
- `bloodpool.bordersquirrel.io` presents Bloodpool multiplexer routing modes, Layer-1 guard posture, neutrality receipts, a pending below-the-fold benchmark matrix (local daemon and live provider caveats, zero unverified numbers), and a poster-only `MediaStage` slot ready to upgrade when a Cutaway film ships.

## Documentation & Verification

- [Architecture Reference](ARCHITECTURE.md): Seven-site topology, dependency pins, verified benchmark table, Cutaway `MediaStage` slot matrix, and Cloudflare caching policy.
- [Design System & QA Gates](docs/DESIGN_SYSTEM.md): OKLCH Ironbark and Obsidian tokens, WCAG AAA contrast invariants, component kit, `MediaStage` video contract, portable exports, and Lighthouse-readiness gates.
- [SlopTotal Voice Report](docs/SLOPTOTAL_REPORT.md): Prose audit scores and automated threshold policy across all seven sites and public docs.
- Automated QA suite: `src/verify/site_qa.blood` and `src/verify/site_qa_tests.blood` check landmarks, single `<h1>`, `alt` text and explicit image dimensions, `<track kind="captions">` on videos, `prefers-reduced-motion` CSS, strict-CSP script hygiene, zero legacy names across HTML, JS bundles, and `_headers`, SEO/OpenGraph tags, and the `< 100 KiB` initial HTML+CSS budget across all seven sites.
- Recursive build audit: `src/verify/site_qa_audit.blood` runs at the end of `blood run` to scan `dist/**`, `docs/**`, and `README.md` for legacy tokens, Jugular IP leaks in `dist/jugular/**`, Sightline/Bloodpool neutrality breaches, and SlopTotal prose thresholds (`<= 25.0` average, `<= 35.0` peak).

```sh
blood run
blood check
BLOOD_DB=/tmp/bt-38 blood test
bandage audit
```
