# BorderSquirrel Design Reference

Compact reference for the shared BorderSquirrel Design System (`--bds-*` / `.bds-*`) used across all nine `*.bordersquirrel.io` properties (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`, `pulpcms`, `historybuff`), Jugular by Bordersquirrel WebUI, Wireglass, and Telltale.

Toolchain: root `package.blood` uses Blood `0.0.28`; standalone `packages/bordersquirrel_design/` still pins Blood `0.0.26`. All prose uses Australian English.

## Colours (`--bds-*`)

- **Obsidian surfaces:** Void `#07080B` (`oklch(0.135 0.007 269.0)`), Base `#0B0D12`, Card `#11141C`, Control `#171B26`, Overlay `#1E2331`.
- **Obsidian borders:** subtle `#262D3D`, ui `#7B859F` (`>= 4.5:1`), strong `#8A94AD`.
- **Obsidian text (AAA `>= 7.0:1`):** primary `#F4F6FA`, secondary `#C9D0DE`, muted `#9EA8BC`.
- **Ironbark paper (light polarity):** paper `#F5F1E8`, cream `#FAF7F0`, card `#ECE5D6`, panel `#E2D8C4`, border ui `#5E5343`, ink `#181410`, muted `#453C32`, rust text `#6B1D12`, eucalyptus `#0F4B36`, harbour `#0E4658`.
- **Crimson:** core `#E11D48`, action `#BE123C` (`src/design/tokens.blood`), PulpCMS action accent `#991136` (`design/tokens.toml`, AAA `7.80:1` with `#F4F6FA`), ui `#F43F5E`, text `#FF8FA3`, deep `#9F1239`.
- **Cyan:** core `#22D3EE`, bright `#67E8F9`, deep `#0891B2`.
- **Telemetry:** pacing `#34D399`, arrhythmia `#FBBF24`, diastolic `#A5B4FC`, flatline `#F43F5E`.

## Type, Surface & Motion

- **Display:** Bricolage Grotesque (`assets/fonts/bricolage-grotesque-latin.woff2`).
- **Sans:** Instrument Sans (`assets/fonts/instrument-sans-latin.woff2`).
- **Mono (`tabular-nums`):** Commit Mono 400 and 500 (`assets/fonts/commit-mono-*-latin.woff2`).
- **Editorial:** Newsreader italic (`assets/fonts/newsreader-italic-latin.woff2`).
- **Scale:** `h1` uses `clamp(2.125rem, 5.2vw, 4.5rem)`, line-height `1.06`, tracking `-0.032em`, `text-wrap: balance`. `h2` uses `clamp(1.625rem, 3.2vw, 2.75rem)`, line-height `1.1`, tracking `-0.024em`.
- **Surfaces:** 1px top specular highlight (`--bds-specular-top`), soft `oklab` ambient hero glow (`--bds-ambient-hero`), tactile arrow CTAs.
- **Motion:** `120ms` to `420ms` cubic-bezier; `@media (prefers-reduced-motion: reduce)` collapses durations to `0.01ms`.

## Mobile 390px & Accessibility

- `overflow-x: clip` on `html` and `body`, `min-width: 0` on grid and flex items, `max-width: 100%` on media and SVG.
- Stack metric card label above tabular display value.
- Escape SVG attributes with `html.escape_attr`; empty label emits `aria-hidden="true" focusable="false"`.
- Exports: `std.json.encode`, [`docs/design-tokens.json`](design-tokens.json), and `hero.theme.ThemeDocument` snippet (`src/design/css.blood`; external `BloodHeroUI v0.2.0` consumer contract).

## Related Links

- Full design system: [docs/DESIGN_SYSTEM.md](DESIGN_SYSTEM.md)
- PulpCMS workspace CMS: [`pulpcms.bordersquirrel.io`](https://pulpcms.bordersquirrel.io/) / [`gofastercloud/pulpcms`](https://github.com/gofastercloud/pulpcms)
- Worldbuilding engine: [`historybuff.bordersquirrel.io`](https://historybuff.bordersquirrel.io/) / [`gofastercloud/historybuff`](https://github.com/gofastercloud/historybuff)
