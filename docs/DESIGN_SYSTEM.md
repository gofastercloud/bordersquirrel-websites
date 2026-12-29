# BorderSquirrel Design System (`bds`)

Canonical **Pure Blood 0.0.26** design system shared across all seven `*.bordersquirrel.io` websites (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`) and reusable by Jugular WebUI, Wireglass (`BloodHeroUI v0.2.0`), and Telltale WebUI.

All prose, documentation, and site copy use **Australian English** (`colour`, `analyser`, `linearises`, `serialisation`, `virtualised`).

## 1. Colour System & WCAG AAA Contrast

Tokens are defined in [`src/design/tokens.blood`](../src/design/tokens.blood) and the standalone zero-FFI 1P package [`packages/bordersquirrel_design/`](../packages/bordersquirrel_design/) with dual OKLCH (`oklch(L C H)`) and sRGB hex values, and exported canonically to [`docs/design-tokens.json`](./design-tokens.json) alongside the compact design reference sheet. Obsidian contrast linearisation uses 1P `std.f64.pow`; `packages/bordersquirrel_design/` audits against 1P `pkg/color`. Built-in gates verify every token against its canonical canvas and card surfaces:

- **Body text, accent text, and telemetry data:** `>= 7.0:1` (WCAG AAA)
- **UI borders, UI accents, and critical telemetry:** `>= 4.5:1`

### Obsidian Noir Surfaces & Text

| Token | CSS Variable | Hex | Role |
| --- | --- | --- | --- |
| `obsidian-void` | `--bds-surface-void` | `#07080B` | Primary canvas |
| `obsidian-base` | `--bds-surface-base` | `#0B0D12` | Secondary base, headers, footers |
| `obsidian-surface` | `--bds-surface-card` | `#11141C` | Cards and panels |
| `obsidian-elevated` | `--bds-surface-elevated` | `#171B26` | Interactive controls |
| `obsidian-overlay` | `--bds-surface-overlay` | `#1E2331` | Overlays |
| `border-subtle` | `--bds-border-subtle` | `#262D3D` | Decorative dividers |
| `border-ui` | `--bds-border-ui` | `#7B859F` | UI boundaries (`>= 4.5:1`) |
| `border-strong` | `--bds-border-strong` | `#8A94AD` | High-emphasis UI borders |
| `text-primary` | `--bds-text-primary` | `#F4F6FA` | Primary body copy (WCAG AAA) |
| `text-secondary` | `--bds-text-secondary` | `#C9D0DE` | Supporting copy (WCAG AAA) |
| `text-muted` | `--bds-text-muted` | `#9EA8BC` | Captions and metadata (WCAG AAA) |

### Ironbark Editorial Palette (Light Polarity)

Selected via `[data-bds-theme="ironbark"]` and audited against warm paper (`#F5F1E8`) and card (`#ECE5D6`):

| Token | CSS Variable | Hex | Role |
| --- | --- | --- | --- |
| `ironbark-paper` | `--bds-ib-surface-paper` | `#F5F1E8` | Light canvas |
| `ironbark-cream` | `--bds-ib-surface-cream` | `#FAF7F0` | Raised paper |
| `ironbark-card` | `--bds-ib-surface-card` | `#ECE5D6` | Cards and panels |
| `ironbark-elevated` | `--bds-ib-surface-elevated` | `#E2D8C4` | Interactive controls |
| `ironbark-border-subtle` | `--bds-ib-border-subtle` | `#C9BFA9` | Decorative dividers |
| `ironbark-border-ui` | `--bds-ib-border-ui` | `#5E5343` | UI boundaries (`>= 4.5:1`) |
| `ironbark-border-strong` | `--bds-ib-border-strong` | `#473E31` | High-emphasis UI borders |
| `ironbark-ink-primary` | `--bds-ib-text-primary` | `#181410` | Primary ink (WCAG AAA) |
| `ironbark-ink-secondary` | `--bds-ib-text-secondary` | `#2C251E` | Supporting ink (WCAG AAA) |
| `ironbark-ink-muted` | `--bds-ib-text-muted` | `#453C32` | Captions and metadata (WCAG AAA) |
| `ironbark-rust-core` | `--bds-ib-rust-core` | `#7E2416` | Primary rust fill |
| `ironbark-rust-text` | `--bds-ib-rust-text` | `#6B1D12` | Rust text accent (WCAG AAA) |
| `ironbark-rust-ui` | `--bds-ib-rust-ui` | `#8C2D1E` | Rust UI border |
| `ironbark-eucalyptus-text` | `--bds-ib-eucalyptus-text` | `#0F4B36` | Secondary green accent (WCAG AAA) |
| `ironbark-harbour-text` | `--bds-ib-harbour-text` | `#0E4658` | Focus and harbour accent (WCAG AAA) |
| `ironbark-timber` | `--bds-ib-timber` | `#4E3422` | Supporting timber accent (WCAG AAA) |
| `ironbark-brass-ui` | `--bds-ib-brass-ui` | `#695111` | Brass UI accent |

### Brand Accents & Telemetry

| Palette | Core Tokens |
| --- | --- |
| **Arterial Crimson** | `--bds-crimson-core` (`#E11D48`), `--bds-crimson-action` (`#BE123C`), `--bds-crimson-ui` (`#F43F5E`), `--bds-crimson-text` (`#FF8FA3`), `--bds-crimson-deep` (`#9F1239`) |
| **Cherenkov Cyan** | `--bds-cyan-core` (`#22D3EE`), `--bds-cyan-bright` (`#67E8F9`), `--bds-cyan-deep` (`#0891B2`) |
| **Telemetry** | `--bds-tel-systolic` (`#FF8FA3`), `--bds-tel-diastolic` (`#A5B4FC`), `--bds-tel-sinus` (`#22D3EE`), `--bds-tel-pacing` (`#34D399`), `--bds-tel-arrhythmia` (`#FBBF24`), `--bds-tel-flatline` (`#F43F5E`) |

## 2. Typography, Spacing & Motion

Self-hosted WOFF2 fonts live under `assets/fonts/` and are BLAKE3-hashed into `./assets/fonts/` on build:

- **Display stack (`--bds-font-display`):** `"Bricolage Grotesque", "Instrument Sans", system-ui, -apple-system, sans-serif`
- **Body stack (`--bds-font-sans`):** `"Instrument Sans", system-ui, -apple-system, "Helvetica Neue", sans-serif`
- **Telemetry & code stack (`--bds-font-mono`):** `"Commit Mono", ui-monospace, "SFMono-Regular", Menlo, monospace` (`font-variant-numeric: tabular-nums`)
- **Editorial italic (`--bds-font-editorial`):** `"Newsreader", Georgia, "Times New Roman", serif`
- **Fluid type scale:** `--bds-type-hero` (`clamp(2.125rem, 5.2vw, 4.5rem)`, `1.06` leading, `-0.032em` tracking), `--bds-type-section`, `--bds-type-heading`, `--bds-type-body`, `--bds-type-label`, `--bds-type-telemetry`, and `--bds-type-micro` using CSS `clamp(...)`.
- **Surface & overflow craft:** 1px top specular inner highlights (`--bds-specular-top`), soft `oklab` ambient hero glow (`--bds-ambient-hero`), tactile arrow CTAs, stacked metric card labels above tabular numerals, `overflow-x: clip` and `min-width: 0` guards for 390px mobile viewports, and a single-row scrollable pill switcher.
- **4px architectural spacing grid:** `--bds-space-1` (`0.25rem`) through `--bds-space-12` (`3rem`), `--bds-gutter`, `--bds-section-y`, `--bds-container-max` (`80rem`), and radii `--bds-radius-xs` to `--bds-radius-pill`.
- **Motion tokens:** `--bds-motion-snappy` (`140ms`), `--bds-motion-tail-flick` (`240ms`), `--bds-motion-acorn` (`120ms`), `--bds-motion-sweep` (`360ms`), `--bds-motion-reveal` (`420ms`). Every motion rule has a matching `@media (prefers-reduced-motion: reduce)` override collapsing animation and transition durations to `0.01ms` and disabling hover transforms.

## 3. Shared Layout Shell, Components & Media Stages

Implemented in [`src/design/layout.blood`](../src/design/layout.blood), [`src/design/components.blood`](../src/design/components.blood), [`src/design/media_stage.blood`](../src/design/media_stage.blood), and [`src/sites/trust_pages.blood`](../src/sites/trust_pages.blood):

- **Page shell (`render_page_shell` and `render_bds_header`):** `<!DOCTYPE html>`, `<html lang="en-AU">`, skip-links (`#main-content`, `#primary-nav`, `#site-footer`), sticky banner `<header role="banner">`, responsive `<nav>` with ecosystem switcher pills across all seven sites (`hub`, `jugular`, `wireglass`, `telltale`, `cutaway`, `sightline`, `bloodpool`), `<main id="main-content" tabindex="-1">`, `<footer role="contentinfo">`, and same-origin View Transitions. Neutral product sites (`sightline`, `bloodpool`) omit `jugular` from their switchers to enforce strict open-source independence.
- **Reusable components:** `render_video_hero_stage`, `render_media_stage`, `render_terminal_card`, `render_copy_prompt_card`, `render_benchmark_strip` (`role="meter"`), `render_bento_grid`, and `render_ecg_pulse_line`.
- **Cutaway product demo video player slot (`bds.media.render_media_stage`):** Uses `bds.media.cutaway_media_url(product_slug, filename)` to target `https://cutaway.bordersquirrel.io/<product>/<filename>`. When `webm_url` or `mp4_url` is populated, the slot renders a lazy `<video preload="none" controls playsinline crossorigin="anonymous">` (`data-media-stage="video"`, `1280x720`) with `<track kind="captions" srclang="en-AU" default>` and keyboard controls (`Space`, `M`, `C`) backed by an `aria-live="polite"` status line. When both URLs are empty, the same component renders a poster-only `<img fetchpriority="high">` (`data-media-stage="poster"`) that upgrades in place without layout changes once a rendered Cutaway film lands.
  - **Live video slots:** `jugular` (`30s`), `telltale` (`20s`), and `wireglass` (`24s`), all hosted in the `cutaway` gallery (`#launch-films`, `CORP: cross-origin`).
  - **Poster-only video-ready slots:** `sightline` (`./assets/hero/sightline_poster.jpg`, `1344x756`) and `bloodpool` (`./assets/hero/bloodpool_poster.jpg`, `1344x756`).
- **Below-the-fold proof & benchmark pattern (`data-zone="proof"` / `#benchmarks`):** Hero zones remain outcome-focused with zero benchmark jargon. Verified telemetry and methodology tables live below the fold with explicit scope caveats:
  - **`telltale`:** Verified replay summary (1.1B records, 1.45 MiB peak ring ceiling) plus Apple Silicon commit `2209af5` receipts (`--iters 512` under active load, 0 dropped) with interactive in-process versus UDS scope toggles.
  - **`sightline`:** Four planned AST benchmark workloads marked `Pending run`, paired with workstation versus shared CI runner caveat toggles. No unverified timings are published.
  - **`bloodpool`:** Four planned multiplexer benchmark workloads marked `Pending run`, paired with local daemon versus live provider caveat toggles. No unverified latency or throughput figures are published.
- **Brand motifs:** Minimalist geometric Border-Spiral monogram (`.bds-monogram`, `0 0 64 64`), single-curve tail divider (`.bds-tail-divider`, `0 0 240 16`), and 4% obsidian watermark texture (`.bds-watermark-obsidian`). No hand-crafted SVGs are used for hero artwork; hero visuals are staged Nano Banana 3 JPEGs under `assets/hero/`.
- **Dark-studio Obsidian hero art direction:** Default Obsidian pages (`#07080B` canvas) pair hero photography and video posters with dark-studio optical framing, matching `sightline_poster.jpg` and `bloodpool_poster.jpg`. Where legacy travertine plates remain staged in `assets/hero/` (`hub_hero.jpg`, `design_system_specimen.jpg`, `jugular_poster.jpg`), `hub` (`.bds-hub-obsidian-frame`) and `jugular` (`#jugular-hero-stage`) apply Obsidian-only optical grading (`brightness(.62) contrast(1.16)`), a radial vignette scrim with `pointer-events: none`, and a crisp low-glare specular border so bright stone does not clash with `#07080B`. Switching to `[data-bds-theme="ironbark"]` clears the scrim and filter to show the daylight plates naturally. On `jugular`, starting playback sets `data-playing="true"` to lift the scrim from Cutaway video frames, and mobile viewports (`max-width: 40rem`) add extra bottom padding under `.bds-media-controls` and `.bds-hero` so wrapped playback controls keep clear breathing room.

## 4. Portable Theme Exports

[`src/design/css.blood`](../src/design/css.blood) and [`packages/bordersquirrel_design/`](../packages/bordersquirrel_design/) export the canonical tokens for every consumer target:

- `render_stylesheet()` / `render_full_stylesheet()`: CSS custom properties (Ironbark and Obsidian), base styles, motifs, polish/overflow guards, reduced-motion overrides, and component kit CSS.
- `export_theme_json(target)`: JSON token bundle encoded via 1P `std.json.encode`.
- `export_blood_hero_theme(target)`: `hero.theme.ThemeDocument` snippet for `BloodHeroUI v0.2.0` (`StaticSite`, `JugularWebUi`, `WireglassHeroUi`, `TelltaleWebUi`).
- `web_kit.blood` and `native_kit.blood`: Pure 1P web and zero-FFI native adapters under `packages/bordersquirrel_design/src/`.
- Inline SVG helpers (`render_bds_monogram_svg`, `render_tail_divider_svg`) escape all attributes with `html.escape_attr` and mark empty-label SVGs decorative with `aria-hidden="true" focusable="false"`.

## 5. Automated QA & Lighthouse-Readiness Gates

[`src/verify/site_qa.blood`](../src/verify/site_qa.blood), [`src/verify/site_qa_audit.blood`](../src/verify/site_qa_audit.blood), and [`src/verify/site_qa_tests.blood`](../src/verify/site_qa_tests.blood) verify every generated page across all seven sites (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`):

| Gate | Requirement |
| --- | --- |
| **Landmarks & language** | `<!DOCTYPE html>`, `<html lang="en-AU">`, `<header role="banner">`, `<nav>`, `<main>`, `<footer role="contentinfo">`, skip link to `#main-content` |
| **Heading hierarchy** | Exactly one `<h1>` per page |
| **Image accessibility & 0 CLS** | Non-empty `alt` text and explicit `width` + `height` attributes on every `<img>` |
| **Video captions** | Every `<video>` includes `<track kind="captions">` |
| **Motion safety** | `@media (prefers-reduced-motion: reduce)` CSS present on every page |
| **Strict CSP & script hygiene** | Zero inline event handlers (`on*=`), zero `javascript:` URIs, zero `eval(` / `new Function(` / `document.write(`, zero inline executable `<script>` blocks (extracted into BLAKE3-hashed `.js` bundles), and zero untrusted third-party `<script src>` origins (same-origin `/` or `https://*.bordersquirrel.io/` only; JSON-LD exempt) |
| **Zero legacy naming & IP guards** | Rejects deprecated brand/token prefixes across HTML, JS bundles, `_headers`, `docs/**`, and `README.md`. Blocks Jugular internal-mechanism terms in `dist/jugular/**` and blocks `jugular` references in `sightline` and `bloodpool` index pages |
| **Page-Zone & SlopTotal prose** | Enforces outcome-first `data-zone="hero"` copy (zero exclamation marks or spec tokens), zero double-escaped entities, and `<= 25.0` average / `<= 35.0` peak SlopTotal scores across rendered pages and public docs |
| **SEO & OpenGraph** | `<title>`, `description`, `viewport`, `canonical`, `og:title`, `og:description`, `og:url`, `og:image`, and `twitter:card` |
| **Performance budget** | Initial HTML + CSS payload strictly under `100 KiB` (`102400` bytes) |

## 6. Verification Commands

```sh
blood check
BLOOD_DB=/tmp/bt-38 blood test
bandage audit
```
