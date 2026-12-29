# BorderSquirrel Websites — Agent Rules

- **Pure Blood 0.0.26 only:** Zero React/Next/Vite/npm bloat. Use Blood `0.0.26`, `Porabuild/BloodHeroUI@v0.2.0` (`hero.core`, `hero.theme`, `hero`), and Blood 1P `pkg/*` (`pkg/ui`, `pkg/ui.web`, `pkg/ui.tokens`, `pkg/html`, `pkg/color`).
- **Shared BorderSquirrel Design System (`src/design/`, `packages/bordersquirrel_design/`):** One canonical OKLCH Ironbark & Obsidian token set (`--bds-*` / `.bds-*`) and component library shared across all `*.bordersquirrel.io` sites (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`) and reusable by Jugular WebUI, Wireglass, and Telltale.
- **Static-First + Pure-Blood WASM Islands:** Pre-render semantic HTML/CSS for instant LCP (<1.0s), 100 Lighthouse/a11y (WCAG AAA contrast, `prefers-reduced-motion`, keyboard focus, semantic landmarks, `<track>` video captions), hydrated with tiny pure-Blood interactive components.
- **No hand-crafted SVGs for hero art:** Use staged Gemini Nano Banana 3 artwork in `assets/hero/` (and embed product films from `cutaway.bordersquirrel.io` when ready).
- **Cloudflare Free Tier:** Deploy to Cloudflare Workers Static Assets under `*.bordersquirrel.io` with strict CSP/HSTS/security headers.
- **Australian English** in prose, copy, and docs.
- **Mechanical gates:** `blood check`, `blood test`, and `bandage audit` must pass with 0 errors (`<= 600` non-blank LOC per prod file, `<= 25` cognitive complexity).
