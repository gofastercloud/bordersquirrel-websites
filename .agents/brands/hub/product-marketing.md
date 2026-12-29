# Brand Positioning Brief v2: BorderSquirrel Hub

- **Property:** `bordersquirrel.io` (`hub`)
- **Role:** Workshop index for four focused tools, shared design tokens, WorldBuilder lore, and studio essays at `https://davebarton.cc`
- **Routes:** `/` (What and Why), `/docs` (How), `/trust` (Receipts and Live-vs-Wave-2 Status)
- **Voice:** Plain, wry, grounded Australian English with calm engineering confidence

## 1. Product Summary and Best-Fit Reader

BorderSquirrel is Dave Barton's workshop for small, focused software tools, one shared accessible interface system, and a Git-versioned worldbuilding plugin. Visitors pick the right tool in one glance instead of digging through scattered repositories.

- **Best-fit reader:** Staff engineers, toolmakers, security practitioners, and fiction or RPG worldbuilders who favour sharp single-purpose utilities over sprawling SaaS suites.
- **Trigger moment:** Arriving from a release note, `davebarton.cc`, a repository link, or a product subdomain to see how the workshop connects.
- **Not for:** Teams shopping for an enterprise platform vendor, hosted multi-tenant dashboards, or commercial SLA contracts.

## 2. April Dunford Positioning Chain

| Link | Positioning Statement |
| --- | --- |
| **Alternative** | Scattered personal repositories, heavy front-end starter templates that rot between projects, and campaign wikis that contradict themselves by session four. |
| **Attribute** | One static-first workshop sharing a single accessible colour and typography system across four products, paired with plain-text Git-versioned lore. |
| **Capability** | Move between focused tools with identical readability and keyboard behaviour, copy verified token exports, and keep fictional histories reviewable in source control. |
| **Outcome** | Visitors locate the right tool fast, pages load cleanly on slow connections, and creators keep code and fictional worlds coherent across years. |
| **Category** | Independent engineering workshop and open-source tool index. |

## 3. Hormozi and Haines Offer Framing

**Core Offer:** Browse four focused developer tools, inspect a shared accessible token system, and open a Git-versioned worldbuilding plugin from one quiet, fast index.

| Value Equation Lever | How the Hub Moves It |
| --- | --- |
| **Dream Outcome** | One calm home where sharp tools, readable interface standards, and consistent story worlds stay aligned. |
| **Perceived Likelihood** | Direct links to four working subdomains, public build checks, and published trust receipts. |
| **Time Delay** | Static pre-rendered pages display immediately; the switcher jumps straight to each product without sign-up walls. |
| **Effort & Sacrifice** | Skip accounts, trackers, and cookie banners; keep plain-text files you own outright. |

- **Honest caveats:** These are independent workshop tools built by one maintainer. They prioritise clarity and correctness over commercial support tiers or large plugin marketplaces.
- **Low-friction first step:** Open the product matching today's job, or visit `/docs` for the shared token reference.

## 4. Headline Gate (`Now you can...`)

- **Gate draft:** `Now you can find sharp engineering tools and consistent worlds in one quiet place.`
- **Rejected draft 1:** `Small sharp tools, zero JavaScript bloat.` (Describes the stack rather than what the visitor gains.)
- **Rejected draft 2:** `BorderSquirrel open-source ecosystem index.` (Names a category label without a clear reader action.)
- **Approved `/` H1 (7 words):** `Find sharp engineering tools in one place.`

## 5. Three-Surface Content Boundary

Each route carries one distinct job. Material must stay inside its assigned surface.

### Surface 1: `/` (What and Why Only)

Plain human outcomes, problem framing, unboxed ledger figures, and calm verb-first navigation. Zero setup commands, zero toolchain internals, zero visible prompt captions, and zero trailing arrow characters on CTAs.

- **Eyebrow (2 words, budget `<= 4`):** `BorderSquirrel workshop`
- **H1 (7 words, budget `5-9`):** `Find sharp engineering tools in one place.`
- **Subtitle (23 words, budget `18-28`):** `Dave Barton builds focused software for shipping code, watching services, inspecting captures, recording product demos, and keeping long-running fictional worlds consistent without clutter.`
- **Primary CTA (3 words, verb-first):** `Explore the tools`
- **Secondary CTA (2 words, verb-first):** `Open WorldBuilder`
- **Quiet route links:** `Read the docs` (`/docs`), `Inspect trust receipts` (`/trust`), `Visit davebarton.cc`
- **Hero artwork note:** Screen-reader `alt` description only (`Workshop hero illustration with high-contrast crimson and cyan accents.`). Keep visible prompt captions and hex dumps off the rendered page.

#### Unboxed Ledger Figures (4 items, budget `3-4`)

Render as a clean typographic ledger separated by thin hairlines, never inside bordered cards or boxes.

| Figure | Label | Plain Scope |
| --- | --- | --- |
| `4` | Focused tools | Shipping, monitoring, captures, and launch demos |
| `< 1.0s` | Edge load target | Pre-rendered static pages on Cloudflare Workers |
| `18.3:1` | Body contrast | Primary text over obsidian background (exceeds AAA) |
| `< 100 KiB` | Page budget | Combined HTML and CSS ceiling checked per build |

