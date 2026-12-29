# Brand Positioning Brief: BorderSquirrel Hub

- **Property:** `bordersquirrel.io` (`hub`)
- **Role:** Ecosystem index, shared design-system gallery, WorldBuilder landing section, and studio link to `https://davebarton.cc`
- **Primary Action:** Explore the four ecosystem tools
- **Secondary Action:** Inspect WorldBuilder
- **Voice:** Plain, wry, grounded Australian English with calm engineering confidence

## 1. Product Summary and Best-Fit Reader

BorderSquirrel is Dave Barton's workshop for small, focused software tools, one shared interface token set, and a Git-versioned worldbuilding plugin. The hub helps visiting engineers and writers pick the right tool in one glance instead of wading through fragmented repos.

- **Best-fit reader:** Staff engineers, toolmakers, security practitioners, and fiction or RPG worldbuilders who prefer sharp single-purpose utilities over sprawling SaaS suites.
- **Trigger moment:** Clicking from a release post, `davebarton.cc`, a GitHub repo, or a product subdomain to understand what ties the workshop together.
- **Not for:** Teams looking for an enterprise platform vendor, hosted multi-tenant SaaS dashboards, or commercial support contracts.

## 2. April Dunford Positioning Chain

| Link | Positioning Statement |
| --- | --- |
| **Alternative** | Scattered personal GitHub repos, heavy front-end starter templates that rot between side projects, and campaign wikis that contradict themselves by session four. |
| **Attribute** | One compiled static-first workshop sharing a single accessible colour and typography system across four products, paired with plain-text Git-versioned worldbuilding lore. |
| **Capability** | Switch between focused software tools with identical readability and keyboard behaviour, inspect live token exports on the spot, and track fictional histories in reviewable files. |
| **Outcome** | Visitors find the right tool fast, pages load cleanly on slow connections, and creators keep both code and fictional worlds coherent over years instead of rebuilding from scratch. |
| **Category** | Independent engineering workshop and open-source tool index. |

## 3. Hormozi and Haines Offer Framing

**Core Offer:** Browse four focused developer tools, inspect a live accessible design-token workbench, and clone a Git-versioned worldbuilding plugin from one fast, distraction-free index.

| Value Equation Lever | How the Hub Moves It |
| --- | --- |
| **Dream Outcome** | One calm home where reliable tools, readable interface standards, and consistent story worlds all live cleanly together. |
| **Perceived Likelihood** | Live interactive swatch/export tabs on the page itself, direct links to four working subdomains, and public verification commands. |
| **Time Delay** | Static pre-rendered page renders immediately; ecosystem switcher jumps directly to any product without sign-up walls or search friction. |
| **Effort & Sacrifice** | Skip accounts, trackers, and cookie banners; keep plain-text files you own outright. |

- **Honest caveats:** These are independent workshop tools built by one maintainer and managed autonomously. They prioritise clarity and correctness over commercial SLA tiers or sprawling plugin marketplaces.
- **Low-friction first step:** Jump straight into the tool that matches today's job, or toggle the three accent previews inside the design-system frame.

## 4. Headline Gate (`Now you can...`)

- **Gate draft:** `Now you can explore four sharp engineering tools and a shared interface kit from one fast, distraction-free page.`
- **Rejected draft 1:** `Small sharp tools, zero JavaScript bloat.` (Describes the stack rather than what the visitor can do.)
- **Rejected draft 2:** `BorderSquirrel: Pure Blood 0.0.25 ecosystem index.` (Leaks toolchain internals and version numbers above the fold.)
- **Approved Zone A headline:** `Now you can find sharp engineering tools and consistent worlds in one quiet place.`

## 5. Page-Zone Copy Spec

### Zone A: Above the Fold

Zone A contains plain human outcomes only. Zero raw latency figures, memory sizes, stack names, package claims, or internal code nouns.

- **Eyebrow:** `BorderSquirrel workshop`
- **Headline (H1):** `Now you can find sharp engineering tools and consistent worlds in one quiet place.`
- **Subtitle:** `Dave Barton builds focused software for shipping code, watching services, inspecting captures, recording product demos, and keeping long-running fictional histories straight. Open any tool below without creating an account or wading through clutter.`
- **Primary CTA:** `Explore the tools`
- **Secondary CTA:** `Open WorldBuilder`
- **Quiet author link:** `Essays and field notes at davebarton.cc`
- **Hero figure caption:** `BorderSquirrel engineering bay artwork with high-contrast crimson and cyan accents.`

