# Brand Positioning Brief v3: BorderSquirrel Hub

- **Property:** `bordersquirrel.io` (`hub`)
- **Role:** Workshop index for six focused tools (proprietary private-beta Jugular by Bordersquirrel; MIT open-source Telltale, Wireglass, Cutaway, Sightline, and Bloodpool), the MIT open-source `packages/bordersquirrel_design` interface kit (`--bds-*` / `.bds-*`), MIT open-source WorldBuilder lore, and studio essays at `https://davebarton.cc`
- **Routes:** `/` (What and Why), `/trust` (Receipts and Launch Readiness)
- **Voice:** Plain, wry, grounded Australian English with calm engineering confidence

## 1. Product Summary and Best-Fit Reader

BorderSquirrel is Dave Barton's workshop for small, focused software tools, one shared Ironbark and Obsidian interface system (`packages/bordersquirrel_design`), and a Git-versioned worldbuilding plugin (WorldBuilder). Visitors pick the right tool in one glance and see the licence model upfront: Jugular by Bordersquirrel is proprietary private-beta software, while Telltale, Wireglass, Cutaway, Sightline, Bloodpool, WorldBuilder, and the design system are MIT open source.

- **Best-fit reader:** Staff engineers, toolmakers, security practitioners, and fiction or RPG worldbuilders who favour sharp single-purpose utilities over sprawling SaaS suites.
- **Trigger moment:** Arriving from a release note, `davebarton.cc`, a repository link, or a product subdomain to see how the workshop connects.
- **Not for:** Teams shopping for an enterprise platform vendor, hosted multi-tenant dashboards, or commercial SLA contracts.

## 2. April Dunford Positioning Chain

| Link | Positioning Statement |
| --- | --- |
| **Alternative** | Scattered personal repositories, heavy front-end starter templates that rot between projects, and campaign wikis that contradict themselves by session four. |
| **Attribute** | One static-first workshop sharing the MIT open-source Ironbark and Obsidian colour and typography system across seven properties, paired with plain-text Git-versioned lore and explicit licence labels. |
| **Capability** | Move between focused tools with consistent readability and keyboard behaviour, copy verified token exports, separate proprietary private beta from MIT open source immediately, and keep fictional histories reviewable in source control. |
| **Outcome** | Visitors locate the right tool fast, pages load cleanly on slow connections, and creators keep code and fictional worlds coherent across years. |
| **Category** | Independent engineering workshop and focused tool index. |

## 3. Hormozi and Haines Offer Framing

**Core Offer:** Browse six focused developer tools, inspect the MIT open-source Ironbark and Obsidian token system, and open MIT open-source WorldBuilder from one quiet, fast index.

| Value Equation Lever | How the Hub Moves It |
| --- | --- |
| **Dream Outcome** | One calm home where sharp tools, readable interface standards, and consistent story worlds stay aligned. |
| **Perceived Likelihood** | Direct links to six product subdomains, clear licence labels, public build checks, and published trust receipts. |
| **Time Delay** | Static pre-rendered pages display immediately; the switcher jumps straight to each product without sign-up walls. |
| **Effort and Sacrifice** | Skip accounts, trackers, and cookie banners; adopt MIT open-source tools directly or request early access for Jugular by Bordersquirrel without guesswork. |

- **Honest caveats:** These are independent workshop tools built by one maintainer. They prioritise clarity and correctness over large plugin marketplaces. Jugular by Bordersquirrel is proprietary and source-closed initially, available via private beta early access only.
- **Low-friction first step:** Open the product matching today's job, or jump to `#design-system` to copy Ironbark and Obsidian token exports.

## 4. Headline Gate (`Now you can...`)

- **Gate draft:** `Now you can find sharp engineering tools and consistent worlds in one quiet place.`
- **Rejected draft 1:** `Small sharp tools, zero JavaScript bloat.` (Describes the stack rather than what the visitor gains.)
- **Rejected draft 2:** `BorderSquirrel software ecosystem index.` (Names a category label without a clear reader action.)
- **Approved `/` H1 (7 words):** `Find sharp engineering tools in one place.`

## 5. Page-Zone Spec Budget

Each zone carries one distinct job. Material stays inside its assigned zone.

### Zone A: Hero (`data-zone="hero"`, What and Why Only)

Plain human outcomes, problem framing, clear licence cues, and calm verb-first navigation. Zero setup commands, zero toolchain internals, zero visible prompt captions, and zero trailing arrow characters on CTAs.

- **Eyebrow (2 words, budget `<= 4`):** `BorderSquirrel workshop`
- **H1 (7 words, budget `5-9`):** `Find sharp engineering tools in one place.`
- **Subtitle (23 words, budget `18-28`):** `Dave Barton builds focused software for shipping code, watching services, inspecting captures, recording product demos, and keeping long-running fictional worlds consistent without clutter.`
- **Primary CTA (3 words, verb-first):** `Explore the tools`
- **Secondary CTA (2 words, verb-first):** `Open WorldBuilder`
- **Quiet route links:** `Inspect trust receipts` (`./trust/index.html`), `Visit davebarton.cc`
- **Hero artwork note:** Screen-reader `alt` description only (`Workshop hero illustration with high-contrast crimson and cyan accents.`). Keep visible prompt captions and hex dumps off the rendered page.