#### `/` Section Scope

- **Tool index:** Four concise outcome summaries linking to `jugular.bordersquirrel.io`, `pacemaker.bordersquirrel.io`, `wasmshark.bordersquirrel.io`, and `demo.bordersquirrel.io`. Link `blood.demo` and `bdd` strictly to `demo.bordersquirrel.io` rather than duplicating demo-studio docs on the hub.
- **WorldBuilder summary:** One short pitch covering Git-versioned lore, contradiction checks, and the repository link (`https://github.com/gofastercloud/worldbuilder`).
- **Author note:** Calm invitation linking to `https://davebarton.cc`.

### Surface 2: `/docs` (How)

All implementation guides, copyable token exports, and setup instructions move here.

- **Design-token workbench:** Interactive swatches with contrast calculations, accent toggles (`Obsidian / Crimson`, `Cherenkov Cyan`, `Cardiac Pacing`), and copyable exports (`CSS Variables`, shared theme bundle, `JSON Bundle`).
- **Local build workflow:** Repository layout, static generation steps, and verification commands (`blood check`, `blood test`, `bandage audit`).
- **WorldBuilder usage guide:** Plain-text Markdown and YAML layout, causal contradiction checks, magic-gate rules, optional media pipeline, and 3D/2D viewer setup.
- **Cross-property routing:** Explain how `blood.demo` and `bdd` documentation live on `demo.bordersquirrel.io/docs`.

### Surface 3: `/trust` (Receipts and Live-vs-Wave-2 Honesty Table)

Verifiable security posture, accessibility math, build budgets, and an explicit record of what runs today versus what waits for Wave 2.

#### Verified Receipts

| Check | Receipt | Scope / Caveat |
| --- | --- | --- |
| **Body text contrast** | `18.3:1` | `#F4F6FA` on `#07080B` (exceeds WCAG 2.2 AAA `7.0:1` target). |
| **Initial payload** | `< 100 KiB` | Combined HTML and CSS verified automatically in `site_qa.blood`. |
| **npm dependencies** | `0` | Static build with zero `node_modules` tree or client SPA runtime. |
| **Script execution** | `script-src 'self'` | External BLAKE3-hashed JS bundles emitted under `./assets/`. |
| **Loopback isolation** | Restricted | Hub `connect-src` stays `'self'` only; no loopback Ollama grant. |

#### Live Today vs Wave 2 Honesty Table

| Capability | Status | Honest Scope |
| --- | --- | --- |
| Static HTML hub and 4 subdomain links | **Live today** | Pre-rendered with `en-AU` locale, skip link, and keyboard navigation. |
| External BLAKE3-hashed JS bundles | **Live today** | `script-src 'self'` enforced without inline scripts. |
| Per-site `_headers` with COOP and CORP | **Live today** | `same-origin` isolation emitted on HTML and script assets. |
| BLAKE3-hashed hero poster assets | **Live today** | Six staged hero posters copied with immutable caching headers. |
| Zero inline style attributes (`style-src 'self'`) | **Wave 2 (deferred)** | Inline styles remain in the baseline stylesheet policy; extraction planned. |
| Dedicated `/docs` and `/trust` route split | **Wave 2 (deferred)** | Content currently lives on a single scrolling page pending route split. |
| Full automated cross-property Lighthouse CI | **Wave 2 (deferred)** | Local QA audits pass; hosted CI reporting is planned. |

## 6. Migration Notes (`src/sites/hub.blood`)

- **Eyebrow & H1:** Keep `BorderSquirrel workshop` and `Find sharp engineering tools in one place.` (`7` words).
- **Subtitle:** Trim to the approved `23`-word sentence above.
- **CTAs:** Remove any trailing arrow characters and use `Explore the tools` and `Open WorldBuilder`.
- **Unboxed ledger:** Replace boxed metric cards below the hero with a hairline-separated unboxed ledger strip.
- **Hero caption:** Remove visible caption text from the hero figure; preserve clean screen-reader `alt` text only.
- **Route split:** Move swatch/export workbench and build commands into `/docs`, and move contrast math, CSP baseline-vs-Wave-2 table, and payload receipts into `/trust`.

## 7. Pre-Publish Gate Checklist

- [x] Three-Surface Content Boundary enforced (`/` What & Why, `/docs` How, `/trust` Receipts & Live-vs-Wave-2).
- [x] Hard word budgets verified: eyebrow `2` (`<= 4`), H1 `7` (`5-9`), subtitle `23` (`18-28`), `4` unboxed ledger items (`3-4`), CTAs `2-3` words verb-first with zero trailing arrows.
- [x] `blood.demo` and `bdd` anchored strictly on `demo.bordersquirrel.io`.
- [x] Zero compiler versions, zero legacy internal jargon, zero visible prompt captions, and honest Wave 2 status labels.
- [x] Free of exclamation marks, em-dashes, clichés, filler hedges, and negative parallelism.
- [x] Australian English verified (`colour`, `behaviour`, `prioritise`, `favour`, `practitioner`).
