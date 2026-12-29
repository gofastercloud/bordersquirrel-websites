# Brand Positioning Brief v3: Cutaway

- **Property:** `cutaway.bordersquirrel.io` (`cutaway`)
- **Role:** Canonical home for MIT open-source Cutaway scripted demo studio and the launch-film gallery for BorderSquirrel products
- **Licence:** MIT open source (`https://github.com/gofastercloud/cutaway`)
- **Routes:** `/` (What and Why), `/trust` (Receipts and Launch Readiness)
- **Voice:** Crisp, practical, craft-focused Australian English for engineers who dislike timeline editors

> **Directory note:** This brief remains under `.agents/brands/demo/` for path continuity; the canonical brand, domain, and repository are **Cutaway** (`cutaway.bordersquirrel.io`).

## 1. Product Summary and Best-Fit Reader

Cutaway is an MIT open-source studio that turns scripted product sessions into crisp, captioned launch films you can version, diff, and re-render whenever your interface changes. Instead of re-recording shaky screen grabs after every release, you edit plain scripts and inspect final frames before publishing.

- **Best-fit reader:** Developer-tool builders, indie founders, and engineering leads who ship frequent product updates and want reproducible, fast-loading launch videos without learning a timeline editor.
- **Trigger moment:** A UI update made last month's launch clip stale, a third-party embed slowed down a landing page, or uncaptioned screen recordings failed accessibility review.
- **Not for:** Narrative filmmakers, wedding videographers, or teams grading multi-camera live-action footage.

## 2. April Dunford Positioning Chain

| Link | Positioning Statement |
| --- | --- |
| **Alternative** | Manual screen recordings stitched inside GUI timeline editors that go stale after every tweak, or heavy third-party embeds that drag down load speed and omit accurate captions. |
| **Attribute** | MIT open-source scripted scene direction in source control, versioned Australian-English WebVTT caption tracks, lazy native playback packages, and a two-stage authoring and visual QA pass. |
| **Capability** | Edit cuts, overlays, and captions like code, re-render matched multi-format streams cleanly, and catch clipped labels or timing drift before publishing. |
| **Outcome** | Current, accessible launch demos that ship alongside product releases instead of lagging weeks behind. |
| **Category** | MIT open-source scripted product-demo and launch-film studio. |

## 3. Hormozi and Haines Offer Framing

**Core Offer:** Direct scenes and captions in plain source control, inspect visual QA frames, and publish lazy-loaded launch films that stay current with your live product, under an MIT open-source licence.

| Value Equation Lever | How Cutaway Moves It |
| --- | --- |
| **Dream Outcome** | Sharp, accessible product films that match every release and never bog down landing pages. |
| **Perceived Likelihood** | Three finished launch cuts sit on `cutaway.bordersquirrel.io` so visitors can inspect framing, pacing, keyboard controls, and captions directly. |
| **Time Delay** | Stage 1 fast authoring iterates against lightweight contact sheets before paying for a full final encode. |
| **Effort and Sacrifice** | Skip manual mouse choreography, timeline dragging, separate caption vendors, commercial licences, and bloated iframe embeds. |

- **Honest caveats:** Full release encodes still require deliberate review during Stage 2 visual QA. Automated desktop live-session capture is marked `Planned` and is not live at launch. Cutaway serves software walkthroughs rather than live-action production.
- **Low-friction first step:** Play one of the three rendered cuts and test keyboard playback controls (`Space`, `M`, `C`).

## 4. Headline Gate (`Now you can...`)

- **Gate draft:** `Now you can script reproducible product demos and catch visual bugs before a launch film ships.`
- **Rejected draft 1:** `Script product demos. Verify every frame.` (Split fragments weaken the direct capability promise.)
- **Rejected draft 2:** `Scripted capture and encode pipeline for product films.` (Describes internal plumbing instead of the release outcome.)
- **Approved `/` H1 (8 words):** `Script product demos that verify cleanly before launch.`

## 5. Page-Zone Spec Budget

Cutaway studio documentation and rendered launch films live exclusively on `cutaway.bordersquirrel.io`. Sibling BorderSquirrel sites link here instead of duplicating studio docs.

### Zone A: Hero (`data-zone="hero"`, What and Why Only)

Plain workflow outcome, clear MIT open-source attribution, and verb-first CTAs. Zero codec jargon, zero visible prompt captions, and zero trailing arrow characters on CTAs.