### Zone B: Unboxed Proof Ledger (`data-zone="proof"`, 4 items, budget `3-4`)

Rendered as a clean typographic ledger separated by thin hairlines, never inside bordered cards or boxes.

| Figure | Label | Plain Scope |
| --- | --- | --- |
| `6` | Focused tools | Shipping, monitoring, captures, demos, symbol graphs, and model routing |
| `< 1.0s` | Edge load target | Pre-rendered static pages on Cloudflare Workers |
| `18.3:1` | Body contrast | Primary text over obsidian background (exceeds AAA) |
| `< 100 KiB` | Page budget | Combined HTML and CSS ceiling checked per build |

### Zone C: Ecosystem, Specimen, WorldBuilder, and Trust Dossier

- **Tool index (`#ecosystem`):** Six concise outcome summaries with explicit licence labels:
  - `jugular.bordersquirrel.io` (Jugular by Bordersquirrel; Proprietary, Private Beta; CTA `Request Early Access`, no public repository link).
  - `telltale.bordersquirrel.io` (MIT open source at `https://github.com/gofastercloud/telltale`).
  - `wireglass.bordersquirrel.io` (MIT open source at `https://github.com/gofastercloud/wireglass`).
  - `cutaway.bordersquirrel.io` (MIT open source at `https://github.com/gofastercloud/cutaway`). Launch films and studio documentation live on `cutaway.bordersquirrel.io`.
  - `sightline.bordersquirrel.io` (MIT open source at `https://github.com/gofastercloud/sightline`).
  - `bloodpool.bordersquirrel.io` (MIT open source at `https://github.com/gofastercloud/bloodpool`).
- **Design system specimen (`#design-system`):** Interactive Ironbark and Obsidian accent toggles plus copyable `CSS Variables`, `Ironbark`, and `JSON Bundle` exports from `packages/bordersquirrel_design`.
- **WorldBuilder summary (`#worldbuilder`):** MIT open-source licensing, Git-versioned Markdown and YAML lore, causal contradiction checks, magic-gate rules, interactive viewer, and repository link (`https://github.com/gofastercloud/worldbuilder`).
- **Trust dossier (`#trust` and `/trust/index.html`):** Contrast receipts, CSP headers, payload budget, licence split, and launch-readiness matrix.
- **Author note (`#dave-barton`):** Calm invitation linking to `https://davebarton.cc`.

## 6. Licence Matrix and Launch Readiness

| Project | Licence | Public Repo |
| --- | --- | --- |
| **Jugular by Bordersquirrel** | Proprietary / Private Beta | None (`Request Early Access`) |
| **Telltale** | MIT open source | `https://github.com/gofastercloud/telltale` |
| **Wireglass** | MIT open source | `https://github.com/gofastercloud/wireglass` |
| **Cutaway** | MIT open source | `https://github.com/gofastercloud/cutaway` |
| **Sightline** | MIT open source | `https://github.com/gofastercloud/sightline` |
| **Bloodpool** | MIT open source | `https://github.com/gofastercloud/bloodpool` |
| **WorldBuilder** | MIT open source | `https://github.com/gofastercloud/worldbuilder` |
| **`packages/bordersquirrel_design`** | MIT open source | Included in workshop repository |

### Verified Receipts

| Check | Receipt | Scope / Caveat |
| --- | --- | --- |
| **Body text contrast** | `18.3:1` | `#F4F6FA` on `#07080B` (exceeds WCAG 2.2 AAA `7.0:1` target). |
| **Ironbark contrast** | `>= 7.0:1` | Warm editorial paper palette audited for WCAG 2.2 AAA body readability. |
| **Initial payload** | `< 100 KiB` | Combined HTML and CSS verified automatically on every build. |
| **External packages** | `0 packages` | Static build with zero `node_modules` tree or client SPA runtime. |
| **Script policy** | `script-src 'self'` | External BLAKE3-hashed JS bundles and same-origin COOP/CORP headers. |
| **Loopback isolation** | Restricted | Hub `connect-src` stays `'self'` only; no loopback Ollama grant. |

## 7. Pre-Publish Gate Checklist

- [x] Page-Zone Spec Budget verified: eyebrow `2` (`<= 4`), H1 `7` (`5-9`), subtitle `23` (`18-28`), `4` unboxed ledger items (`3-4`), CTAs `2-3` words verb-first with zero trailing arrows.
- [x] Six-tool index and seven-property switcher match live `src/sites/hub.blood` and `src/sites/trust_pages.blood`.
- [x] Licence boundary enforced: Jugular by Bordersquirrel labelled `Proprietary / Private Beta` with zero public repo link; sibling tools, WorldBuilder, and `packages/bordersquirrel_design` labelled MIT open source.
- [x] Canonical `Ironbark and Obsidian` / `--bds-*` / `.bds-*` naming used throughout with zero legacy identifiers.
- [x] Free of exclamation marks, em-dashes, middots, AI clichés, filler hedges, and negative parallelism.
- [x] Australian English verified (`colour`, `behaviour`, `prioritise`, `favour`, `practitioner`, `licence`).
