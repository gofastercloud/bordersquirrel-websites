# BorderSquirrel Design System

Canonical design system shared across all nine `*.bordersquirrel.io` properties (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`, `pulpcms`, `historybuff`) and reusable by Jugular WebUI, Wireglass, and Telltale WebUI.

Root `package.blood` targets **Blood `0.0.28`**. The standalone zero-FFI package [`packages/bordersquirrel_design/`](../packages/bordersquirrel_design/) still declares `toolchain: "0.0.26"` (`caps: []`, deps `color`, `html`, `ui.tokens`). PulpCMS reads a strict token subset from [`design/tokens.toml`](../design/tokens.toml) and [`design/custom.css`](../design/custom.css).

All prose, documentation, and site copy use **Australian English** (`colour`, `analyser`, `linearises`, `serialisation`, `virtualised`).

## 1. Colour System & WCAG AAA Contrast

Tokens live in [`src/design/tokens.blood`](../src/design/tokens.blood) and [`packages/bordersquirrel_design/src/tokens.blood`](../packages/bordersquirrel_design/src/tokens.blood) with dual OKLCH and sRGB hex values, exported to [`docs/design-tokens.json`](design-tokens.json). Obsidian contrast linearisation uses `std.f64.pow`; `packages/bordersquirrel_design/` audits against `pkg/color`.

- **Body text, accent text, and telemetry data:** `>= 7.0:1` (WCAG 2.2 AAA)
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
| **Arterial Crimson** | `--bds-crimson-core` (`#E11D48`), `--bds-crimson-action` (`#BE123C`), `--bds-crimson-ui` (`#F43F5E`), `--bds-crimson-text` (`#FF8FA3`), `--bds-crimson-deep` (`#9F1239`). PulpCMS `design/tokens.toml` uses `#991136` for `accent` (AAA `7.80:1` with `#F4F6FA`). |
| **Cherenkov Cyan** | `--bds-cyan-core` (`#22D3EE`), `--bds-cyan-bright` (`#67E8F9`), `--bds-cyan-deep` (`#0891B2`) |
| **Telemetry** | `--bds-tel-systolic` (`#FF8FA3`), `--bds-tel-diastolic` (`#A5B4FC`), `--bds-tel-sinus` (`#22D3EE`), `--bds-tel-pacing` (`#34D399`), `--bds-tel-arrhythmia` (`#FBBF24`), `--bds-tel-flatline` (`#F43F5E`) |

## 2. Typography, Spacing & Motion

Self-hosted WOFF2 fonts live under `assets/fonts/` and are BLAKE3-hashed on build by `src/design/assets.blood`:

- **Display (`--bds-font-display`):** `"Bricolage Grotesque", "Instrument Sans", system-ui, -apple-system, sans-serif` (preloaded)
- **Body (`--bds-font-sans`):** `"Instrument Sans", system-ui, -apple-system, "Helvetica Neue", sans-serif` (preloaded)
- **Telemetry & code (`--bds-font-mono`):** `"Commit Mono", ui-monospace, "SFMono-Regular", Menlo, monospace` (`400`, `500`, `tabular-nums`)
- **Editorial italic (`--bds-font-editorial`):** `"Newsreader", Georgia, "Times New Roman", serif`
- **Fluid scale & safety:** `--bds-type-hero` (`clamp(2.125rem, 5.2vw, 4.5rem)`), 4px spacing grid (`--bds-space-1` to `--bds-space-12`), `--bds-container-max` (`80rem`), `overflow-x: clip`, `min-width: 0` guards for `390px` viewports.
- **Motion:** `--bds-motion-acorn` (`120ms`), `--bds-motion-snappy` (`140ms`), `--bds-motion-tail-flick` (`240ms`), `--bds-motion-sweep` (`360ms`), `--bds-motion-reveal` (`420ms`), with `@media (prefers-reduced-motion: reduce)` collapsing durations to `0.01ms`.

## 3. Shared Layout Shell, Components & `MediaStage`

Implemented in [`src/design/layout.blood`](../src/design/layout.blood), [`src/design/components.blood`](../src/design/components.blood), [`src/design/media_stage.blood`](../src/design/media_stage.blood), and [`src/sites/trust_pages.blood`](../src/sites/trust_pages.blood):

- **Page shell & header:** `<!DOCTYPE html>`, `<html lang="en-AU">`, skip-links (`#main-content`), sticky `<header role="banner">`, responsive `<nav>`, `<main id="main-content" tabindex="-1">`, and `<footer role="contentinfo">`. Note: `render_bds_header()` in `src/sites/trust_pages.blood` currently lists the seven Blood-generator slugs (`pulpcms` and `historybuff` are **Staged (unwired)** in `src/`). Neutral sites (`sightline`, `bloodpool`) use custom headers omitting `jugular`.
- **Cutaway `MediaStage` (`bds.media.render_media_stage`):** Targets `https://cutaway.bordersquirrel.io/<product>/<filename>`. In live code, `is_unrendered_cutaway_film()` marks `jugular/launch-*`, `telltale/launch-*`, and `wireglass/launch-*` as **in production** (`data-film-status="in-production"`), rendering poster plates with disabled playback buttons until final `.webm`, `.mp4`, and `.en-AU.vtt` assets publish. `sightline` and `bloodpool` use poster-only slots.
- **Hero artwork:** Ten staged JPEGs live in `assets/hero/`, including `pulpcms_hero.jpg` and `historybuff_hero.jpg` (`1200x676`). Zero hand-crafted hero SVGs are permitted.
- **Brand motifs:** Minimalist geometric Border-Spiral monogram (`0 0 64 64`), single-curve tail divider (`0 0 240 16`), and 4% obsidian watermark texture.

## 4. Portable Exports

[`src/design/css.blood`](../src/design/css.blood) and [`packages/bordersquirrel_design/src/`](../packages/bordersquirrel_design/src/) export:

- `render_stylesheet()` / `render_full_stylesheet()`: CSS custom properties, base styles, motifs, polish/overflow guards, reduced-motion overrides, and component CSS.
- `export_theme_json(target)`: JSON token bundle encoded with `std.json.encode`.
- `export_blood_hero_theme(target)`: `hero.theme.ThemeDocument` snippet for external `BloodHeroUI v0.2.0` consumers (**Staged / external**: no `hero.*` dep declared in this repo).
- `web_kit.blood` and `native_kit.blood`: Pure zero-FFI adapters in `packages/bordersquirrel_design/src/` (Blood `0.0.26` lockfile).

## 5. Automated QA Gates (Shipped vs Staged)

| Gate | Status | Where Executed |
| --- | --- | --- |
| Landmarks, `<html lang="en-AU">`, single `<h1>`, `alt` + dimensions, `<track kind="captions">`, reduced motion | **Shipped (wired)** | `src/verify/site_qa.blood` (`blood test`) |
| Script hygiene (zero inline handlers, `javascript:` URIs, `eval(`, inline executable `<script>`, foreign `<script src>`) | **Shipped (wired)** | `src/verify/site_qa.blood` (`blood test`) |
| SEO / OpenGraph tags & `< 100 KiB` initial HTML+CSS budget | **Shipped (wired)** | `src/verify/site_qa.blood` (`blood test`) |
| `audit_headers_policy()` (strict `script-src`, COOP/CORP, `wireglass` Ollama isolation, `cutaway` CORP cross-origin) | **Shipped (wired)** | `src/verify/site_qa.blood` (`blood test`) |
| `audit_dist_and_docs()` (`dist/`, `docs/`, `skills/`, `README.md`, legacy tokens, Jugular IP-leak terms, neutrality, SlopTotal `25.0` avg / `35.0` peak) | **Shipped (wired)** | `bds.web.main` (`blood run`) |
| `audit_defined_bds_vars()`, `audit_cwv_static()`, `audit_contrast_and_focus()`, `audit_responsive_css()` | **Shipped (wired in `blood test`)** | `verify_all_sites_full_qa()` in `src/verify/site_qa_tests.blood` (not called by `bds.web.main`) |
| `pulpcms --repo . gate` (`a11y`, `seo`, `lighthouse_min = 90`, `slop_max = 20`) | **Shipped (wired)** | `pulpcms` CLI (all 9 sites) |
| `scripts/verify_live_fleet.py` (`wOF2` integrity, `390x844` overflow, single `<h1>`, console/CSP errors) | **Shipped (wired)** | Post-deploy script (all 9 live domains) |
| Legacy worldbuilding name ban in `find_legacy_tokens()` | **Staged (unwired)** | Not present in `src/verify/site_qa_audit.blood` |

## 6. Verification Commands

```sh
blood check
BLOOD_DB=/tmp/bt-58 blood test
bandage audit
pulpcms --repo . build
pulpcms --repo . gate
python3 scripts/verify_live_fleet.py
```
