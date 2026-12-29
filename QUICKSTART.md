# 60-Second BDS Quickstart

Build, preview, and verify all seven `*.bordersquirrel.io` sites and the shared **BorderSquirrel Design System (BDS)** in pure **Blood 0.0.26**. Zero npm, React, Next.js, or Vite setup required.

## Prerequisites (~5 seconds)

Confirm the Blood toolchain and Bandage linter are on your `PATH`:

```sh
blood --version
bandage --version
```

Expected toolchain: Blood `0.0.26` and Bandage `0.2.0` (or newer). Python 3 (`python3 --version`) is handy for local static preview.

## 1. Build All Sites (~15 seconds)

Generate all seven static sites into `dist/` and run the recursive post-build audit:

```sh
blood run
```

`blood run` builds `dist/{hub,jugular,telltale,wireglass,cutaway,sightline,bloodpool}/` with:

- pre-rendered semantic HTML5 (`index.html`, `trust/index.html`, `404.html`)
- BLAKE3-hashed CSS, JS, WOFF2 fonts, and hero poster assets (`assets/`, `asset-manifest.json`)
- crawler and security files (`robots.txt`, `sitemap.xml`, `llms.txt`, `.well-known/security.txt`, `favicon.svg`)
- strict per-site Cloudflare `_headers`

At the end of the build, `src/verify/site_qa_audit.blood` automatically scans `dist/**`, `docs/**`, and [README.md](README.md) for forbidden legacy tokens, public boundary breaches, and SlopTotal prose thresholds (`<= 25.0` average, `<= 35.0` peak). A successful run prints `PASS audit:` and exits `0`.

## 2. Preview Locally (~10 seconds)

Serve any built site over loopback with zero extra packages:

```sh
python3 -m http.server 8787 --bind 127.0.0.1 --directory dist/hub
```

Open `http://127.0.0.1:8787/`. Swap `dist/hub` for `dist/jugular`, `dist/telltale`, `dist/wireglass`, `dist/cutaway`, `dist/sightline`, or `dist/bloodpool` to inspect another property.

> Note: `python3 -m http.server` serves static files without applying `_headers`. To test CSP, CORP, COOP, and routing rules locally with Wrangler (when already installed globally), run:
>
> ```sh
> wrangler dev --config deploy/cloudflare/wrangler.hub.jsonc
> ```

## 3. Run QA & Mechanical Checks (~30 seconds)

Run the same gates enforced before merge:

```sh
blood check
BLOOD_DB=/tmp/bt-bds blood test
bandage audit
```

| Command | What it verifies |
| --- | --- |
| `blood check` | Type-checks the generator and imported packages under Blood `0.0.26` |
| `BLOOD_DB=/tmp/bt-bds blood test` | Runs unit tests for tokens, WCAG AAA contrast, components, all seven sites, HTML/a11y/CSP QA, responsive CSS guards, and the `< 100 KiB` initial HTML+CSS budget |
| `bandage audit` | Enforces [bandage.toml](bandage.toml) rules (`unused-variant`, `duplicate-function`, `new-access`, cognitive complexity `<= 25`) |

## Using the Shared BDS Package

The standalone design package lives in `packages/bordersquirrel_design/` (`caps: []`, pure 1P Blood `0.0.26` dependencies: `color`, `html`, `ui.tokens`) and exports:

- `tokens.blood`: Dual Ironbark (light editorial AAA) and Obsidian (dark telemetry AAA) OKLCH palettes with contrast checks
- `primitives.blood`: Semantic HTML/CSS helpers with `prefers-reduced-motion: reduce` safety
- `motifs.blood`: Minimal geometric Border-Spiral marks with strict attribute escaping
- `web_kit.blood`: Pure 1P web adapter for landmarks, metadata, navigation, hero zones, and theme sheets
- `native_kit.blood`: Zero-FFI desktop/native adapter exporting resolved RGBA palettes and widget styles

## Quick Troubleshooting

- **Test DB lock or stale state:** Choose a fresh path, for example `BLOOD_DB=/tmp/bt-clean blood test`.
- **Audit failure after editing copy:** Read the `FAIL audit:` line printed by `blood run` on stderr; it names the exact file and check (`legacy-token`, `neutrality-leak`, `sloptotal-avg`, or `sloptotal-peak`).
- **Missing CSP headers in local preview:** Inspect `dist/<slug>/_headers` directly, or serve with `wrangler dev --config deploy/cloudflare/wrangler.<slug>.jsonc`.

## Next Steps

- [README.md](README.md): Ecosystem overview and site summary
- [docs/DESIGN_SYSTEM.md](docs/DESIGN_SYSTEM.md): Tokens, contrast gates, component kit, and `MediaStage` contract
- [ARCHITECTURE.md](ARCHITECTURE.md): Build pipeline, benchmark scopes, and Cloudflare caching policy
- [CONTRIBUTING.md](CONTRIBUTING.md): Code, prose, accessibility, and privacy contribution rules
- [SECURITY.md](SECURITY.md): Security headers baseline and vulnerability reporting
- [LICENSE](LICENSE): MIT Licence
