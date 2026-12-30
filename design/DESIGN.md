---
name: bordersquirrel-obsidian-noir
summary: Canonical BorderSquirrel Design System (BDS) extracted from src/design/tokens.blood for PulpCMS v0.1.0 sites.
tone: industrial-noir
palette: obsidian-crimson-cyan
font_heading: "Bricolage Grotesque", "Instrument Sans", system-ui, -apple-system, sans-serif
font_body: "Instrument Sans", system-ui, -apple-system, "Helvetica Neue", sans-serif
components: [header, hero, media-stage, terminal, benchmark-strip, bento-grid, prose, footer]
---
# Bordersquirrel Design System (BDS)

This specification defines the canonical design tokens and accessibility rules for all nine public `*.bordersquirrel.io` sites (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`, `pulpcms`, and `historybuff`). All token values are extracted directly from `src/design/tokens.blood` (pure Blood `0.0.26`) and mirrored in `design/tokens.toml`.

All prose, interface copy, and documentation use Australian English (`colour`, `analyser`, `linearises`, `serialisation`, `customise`).

## 1. Colour Palette

Default sites render in the Obsidian Noir polarity rooted at `#07080B`. Dual OKLCH and sRGB hex values are kept together so CSS custom properties and `BloodHeroUI v0.2.0` themes stay aligned.

### Obsidian Noir Surfaces, Borders, and Text

| Token | CSS Variable | OKLCH | Hex | Role | vs Void (`#07080B`) | vs Card (`#11141C`) |
| --- | --- | --- | --- | --- | --- | --- |
| `obsidian-void` | `--bds-surface-void` | `oklch(0.135 0.007 269.0)` | `#07080B` | Primary canvas | N/A | N/A |
| `obsidian-base` | `--bds-surface-base` | `oklch(0.159 0.011 268.0)` | `#0B0D12` | Headers and footers | N/A | N/A |
| `obsidian-surface` | `--bds-surface-card` | `oklch(0.192 0.017 268.7)` | `#11141C` | Cards and panels | N/A | N/A |
| `obsidian-elevated` | `--bds-surface-elevated` | `oklch(0.223 0.022 269.0)` | `#171B26` | Interactive controls | N/A | N/A |
| `obsidian-overlay` | `--bds-surface-overlay` | `oklch(0.258 0.027 269.2)` | `#1E2331` | Overlays | N/A | N/A |
| `border-subtle` | `--bds-border-subtle` | `oklch(0.298 0.031 266.2)` | `#262D3D` | Decorative dividers | Decorative | Decorative |
| `border-ui` | `--bds-border-ui` | `oklch(0.618 0.041 268.6)` | `#7B859F` | UI boundaries | `5.43:1` (AA) | `5.00:1` (AA) |
| `border-strong` | `--bds-border-strong` | `oklch(0.667 0.039 268.1)` | `#8A94AD` | High-emphasis borders | `6.60:1` (AA) | `6.07:1` (AA) |
| `text-primary` | `--bds-text-primary` | `oklch(0.973 0.006 264.5)` | `#F4F6FA` | Primary body copy | `18.51:1` (AAA) | `17.02:1` (AAA) |
| `text-secondary` | `--bds-text-secondary` | `oklch(0.856 0.021 264.5)` | `#C9D0DE` | Supporting copy | `12.93:1` (AAA) | `11.89:1` (AAA) |
| `text-muted` | `--bds-text-muted` | `oklch(0.730 0.031 264.4)` | `#9EA8BC` | Captions and metadata | `8.37:1` (AAA) | `7.70:1` (AAA) |

### Arterial Crimson and Cherenkov Cyan Accents

| Token | CSS Variable | OKLCH | Hex | Role | Contrast Note |
| --- | --- | --- | --- | --- | --- |
| `crimson-core` | `--bds-crimson-core` | `oklch(0.586 0.222 17.6)` | `#E11D48` | Brand fill and emblem | Brand accent; avoid small text |
| `crimson-action` | `--bds-crimson-action` | `oklch(0.514 0.198 16.9)` | `#BE123C` | Primary button fill | `5.81:1` (AA) with `#F4F6FA` |
| `crimson-ui` | `--bds-crimson-ui` | `oklch(0.645 0.215 16.4)` | `#F43F5E` | Active borders and alerts | `5.45:1` void, `5.01:1` card |
| `crimson-text` | `--bds-crimson-text` | `oklch(0.775 0.136 9.3)` | `#FF8FA3` | Crimson text on dark | `9.26:1` void, `8.51:1` card (AAA) |
| `crimson-deep` | `--bds-crimson-deep` | `oklch(0.455 0.171 13.7)` | `#9F1239` | Pressed or deep brand fill | `7.41:1` (AAA) with `#F4F6FA` |
| `cyan-core` | `--bds-cyan-core` | `oklch(0.797 0.134 211.5)` | `#22D3EE` | Links and focus ring | `11.08:1` void, `10.19:1` card (AAA) |
| `cyan-bright` | `--bds-cyan-bright` | `oklch(0.865 0.115 207.1)` | `#67E8F9` | Highlight text | `13.82:1` void, `12.70:1` card (AAA) |
| `cyan-deep` | `--bds-cyan-deep` | `oklch(0.609 0.111 221.7)` | `#0891B2` | Secondary UI border | `5.44:1` void, `5.00:1` card (AA) |

### Telemetry Palette

Used for Telltale metrics, Jugular pipeline states, and Wireglass traces.

| Token | CSS Variable | OKLCH | Hex | Role | vs Void | vs Card |
| --- | --- | --- | --- | --- | --- | --- |
| `telemetry-systolic` | `--bds-tel-systolic` | `oklch(0.775 0.136 9.3)` | `#FF8FA3` | `telemetry-data` | `9.26:1` (AAA) | `8.51:1` (AAA) |
| `telemetry-diastolic` | `--bds-tel-diastolic` | `oklch(0.785 0.104 274.7)` | `#A5B4FC` | `telemetry-data` | `10.05:1` (AAA) | `9.23:1` (AAA) |
| `telemetry-sinus` | `--bds-tel-sinus` | `oklch(0.797 0.134 211.5)` | `#22D3EE` | `telemetry-data` | `11.08:1` (AAA) | `10.19:1` (AAA) |
| `telemetry-pacing` | `--bds-tel-pacing` | `oklch(0.773 0.153 163.2)` | `#34D399` | `telemetry-data` | `10.42:1` (AAA) | `9.58:1` (AAA) |
| `telemetry-arrhythmia` | `--bds-tel-arrhythmia` | `oklch(0.837 0.164 84.4)` | `#FBBF24` | `telemetry-data` | `12.00:1` (AAA) | `11.03:1` (AAA) |
| `telemetry-flatline` | `--bds-tel-flatline` | `oklch(0.645 0.215 16.4)` | `#F43F5E` | `telemetry-critical` | `5.45:1` (AA) | `5.01:1` (AA) |

### Ironbark Editorial Polarity

An optional light editorial polarity is defined under `[data-bds-theme="ironbark"]` in `design/tokens.toml` (`[palettes.ironbark.*]`). It anchors on warm paper (`#F5F1E8`) and card (`#ECE5D6`), passing WCAG AAA for primary, secondary, muted, rust, eucalyptus, harbour, and timber text, and passing `>= 4.5:1` for UI borders and brass accents.

## 2. Typography

All fonts are self-hosted WOFF2 assets under `assets/fonts/` and content-addressed with BLAKE3 during builds.

- Display (`--bds-font-display`): `"Bricolage Grotesque", "Instrument Sans", system-ui, -apple-system, sans-serif`
- Body (`--bds-font-sans`): `"Instrument Sans", system-ui, -apple-system, "Helvetica Neue", sans-serif`
- Mono (`--bds-font-mono`): `"Commit Mono", ui-monospace, "SFMono-Regular", Menlo, monospace`
- Editorial italic (`--bds-font-editorial`): `"Newsreader", Georgia, "Times New Roman", serif`

| Token | CSS Variable | Family Variable | Size | Line Height | Tracking | Weight | Tabular Numerals |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `display-hero` | `--bds-type-hero` | `var(--bds-font-sans)` | `clamp(2.125rem, 5.2vw, 4.5rem)` | `1.06` | `-0.032em` | `650` | No |
| `display-section` | `--bds-type-section` | `var(--bds-font-sans)` | `clamp(1.625rem, 3.2vw, 2.75rem)` | `1.1` | `-0.024em` | `600` | No |
| `heading` | `--bds-type-heading` | `var(--bds-font-sans)` | `clamp(1.25rem, 2vw, 1.625rem)` | `1.2` | `-0.015em` | `600` | No |
| `body` | `--bds-type-body` | `var(--bds-font-sans)` | `clamp(1rem, 1.05vw, 1.125rem)` | `1.6` | `0em` | `400` | No |
| `label-ui` | `--bds-type-label` | `var(--bds-font-mono)` | `0.8125rem` | `1.35` | `0.06em` | `500` | Yes |
| `telemetry` | `--bds-type-telemetry` | `var(--bds-font-mono)` | `clamp(1.125rem, 1.8vw, 1.5rem)` | `1.1` | `-0.02em` | `600` | Yes |
| `micro` | `--bds-type-micro` | `var(--bds-font-mono)` | `0.75rem` | `1.3` | `0.08em` | `500` | Yes |

Use `font-variant-numeric: tabular-nums` on every code block, metric readout, label, and table column containing figures.

## 3. Spacing, Layout, and Radii

Spacing follows a strict 4px architectural grid with fluid gutters and vertical section rhythm.

| Token | CSS Variable | Value |
| --- | --- | --- |
| `space-1` | `--bds-space-1` | `0.25rem` |
| `space-2` | `--bds-space-2` | `0.5rem` |
| `space-3` | `--bds-space-3` | `0.75rem` |
| `space-4` | `--bds-space-4` | `1rem` |
| `space-6` | `--bds-space-6` | `1.5rem` |
| `space-8` | `--bds-space-8` | `2rem` |
| `space-12` | `--bds-space-12` | `3rem` |
| `gutter` | `--bds-gutter` | `clamp(1rem, 3vw, 2.5rem)` |
| `section-y` | `--bds-section-y` | `clamp(3rem, 7vw, 6.5rem)` |
| `container-max` | `--bds-container-max` | `80rem` |
| `radius-xs` | `--bds-radius-xs` | `0.25rem` |
| `radius-sm` | `--bds-radius-sm` | `0.5rem` |
| `radius-md` | `--bds-radius-md` | `0.875rem` |
| `radius-pill` | `--bds-radius-pill` | `9999px` |

Guard 390px mobile viewports with `overflow-x: clip` on `html` and `body`, `min-width: 0` on flex and grid children, `max-width: 100%` on media elements, and single-row horizontal scroll-snap for the site switcher.

## 4. Motion

Every interactive transition uses a named cubic-bezier curve paired with an explicit zero-duration reduced-motion fallback.

| Token | CSS Variable | Duration | Curve | Reduced Duration |
| --- | --- | --- | --- | --- |
| `snappy` | `--bds-motion-snappy` | `140ms` | `cubic-bezier(0.22, 1, 0.36, 1)` | `0ms` |
| `tail-flick` | `--bds-motion-tail-flick` | `240ms` | `cubic-bezier(0.34, 1.56, 0.64, 1)` | `0ms` |
| `acorn-press` | `--bds-motion-acorn` | `120ms` | `cubic-bezier(0.2, 0.8, 0.2, 1)` | `0ms` |
| `telemetry-sweep` | `--bds-motion-sweep` | `360ms` | `cubic-bezier(0.16, 1, 0.3, 1)` | `0ms` |
| `panel-reveal` | `--bds-motion-reveal` | `420ms` | `cubic-bezier(0.19, 1, 0.22, 1)` | `0ms` |

Place `@media (prefers-reduced-motion: reduce)` last in the cascade. Collapse animation and transition durations to `0.01ms`, force `scroll-behavior: auto`, and disable hover transforms.

## 5. WCAG AA and AAA Rules

Every PulpCMS build and pure-Blood site check enforces these accessibility invariants:

1. **Body text, accent text, and telemetry data (`>= 7.0:1`, WCAG AAA):** Test every `body-text`, `accent-text`, and `telemetry-data` token against both `#07080B` and `#11141C` (and against `#F5F1E8` and `#ECE5D6` for Ironbark).
2. **UI borders, UI accents, and critical telemetry (`>= 4.5:1`, WCAG AA):** Ensure `border-ui`, `border-strong`, `crimson-ui`, `cyan-deep`, and `telemetry-flatline` meet or exceed `4.5:1` on both primary canvas and card surfaces.
3. **Action button fills (`>= 4.5:1` AA, `>= 7.0:1` AAA option):** Pair primary button ink `#F4F6FA` with `crimson-action` (`#BE123C`, `5.81:1`) rather than `crimson-core` (`#E11D48`, `4.34:1`). Use `crimson-deep` (`#9F1239`, `7.41:1`) where AAA button contrast is required.
4. **Keyboard focus:** Every interactive element displays a high-contrast two-ring `:focus-visible` indicator (`0 0 0 2px` canvas gap plus `0 0 0 4px` `#22D3EE` ring in Obsidian, `#0E4658` in Ironbark).
5. **Landmarks and document language:** Set `<html lang="en-AU">`, provide skip links targeting `#main-content`, keep exactly one `<h1>` per page, and use `<header role="banner">`, `<nav>`, `<main id="main-content" tabindex="-1">`, and `<footer role="contentinfo">`.
6. **Media and graphics:** Require non-empty `alt` text and explicit `width` and `height` on every `<img>`. Pair every `<video>` with `<track kind="captions" srclang="en-AU" default>`. Escape all SVG attributes and mark empty-label SVGs with `aria-hidden="true" focusable="false"`.
7. **Reduced motion and zoom safety:** Keep viewport pinch-to-zoom enabled (never set `user-scalable=no` or `maximum-scale=1`). Respect `prefers-reduced-motion: reduce` across CSS and `BloodHeroUI v0.2.0` surfaces.
8. **Strict CSP:** Emit zero inline event handlers, zero `javascript:` URIs, and zero inline executable scripts. Serve all fonts, scripts, and styles from same-origin content-addressed assets.

## 6. Brand Motifs and Portable Themes

Use subtle geometric motifs rather than cartoon illustrations or hand-drawn hero SVGs:

- Border-Spiral monogram viewBox: `0 0 64 64`
- Tail divider viewBox: `0 0 240 16`, path: `M0 12h104c10 0 12-9 20-9s10 9 20 9h96`
- Obsidian watermark opacity: `0.04` on a `192px` tile
- Subtle hover limits: `2.0deg` tail flick and `-1px` lift

Portable consumer descriptors share `#07080B`, `#11141C`, `#171B26`, `#F4F6FA`, `#C9D0DE`, `#9EA8BC`, `#7B859F`, `#E11D48`, and focus ring `#22D3EE`. `TelltaleWebUi` overrides the secondary accent to `#34D399` (`telemetry-pacing`), while `StaticSite`, `JugularWebUi`, and `WireglassHeroUi` retain `#22D3EE` (`cyan-core`).

## 7. Mandatory PulpCMS Release Process & QA Checklist

Every release to Cloudflare Workers Static Assets must pass the four-stage fail-closed pipeline below. Stop on the first non-zero exit code; never deploy past a failing gate or skip post-deploy verification.

```text
pulpcms --repo . build
  -> pulpcms --repo . gate          (fail-closed: a11y, SEO, Lighthouse >= 90, SlopTotal <= 20)
  -> wrangler deploy                (per-site deploy/cloudflare/wrangler.<slug>.jsonc)
  -> pulpcms --repo . verify-live   (when supported) + python3 scripts/verify_live_fleet.py
```

### Nine-Site Release Fleet

| Slug | Live URL | Wrangler Config | Special Header Policy |
| --- | --- | --- | --- |
| `hub` | `https://bordersquirrel.io/` | `deploy/cloudflare/wrangler.hub.jsonc` | Strict baseline (`script-src 'self'`, `connect-src 'self'`) |
| `jugular` | `https://jugular.bordersquirrel.io/` | `deploy/cloudflare/wrangler.jugular.jsonc` | Strict baseline |
| `telltale` | `https://telltale.bordersquirrel.io/` | `deploy/cloudflare/wrangler.telltale.jsonc` | Strict baseline |
| `wireglass` | `https://wireglass.bordersquirrel.io/` | `deploy/cloudflare/wrangler.wireglass.jsonc` | Permits `'wasm-unsafe-eval'` and `connect-src 'self' http://127.0.0.1:11434` |
| `cutaway` | `https://cutaway.bordersquirrel.io/` | `deploy/cloudflare/wrangler.cutaway.jsonc` | `Cross-Origin-Resource-Policy: cross-origin` on `/*.webm`, `/*.mp4`, `/*.vtt` |
| `sightline` | `https://sightline.bordersquirrel.io/` | `deploy/cloudflare/wrangler.sightline.jsonc` | Strict baseline |
| `bloodpool` | `https://bloodpool.bordersquirrel.io/` | `deploy/cloudflare/wrangler.bloodpool.jsonc` | Strict baseline |
| `pulpcms` | `https://pulpcms.bordersquirrel.io/` | `deploy/cloudflare/wrangler.pulpcms.jsonc` | Strict baseline |
| `historybuff` | `https://historybuff.bordersquirrel.io/` | `deploy/cloudflare/wrangler.historybuff.jsonc` | Strict baseline |

### Post-Deploy Acceptance Criteria (`scripts/verify_live_fleet.py`)

`python3 scripts/verify_live_fleet.py` uses Python 3 standard library modules and a local headless Chromium instance over loopback CDP (no npm or Playwright dependencies). Every domain must satisfy:

1. **HTTP and security headers:** HTTP `200` on `/`, `Content-Security-Policy` (`script-src 'self'` without `'unsafe-inline'` or `'unsafe-eval'`, `font-src 'self'`, `object-src 'none'`, `frame-ancestors 'none'`), `Strict-Transport-Security` (`max-age >= 31536000`), `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy`, `Permissions-Policy`, `Cross-Origin-Opener-Policy: same-origin`, and `Cross-Origin-Resource-Policy: same-origin`. `http://127.0.0.1:11434` and `'wasm-unsafe-eval'` are permitted on `wireglass` only.
2. **Self-hosted WOFF2 fonts:** Every same-origin `@font-face` WOFF2 URL referenced by HTML or stylesheets returns HTTP `200` with valid `wOF2` magic bytes, and `document.fonts` reports zero failed loads after `document.fonts.ready`. Any core family (`Bricolage Grotesque`, `Instrument Sans`, `Commit Mono`) actively rendered in the page must report `status === "loaded"`.
3. **390px mobile layout (`390x844`, mobile emulation):** Zero horizontal overflow (`document.documentElement.scrollWidth <= window.innerWidth`), `<html lang="en-AU">`, exactly one `<h1>`, and zero broken `<img>` elements (`complete && naturalWidth > 0`).
4. **Runtime console and CSP integrity:** Zero `console.error` calls, zero uncaught exceptions (`Runtime.exceptionThrown`), zero `securitypolicyviolation` events, zero error-level `Log` entries, and zero unexpected failed network requests (`status >= 400` or `loadingFailed`).

### Release Sign-Off Checklist

- [ ] `blood check`, `blood test`, and `bandage audit` exit `0`
- [ ] `pulpcms --repo . build` exits `0` for all nine sites in `pulp.toml`
- [ ] `pulpcms --repo . gate` exits `0` (fail-closed; no waived thresholds)
- [ ] `wrangler deploy --config deploy/cloudflare/wrangler.<slug>.jsonc` succeeds for affected/all nine sites
- [ ] `pulpcms --repo . verify-live` exits `0` (on PulpCMS releases providing `verify-live`)
- [ ] `python3 scripts/verify_live_fleet.py` exits `0` across all nine domains (or note if an older `pulpcms` binary lacks `verify-live`, in which case `scripts/verify_live_fleet.py` is the mandatory live gate)
- [ ] Copy, captions, and docs follow Australian English spelling
