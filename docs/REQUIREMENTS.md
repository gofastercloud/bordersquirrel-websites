# Requirements & Quality Gates

Normative functional, accessibility, performance, voice, security, and maintainability requirements for `bordersquirrel-websites` (`*.bordersquirrel.io`). Every requirement maps to an automated test or documented audit command.

## 1. Accessibility: WCAG 2.2 AA/AAA

| ID | Requirement | Target | Verification |
| --- | --- | --- | --- |
| A11Y-1 | Body text, accent text, and telemetry data contrast against Obsidian Void (`#07080B`) and Obsidian Card (`#11141C`), plus Ironbark paper (`#F5F1E8`) and card (`#ECE5D6`) | `>= 7.0:1` (WCAG 2.2 AAA) | `audit_contrast_ok()`, `ironbark_contrast_ok()`, and `obsidian_contrast_ok()` in `src/design/tokens_tests.blood` and `packages/bordersquirrel_design/` |
| A11Y-2 | UI borders, focus indicators, and critical telemetry contrast against both canvas and card surfaces | `>= 4.5:1` (exceeds WCAG 2.2 AA `3:1` non-text minimum) | `audit_contrast_ok()` and `packages/bordersquirrel_design/` |
| A11Y-3 | Semantic HTML5 landmarks and locale | `<!DOCTYPE html>`, `<html lang="en-AU">`, `<header role="banner">`, `<nav>`, `<main id="main-content">`, `<footer role="contentinfo">`, skip link to `#main-content` | `src/verify/site_qa.blood` |
| A11Y-4 | Heading hierarchy | Exactly one `<h1>` per page; no skipped semantic heading levels | `site_qa.blood` (`h1_count == 1`) |
| A11Y-5 | Images and media | Non-empty `alt` on every `<img>`; explicit `width` and `height` attributes; `<track kind="captions">` on every `<video>` | `site_qa.blood` |
| A11Y-6 | Motion safety | `@media (prefers-reduced-motion: reduce)` collapses animations/transitions to `0.01ms` and removes hover transforms | `site_qa.blood` and `render_reduced_motion_css()` |
| A11Y-7 | Keyboard navigation and focus visibility | Visible `:focus-visible` ring (`--bds-focus-ring`), never hidden under sticky headers (WCAG 2.2 Focus Not Obscured); operable controls via keyboard (`Space`/`M`/`C` for video stage) | Manual/browser audit + CSS check |
| A11Y-8 | Target size and mobile viewport | Interactive targets meet WCAG 2.2 minimum (`>= 24x24` CSS px, `>= 44x44` preferred for primary touch actions) with zero horizontal overflow at `390px` viewport width | Browser audit at `390x844` |

## 2. Performance & Core Web Vitals

| ID | Requirement | Target | Verification |
| --- | --- | --- | --- |
| PERF-1 | Lighthouse scores (Performance, Accessibility, Best Practices, SEO) across all five sites | `>= 95` (stretch `100`) on mobile and desktop | Lighthouse CI / headless Chromium pass before deploy |
| PERF-2 | Largest Contentful Paint (LCP) | `< 1.0s` | Static pre-rendered HTML, staged poster JPEGs, lazy `<video preload="none">`, preloaded WOFF2 display/body fonts |
| PERF-3 | Cumulative Layout Shift (CLS) | `0.0` | Explicit `width`/`height` on all `<img>` and `<video>` elements (`site_qa.blood`) |
| PERF-4 | Initial HTML + CSS payload budget | `< 100 KiB` (`102400` bytes) per site page | `site_qa.blood` (`bytes_total < budget_bytes`) |
| PERF-5 | Responsive layout at narrow mobile width | Zero horizontal overflow (`scrollWidth <= innerWidth`) at `390px` | Browser / Playwright check at `390px` |
| PERF-6 | Asset caching | Immutable `max-age=31536000` for BLAKE3-hashed static assets under `./assets/`; `max-age=300` for `index.html`, `404.html`, and `asset-manifest.json` | `deploy/cloudflare/_headers` + [ADR-002](adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md) |
| PERF-7 | Zero heavy JS frameworks | Zero React, Next.js, Vite, or npm runtime bundles; pure Blood `0.0.25` + minimal WASM islands | `package.blood` inspection |

## 3. Prose, Voice & SlopTotal Budget

