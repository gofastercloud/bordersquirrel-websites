# Brand Positioning Brief: blood.demo

- **Property:** `demo.bordersquirrel.io` (`demo`)
- **Role:** Product site and launch-film gallery for the scripted demo and capture studio
- **Primary Action:** Watch the three launch films
- **Secondary Action:** See the two-stage workflow
- **Voice:** Crisp, practical, craft-focused Australian English for engineers who dislike timeline editors

## 1. Product Summary and Best-Fit Reader

`blood.demo` turns scripted software sessions into crisp, captioned launch films you can version, diff, and re-render whenever your app changes. Instead of re-recording shaky screen captures after every UI tweak, you edit plain code and verify final frames before publishing.

- **Best-fit reader:** Developer-tool builders, indie founders, and engineering leads who ship frequent product updates and want reproducible, fast-loading launch videos without learning a full video-editing suite.
- **Trigger moment:** A UI update invalidated last month's launch clip, a third-party player embed slowed down a landing page, or uncaptioned screen recordings failed accessibility review.
- **Not for:** Narrative filmmakers, wedding videographers, or teams editing multi-camera live-action footage with complex colour grading.

## 2. April Dunford Positioning Chain

| Link | Positioning Statement |
| --- | --- |
| **Alternative** | Manual screen recordings stitched inside GUI timeline editors that go stale on every UI tweak, or heavy third-party video embeds that drag down page speed and miss accurate captions. |
| **Attribute** | Deterministic frame capture, scripted scene direction with versioned caption tracks, and a split workflow that separates fast draft iteration from multimodal visual QA before release. |
| **Capability** | Edit cuts, overlays, and captions in source control, re-render consistent multi-format packages quickly, and catch clipped labels or timing drift before publishing. |
| **Outcome** | Up-to-date, accessible launch demos that ship alongside code releases instead of lagging weeks behind. |
| **Category** | Scripted product-demo and capture studio. |

## 3. Hormozi and Haines Offer Framing

**Core Offer:** Capture real app states once, direct scenes and captions in plain source control, and publish verified, lazy-loaded launch films that match your live product.

| Value Equation Lever | How `blood.demo` Moves It |
| --- | --- |
| **Dream Outcome** | Sharp, accessible product films that stay current with every release and never bog down your landing page. |
| **Perceived Likelihood** | Three finished launch cuts sit right on the page so visitors can inspect framing, pacing, keyboard controls, and captions directly. |
| **Time Delay** | Stage 1 draft iteration runs against lightweight previews before paying the cost of a final release encode. |
| **Effort & Sacrifice** | Skip manual mouse choreography, timeline dragging, separate caption vendors, and bloated iframe embeds. |

- **Honest caveats:** Full release encodes still take deliberate review time during Stage 2 visual QA. This studio serves software walkthroughs and crisp product cuts, not cinematic live-action production.
- **Low-friction first step:** Play any of the three finished launch cuts in the gallery and test keyboard playback controls (`Space`, `M`, `C`).

## 4. Headline Gate (`Now you can...`)

- **Gate draft:** `Now you can script reproducible product demos and catch visual bugs before a launch film ships.`
- **Rejected draft 1:** `Script product demos. Verify every frame.` (Clear, though splitting into fragments softens the direct human capability statement.)
- **Rejected draft 2:** `bloodcap + bloodwright -> bloodshot pure Blood 0.0.25 pipeline.` (Exposes internal sub-tool names and toolchain versions above the fold.)
- **Approved Zone A headline:** `Now you can script product demos that verify cleanly before launch.`

## 5. Page-Zone Copy Spec

### Zone A: Above the Fold

Zone A states the human workflow gain in plain words. Zero raw latency figures, memory sizes, `pure-Blood`, `zero-npm`, `WASM`, and zero internal sub-tool or struct names (`bloodcap`, `bloodwright`, `bloodshot`, `LaunchFilmSpec`, `WebM`, `MP4`).

