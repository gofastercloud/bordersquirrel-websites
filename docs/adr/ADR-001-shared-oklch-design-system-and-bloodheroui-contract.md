# ADR-001: Shared OKLCH Design System and BloodHeroUI v0.2.0 Contract

- **Status:** Accepted
- **Date:** 2026-12-29
- **Scope:** `src/design/`, `packages/bordersquirrel_design/`, the `BloodHeroUI v0.2.0` theme package, `*.bordersquirrel.io`, Jugular WebUI, Wireglass, Telltale WebUI

## Context

BorderSquirrel ships five static marketing and studio websites (`bordersquirrel.io`, `jugular.bordersquirrel.io`, `telltale.bordersquirrel.io`, `wireglass.bordersquirrel.io`, `cutaway.bordersquirrel.io`) alongside interactive pure-Blood WASM islands and sibling desktop/web UIs built with `Porabuild/BloodHeroUI@v0.2.0`.

Without one canonical token contract, colour coordinates, contrast guarantees, typography scales, and brand motifs drift between HTML/CSS static pages and `hero.theme.ThemeDocument` runtime widgets. Perceptual contrast also varies unpredictably when dark-mode accents are tuned in raw sRGB hex instead of OKLCH.

## Decision

1. **Dual-layer single source of truth:**
   - **Static HTML/CSS layer (`src/design/` and `packages/bordersquirrel_design/`):** defines canonical D65 OKLCH coordinates (`Oklch`) paired with verified sRGB hex/triplet values (`ColorToken`) for both **Ironbark** (warm light editorial paper) and **Obsidian Noir** (deep dark telemetry), fluid `clamp(...)` typography, 4px spacing tokens, motion curves, brand motifs, and CSS/JSON/`HeroTheme` exporters (`src/design/css.blood`).
   - **Interactive runtime layer (`BloodHeroUI v0.2.0` theme package):** maps those exact D65 OKLCH coordinates into `hero.core.oklch(L, C, H)` and `hero.theme.ThemeDocument` for `Porabuild/BloodHeroUI@v0.2.0` (`hero.core`, `hero.theme`, `hero`, `ui`, `ui.web`, `color`).
2. **Locked canonical palettes (Obsidian Noir & Ironbark):**
   - **Obsidian Noir surfaces:** `#07080B` (`oklch(0.135 0.007 269.0)`), `#0B0D12` (`oklch(0.159 0.011 268.0)`), `#11141C` (`oklch(0.192 0.017 268.7)`), `#171B26` (`oklch(0.223 0.022 269.0)`), `#1E2331` (`oklch(0.258 0.027 269.2)`).
   - **Obsidian borders & foregrounds:** borders `#262D3D` (subtle), `#7B859F` (UI), `#8A94AD` (strong); inks `#F4F6FA` (primary), `#C9D0DE` (secondary), `#9EA8BC` (muted).
   - **Ironbark surfaces & inks:** `#F5F1E8` (paper), `#FAF7F0` (cream), `#ECE5D6` (card), `#E2D8C4` (elevated); borders `#C9BFA9` (subtle), `#5E5343` (UI), `#473E31` (strong); inks `#181410` (primary), `#2C251E` (secondary), `#453C32` (muted); accents `#7E2416` (rust core), `#6B1D12` (rust text), `#0F4B36` (eucalyptus text), `#0E4658` (harbour text).
   - **Brand accents:** `#E11D48` (crimson core), `#BE123C` (action), `#F43F5E` (UI/flatline), `#FF8FA3` (AAA text), `#22D3EE` (Cherenkov cyan core), `#67E8F9` (bright), `#0891B2` (deep).
   - **Telemetry:** `#FF8FA3` (systolic), `#A5B4FC` (diastolic), `#22D3EE` (sinus), `#34D399` (pacing), `#FBBF24` (arrhythmia), `#F43F5E` (flatline).
3. **Target secondary accent mapping:**

| Target (`ThemeTarget`) | Portable Theme ID | Secondary Accent |
| --- | --- | --- |
| `StaticSite` / `Playground` | `bordersquirrel-static-noir` / `bordersquirrel-playground-noir` | Cherenkov Cyan (`#22D3EE`) |
| `JugularWebUi` | `jugular-webui-noir` | Cherenkov Cyan (`#22D3EE`) |
| `WireglassHeroUi` | `wireglass-bloodheroui-v020` | Cherenkov Cyan (`#22D3EE`) |
| `TelltaleWebUi` | `telltale-webui-noir` | Pacing Green (`#34D399`) |

4. **Automated WCAG contrast gates on all layers:**
   - `obsidian_contrast_ok()` and `ironbark_contrast_ok()` verify body text, accent text, and telemetry data meet `>= 7.0:1` (WCAG 2.2 AAA), and UI borders/accents/critical telemetry meet `>= 4.5:1` against canonical canvas and card surfaces.
   - The `BloodHeroUI v0.2.0` theme audit verifies resolved `hero.theme.Theme` primary text `>= 7.0:1` and muted text, border, and focus `>= 4.5:1` on void and surface backgrounds.
5. **Motion safety and brand motif parity:**
   - Both layers share the Border-Spiral geometric monogram (`0 0 64 64`), single-curve tail divider (`0 0 240 16`), and 4% obsidian watermark opacity (`0.04`).
   - Every animated CSS rule carries a `@media (prefers-reduced-motion: reduce)` override; `PortableTheme.reduced_motion_required` stays `true`.
   - Hero artwork uses staged Nano Banana 3 JPEGs in `assets/hero/`; no hand-crafted hero SVGs are permitted.
6. **Lockfile pinning:** `BloodHeroUI` is pinned to `tag: "v0.2.0"` (`9ba142db506c52d034abbe92f3d2b79d4418cfe3`) with BLAKE3 digests. The base `bordersquirrel_design` package declares `caps: []` and depends strictly on zero-FFI 1P Blood packages (`color`, `html`, `ui.tokens`).

## Parity Contract & Drift Prevention

Any token edit must update `src/design/tokens.blood`, `packages/bordersquirrel_design/src/tokens.blood`, and the `BloodHeroUI v0.2.0` theme module in the same change set, passing:

- `src/design/tokens_tests.blood` (`audit_contrast_ok()`, `ironbark_contrast_ok()`, `obsidian_contrast_ok()`)
- `packages/bordersquirrel_design/src/tokens_tests.blood`
- The `BloodHeroUI v0.2.0` theme contrast test suite

One deliberate distinction applies to `text-muted` (`#9EA8BC`): it is gated at `>= 4.5:1` in the `BloodHeroUI` theme package (matching `hero.theme` minimum field/placeholder semantics) and `>= 7.0:1` in `src/design/` (AAA body-text role). The tighter `>= 7.0:1` check governs the shared value.

## Consequences

- **Positive:** One visual identity across static sites, WASM islands, Jugular WebUI, Wireglass, and Telltale; zero npm CSS toolchains; deterministic JSON and `HeroTheme` exports; machine-checked contrast across both light and dark polarities.
- **Negative:** Changing a colour coordinate currently requires updating parallel Blood token files until the `BloodHeroUI` adapter imports a shared generated token constant.
- **Follow-up:** Add a cross-package parity test comparing hex/OKLCH values exported from `src/design/` against `packages/bordersquirrel_design/` and the `BloodHeroUI` JSON bundle.