All human-facing copy, READMEs, ADRs, SDRs, and governance documents use **Australian English** (`colour`, `analyser`, `authorisation`, `behaviour`, `normalise`, `serialise`, `linearise`, `artefact`, `programme` only for non-software contexts).

| ID | Requirement | Target | Notes |
| --- | --- | --- | --- |
| VOICE-1 | SlopTotal average score across sites and docs | `<= 15.0` | Budget tracked in [SLOPTOTAL_REPORT.md](SLOPTOTAL_REPORT.md) |
| VOICE-2 | SlopTotal peak score on any single page or doc | `<= 25.0` (hard report ceiling `<= 35.0`) | Verified across sites and repository documentation |
| VOICE-3 | US spelling drift | `0` hits | Checked across prose, metadata, and docs |
| VOICE-4 | AI clichés, filler hedges, and em-dash noise | `0` avoidable hits | Prefer plain nouns, verbs, colons, and full stops |

## 4. Security & Privacy Requirements

| ID | Requirement | Target | Verification |
| --- | --- | --- | --- |
| SEC-1 | Script execution policy | `script-src 'self'`; zero `'unsafe-inline'`, zero `'unsafe-eval'`, zero inline event handlers, zero `javascript:` URIs | `site_qa.blood` + [SDR-001](sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md) |
| SEC-2 | Style policy | Target `style-src 'self'` with hashed external CSS (currently `style-src 'self' 'unsafe-inline'` during migration) | [SDR-001](sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md) |
| SEC-3 | Per-site `connect-src` isolation | `http://127.0.0.1:11434` (and `upgrade-insecure-requests` omission) permitted on `wireglass.bordersquirrel.io` only; all other sites restricted to `'self'` | `audit_headers_policy()` in `site_qa.blood` |
| SEC-4 | Cross-origin isolation headers | `COOP: same-origin` and `CORP: same-origin` on HTML/JS/WASM (`cross-origin` on public media served by `cutaway.bordersquirrel.io`) | `audit_headers_policy()` in `site_qa.blood` |
| SEC-5 | Supply-chain pinning | All dependencies pinned by commit SHA and `blake3:` digest in lockfiles | `package.lock`, `packages/bordersquirrel_design/package.lock` |
| SEC-6 | Zero-egress packet inspection | `wireglass` never uploads PCAP bytes or `SSLKEYLOGFILE` material to remote hosts or persistent browser storage | Code review + CSP `connect-src` |
| SEC-7 | SEO and OpenGraph integrity | `<title>`, `description`, `viewport`, `canonical`, `og:*`, and `twitter:card` present on every page | `site_qa.blood` |

## 5. Maintainability & Code Quality Limits

| ID | Requirement | Target | Current Repository Note |
| --- | --- | --- | --- |
| MAINT-1 | Production file length (governance target) | `<= 450` non-blank LOC per file | Hard merge ceiling in `AGENTS.md` is `<= 600` LOC. Current site modules are all under `400` total lines: `cutaway.blood` (`386`), `wireglass.blood` (`385`), `hub.blood` (`342`), `telltale.blood` (`295`), `jugular.blood` (`287`) |
| MAINT-2 | Cognitive complexity | `<= 25` per function | Enforced by `bandage.toml` (`[complexity] max = 25`) |
| MAINT-3 | Zero dead/duplicate code | `bandage audit` exits with 0 errors | `unused-variant`, `duplicate-function`, and `new-access` are set to `"error"` |
| MAINT-4 | Deterministic tests | Zero wall-clock sleeps in tests | Code review across `*_tests.blood` |
| MAINT-5 | Shared design token single source of truth | `src/design/` and `packages/bordersquirrel_design/` emit identical OKLCH/hex values and contrast rules | [ADR-001](adr/ADR-001-shared-oklch-design-system-and-bloodheroui-contract.md) |
| MAINT-6 | No hand-crafted SVG hero artwork | Staged Nano Banana 3 JPEGs in `assets/hero/` only; inline SVGs limited to geometric Border-Spiral monogram (`64x64`) and tail divider (`240x16`) | Asset and template review |

## 6. Verification Checklist

```sh
blood check
BLOOD_DB=/tmp/bt-30 blood test
bandage audit
```

Pre-deploy verification adds headless browser checks for `390px` overflow, Lighthouse `>= 95`, and live response-header validation against [SDR-001](sdr/SDR-001-strict-csp-zero-inline-js-and-per-site-connect-src.md).
