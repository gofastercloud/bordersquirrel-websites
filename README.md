<p><img src="docs/assets/bordersquirrel-monogram.svg" alt="BorderSquirrel crimson monogram" width="48" height="48"></p>

# BorderSquirrel Websites (`*.bordersquirrel.io`)

Pure **Blood 0.0.26** shared design system and static product sites for the BorderSquirrel ecosystem, hosted on **Cloudflare Free Tier**:

- **`bordersquirrel.io`**: BorderSquirrel studio hub, live Ironbark and Obsidian design system gallery, and WorldBuilder.
- **`jugular.bordersquirrel.io`**: Jugular by Bordersquirrel, a proprietary private-beta autonomous software factory.
- **`telltale.bordersquirrel.io`**: AI-first metrics engine written in Blood with Learning Mode and an 11-tool MCP server.
- **`wireglass.bordersquirrel.io`**: Pure-Blood WebAssembly local packet analyser with zero upload egress.
- **`cutaway.bordersquirrel.io`**: Scripted product demo studio delivering captioned launch films.
- **`sightline.bordersquirrel.io`**: Visual and layout verification for any web stack with zero language lock-in.
- **`bloodpool.bordersquirrel.io`**: Bounded connection pooling with explicit backpressure and zero Blood lock-in.

Built with Blood `0.0.26`, `BloodHeroUI v0.2.0`, and staged studio artwork.

## Design System Package

The shared BorderSquirrel Design System lives in `packages/bordersquirrel_design/` and exports canonical `bds.*` modules with `--bds-*` CSS custom properties and `.bds-*` classes:

- `src/tokens.blood`: Dual Ironbark (light editorial AAA) and Obsidian (dark telemetry AAA) OKLCH palettes with 1P `pkg/color` contrast checks and `pkg/ui.tokens` polarity mapping.
- `src/primitives.blood`: Semantic HTML and CSS primitives with `prefers-reduced-motion: reduce` safety rules.
- `src/motifs.blood`: Geometric Border-Spiral brand marks with strict attribute escaping.
- `src/web_kit.blood`: Pure 1P web adapter (`color`, `html`, `ui.tokens`) for accessible landmarks, meta tags, navigation, hero zones, and theme sheets.
- `src/native_kit.blood`: Zero-FFI native/desktop adapter (`color`, `ui.tokens`) exporting resolved `color.Rgba` palettes, packed `0xRRGGBBAA` colours, window chrome, and widget styles for `pkg/ui` and `pkg/ui.desktop` hosts.

## Properties

Each site builds to `dist/<slug>/` with pre-rendered semantic HTML5, BLAKE3-hashed CSS/JS/font/poster assets, `asset-manifest.json`, `robots.txt`, `sitemap.xml`, `llms.txt`, `.well-known/security.txt`, `404.html`, `favicon.svg`, `trust/index.html`, and strict per-site Cloudflare `_headers`.

- `bordersquirrel.io` presents the studio hub, design system specimen, and WorldBuilder overview.
- `jugular.bordersquirrel.io` presents Jugular by Bordersquirrel with early-access workflow previews and strict public boundaries.
- `telltale.bordersquirrel.io` presents Telltale benchmarks, agent setup guidance, Learning Mode, and the 11-tool MCP Explorer.
- `wireglass.bordersquirrel.io` presents Wireglass packet forensics, the JA4 filter playground, and explicit loopback Ollama isolation.
- `cutaway.bordersquirrel.io` presents Cutaway launch films with WebVTT captions and cross-origin media headers.
- `sightline.bordersquirrel.io` presents Sightline visual verification profiles, neutrality receipts, and pending benchmark methodology.
- `bloodpool.bordersquirrel.io` presents Bloodpool bounded connection pooling modes, backpressure controls, and pending benchmark methodology.

## Documentation & Verification

- [Design System & QA Gates](docs/DESIGN_SYSTEM.md): OKLCH Ironbark and Obsidian tokens, WCAG AAA contrast invariants, component kit, portable exports, and Lighthouse-readiness gates.
- [SlopTotal Voice Report](docs/SLOPTOTAL_REPORT.md): Prose audit scores and automated threshold policy across all seven sites and public docs.
- Automated QA suite: `src/verify/site_qa.blood` and `src/verify/site_qa_tests.blood` check landmarks, single `<h1>`, `alt` text and explicit image dimensions, `<track kind="captions">` on videos, `prefers-reduced-motion` CSS, strict-CSP script hygiene, zero legacy names across HTML, JS bundles, and `_headers`, SEO/OpenGraph tags, and the `< 100 KiB` initial HTML+CSS budget across all seven sites.
- Recursive build audit: `src/verify/site_qa_audit.blood` runs at the end of `blood run` to scan `dist/**`, `docs/**`, and `README.md` for legacy tokens, Jugular IP leaks in `dist/jugular/**`, and SlopTotal prose thresholds (`<= 25.0` average, `<= 35.0` peak).

```sh
blood run
blood check
BLOOD_DB=/tmp/bt-27 blood test
bandage audit
```
