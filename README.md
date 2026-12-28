# BorderSquirrel Websites (`*.bordersquirrel.io`)

Pure **Blood 0.0.25** shared design system and static + WASM product websites for the BorderSquirrel ecosystem, hosted on **Cloudflare Free Tier**:

- **`bordersquirrel.io`** — BorderSquirrel Studio Hub & Shared Design System Gallery
- **`jugular.bordersquirrel.io`** — Autonomous Blood Software Factory
- **`pacemaker.bordersquirrel.io`** — AI-First Metrics Engine Written in Blood
- **`wasmshark.bordersquirrel.io`** — Pure-Blood WASM Packet Analyser
- **`demo.bordersquirrel.io`** — `blood.demo` Pure-Blood Video & Capture Studio

Built with Blood `0.0.25`, `BloodHeroUI v0.2.0`, and Nano Banana 3 artwork — managed autonomously by Jugular.

## Documentation & Verification

- [Design System & QA Gates](docs/DESIGN_SYSTEM.md) — OKLCH obsidian/crimson/Cherenkov tokens, WCAG AAA contrast invariants, component kit, portable exports, and Lighthouse-readiness gates.
- Automated QA suite: `src/verify/site_qa.blood` and `src/verify/site_qa_tests.blood` verify landmarks, single `<h1>`, `alt` text and explicit dimensions on images, `<track kind="captions">` on videos, `prefers-reduced-motion` CSS, strict-CSP script hygiene, SEO/OpenGraph tags, and the `< 100 KiB` initial HTML+CSS budget across all five sites.

```sh
blood check
BLOOD_DB=/tmp/bt-10 blood test
bandage audit
```
