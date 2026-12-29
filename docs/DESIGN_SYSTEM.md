# BorderSquirrel Design System (`bsq.design`)

Canonical **Pure Blood 0.0.25** design system shared across all five `*.bordersquirrel.io` websites and reusable by Jugular WebUI, WASMShark (`BloodHeroUI v0.2.0`), and Pacemaker WebUI.

All prose, documentation, and site copy use **Australian English** (`colour`, `analyser`, `linearises`).

## 1. Colour System & WCAG AAA Contrast

Tokens are defined in [`src/design/tokens.blood`](../src/design/tokens.blood) with dual OKLCH (`oklch(L C H)`) and sRGB hex values, and exported canonically to [`docs/design-tokens.json`](./design-tokens.json) and the compact [`docs/BSQ_DESIGN_REF.md`](./BSQ_DESIGN_REF.md) quick reference. Contrast linearisation uses 1P `std.f64.pow`. The built-in `bsq.design.audit_contrast_ok()` gate verifies every token against Obsidian Void (`#07080B`) and Obsidian Surface (`#11141C`):

- **Body text, accent text, and telemetry data:** `>= 7.0:1` (WCAG AAA)
- **UI borders, UI accents, and critical telemetry:** `>= 4.5:1`

### Obsidian Noir Surfaces & Text

| Token | CSS Variable | Hex | Role |
| --- | --- | --- | --- |
| `obsidian-void` | `--bsq-surface-void` | `#07080B` | Primary canvas |
| `obsidian-base` | `--bsq-surface-base` | `#0B0D12` | Secondary base / headers / footers |
| `obsidian-surface` | `--bsq-surface-card` | `#11141C` | Cards and panels |
| `obsidian-elevated` | `--bsq-surface-elevated` | `#171B26` | Interactive controls |
| `obsidian-overlay` | `--bsq-surface-overlay` | `#1E2331` | Overlays |
| `border-subtle` | `--bsq-border-subtle` | `#262D3D` | Decorative dividers |
| `border-ui` | `--bsq-border-ui` | `#7B859F` | UI boundaries (`>= 4.5:1`) |
| `border-strong` | `--bsq-border-strong` | `#8A94AD` | High-emphasis UI borders |
| `text-primary` | `--bsq-text-primary` | `#F4F6FA` | Primary body copy (WCAG AAA) |
| `text-secondary` | `--bsq-text-secondary` | `#C9D0DE` | Supporting copy (WCAG AAA) |
| `text-muted` | `--bsq-text-muted` | `#9EA8BC` | Captions and metadata (WCAG AAA) |

### Brand Accents & Cardiac Telemetry

| Palette | Core Tokens |
| --- | --- |
| **Arterial Crimson** | `--bsq-crimson-core` (`#E11D48`), `--bsq-crimson-action` (`#BE123C`), `--bsq-crimson-ui` (`#F43F5E`), `--bsq-crimson-text` (`#FF8FA3`), `--bsq-crimson-deep` (`#9F1239`) |
| **Cherenkov Cyan** | `--bsq-cyan-core` (`#22D3EE`), `--bsq-cyan-bright` (`#67E8F9`), `--bsq-cyan-deep` (`#0891B2`) |
| **Cardiac Telemetry** | `--bsq-tel-systolic` (`#FF8FA3`), `--bsq-tel-diastolic` (`#A5B4FC`), `--bsq-tel-sinus` (`#22D3EE`), `--bsq-tel-pacing` (`#34D399`), `--bsq-tel-arrhythmia` (`#FBBF24`), `--bsq-tel-flatline` (`#F43F5E`) |

## 2. Typography, Spacing & Motion

- **Editorial grotesque stack:** `"Space Grotesk", "Inter", "Helvetica Neue", system-ui, -apple-system, sans-serif`
- **Telemetry & code stack:** `"JetBrains Mono", "IBM Plex Mono", ui-monospace, "SFMono-Regular", Menlo, monospace` (`font-variant-numeric: tabular-nums`)
- **Fluid type scale:** `--bsq-type-hero` (`clamp(2.125rem, 5.2vw, 4.5rem)`, `1.06` leading, `-0.032em` tracking), `--bsq-type-section`, `--bsq-type-heading`, `--bsq-type-body`, `--bsq-type-label`, `--bsq-type-telemetry`, and `--bsq-type-micro` using CSS `clamp(...)`.
- **Surface & overflow craft:** 1px top specular inner highlights (`--bsq-specular-top`), soft `oklab` ambient hero glow (`--bsq-ambient-hero`), tactile arrow CTAs, stacked metric card labels above tabular numerals, `overflow-x: clip` and `min-width: 0` guards for 390px mobile viewports, and a single-row scrollable pill switcher.
- **4px architectural spacing grid:** `--bsq-space-1` (`0.25rem`) through `--bsq-space-12` (`3rem`), `--bsq-gutter`, `--bsq-section-y`, `--bsq-container-max` (`80rem`), and radii `--bsq-radius-xs` to `--bsq-radius-pill`.
- **Motion tokens:** `--bsq-motion-snappy` (`140ms`), `--bsq-motion-tail-flick` (`240ms`), `--bsq-motion-acorn` (`120ms`), `--bsq-motion-sweep` (`360ms`), `--bsq-motion-reveal` (`420ms`). Every motion rule has a matching `@media (prefers-reduced-motion: reduce)` override collapsing animation and transition durations to `0.01ms` and disabling hover transforms.

