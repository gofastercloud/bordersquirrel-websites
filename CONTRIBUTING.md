# Contributing to BorderSquirrel Websites & BDS

Thank you for contributing to the public `bordersquirrel-websites` repository and the shared **BorderSquirrel Design System (BDS)**.

This repository generates the seven `*.bordersquirrel.io` static sites (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`) in pure **Blood 0.0.26**, with zero React, Next.js, Vite, or npm dependencies.

For a fast local setup, start with [QUICKSTART.md](QUICKSTART.md).

## 1. Repository Layout

| Path | Responsibility |
| --- | --- |
| `src/main.blood` | Static site generator CLI, bundle extraction, manifest, crawler files, and per-site `_headers` |
| `src/site_meta.blood` | `llms.txt` and RFC 9116 `.well-known/security.txt` emitters |
| `src/design/` | Site tokens, CSS emission, page shell, shared components, and `MediaStage` |
| `src/sites/` | Content modules and paired `*_tests.blood` suites for all seven properties |
| `src/verify/` | Automated HTML/a11y/CSP QA checks and recursive post-build audit |
| `packages/bordersquirrel_design/` | Zero-FFI pure 1P Blood `0.0.26` BDS package (`caps: []`) |
| `assets/` | Staged hero artwork (`assets/hero/`) and self-hosted WOFF2 fonts (`assets/fonts/`) |
| `deploy/cloudflare/` | Wrangler Static Assets configs (`.jsonc`) and baseline `_headers` |
| `docs/` | Design system reference, architecture decisions, security decisions, and prose reports |

See [ARCHITECTURE.md](ARCHITECTURE.md) for the full pipeline diagram and caching policy.

## 2. Prerequisites

- **Blood `0.0.26`** (`blood --version`)
- **Bandage `0.2.0` or newer** (`bandage --version`)
- **Python 3** (optional, for local static preview with `python3 -m http.server`)
- **Wrangler** (optional, for previewing Cloudflare Workers Static Assets and `_headers`)

Optional pre-push hook:

```sh
git config core.hooksPath .githooks
```

## 3. Making Changes

Keep pull requests small, readable, and focused on one change.

### Code & Test Rules

- **Pure Blood `0.0.26` only:** Do not introduce Node, npm, React, Next.js, Vite, or unpinned dependencies. Dependencies in `package.lock` and `packages/bordersquirrel_design/package.lock` must stay pinned by Git commit SHA and `blake3:` digest.
- **Complexity & size:** Respect [bandage.toml](bandage.toml) (`unused-variant = "error"`, `duplicate-function = "error"`, `new-access = "error"`, cognitive complexity `<= 25`). Keep production files at or below 600 non-blank lines and test files at or below 800 non-blank lines with zero `pub` items.
- **Deterministic tests:** Pair code changes with focused `*_tests.blood` coverage. Do not use wall-clock sleeps or elapsed-duration assertions in unit tests.
- **Zero hand-crafted hero SVGs:** Store staged hero imagery under `assets/hero/` and reuse `bds.media.render_media_stage` for poster and captioned video slots.

### Copy, Accessibility & Privacy Rules

- **Australian English:** Use Australian spelling in prose, UI copy, captions, and docs (`colour`, `licence`, `analyse`, `analyser`, `behaviour`, `artefact`, `summarise`, `prioritise`, `visualise`, `optimise`).
- **Plain, direct prose:** The post-build audit checks rendered site HTML, `docs/**`, and [README.md](README.md) against SlopTotal thresholds (`<= 25.0` average, `<= 35.0` peak). Avoid hype phrases, filler hedges, and unnecessary em dashes.
- **Accessibility:** Maintain WCAG AAA contrast across Ironbark and Obsidian tokens, keep visible `:focus-visible` outlines, preserve `prefers-reduced-motion: reduce` fallbacks, use a single `<h1>` per page, and supply `alt` text, explicit image dimensions, and `<track kind="captions" srclang="en-AU">` for videos.
- **Strict CSP & loopback isolation:** Never add inline executable `<script>` blocks, inline `on*=` event handlers, `javascript:` URIs, or third-party `<script src>` origins. Keep `http://127.0.0.1:11434` loopback `connect-src` scoped to `wireglass.bordersquirrel.io` only.
- **Public boundaries & zero secrets:** Never commit API keys, credentials, tokens, or private repository references. Keep `sightline` and `bloodpool` strictly neutral with zero cross-links to Jugular, and keep `jugular` copy high-level (`Jugular by Bordersquirrel`, proprietary private beta) with zero internal implementation details or repository links.

## 4. Required Verification

Run all four checks before opening a pull request:

```sh
blood run
blood check
BLOOD_DB=/tmp/bt-contrib blood test
bandage audit
```

Every check must exit `0` with zero errors. Using a dedicated `BLOOD_DB` path keeps test runs isolated when multiple terminals are active.

Check rendered output visually at both desktop and mobile widths (`390px`) whenever you edit layout, navigation, CSS, or hero plates.

## 5. Security & Reporting

Do not open public issues with exploit details, sensitive captures, or live payloads. Follow [SECURITY.md](SECURITY.md) or send a private report to `mailto:security@bordersquirrel.io`.

## 6. Licence

By contributing to this repository, you agree that your contributions will be licensed under the [MIT License](LICENSE).
