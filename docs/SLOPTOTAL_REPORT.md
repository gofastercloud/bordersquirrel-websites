# SlopTotal Voice and H2H Copywriting Audit Report

This report records the H2H offer, Page-Zone Spec Budget, headline-gate, IP-boundary, and plain-prose audit across all seven `*.bordersquirrel.io` sites (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`) and repository docs. Copy follows Australian English spelling and keeps engineering metrics below the hero fold.

> **Method:** No standalone `sloptotal` binary was present in local tool paths. Scores come from the repository's reproducible scoring rubric mirrored in Python over extracted prose after stripping CSS, JavaScript, HTML tags, URLs, and fenced or inline code blocks. Lower values indicate plainer writing (`0` = plain copy, `100` = heavy template prose).

## Thresholds and Editorial Gates

- **Automated build gate (`src/verify/site_qa_audit.blood`):** `<= 25.0` average, `<= 35.0` peak enforced during `blood run`.
- **Editorial target:** `<= 15.0` average and `<= 25.0` peak across rendered pages.
- **Locale:** Australian English (`colour`, `analyser`, `behaviour`, `artefact`, `summarise`, `prioritise`, `judgement`, `organisation`, `licence`, `enquiries`).
- **Voice constraints:** Zero exclamation marks, zero em-dashes, zero promotional buzzwords, zero filler hedges, zero negative parallelism, and zero legacy tokens.
- **Jugular IP boundary:** Public copy uses `Jugular by Bordersquirrel` and `Proprietary / Private Beta` with zero internal mechanism terms and zero public repository links.
- **Page-zone budget:** Eyebrow `<= 4` words, H1 `5-9` words (derived from the `Now you can...` gate), subtitle `18-28` words, unboxed proof ledger `3-4` items, CTAs `2-3` verb-first words with zero trailing arrow glyphs.

## Seven-Site H2H Headline Gate and Page-Zone Budget

| Site | Gate Draft (`Now you can...`) | Live H1 | Eyebrow | H1 | Subtitle | CTAs | Ledger | Status |
| --- | --- | --- | ---: | ---: | ---: | :---: | ---: | --- |
| `hub` | Now you can find sharp engineering tools and consistent worlds in one quiet place. | Find sharp engineering tools in one place. | 2 | 7 | 23 | 3 / 2 | 4 | Pass |
| `jugular` | Now you can delegate coding tasks without waking up to broken builds or out-of-scope diffs. | Delegate coding tasks without waking to broken builds. | 3 | 8 | 23 | 3 / 2 | 4 | Pass |
| `telltale` | Now you can catch real service drift and stop false alerts without running a heavy metrics cluster. | Catch real service drift without heavy metrics clusters. | 3 | 8 | 22 | 3 / 3 | 4 | Pass |
| `wireglass` | Now you can inspect private packet captures in your browser without uploading traffic or keys to a cloud server. | Inspect private captures without uploading a byte. | 3 | 7 | 21 | 3 / 3 | 4 | Pass |
| `cutaway` | Now you can script reproducible product demos and catch visual bugs before a launch film ships. | Script product demos that verify cleanly before launch. | 3 | 8 | 22 | 3 / 3 | 4 | Pass |
| `sightline` | Now you can give coding agents exact code scope and check edits against syntax contracts before merging. | Give coding agents exact code scope before they edit. | 3 | 9 | 25 | 2 / 3 | 0 | Follow-up: add 3-4 ledger items |
| `bloodpool` | Now you can route multi-provider agent traffic behind local privacy guards with warm caches and clean failover. | Route multi-provider agent traffic with strict local guardrails. | 5 | 8 | 31 | 3 / 3 | 0 | Follow-up: trim eyebrow, subtitle, add ledger |

### Recommended Tightened Copy (Follow-Up Source Tasks)

Source templates under `src/sites/` lie outside this documentation task's file ownership, so recommended adjustments are recorded here for the next code pass:

- **`bloodpool` (`src/sites/bloodpool.blood`):** Trim eyebrow from `5` words to `4` (`Agent and LLM multiplexer`). Trim subtitle from `31` words to `23` (`Route warm agent calls behind one local daemon. Enforce privacy, network, and residency rules, pin prefix caches, and fail over without language lock-in.`). Add a `4`-item unboxed proof ledger directly below the hero.
- **`sightline` (`src/sites/sightline.blood`):** Add a `3-4`-item unboxed proof ledger (`< 2 KiB` capsule cap, `Offline`, `MIT`, `Zero lock-in`) directly below the hero while keeping benchmarks marked pending.
- **Middot cleanup (`hub`, `jugular`, `telltale`):** Replace UI middot separators inside kicker strings and badges with colons or commas so raw prose scores drop closer to `0.0`.

## SlopTotal Scorecard (Measured Against Current Repo)

| Target | File | Lines | Burstiness (CV) | Clichés | Em-dashes | Hedges | Neg. Parallelism | Excl. | Legacy / IP Leaks | Raw Score |
| --- | --- | ---: | ---: | :---: | :---: | :---: | :---: | :---: | :---: | ---: |
| `hub` | `src/sites/hub.blood` | 356 | 1.01 | 0 | 0 | 0 | 0 | 0 | 0 / n/a | **0.9** |
| `jugular` | `src/sites/jugular.blood` | 287 | 0.96 | 0 | 0 | 0 | 0 | 0 | 0 / 0 | **1.7** |
| `telltale` | `src/sites/telltale.blood` | 345 | 1.07 | 0 | 0 | 0 | 0 | 0 | 0 / n/a | **1.0** |
| `wireglass` | `src/sites/wireglass.blood` | 385 | 1.28 | 0 | 0 | 0 | 0 | 0 | 0 / n/a | **0.9** |
| `cutaway` | `src/sites/cutaway.blood` | 386 | 1.20 | 0 | 0 | 0 | 0 | 0 | 0 / n/a | **1.1** |
| `sightline` | `src/sites/sightline.blood` | 415 | 1.08 | 0 | 0 | 0 | 0 | 0 | 0 / n/a | **2.5** |
| `bloodpool` | `src/sites/bloodpool.blood` | 418 | 0.96 | 0 | 0 | 0 | 0 | 0 | 0 / n/a | **0.7** |
| `README.md` | `README.md` | 51 | 0.60 | 0 | 0 | 0 | 0 | 0 | 0 / n/a | **0.0** |
| `docs/DESIGN_SYSTEM.md` | `docs/DESIGN_SYSTEM.md` | 113 | 2.65 | 1 | 0 | 0 | 0 | 2 | 0 / n/a | **2.0** |

The seven source files averaged **`1.3`** with a peak of **`2.5`** when scored over raw quoted literals. Zero em-dashes, zero filler hedges, zero negative parallelism, zero exclamation marks, zero legacy tokens, and zero Jugular IP leaks appeared across all seven sites. Non-zero literal scores come strictly from code-side token names: CSS property strings, schema.org JSON-LD licence keys, and UI middot characters. Reader-facing prose contains zero US spellings and zero promotional buzzwords.

In `docs/DESIGN_SYSTEM.md`, the single cliché hit is a substring match on the CSS surface token name `elevated`, and the two exclamation marks occur in CSS override declarations or comment syntax rather than prose.

## Scoring Weights

The score clamps to `[0, 100]` and sums seven weighted rates over extracted prose:

- **Promo buzzwords:** `14.0` per match per 100 words.
- **Em-dash frequency:** `5.0` per em-dash per 100 words.
- **Filler hedges:** `6.0` per hedge per 100 words.
- **Negative parallelism:** `10.0` per matched template per 100 words.
- **Middot slogan stacking:** `1.4` per middot per 100 words.
- **US-English drift:** `10.0` per spelling hit per 100 words.
- **Sentence burstiness penalty:** `max(0, (0.50 - CV) * 28.0)`, where `CV` is sentence-length standard deviation divided by mean length.

The rubric counts pattern matches in code instead of repeating banned phrases inside this document.

## Brand Brief Alignment Pass

All five brand positioning briefs under `.agents/brands/` were updated to v3 to match the live seven-site ecosystem, canonical `Ironbark and Obsidian` (`--bds-*` / `.bds-*`) naming, explicit licence boundaries, Page-Zone Spec Budgets, and `Now you can...` headline gates:

- **Hub (`.agents/brands/hub/product-marketing.md`):** Updated from four to six focused tools and canonical `packages/bordersquirrel_design` exports.
- **Jugular by Bordersquirrel (`.agents/brands/jugular/product-marketing.md`):** Enforced paired branding, `Proprietary / Private Beta` posture, zero public repository links, and zero internal mechanism leaks.
- **Cutaway (`.agents/brands/demo/product-marketing.md`):** Aligned to `cutaway.bordersquirrel.io` with MIT open-source attribution and three rendered launch cuts.
- **Telltale (`.agents/brands/*/product-marketing.md`, metrics brief):** Aligned to `telltale.bordersquirrel.io`, `tt_*` MCP tools, and commit `2209af5` Apple Silicon benchmark receipts with candid caveats.
- **Wireglass (`.agents/brands/*/product-marketing.md`, packet brief):** Aligned to `wireglass.bordersquirrel.io`, zero-egress posture, and pinned loopback `OLLAMA_ORIGINS` guidance.

## Verification

- `BLOOD_DB=/tmp/bt-37 blood test`
- Python copy, legacy-token, Jugular IP-leak, exclamation-mark, and SlopTotal check across all six edited files.