### Zone B: Below-the-Fold Proof Strip

All quantitative claims and implementation receipts sit here, paired with their measurement scope.

| Metric | Receipt | Scope / Caveat |
| --- | --- | --- |
| **Edge LCP target** | `< 1.0s` | Static pre-rendered HTML with eager `1920x1080` poster artwork on Cloudflare Workers Static Assets (free tier). |
| **npm dependencies** | `0` | Built with pure Blood `0.0.25` and `pkg/html`; zero React, Vite, Next.js, or `node_modules`. |
| **Body contrast** | `18.3:1` | `#F4F6FA` body text against `#07080B` Obsidian Void (exceeds WCAG 2.2 AAA `7.0:1`). |
| **Initial payload budget** | `< 100 KiB` | HTML plus CSS budget enforced automatically by `src/verify/site_qa.blood`. |
| **Interactive JS footprint** | Minimal islands | Accent toggle, export format tabs, and copy buttons only; no SPA runtime. |

### Zone C: Mechanism and Deep-Dive Sections

- **Ecosystem bento grid:** Short, outcome-led cards linking to `jugular.bordersquirrel.io`, `pacemaker.bordersquirrel.io`, `wasmshark.bordersquirrel.io`, and `demo.bordersquirrel.io`. Note shared `BloodHeroUI v0.2.0` compatibility here rather than above the fold.
- **Design system workbench:** Interactive swatches with contrast ratios versus `#07080B`, three accent preview buttons (`Obsidian / Crimson`, `Cherenkov Cyan`, `Cardiac Pacing`), and copyable exports (`CSS Variables`, `BloodHeroUI v0.2.0`, `JSON Bundle`). Include the local verification command (`blood test && bandage audit`).
- **WorldBuilder section:** Git-versioned Markdown and YAML lore store for Antigravity, Claude Code/Cowork, and Codex. Highlight causal contradiction checking, magic-gate enforcement, the 7-view 3D/2D viewer, optional `fal.ai` artwork/maps/audio pipeline, and D&D 5e or fiction campaign briefs (`https://github.com/gofastercloud/worldbuilder`).
- **Author banner:** Calm closing invitation linking to `https://davebarton.cc`.

### Zone D: Close and Verification Action

- **Primary close CTA:** `Visit davebarton.cc`
- **Fit reminder:** Pick one tool from the switcher above when you need it; everything remains readable with keyboard navigation and reduced motion enabled.

## 6. Current Site Migration Notes (`src/sites/hub.blood`)

- **Eyebrow:** Replace `BorderSquirrel · Pure Blood 0.0.25 · Zero npm` with `BorderSquirrel workshop`. Move `Pure Blood 0.0.25` and `0 npm` into Zone B.
- **H1:** Replace `Small sharp tools, zero JavaScript bloat.` with the approved `"Now you can..."` headline above.
- **Hero subtitle:** Remove `pure-Blood` and `Cloudflare's free tier` from Zone A; place hosting and stack facts in Zone B/C.
- **Hero caption:** Replace hex token dump (`#07080B`, `#E11D48`, `#22D3EE`, `1920x1080`) with a plain visual description; keep hex values inside the Zone C swatch workbench.
- **Proof strip:** Add the `< 100 KiB` automated HTML+CSS payload budget receipt alongside the existing four metrics.

## 7. Pre-Publish Gate Checklist

- [x] Dunford chain complete (`Alternative -> Attribute -> Capability -> Outcome -> Category`).
- [x] Hormozi/Haines offer covers all four Value Equation levers and honest caveats.
- [x] Headline passes `"Now you can..."` gate with rejected drafts recorded.
- [x] Zone A free of raw latency, `MiB`/`KiB`, `pure-Blood`, `zero-npm`, `WASM`, and struct nouns.
- [x] Receipts placed strictly in Zone B/C with explicit scope.
- [x] Zero exclamation marks and zero em-dashes.
- [x] Australian English verified (`colour`, `prioritise`, `behaviour`, `practitioner`).
