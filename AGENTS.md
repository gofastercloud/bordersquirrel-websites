# BorderSquirrel Websites: Agent Rules

- **Pure Blood 0.0.28 (root):** Zero React, Next.js, Vite, or npm bloat. Root `package.blood` targets Blood `0.0.28` (`html` pinned to `refs/tags/v0.0.28`). Note: standalone `packages/bordersquirrel_design/package.blood` still declares `toolchain: "0.0.26"` (`color`, `html`, `ui.tokens`); upgrading it is **Staged (unwired)**. Sibling `Porabuild/BloodHeroUI@v0.2.0` is an external consumer contract (not declared as a dependency in this repo).
- **Shared BorderSquirrel Design System (`src/design/`, `packages/bordersquirrel_design/`, `design/`):** One canonical OKLCH Ironbark and Obsidian token set (`--bds-*` / `.bds-*`) across all nine `*.bordersquirrel.io` properties (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`, `pulpcms`, `historybuff`). Note: `design/tokens.toml` (PulpCMS) uses `#991136` for `accent`; `src/design/tokens.blood` uses `#BE123C` for `crimson-action`.
- **Naming:** Always use **HistoryBuff** (`historybuff.bordersquirrel.io`, [`gofastercloud/historybuff`](https://github.com/gofastercloud/historybuff)) and **PulpCMS** (`pulpcms.bordersquirrel.io`, [`gofastercloud/pulpcms`](https://github.com/gofastercloud/pulpcms)). Do not introduce legacy worldbuilding names in new copy or docs.
- **Static-First + Pure-Blood WASM Islands:** Pre-render semantic HTML/CSS for fast LCP (`< 1.0s`), WCAG AAA contrast, `prefers-reduced-motion: reduce`, keyboard focus, semantic landmarks, and `<track kind="captions">` on videos.
- **No hand-crafted SVGs for hero art:** Use staged artwork in `assets/hero/` (and `sites/<slug>/assets/hero/`). Cutaway launch films remain `in-production` poster previews in `src/design/media_stage.blood` until final `.webm`/`.mp4`/`.vtt` files publish.
- **Cloudflare Free Tier:** Deploy all nine properties to Cloudflare Workers Static Assets under `*.bordersquirrel.io` with strict per-site `_headers` (isolating loopback Ollama `127.0.0.1:11434` and `'wasm-unsafe-eval'` strictly to `wireglass`).
- **Australian English** in prose, copy, and docs.
- **Mechanical gates:** `blood check`, `blood test`, and `bandage audit` must pass with 0 errors (`<= 600` non-blank LOC per prod file, `<= 800` non-blank LOC per test file with zero `pub` items, `<= 25` cognitive complexity).

## Mandatory PulpCMS Release Process & Checklist (Fail-Closed)

Every production release across the nine `*.bordersquirrel.io` properties MUST execute this sequence in order. Halt immediately on any non-zero exit code; never skip, override, or deploy past a failed gate.

1. **Build:** `pulpcms --repo . build` compiles all nine properties declared in `pulp.toml` into `dist/<slug>/`.
2. **Gate (fail-closed):** `pulpcms --repo . gate` enforces `a11y = true`, `seo = true`, `lighthouse_min = 90`, and `slop_max = 20`. Do not deploy if any site fails.
3. **Deploy:** Deploy via Cloudflare Workers Static Assets using each site's `deploy/cloudflare/wrangler.<slug>.jsonc`:
   ```sh
   for site in hub jugular telltale wireglass cutaway sightline bloodpool pulpcms historybuff; do
     wrangler deploy --config "deploy/cloudflare/wrangler.${site}.jsonc"
   done
   ```
4. **Verify live + 390px headless Chromium check:** Run `pulpcms --repo . verify-live` (supported by the installed `pulpcms 0.1.0` binary) and `python3 scripts/verify_live_fleet.py` against all nine live domains.

### Release Checklist

- [ ] `blood check`, `blood test`, and `bandage audit` pass with `0` errors (**Shipped (wired)**)
- [ ] `pulpcms --repo . build` exits `0` for all nine sites (**Shipped (wired)**)
- [ ] `pulpcms --repo . gate` exits `0` (fail-closed; zero bypassed gates; **Shipped (wired)**)
- [ ] `wrangler deploy --config deploy/cloudflare/wrangler.<slug>.jsonc` succeeds for affected/all nine sites
- [ ] `pulpcms --repo . verify-live` exits `0` (subcommand present in `pulpcms 0.1.0`)
- [ ] `python3 scripts/verify_live_fleet.py` exits `0` across all nine domains (HTTP `200`, security headers, WOFF2 fonts loaded with `wOF2` integrity, `390x844` zero horizontal overflow, single `<h1>`, zero broken images, zero console/runtime/CSP errors; **Shipped (wired)**)
- [ ] Australian English verified across prose, copy, and docs
- [ ] Automated `.github/` CI workflows and hosted Lighthouse CI (**Staged (unwired)**: not present in this repository)
