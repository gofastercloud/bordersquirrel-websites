# Contributing to BorderSquirrel Websites & BDS

Thank you for contributing to `bordersquirrel-websites` and the shared **BorderSquirrel Design System (BDS)**.

This repository manages all nine `*.bordersquirrel.io` properties (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`, `pulpcms`, `historybuff`) with **PulpCMS** (`pulp.toml`) and **Blood 0.0.28** (`package.blood`), with zero React, Next.js, Vite, or npm dependencies.

Start with [QUICKSTART.md](QUICKSTART.md) for local commands.

## 1. Repository Layout

| Path | Responsibility |
| --- | --- |
| `pulp.toml` | Nine-site PulpCMS workspace definition, gates, robots policy, and security contact |
| `sites/<slug>/` | Content Markdown, per-site `_headers`, media manifests, and staged assets for all nine sites |
| `design/` | PulpCMS theme subset (`tokens.toml`, `custom.css`, `DESIGN.md`) |
| `src/main.blood` | Seven-site pure-Blood generator CLI, BLAKE3 asset/bundle extraction, crawler files, and `_headers` |
| `src/site_meta.blood` | Seven-site `llms.txt` and RFC 9116 `.well-known/security.txt` emitters |
| `src/design/` | Site tokens, CSS emission, page shell, shared components, and `MediaStage` |
| `src/sites/` | Seven site modules, `trust_pages.blood`, `github_releases_gen.blood`, and paired `*_tests.blood` |
| `src/verify/` | Automated HTML/a11y/CSP QA checks and recursive post-build audit |
| `packages/bordersquirrel_design/` | Zero-FFI pure 1P BDS package (`caps: []`, currently pinned to Blood `0.0.26`) |
| `scripts/` | `verify_live_fleet.py` (9-site live verifier) and `sync_github_releases.py` (5-repo MIT sync) |
| `assets/` | Staged hero artwork (`assets/hero/`) and self-hosted WOFF2 fonts (`assets/fonts/`) |
| `deploy/cloudflare/` | Nine Wrangler Static Assets configs (`wrangler.<slug>.jsonc`) and baseline `_headers` |
| `docs/` | Design reference, requirements, threat model, ADRs, SDR, and SlopTotal report |

See [ARCHITECTURE.md](ARCHITECTURE.md) for the dual build pipeline and Shipped vs Staged status.

## 2. Prerequisites

- **Blood `0.0.28`** (`blood --version`)
- **Bandage `0.2.0` or newer** (`bandage --version`)
- **PulpCMS** (`pulpcms --version`; installed workspace binary reports `0.1.0`)
- **Python 3** (local preview and `scripts/*.py`)
- **Wrangler** (optional, for Cloudflare Workers Static Assets preview and deploy)

Optional pre-push hook:

```sh
git config core.hooksPath .githooks
```

## 3. Code, Copy & Boundary Rules

### Code & Tests

- **Pure Blood only:** Zero Node, npm, React, Next.js, Vite, or unpinned dependencies. Keep `package.lock` (Blood `0.0.28`) and `packages/bordersquirrel_design/package.lock` (currently `0.0.26`) pinned by Git commit SHA and `blake3:` digest.
- **Complexity & size:** Respect [bandage.toml](bandage.toml) (`unused-variant = "error"`, `duplicate-function = "error"`, `new-access = "error"`, cognitive complexity `<= 25`). Production files must stay `<= 600` non-blank LOC; test files must stay `<= 800` non-blank LOC with zero `pub` items.
- **Deterministic tests:** Pair code changes with focused `*_tests.blood` coverage. Zero wall-clock sleeps or elapsed-duration assertions in unit tests.
- **Hero artwork:** Use staged imagery under `assets/hero/` (or `sites/<slug>/assets/hero/`). No hand-crafted SVGs for hero art.

### Copy, Accessibility & Privacy

- **Australian English:** Use Australian spelling in prose, copy, captions, and docs (`colour`, `licence`, `analyse`, `analyser`, `behaviour`, `artefact`, `summarise`, `prioritise`, `visualise`, `optimise`, `zeroise`).
- **Plain prose & SlopTotal:** Keep copy direct and free of hype words, filler hedges, and em-dashes. Three thresholds apply: `site_qa_audit.blood` enforces `<= 25.0` average / `<= 35.0` peak during `blood run`; `pulp.toml` sets `slop_max = 20`; editorial target in [docs/REQUIREMENTS.md](docs/REQUIREMENTS.md) is `<= 15.0` average / `<= 25.0` peak.
- **Accessibility:** Maintain WCAG AAA contrast across Ironbark and Obsidian tokens, visible `:focus-visible` outlines, `prefers-reduced-motion: reduce` fallbacks, one `<h1>` per page, `alt` text with explicit image dimensions, and `<track kind="captions" srclang="en-AU">` on videos.
- **Strict CSP & loopback isolation:** Zero inline executable `<script>` blocks, inline `on*=` handlers, `javascript:` URIs, or third-party `<script src>` origins. Keep `http://127.0.0.1:11434` (`connect-src`) and `'wasm-unsafe-eval'` scoped to `wireglass.bordersquirrel.io` only.
- **Naming & public boundaries:** Refer to the worldbuilding engine as **HistoryBuff** (`historybuff.bordersquirrel.io`, [`gofastercloud/historybuff`](https://github.com/gofastercloud/historybuff)) and the static CMS as **PulpCMS** (`pulpcms.bordersquirrel.io`, [`gofastercloud/pulpcms`](https://github.com/gofastercloud/pulpcms)). Keep `sightline` and `bloodpool` strictly neutral (zero links to Jugular), and keep `jugular` copy high-level (`Jugular by Bordersquirrel`, proprietary private beta) with zero internal mechanism leaks or public repository links.

## 4. Required Verification

Before opening a pull request touching `.blood` code or content:

```sh
blood check
BLOOD_DB=/tmp/bt-contrib blood test
bandage audit
pulpcms --repo . build
pulpcms --repo . gate
```

For documentation-only changes, verify cross-links, spelling, and line limits, and run `BLOOD_DB=/tmp/bt-contrib blood test` (which checks the Blood package cleanly). Check rendered layouts at desktop and `390px` mobile widths when modifying CSS, navigation, or hero plates.

## 5. Security & Reporting

Do not open public issues with exploit details, sensitive captures, or live payloads. Follow [SECURITY.md](SECURITY.md) or email `mailto:security@bordersquirrel.io`.

## 6. Licence

By contributing to this repository, you agree that your contributions are licensed under the [MIT Licence](LICENSE).