## 3. Shared Layout Shell & Components

Implemented in [`src/design/layout.blood`](../src/design/layout.blood) and [`src/design/components.blood`](../src/design/components.blood):

- **Page shell (`render_page_shell`):** `<!DOCTYPE html>`, `<html lang="en-AU">`, skip-links (`#main-content`, `#primary-nav`, `#site-footer`), sticky banner `<header role="banner">`, responsive `<nav>` with live ecosystem switcher across all five `*.bordersquirrel.io` properties, `<main id="main-content" tabindex="-1">`, `<footer role="contentinfo">`, and same-origin View Transitions.
- **Reusable components:** `render_video_hero_stage` (lazy WebM/MP4 with poster, explicit `1280x720`, `<track kind="captions">`, keyboard controls `Space`/`M`/`C`), `render_terminal_card`, `render_copy_prompt_card`, `render_benchmark_strip` (`role="meter"`), `render_bento_grid`, and `render_ecg_pulse_line`.
- **Brand motifs:** Minimalist geometric squirrel monogram (`.bsq-monogram`), single-curve tail divider (`.bsq-tail-divider`), and 4% obsidian watermark texture (`.bsq-watermark-obsidian`). No hand-crafted SVGs are used for hero artwork; hero visuals are staged Nano Banana 3 JPEGs under `assets/hero/`.

## 4. Portable Theme Exports

[`src/design/css.blood`](../src/design/css.blood) exports the canonical tokens for every consumer target:

- `render_stylesheet()` / `render_full_stylesheet()`: CSS custom properties, base styles, motifs, polish/overflow guards, reduced-motion overrides, and component kit CSS.
- `export_theme_json(target)`: JSON token bundle encoded via 1P `std.json.encode`.
- `export_blood_hero_theme(target)`: `hero.theme.ThemeDocument` snippet for `BloodHeroUI v0.2.0` (`StaticSite`, `JugularWebUi`, `WasmSharkHeroUi`, `PacemakerWebUi`).
- Inline SVG helpers (`render_monogram_svg`, `render_tail_divider_svg`) escape all attributes with `html.escape_attr` and mark empty-label SVGs decorative with `aria-hidden="true" focusable="false"`.

## 5. Automated QA & Lighthouse-Readiness Gates

[`src/verify/site_qa.blood`](../src/verify/site_qa.blood) and [`src/verify/site_qa_tests.blood`](../src/verify/site_qa_tests.blood) verify every generated page across all five sites (`hub`, `jugular`, `pacemaker`, `wasmshark`, `demo`):

| Gate | Requirement |
| --- | --- |
| **Landmarks & language** | `<!DOCTYPE html>`, `<html lang="en-AU">`, `<header role="banner">`, `<nav>`, `<main>`, `<footer role="contentinfo">`, skip link to `#main-content` |
| **Heading hierarchy** | Exactly one `<h1>` per page |
| **Image accessibility & 0 CLS** | Non-empty `alt` text and explicit `width` + `height` attributes on every `<img>` |
| **Video captions** | Every `<video>` includes `<track kind="captions">` |
| **Motion safety** | `@media (prefers-reduced-motion: reduce)` CSS present on every page |
| **Strict CSP & script hygiene** | Zero inline event handlers (`on*=`), zero `javascript:` URIs, zero `eval(` / `new Function(` / `document.write(`, and zero untrusted third-party `<script src>` origins (same-origin `/` or `https://*.bordersquirrel.io/` only; JSON-LD exempt). Tiny progressive-enhancement island `<script>` blocks are counted separately and served under the Cloudflare `_headers` CSP policy. |
| **SEO & OpenGraph** | `<title>`, `description`, `viewport`, `canonical`, `og:title`, `og:description`, `og:url`, `og:image`, and `twitter:card` |
| **Performance budget** | Initial HTML + inline CSS payload strictly under `100 KiB` (`102400` bytes) |

## 6. Verification Commands

```sh
blood check
BLOOD_DB=/tmp/bt-13 blood test
bandage audit
```
