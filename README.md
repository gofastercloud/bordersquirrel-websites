<p><img src="docs/assets/bordersquirrel-monogram.svg" alt="BorderSquirrel crimson monogram" width="48" height="48"></p>

# BorderSquirrel Websites (`*.bordersquirrel.io`)

Pure **Blood 0.0.25** shared design system and static plus WASM product sites for the BorderSquirrel ecosystem, hosted on **Cloudflare Free Tier**:

- **`bordersquirrel.io`**: BorderSquirrel studio hub and shared design system gallery.
- **`jugular.bordersquirrel.io`**: Autonomous Blood software factory.
- **`pacemaker.bordersquirrel.io`**: AI-first metrics engine written in Blood.
- **`wasmshark.bordersquirrel.io`**: Pure-Blood WASM packet analyser.
- **`demo.bordersquirrel.io`**: `blood.demo` pure-Blood video and capture studio.

Built with Blood `0.0.25`, `BloodHeroUI v0.2.0`, and Nano Banana 3 artwork. Managed autonomously by Jugular.

## Site Previews

Screenshots captured from `file://dist/<site>/index.html` using `bloodwright screenshot` (756 × 469 px) after running `blood run`.

### `bordersquirrel.io` (Studio Hub)

![Screenshot of the bordersquirrel.io hero section on an obsidian background showing the BorderSquirrel header, the heading 'Find sharp engineering tools and consistent worlds in one quiet place.', a short summary, a crimson 'Explore the tools' button, a secondary 'Open WorldBuilder' button, and a link to davebarton.cc.](docs/assets/site-hub.png)

### `jugular.bordersquirrel.io`

![Screenshot of the jugular.bordersquirrel.io hero section showing the eyebrow 'Autonomous software factory for engineering teams', the heading 'Delegate coding tasks without waking up to broken builds.', a concise description covering independent review and retry caps, 'Walk the review loop' and 'Read the safety rules' buttons, and a teal waveform divider below.](docs/assets/site-jugular.png)

### `pacemaker.bordersquirrel.io`

![Screenshot of the pacemaker.bordersquirrel.io hero section showing the eyebrow 'Metrics engine for backend and agent teams', the heading 'Catch real service drift without running a heavy metrics cluster.', a description of quiet warm-up and baseline tracking, 'See the benchmark receipts' and 'Copy agent setup prompt' buttons, and a teal waveform divider below.](docs/assets/site-pacemaker.png)

### `wasmshark.bordersquirrel.io`

![Screenshot of the wasmshark.bordersquirrel.io hero section showing the eyebrow 'Browser packet analyser for security teams', the heading 'Inspect private captures without uploading a single byte.', a description of local capture filtering and in-memory decryption, 'Try the filter playground' and 'Review the privacy design' buttons, and a teal waveform divider below.](docs/assets/site-wasmshark.png)

### `demo.bordersquirrel.io`

![Screenshot of the demo.bordersquirrel.io hero section showing the eyebrow 'Scripted demo studio for product engineers', the heading 'Script product demos that verify cleanly before launch.', a description of versioned, captioned launch films and rendered-frame checks, 'Watch the three launch films' and 'See the two-stage workflow' buttons, and a teal waveform divider below.](docs/assets/site-demo.png)

## Documentation & Verification

- [Design System & QA Gates](docs/DESIGN_SYSTEM.md): OKLCH obsidian, crimson, and Cherenkov tokens, WCAG AAA contrast invariants, component kit, portable exports, and Lighthouse-readiness gates.
- [SlopTotal Voice Report](docs/SLOPTOTAL_REPORT.md): Humanizer + Write-Like-Me pass results and exact scorecard across all five sites and both docs.
- Automated QA suite: `src/verify/site_qa.blood` and `src/verify/site_qa_tests.blood` check landmarks, single `<h1>`, `alt` text and explicit image dimensions, `<track kind="captions">` on videos, `prefers-reduced-motion` CSS, strict-CSP script hygiene, SEO/OpenGraph tags, and the `< 100 KiB` initial HTML+CSS budget across all five sites.

```sh
blood run
blood check
BLOOD_DB=/tmp/bt-16 blood test
bandage audit
```
