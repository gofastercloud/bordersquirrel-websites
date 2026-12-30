# BorderSquirrel Quickstart

Build, gate, preview, and verify all nine `*.bordersquirrel.io` properties using **PulpCMS** (`pulp.toml`) and **Blood 0.0.28** (`package.blood`). Zero npm, React, Next.js, or Vite setup required.

## Prerequisites

Confirm the installed tools on your `PATH`:

```sh
blood --version
bandage --version
pulpcms --version
python3 --version
```

Observed workspace versions:

- `blood 0.0.28 (#43475fb3, store vintage #b6a0044a)`
- `bandage 0.2.0`
- `pulpcms` CLI prints `0.1.0` (`pulp.toml` header comment notes schema `v0.1.3`)
- Python 3 (used for local static preview, `scripts/verify_live_fleet.py`, and `scripts/sync_github_releases.py`)

## 1. PulpCMS Nine-Site Build & Gate (Primary Release Path)

`pulp.toml` declares all nine properties (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`, `pulpcms`, `historybuff`):

```sh
pulpcms --repo . build
pulpcms --repo . gate
```

`pulpcms --help` lists these exact flags and commands:

```text
Usage: pulpcms [--repo <path>] <command> [args]
Commands: init, build, serve, mcp, media, release, verify-live, gate, run, version, help
```

`pulpcms --repo . gate` fails closed against `[gates]` in `pulp.toml` (`a11y = true`, `seo = true`, `lighthouse_min = 90`, `slop_max = 20`).

## 2. Pure-Blood Build & Mechanical Checks (Seven-Site Generator)

Run the Blood `0.0.28` checks, unit tests, and Bandage audit:

```sh
blood check
BLOOD_DB=/tmp/bt-bds blood test
bandage audit
```

To build the seven properties defined in `src/main.blood` (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`) and run the recursive post-build audit:

```sh
blood run
```

`blood run` writes `dist/<slug>/` with BLAKE3-hashed assets, `asset-manifest.json`, `trust/index.html`, `404.html`, `robots.txt`, `sitemap.xml`, `llms.txt`, `.well-known/security.txt`, and `_headers`, then invokes `audit_dist_and_docs("dist", "docs", "README.md")` (`25.0` average / `35.0` peak SlopTotal). It does **not** build `pulpcms` or `historybuff`.

## 3. Preview Locally

Serve any built site over loopback:

```sh
python3 -m http.server 8787 --bind 127.0.0.1 --directory dist/hub
```

Swap `dist/hub` for `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`, `pulpcms`, or `historybuff`.

`python3 -m http.server` does not apply `_headers`. To test Cloudflare Workers Static Assets headers and routing locally (when Wrangler is installed):

```sh
wrangler dev --config deploy/cloudflare/wrangler.hub.jsonc
```

## 4. Helper Scripts & Live Verification

### Nine-Site Live Fleet Verifier

```sh
python3 scripts/verify_live_fleet.py
```

Verified CLI flags from `scripts/verify_live_fleet.py`:

- `--sites <csv>`: subset of site slugs (default: all nine)
- `--url-override slug=url`: repeatable URL override for staging or local checks
- `--chrome <path>`: explicit Chromium or Google Chrome executable path
- `--timeout <seconds>`: per-request timeout (default: `20.0`)
- `--skip-http`: skip direct HTTP/header/WOFF2 checks
- `--skip-browser`: skip headless Chromium `390x844` checks
- `--json`: emit JSON report to stdout

### Public MIT GitHub Release Sync

```sh
python3 scripts/sync_github_releases.py --self-test
python3 scripts/sync_github_releases.py --check
```

Verified CLI flags: `--output <path>` (default: `src/sites/github_releases_gen.blood`), `--timeout <seconds>` (default: `15.0`), `--check`, `--self-test`. Strictly queries five allowlisted public MIT repos (`telltale`, `sightline`, `bloodpool`, `wireglass`, `cutaway`).

## Quick Troubleshooting

- **Test DB lock or stale state:** Use a fresh path such as `BLOOD_DB=/tmp/bt-clean blood test`.
- **Audit failure on `blood run`:** Check the `FAIL audit:` line on stderr; it names the exact file and check (`legacy-token`, `jugular-ip-leak`, `neutrality-leak`, `sloptotal-avg`, or `sloptotal-peak`).
- **Two different build outputs in `dist/`:** Run `pulpcms --repo . build` last before deploying the nine-site fleet so `dist/pulpcms`, `dist/historybuff`, and `sites/*/_headers` match `pulp.toml`.
- **`packages/bordersquirrel_design/` toolchain mismatch:** Root `package.blood` is `0.0.28`; the standalone design package still declares `0.0.26`.

## Next Steps

- [README.md](README.md): Ecosystem summary and links
- [ARCHITECTURE.md](ARCHITECTURE.md): Dual build layers, Shipped vs Staged status, and caching policy
- [AGENTS.md](AGENTS.md): Mandatory fail-closed PulpCMS release checklist
- [CONTRIBUTING.md](CONTRIBUTING.md): Code, prose, accessibility, and privacy rules
- [SECURITY.md](SECURITY.md): Security headers and vulnerability reporting
- [docs/DESIGN_SYSTEM.md](docs/DESIGN_SYSTEM.md): Tokens, contrast gates, and `MediaStage` contract
- [LICENSE](LICENSE): MIT Licence
