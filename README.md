# BorderSquirrel Websites (`*.bordersquirrel.io`)

Pure **Blood 0.0.25** shared design system and static + WASM product sites for the BorderSquirrel ecosystem, hosted on **Cloudflare Free Tier**:

- **`bordersquirrel.io`**: BorderSquirrel studio hub and shared design system gallery.
- **`jugular.bordersquirrel.io`**: Autonomous Blood software factory.
- **`pacemaker.bordersquirrel.io`**: AI-first metrics engine written in Blood.
- **`wasmshark.bordersquirrel.io`**: Pure-Blood WASM packet analyser.
- **`demo.bordersquirrel.io`**: `blood.demo` pure-Blood video and capture studio.

Built with Blood `0.0.25`, `BloodHeroUI v0.2.0`, and Nano Banana 3 artwork. Managed autonomously by Jugular.

## Documentation & Verification

- [Design System & QA Gates](docs/DESIGN_SYSTEM.md): OKLCH obsidian, crimson, and Cherenkov tokens, WCAG AAA contrast invariants, component kit, portable exports, and Lighthouse-readiness gates.
- [SlopTotal Voice Report](docs/SLOPTOTAL_REPORT.md): Humanizer + Write-Like-Me pass results and exact scorecard across all five sites and both docs.
- Automated QA suite: `src/verify/site_qa.blood` and `src/verify/site_qa_tests.blood` check landmarks, single `<h1>`, `alt` text and explicit image dimensions, `<track kind="captions">` on videos, `prefers-reduced-motion` CSS, strict-CSP script hygiene, SEO/OpenGraph tags, and the `< 100 KiB` initial HTML+CSS budget across all five sites.

```sh
blood check
BLOOD_DB=/tmp/bt-11 blood test
bandage audit
```
