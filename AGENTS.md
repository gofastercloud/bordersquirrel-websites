# BorderSquirrel Websites — Agent Rules

- **Pure Blood 0.0.26 only:** Zero React/Next/Vite/npm bloat. Use Blood `0.0.26`, `Porabuild/BloodHeroUI@v0.2.0` (`hero.core`, `hero.theme`, `hero`), and Blood 1P `pkg/*` (`pkg/ui`, `pkg/ui.web`, `pkg/ui.tokens`, `pkg/html`, `pkg/color`).
- **Shared BorderSquirrel Design System (`src/design/`, `packages/bordersquirrel_design/`):** One canonical OKLCH Ironbark & Obsidian token set (`--bds-*` / `.bds-*`) and component library shared across all nine `*.bordersquirrel.io` sites (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`, `pulpcms`, `historybuff`) and reusable by Jugular WebUI, Wireglass, and Telltale.
- **Static-First + Pure-Blood WASM Islands:** Pre-render semantic HTML/CSS for instant LCP (<1.0s), 100 Lighthouse/a11y (WCAG AAA contrast, `prefers-reduced-motion`, keyboard focus, semantic landmarks, `<track>` video captions), hydrated with tiny pure-Blood interactive components.
- **No hand-crafted SVGs for hero art:** Use staged Gemini Nano Banana 3 artwork in `assets/hero/` (and embed product films from `cutaway.bordersquirrel.io` when ready).
- **Cloudflare Free Tier:** Deploy to Cloudflare Workers Static Assets under `*.bordersquirrel.io` with strict CSP/HSTS/security headers.
- **Australian English** in prose, copy, and docs.
- **Mechanical gates:** `blood check`, `blood test`, and `bandage audit` must pass with 0 errors (`<= 600` non-blank LOC per prod file, `<= 25` cognitive complexity).

## Mandatory PulpCMS Release Process & Checklist (Fail-Closed)

Every production release across the nine `*.bordersquirrel.io` properties MUST execute this sequence in order. Halt immediately on any non-zero exit code; never skip, override, or deploy past a failed gate.

1. **Build:** `pulpcms --repo . build` — compiles all nine properties declared in `pulp.toml` into `dist/<slug>/`.
2. **Gate (fail-closed):** `pulpcms --repo . gate` — enforces `a11y = true`, `seo = true`, `lighthouse_min = 90`, and `slop_max = 20`. Do not deploy if any site fails.
3. **Deploy:** Deploy via Cloudflare Workers Static Assets using each site's `deploy/cloudflare/wrangler.<slug>.jsonc` (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`, `pulpcms`, `historybuff`):
   ```sh
   for site in hub jugular telltale wireglass cutaway sightline bloodpool pulpcms historybuff; do
     wrangler deploy --config "deploy/cloudflare/wrangler.${site}.jsonc"
   done
   ```
4. **Verify live + 390px headless Chromium check:** Run `pulpcms --repo . verify-live` (on PulpCMS versions supporting `verify-live`) and `python3 scripts/verify_live_fleet.py` against all nine live domains.

### Release Checklist

- [ ] `blood check`, `blood test`, and `bandage audit` pass with `0` errors
- [ ] `pulpcms --repo . build` exits `0` for all nine sites
- [ ] `pulpcms --repo . gate` exits `0` (fail-closed; zero bypassed gates)
- [ ] `wrangler deploy --config deploy/cloudflare/wrangler.<slug>.jsonc` succeeds for affected/all nine sites
- [ ] `pulpcms --repo . verify-live` exits `0` (when supported by the installed `pulpcms` binary)
- [ ] `python3 scripts/verify_live_fleet.py` exits `0` across all nine domains (HTTP `200`, security headers, WOFF2 fonts loaded with `wOF2` integrity, `390x844` zero horizontal overflow, single `<h1>`, zero broken images, zero console/runtime/CSP errors)
- [ ] Australian English verified across prose, copy, and docs