- **Eyebrow:** `Scripted demo studio`
- **Headline (H1):** `Now you can script product demos that verify cleanly before launch.`
- **Subtitle:** `Turn real app sessions into crisp, captioned launch films from versioned code. Iterate rapidly on timing and callouts, then inspect rendered frames for visual flaws before visitors ever press play.`
- **Primary CTA:** `Watch the three launch films`
- **Secondary CTA:** `See the two-stage workflow`
- **Hero figure caption:** `Optical prism studio artwork reflecting crimson and cyan light across dark glass.`

### Zone B: Below-the-Fold Proof Strip

Quantitative output receipts and pipeline facts sit here with exact context.

| Metric | Receipt | Scope / Caveat |
| --- | --- | --- |
| **Launch films** | `3` rendered | Jugular (`30s`), Pacemaker (`20s`), and WASMShark (`24s`) product cuts. |
| **Total runtime** | `74 seconds` | Matched `WebM` and `MP4` streams paired with `en-AU` WebVTT caption tracks. |
| **QA passes** | `2 stages` | Stage 1 fast authoring followed by Stage 2 multimodal visual QA before release. |
| **npm dependencies** | `0` | Built with pure Blood `0.0.25` and `BloodHeroUI v0.2.0`; zero third-party player embeds. |
| **Layout stability** | `1280x720` explicit | Lazy `preload="none"` playback with pre-rendered poster JPEGs (`0.0` CLS target). |

### Zone C: Mechanism and Deep-Dive Sections

- **Architecture Trio (`bloodcap` + `bloodwright` -> `bloodshot`):**
  - `bloodcap`: deterministic frame capture, terminal buffers, and timing markers from the live app.
  - `bloodwright`: plain Blood scripts controlling scene order, camera moves, overlays, and Australian-English WebVTT captions.
  - `bloodshot`: encodes matched `WebM`, `MP4`, poster JPEG, and WebVTT sidecars after visual QA passes.
- **Shared Asset Contract:** Predictable paths under `demo.bordersquirrel.io/<product>/launch-<dur>s.*` so product pages load posters immediately and stream video only on demand.
- **Two-Stage Pipeline Explainer:** Stage 1 Fast Authoring (contact sheets, keyframe previews, rapid timing edits) versus Stage 2 Multimodal Visual QA (contrast, legibility, zero clipped labels, poster framing match, caption sync, release gate before Cloudflare Workers upload).
- **Launch Film Gallery:** All three rendered cuts with native HTML5 controls, `en-AU` captions default-on, keyboard shortcuts (`Space`, `M`, `C`), and links back to each product site. Note pure Blood `0.0.25` and strict CSP hygiene here.

### Zone D: Close and Verification Action

- **Command card:** `blood check && blood test && bandage audit`
- **Fit reminder:** Re-run both authoring checks and visual QA after changing product UI or caption copy; broken encodes stay blocked before deploy.

## 6. Current Site Migration Notes (`src/sites/demo.blood`)

- **Eyebrow:** Replace `blood.demo · Capture & Render Studio · Pure Blood 0.0.25` with `Scripted demo studio`.
- **H1:** Replace `Script product demos. Verify every frame.` with the approved `"Now you can..."` headline above.
- **Hero subtitle:** Move `bloodcap`, `bloodwright`, `bloodshot`, `WebM`, and `MP4` out of Zone A into Zone B/C.
- **Hero caption:** Replace `bloodcap + bloodwright -> bloodshot` inside the hero `<figcaption>` with plain visual artwork context; show the three-tool diagram in Zone C directly below the proof strip.
- **Minor copy polish:** In `render_pipeline_section()`, confirm `"fast iteration"` avoids any filler phrasing and keep card headings focused on viewer value.

## 7. Pre-Publish Gate Checklist

- [x] Dunford chain complete (`Alternative -> Attribute -> Capability -> Outcome -> Category`).
- [x] Hormozi/Haines offer covers all four Value Equation levers and honest caveats.
- [x] Headline passes `"Now you can..."` gate with rejected drafts recorded.
- [x] Zone A free of raw latency, `MiB`/`KiB`, `pure-Blood`, `zero-npm`, `WASM`, and struct nouns.
- [x] Receipts placed strictly in Zone B/C with explicit scope.
- [x] Zero exclamation marks and zero em-dashes.
- [x] Australian English verified (`colour`, `en-AU`, `organise` where used).
