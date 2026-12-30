<p><img src="docs/assets/bordersquirrel-monogram.svg" alt="BorderSquirrel crimson monogram" width="48" height="48"></p>

# BorderSquirrel Websites (`*.bordersquirrel.io`)

Pure **Blood 0.0.28** shared design system and static product sites for the nine BorderSquirrel web properties, deployed to **Cloudflare Workers Static Assets** (Free Tier):

- **`bordersquirrel.io`**: Studio hub, Ironbark and Obsidian design system showcase, and ecosystem index.
- **`jugular.bordersquirrel.io`**: Jugular by Bordersquirrel, a proprietary private-beta autonomous software factory.
- **`telltale.bordersquirrel.io`**: MIT AI-first metrics engine with Learning Mode and an 11-tool MCP server.
- **`wireglass.bordersquirrel.io`**: MIT browser-native WebAssembly packet analyser with zero upload egress.
- **`cutaway.bordersquirrel.io`**: MIT scripted product demo studio delivering captioned launch films (poster plates live while final renders are in production).
- **`sightline.bordersquirrel.io`**: MIT polyglot AST symbol-graph, change-scope closure, sub-2 KiB signature capsule, and AST ChangeContract verifier.
- **`bloodpool.bordersquirrel.io`**: MIT warm multi-provider agent and LLM multiplexer daemon with Layer-1 DLP, SSRF, and residency guards.
- **`pulpcms.bordersquirrel.io`**: MIT Git-native static CMS ([`gofastercloud/pulpcms`](https://github.com/gofastercloud/pulpcms)) powering all nine properties in `pulp.toml`.
- **`historybuff.bordersquirrel.io`**: MIT offline-first causal worldbuilding engine ([`gofastercloud/historybuff`](https://github.com/gofastercloud/historybuff)) with dual-era calendars and bounded map layers.

Root `package.blood` targets Blood `0.0.28` (`html` pinned to `refs/tags/v0.0.28`). The standalone design package `packages/bordersquirrel_design/` still declares Blood `0.0.26` until its lockfile advances.

## Dual Build Pipeline

This repository currently carries two static build layers:

1. **Primary nine-site fleet (`pulp.toml`):** Built and gated by **PulpCMS** (`pulpcms --repo . build` and `pulpcms --repo . gate`) from `sites/<slug>/content/index.md`, `sites/<slug>/_headers`, `design/tokens.toml`, and `design/custom.css`. Covers all nine `*.bordersquirrel.io` properties, including `pulpcms` and `historybuff`.
2. **Legacy pure-Blood generator (`src/main.blood`):** Built by `blood run`. Generates seven properties (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`) with BLAKE3-hashed CSS/JS/WOFF2/hero assets, `asset-manifest.json`, `trust/index.html`, `404.html`, `robots.txt`, `sitemap.xml`, `llms.txt`, `.well-known/security.txt`, and `_headers`. It does not yet emit `pulpcms` or `historybuff`, and some inline source strings inside `src/` still carry older `0.0.26` and legacy worldbuilding names pending a separate `.blood` code pass.

## Design System Package

The shared BorderSquirrel Design System lives in `packages/bordersquirrel_design/` (`caps: []`, zero FFI, Blood `0.0.26` lockfile):

- `src/tokens.blood`: Dual Ironbark (light editorial AAA) and Obsidian (dark telemetry AAA) OKLCH palettes with `pkg/color` contrast checks and `pkg/ui.tokens` polarity mapping.
- `src/primitives.blood`: Semantic HTML and CSS primitives with `prefers-reduced-motion: reduce` safety rules.
- `src/motifs.blood`: Geometric Border-Spiral brand marks with strict attribute escaping.
- `src/web_kit.blood`: Pure 1P web adapter (`color`, `html`, `ui.tokens`) for accessible landmarks, metadata, navigation, hero zones, and theme sheets.
- `src/native_kit.blood`: Zero-FFI native adapter exporting resolved `color.Rgba` palettes, packed `0xRRGGBBAA` colours, window chrome, and widget styles.

## Documentation & Quickstart

- [QUICKSTART.md](QUICKSTART.md): Local preview, Blood and PulpCMS commands, exact CLI flags, and troubleshooting.
- [ARCHITECTURE.md](ARCHITECTURE.md): Nine-site topology, dual pipeline, Shipped vs Staged status, benchmark caveats, `MediaStage` slot matrix, and Cloudflare caching policy.
- [SECURITY.md](SECURITY.md): Security headers across PulpCMS and the Blood generator, plus Shipped (wired) vs Staged (unwired) controls.
- [CONTRIBUTING.md](CONTRIBUTING.md): Code, copy, accessibility, privacy, and verification rules.
- [AGENTS.md](AGENTS.md): Repository rules and mandatory fail-closed PulpCMS release checklist.
- [docs/DESIGN_SYSTEM.md](docs/DESIGN_SYSTEM.md): OKLCH Ironbark and Obsidian tokens, WCAG AAA contrast invariants, component kit, and `MediaStage` contract.
- [docs/REQUIREMENTS.md](docs/REQUIREMENTS.md): Accessibility, Core Web Vitals, prose, security, and maintainability gates.
- [docs/THREAT_MODEL.md](docs/THREAT_MODEL.md): STRIDE catalogue with Shipped (wired) vs Staged (unwired) mitigations.
- [docs/SLOPTOTAL_REPORT.md](docs/SLOPTOTAL_REPORT.md): Prose scoring rubric and historical scorecard.

```sh
blood check
BLOOD_DB=/tmp/bt-58 blood test
bandage audit
pulpcms --repo . build
pulpcms --repo . gate
python3 scripts/verify_live_fleet.py
```

## Licence

Public repository code and the BorderSquirrel Design System are MIT licensed ([LICENSE](LICENSE)). Jugular by Bordersquirrel is proprietary private-beta software.