- **Eyebrow (3 words, budget `<= 4`):** `Scripted demo studio`
- **H1 (8 words, budget `5-9`):** `Script product demos that verify cleanly before launch.`
- **Subtitle (22 words, budget `18-28`):** `Turn real app sessions into captioned launch films from versioned scripts. Adjust timing and callouts fast, then verify frames before visitors watch.`
- **Primary CTA (3 words, verb-first):** `Watch launch films`
- **Secondary CTA (3 words, verb-first):** `Read trust receipts`
- **Quiet route links:** `Open studio docs` (`#docs`), `MIT source on GitHub` (`https://github.com/gofastercloud/cutaway`)
- **Hero artwork note:** Screen-reader `alt` description only (`Optical prism studio artwork reflecting crimson and cyan light.`). Keep visible prompt captions and tool labels off the rendered hero figure.

### Zone B: Unboxed Proof Ledger (`data-zone="proof"`, 4 items, budget `3-4`)

Rendered as a clean typographic ledger separated by thin hairlines, never inside bordered cards or boxes.

| Figure | Label | Plain Scope |
| --- | --- | --- |
| `3 films` | Rendered cuts | Jugular, Telltale, and Wireglass launch demos |
| `74s` | Total runtime | Matched streams with Australian-English captions |
| `2 stages` | Review passes | Fast authoring followed by visual QA |
| `0 embeds` | Third-party players | Lazy native playback with explicit dimensions |

### Zone C: Launch Films, Two-Stage Workflow, and Trust Dossier

- **Launch film gallery (`#launch-films`):** Three finished cuts (`Jugular 30s`, `Telltale 20s`, `Wireglass 24s`) with native controls, `en-AU` WebVTT captions, keyboard shortcuts (`Space`, `M`, `C`), and links back to each product site (noting Jugular by Bordersquirrel as proprietary private beta, and Telltale and Wireglass as MIT open source).
- **Two-stage studio workflow (`#docs`):** Stage 1 Fast Authoring (versioned scenes, Australian-English WebVTT, contact sheets) and Stage 2 Visual QA (contrast, legibility, clipping, poster framing, caption sync), plus the shared asset contract under `https://cutaway.bordersquirrel.io/<product>/launch-<dur>s.*`.
- **Trust dossier (`#trust` and `/trust/index.html`):** Delivery receipts, cross-origin media headers, licence status, and launch readiness.

## 6. Verified Receipts and Launch Readiness

| Check | Receipt | Scope / Caveat |
| --- | --- | --- |
| **Licence** | MIT open source | Permissive licence at `github.com/gofastercloud/cutaway` for authoring and delivery. |
| **Rendered films** | `3 cuts (74s)` | Jugular (`30s`), Telltale (`20s`), and Wireglass (`24s`) with `en-AU` WebVTT tracks. |
| **Layout stability** | `1280x720 explicit` | Lazy `preload="none"` playback paired with pre-rendered poster JPEGs. |
| **Cross-origin media** | `CORP: cross-origin` | Set strictly on WebM, MP4, and VTT routes so sibling sites embed safely. |
| **Script policy** | `script-src 'self'` | External BLAKE3-hashed JS bundles and zero third-party player embeds. |
| **Loopback isolation** | `'self' only` | `cutaway.bordersquirrel.io` grants no loopback model access. |
| **External packages** | `0 packages` | Static delivery with zero `node_modules` tree. |

| Capability | Status | Scope |
| --- | --- | --- |
| Cutaway film gallery with 3 captioned launch cuts | **Launch ready** | Native HTML5 video with `en-AU` WebVTT tracks and keyboard controls. |
| Scripted scene authoring and multi-format packaging | **Launch ready** | Outputs matched WebM, MP4, poster JPEG, and WebVTT files. |
| Two-stage fast authoring and visual QA checks | **Launch ready** | Verifies contrast, clipping, poster framing, and caption sync. |
| Strict `script-src` and cross-origin media headers | **Launch ready** | HTML stays same-origin; public video and caption files allow embedding. |
| MIT open-source release licensing | **Launch ready** | Published on GitHub at `gofastercloud/cutaway`. |
| Native desktop live-session capture engine | **Planned** | Unqueued post-sprint future plan; automated desktop capture is not live at launch. |

## 7. Pre-Publish Gate Checklist

- [x] Page-Zone Spec Budget verified: eyebrow `3` (`<= 4`), H1 `8` (`5-9`), subtitle `22` (`18-28`), `4` unboxed ledger items (`3-4`), CTAs `3` words verb-first with zero trailing arrows.
- [x] Canonical `Cutaway` (`cutaway.bordersquirrel.io`) naming enforced with zero legacy identifiers.
- [x] MIT open-source licence stated clearly; Jugular cut marked proprietary early access.
- [x] Native desktop capture marked `Planned` on `/trust` and absent from `/` launch promises.
- [x] Free of exclamation marks, em-dashes, middots, AI clichés, filler hedges, and negative parallelism.
- [x] Australian English verified (`colour`, `en-AU`, `licence`).
