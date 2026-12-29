# BorderSquirrel Design Reference (`bds`)

Shared across `*.bordersquirrel.io`, Jugular by Bordersquirrel, Wireglass (`BloodHeroUI v0.2.0`), and Telltale. Pure Blood `0.0.25`. Australian English.

## Colours (`--bds-*`)
- Obsidian Void `#07080B` (`oklch(0.135 0.007 269.0)`), Base `#0B0D12`, Card `#11141C`, Elevated `#171B26`, Overlay `#1E2331`
- Obsidian borders: subtle `#262D3D`, ui `#7B859F` (4.5:1), strong `#8A94AD`
- Obsidian text (AAA 7:1): primary `#F4F6FA`, secondary `#C9D0DE`, muted `#9EA8BC`
- Ironbark paper `#F5F1E8`, cream `#FAF7F0`, card `#ECE5D6`, elevated `#E2D8C4`, border ui `#5E5343`, ink `#181410`, muted `#453C32`, rust text `#6B1D12`, eucalyptus `#0F4B36`, harbour `#0E4658`
- Crimson: core `#E11D48`, action `#BE123C` (AA fill), ui `#F43F5E`, text `#FF8FA3`
- Cyan: core `#22D3EE`, bright `#67E8F9`, deep `#0891B2`
- Telemetry: pacing `#34D399`, arrhythmia `#FBBF24`, diastolic `#A5B4FC`, flatline `#F43F5E`

## Type, Surface & Motion
- Display: Bricolage Grotesque. Sans: Instrument Sans. Mono (`tabular-nums`): Commit Mono. Editorial: Newsreader italic.
- `h1`: `clamp(2.125rem, 5.2vw, 4.5rem)`, lh `1.06`, tracking `-0.032em`, `text-wrap: balance`.
- `h2`: `clamp(1.625rem, 3.2vw, 2.75rem)`, lh `1.1`, tracking `-0.024em`.
- Surfaces: 1px top specular highlight (`--bds-specular-top`), soft `oklab` ambient hero glow (`--bds-ambient-hero`), tactile arrow CTAs.
- Motion: 120–420ms cubic-bezier; `prefers-reduced-motion: reduce` collapses to `0.01ms`.

## Mobile 390px & A11y
- `overflow-x: clip` on `html`/`body`, `min-width: 0` on grid/flex items, `max-width: 100%` media/SVG, horizontal scroll-snap pill nav.
- Stack metric card label above tabular display value.
- Escape SVG attrs (`html.escape_attr`); empty label emits `aria-hidden="true" focusable="false"`.
- Exports: `std.json.encode`, `docs/design-tokens.json`, `hero.theme.ThemeDocument`.
