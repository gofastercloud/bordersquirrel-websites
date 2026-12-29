# ADR-001: Shared OKLCH Design System and BloodHeroUI v0.2.0 Contract

- **Status:** Accepted
- **Date:** 2026-12-29
- **Scope:** `src/design/`, `packages/bsq_hero_theme/`, `*.bordersquirrel.io`, Jugular WebUI, WASMShark, Pacemaker WebUI

## Context

BorderSquirrel ships five static marketing and studio websites (`bordersquirrel.io`, `jugular.bordersquirrel.io`, `pacemaker.bordersquirrel.io`, `wasmshark.bordersquirrel.io`, `demo.bordersquirrel.io`) alongside interactive pure-Blood WASM islands and sibling desktop/web UIs built with `Porabuild/BloodHeroUI@v0.2.0`.

Without one canonical token contract, colour coordinates, contrast guarantees, typography scales, and brand motifs drift between HTML/CSS static pages and `hero.theme.ThemeDocument` runtime widgets. Perceptual contrast also varies unpredictably when dark-mode accents are tuned in raw sRGB hex instead of OKLCH.

## Decision

1. **Dual-layer single source of truth:**
   - **Static HTML/CSS layer (`src/design/`):** defines canonical D65 OKLCH coordinates (`Oklch`) paired with verified sRGB hex/triplet values (`ColorToken`), fluid `clamp(...)` typography, 4px spacing tokens, motion curves, brand motifs, and CSS/JSON/`HeroTheme` exporters (`src/design/css.blood`).
   - **Interactive runtime layer (`packages/bsq_hero_theme/`):** maps those exact D65 OKLCH coordinates into `hero.core.oklch(L, C, H)` and `hero.theme.ThemeDocument` for `Porabuild/BloodHeroUI@v0.2.0` (`hero.core`, `hero.theme`, `hero`, `ui`, `ui.web`, `color`).
2. **Locked canonical palette (Obsidian Noir, Arterial Crimson, Cherenkov Cyan):**
   - Surfaces: `#07080B` (`oklch(0.135 0.007 269.0)`), `#0B0D12` (`oklch(0.159 0.011 268.0)`), `#11141C` (`oklch(0.192 0.017 268.7)`), `#171B26` (`oklch(0.223 0.022 269.0)`), `#1E2331` (`oklch(0.258 0.027 269.2)`).
   - Borders: `#262D3D` (subtle decorative), `#7B859F` (UI boundary), `#8A94AD` (strong UI boundary).
   - Foreground inks: `#F4F6FA` (primary), `#C9D0DE` (secondary), `#9EA8BC` (muted).
   - Brand accents: `#E11D48` (crimson core), `#BE123C` (action), `#F43F5E` (UI/flatline), `#FF8FA3` (AAA text), `#22D3EE` (Cherenkov cyan core), `#67E8F9` (bright), `#0891B2` (deep).
   - Cardiac telemetry: `#FF8FA3` (systolic), `#A5B4FC` (diastolic), `#22D3EE` (sinus), `#34D399` (pacing), `#FBBF24` (arrhythmia), `#F43F5E` (flatline).
3. **Target secondary accent mapping:**

| Target (`bsq.design.ThemeTarget` / `bsq.hero_theme.BsqTarget`) | Portable Theme ID | Secondary Accent |
| --- | --- | --- |
| `StaticSite` / `Playground` | `bordersquirrel-static-noir` / `bordersquirrel-playground-noir` | Cherenkov Cyan (`#22D3EE`) |
| `JugularWebUi` | `jugular-webui-noir` | Cherenkov Cyan (`#22D3EE`) |
| `WasmSharkHeroUi` / `WasmShark` | `wasmshark-bloodheroui-v020` | Cherenkov Cyan (`#22D3EE`) |
| `PacemakerWebUi` / `Pacemaker` | `pacemaker-webui-noir` | Pacing Green (`#34D399`) |

4. **Automated WCAG contrast gates on both layers:**
   - `bsq.design.audit_contrast_ok()` verifies body text, accent text, and telemetry data meet `>= 7.0:1` (WCAG 2.2 AAA), and UI borders/accents/critical telemetry meet `>= 4.5:1` against `#07080B` and `#11141C`.
   - `bsq.hero_theme.bsq_contrast_ok(theme)` verifies resolved `hero.theme.Theme` primary text `>= 7.0:1` and muted text, border, and focus `>= 4.5:1` on void and surface backgrounds.
5. **Motion safety and brand motif parity:**
   - Both layers share the geometric squirrel monogram (`0 0 24 24`), single-curve tail divider (`0 0 240 16`), and 4% obsidian watermark opacity (`0.04`).
   - Every animated CSS rule carries a `@media (prefers-reduced-motion: reduce)` override; `PortableTheme.reduced_motion_required` stays `true`.
   - Hero artwork uses staged Nano Banana 3 JPEGs in `assets/hero/`; no hand-crafted hero SVGs are permitted.
6. **Lockfile pinning:** `BloodHeroUI` is pinned to `tag: "v0.2.0"` (`9ba142db506c52d034abbe92f3d2b79d4418cfe3`) with BLAKE3 digests in `packages/bsq_hero_theme/package.lock`. `bsq.hero_theme` declares `caps: []`.

## Parity Contract & Drift Prevention

Any token edit must update both `src/design/tokens.blood` and `packages/bsq_hero_theme/src/theme.blood` in the same change set, passing:

- `src/design/tokens_tests.blood` (`audit_contrast_ok()`)
- `packages/bsq_hero_theme/src/theme_tests.blood` (`bsq_contrast_ok()`)

Notice one deliberate distinction in `bsq_contrast_ok()`: `text-muted` (`#9EA8BC`) is gated at `>= 4.5:1` in `bsq.hero_theme` (matching `hero.theme` minimum field/placeholder semantics) and `>= 7.0:1` in `bsq.design` (AAA body-text role). The tighter `>= 7.0:1` check governs the shared value.

## Consequences

- **Positive:** One visual identity across static sites, WASM islands, Jugular WebUI, WASMShark, and Pacemaker; zero npm CSS toolchains; deterministic JSON and `HeroTheme` exports; machine-checked contrast.
- **Negative:** Changing a colour coordinate currently requires updating two Blood files (`tokens.blood` and `theme.blood`) until `bsq.hero_theme` imports a shared generated token constant.
- **Follow-up:** Add a cross-package parity test comparing hex/OKLCH values exported from `bsq.design` against `bsq.hero_theme.bsq_theme_json()`.
