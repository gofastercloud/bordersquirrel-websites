# Requirements & Quality Gates

Normative functional, accessibility, performance, prose, security, and maintainability requirements for `bordersquirrel-websites` (all nine `*.bordersquirrel.io` properties). Each item states its live wiring status (**Shipped (wired)** vs **Staged (unwired)**).

## 1. Accessibility: WCAG 2.2 AA/AAA

| ID | Requirement | Target | Status & Verification |
| --- | --- | --- | --- |
| A11Y-1 | Body text, accent text, and telemetry contrast on Obsidian Void (`#07080B`) / Card (`#11141C`) and Ironbark paper (`#F5F1E8`) / Card (`#ECE5D6`) | `>= 7.0:1` (WCAG 2.2 AAA) | **Shipped (wired):** `obsidian_contrast_ok()`, `ironbark_contrast_ok()`, `audit_contrast_and_focus()` (`blood test`) |
| A11Y-2 | UI borders, focus indicators, and critical telemetry contrast | `>= 4.5:1` | **Shipped (wired):** `audit_contrast_ok()` (`src/design/tokens_tests.blood` and `packages/bordersquirrel_design/`) |
| A11Y-3 | Semantic HTML5 landmarks and locale | `<!DOCTYPE html>`, `<html lang="en-AU">`, `<header role="banner">`, `<nav>`, `<main id="main-content">`, `<footer role="contentinfo">`, skip link | **Shipped (wired):** `src/verify/site_qa.blood` |
| A11Y-4 | Heading hierarchy | Exactly one `<h1>` per page | **Shipped (wired):** `site_qa.blood` and `scripts/verify_live_fleet.py` |
| A11Y-5 | Images and media | Non-empty `alt` and explicit `width`/`height` on `<img>`; `<track kind="captions">` on `<video>` | **Shipped (wired):** `site_qa.blood` |
| A11Y-6 | Motion safety | `@media (prefers-reduced-motion: reduce)` collapses durations to `0.01ms` | **Shipped (wired):** `site_qa.blood` and `render_reduced_motion_css()` |
| A11Y-7 | Focus visibility & keyboard operation | Visible `:focus-visible` ring (`--bds-focus-ring`); keyboard controls (`Space`, `M`, `C` on media stage) | **Shipped (wired):** `audit_contrast_and_focus()` (`blood test`) |
| A11Y-8 | Narrow mobile viewport (`390x844`) | Zero horizontal overflow (`scrollWidth <= innerWidth`) | **Shipped (wired):** `scripts/verify_live_fleet.py` (headless Chromium CDP) and `audit_responsive_css()` (`blood test`) |

## 2. Performance & Core Web Vitals

| ID | Requirement | Target | Status & Verification |
| --- | --- | --- | --- |
| PERF-1 | Lighthouse score gate (9 sites) | `>= 90` fail-closed (`pulp.toml`); `>= 95` editorial goal | **Shipped (wired):** `pulpcms --repo . gate` (`lighthouse_min = 90`). Hosted Lighthouse CI is **Staged (unwired)**. |
| PERF-2 | Largest Contentful Paint (LCP) | `< 1.0s` target | **Shipped (wired proxy):** `audit_cwv_static()` checks `fetchpriority="high"`, `preload="none"` on video, `defer`/`async`, zero `@import`, `font-display: swap` (`blood test`) |
| PERF-3 | Cumulative Layout Shift (CLS) | `0.0` target | **Shipped (wired):** explicit `width`/`height` checks in `site_qa.blood` |
| PERF-4 | Initial HTML + CSS payload budget | `< 100 KiB` (`102400` bytes) | **Shipped (wired):** `site_qa.blood` |
| PERF-5 | Responsive layout at `390px` | Zero horizontal overflow | **Shipped (wired):** `scripts/verify_live_fleet.py` |
| PERF-6 | Asset caching | `max-age=31536000, immutable` on `/assets/*` (and `/fonts/*` in PulpCMS); `max-age=300` on HTML and manifest | **Shipped (wired):** `sites/*/_headers`, `src/main.blood`, [ADR-002](adr/ADR-002-offline-relative-assets-and-blake3-immutable-caching.md) |
| PERF-7 | Zero heavy JS frameworks | Zero React, Next.js, Vite, or npm; root Blood `0.0.28` (`packages/bordersquirrel_design/` still `0.0.26`) | **Shipped (wired):** `package.blood` inspection |

## 3. Prose, Voice & SlopTotal Budget

All human-facing copy and docs use **Australian English** (`colour`, `analyser`, `authorisation`, `behaviour`, `normalise`, `serialise`, `linearise`, `artefact`, `zeroise`, `licence`). Three distinct SlopTotal thresholds apply:

| ID | Threshold Source | Limit | Status |
| --- | --- | --- | --- |
| VOICE-1 | Editorial target ([SLOPTOTAL_REPORT.md](SLOPTOTAL_REPORT.md)) | `<= 15.0` avg, `<= 25.0` peak | Target guideline |
| VOICE-2 | PulpCMS workspace gate (`pulp.toml`) | `slop_max = 20` | **Shipped (wired):** `pulpcms --repo . gate` |
| VOICE-3 | Blood post-build gate (`src/verify/site_qa_audit.blood`) | `<= 25.0` avg, `<= 35.0` peak | **Shipped (wired):** `bds.web.main` (`blood run`) |
| VOICE-4 | US spelling drift | `0` hits in prose | Checked by `score_sloptotal_prose()` |

## 4. Security & Privacy Requirements

| ID | Requirement | Target | Status & Verification |
| --- | --- | --- | --- |
| SEC-1 | Script execution policy | `script-src 'self'` (plus `'wasm-unsafe-eval'` strictly on `wireglass` in PulpCMS); zero `'unsafe-inline'`, zero `'unsafe-eval'` | **Shipped (wired):** `sites/*/_headers`, `src/main.blood`, `scripts/verify_live_fleet.py` |
| SEC-2 | Style execution policy | `style-src 'self'` | **Shipped (wired)** in PulpCMS `sites/*/_headers`; **Staged (unwired)** in `src/main.blood` and `deploy/cloudflare/_headers` (still `'unsafe-inline'`) |
| SEC-3 | Per-site `connect-src` isolation | `http://127.0.0.1:11434` and `upgrade-insecure-requests` omission strictly on `wireglass` | **Shipped (wired):** `audit_headers_policy()` and `scripts/verify_live_fleet.py` |
| SEC-4 | Cross-origin headers | `COOP: same-origin` and `CORP: same-origin` (`CORP: cross-origin` on `cutaway` media; `ACAO: https://bordersquirrel.io` in PulpCMS) | **Shipped (wired)**. `COEP: require-corp` on `wireglass` is **Staged (unwired)**. |
| SEC-5 | Supply-chain pinning | Commit SHA + `blake3:` digests in lockfiles | **Shipped (wired):** `package.lock` (`v0.0.28`), `packages/bordersquirrel_design/package.lock` (`v0.0.26`) |
| SEC-6 | Zero-egress packet inspection | `wireglass` never uploads PCAP bytes or `SSLKEYLOGFILE` material | **Shipped (wired)** header boundary; client WASM runtime is external (`gofastercloud/wireglass`) |
| SEC-7 | SEO, OpenGraph, and JSON-LD escaping | Required meta tags + script-safe JSON-LD escaping | **Shipped (wired):** `site_qa.blood`, `encode_json_ld_string()`, `escape_json_ld_script()` |
| SEC-8 | Nine-site neutrality & public boundaries | `sightline` / `bloodpool` omit `jugular`; `jugular` blocks internal mechanism terms | **Shipped (wired):** `src/verify/site_qa_audit.blood` |

## 5. Maintainability & Measured LOC

| ID | Requirement | Target | Current Verified State |
| --- | --- | --- | --- |
| MAINT-1 | Production file length | `<= 600` non-blank LOC hard ceiling (`<= 450` preferred) | All `src/sites/*.blood` files pass: `jugular.blood` (`275`), `telltale.blood` (`314`), `wireglass.blood` (`349`), `cutaway.blood` (`365`), `hub.blood` (`378`), `sightline.blood` (`395`), `bloodpool.blood` (`397`), `trust_pages.blood` (`448`) |
| MAINT-2 | Cognitive complexity | `<= 25` per function | **Shipped (wired):** `bandage.toml` (`[complexity] max = 25`) |
| MAINT-3 | Zero dead/duplicate code | `bandage audit` exits `0` | **Shipped (wired):** `unused-variant`, `duplicate-function`, `new-access` set to `"error"` |
| MAINT-4 | Deterministic tests | Zero wall-clock sleeps in tests | Test files `<= 800` non-blank LOC with zero `pub` items |
| MAINT-5 | Cross-layer parity (`src/design/`, `packages/bordersquirrel_design/`, `design/tokens.toml`) | Identical semantic tokens across tools | **Partial:** `packages/bordersquirrel_design/` still targets Blood `0.0.26`; `design/tokens.toml` uses `#991136` vs `#BE123C` in `src/design/tokens.blood` |
| MAINT-6 | No hand-crafted hero SVGs | Staged JPEGs in `assets/hero/` only | All 10 hero plates staged in `assets/hero/` (including `pulpcms_hero.jpg`, `historybuff_hero.jpg`) |

## 6. Verification Checklist

```sh
blood check
BLOOD_DB=/tmp/bt-58 blood test
bandage audit
pulpcms --repo . build
pulpcms --repo . gate
python3 scripts/verify_live_fleet.py
```

Note: `pulpcms --repo . verify-live` is also supported by the installed `pulpcms 0.1.0` binary and forms part of the mandatory release checklist in [../AGENTS.md](../AGENTS.md).
