---
name: h2h-offer-copywriting
description: Human-to-human (H2H) positioning and offer copywriting skill for BorderSquirrel websites. Applies April Dunford positioning, Hormozi and Haines offer framing, the "Now you can..." headline gate, zero exclamation marks, the Page-Zone Spec Budget, SlopTotal voice limits, and Australian English.
---

# H2H Offer Copywriting (`*.bordersquirrel.io`)

Operational guide for writing, auditing, and revising product-marketing briefs and site copy across BorderSquirrel properties (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, and `bloodpool`).

Read alongside `AGENTS.md`, `docs/REQUIREMENTS.md`, `docs/SLOPTOTAL_REPORT.md`, and the matching brand brief in `.agents/brands/<slug>/product-marketing.md`.

## 1. Core Principles

Write to a smart, sceptical engineer as one human speaking to another. Lead with what changes in their week, not what sits inside the compiler.

- **Clarity beats cleverness.** A reader scanning on a phone should understand the offer in five seconds.
- **Outcomes earn attention; receipts earn trust.** Put the relief above the fold and the proof right underneath it.
- **Honesty protects credibility.** Name measurement scope, transport limits, and who the tool is not for.
- **Calm authority.** Drop hype, shouting, and exclamation marks.

## 2. April Dunford Positioning Chain

Every brand brief builds positioning strictly in this five-step causal order:

```text
Alternative -> Attribute -> Capability -> Outcome -> Category
```

| Step | Question to Answer | Common Mistake |
| --- | --- | --- |
| **Alternative** | What does the reader use or tolerate today if this product disappears? | Naming a fictional rival instead of real workarounds (scripts, cloud buckets, GUI editors, manual PR review). |
| **Attribute** | Which concrete, verifiable fact is true here and missing from those alternatives? | Listing generic adjectives ("fast", "modern", "secure"). |
| **Capability** | What does that attribute make possible in day-to-day work? | Jumping straight to slogans without explaining the mechanism. |
| **Outcome** | What measurable time, risk, noise, or cost drops for the reader? | Restating the feature as a benefit. |
| **Category** | Which familiar shelf makes that outcome obvious at a glance? | Inventing a vague category nobody searches for or recognises. |

Always pair the chain with two short boundaries:

- **Best-fit reader:** who feels the pain strongly enough to act today.
- **Not for:** who should keep using their current setup.

## 3. Hormozi and Haines Offer Framing

Frame each page around a concrete, low-risk offer rather than a feature list.

### Value Equation (Alex Hormozi)

Shape copy to move all four levers in the reader's favour:

| Lever | Direction | Copy Rule |
| --- | --- | --- |
| **Dream Outcome** | Increase | Name the specific end state the reader wants (merged clean code, calm nights, private packet triage, repeatable launch clips). |
| **Perceived Likelihood** | Increase | Back claims with reproducible receipts, exact test scopes, and visible interactive proof below the fold. |
| **Time Delay** | Decrease | Show how fast the reader reaches a first signal or result (preview filter syntax immediately, copy one setup prompt, run one check command). |
| **Effort & Sacrifice** | Decrease | Remove setup friction, account creation, vendor lock-in, and data uploads wherever verified. |

### H2H Offer Rules (Craig Haines Style)

1. **Name the exact problem** in the reader's own words before mentioning the tool.
2. **State the trade cleanly:** what you do, what you get, and what stays out of the way.
3. **Lower perceived risk** with honest scope boundaries (for example, local execution, read-only exploration, or explicit caveats where numbers shift).
4. **Offer one calm primary action** and one secondary learning link. Avoid competing calls to action.

## 4. The "Now you can..." Headline Gate

Every above-the-fold hero headline must pass the `"Now you can..."` gate before it ships.

### Procedure

1. Draft the raw transformation sentence:
   `"Now you can [plain verb + concrete outcome] [without the status-quo headache]."`
2. Test three checks:
   - Does a reader who has never heard of the product understand what they can do?
   - Does it describe a real change in capability rather than internal implementation?
   - Is every word verifiable against the repository or docs?
3. Treat `"Now you can..."` strictly as a mental-test drafting gate: strip the literal `"Now you can "` prefix before shipping so the live H1 leads with the active verb and concrete outcome (concise 2-3 lines on desktop).
4. Record the raw gate sentence, two rejected drafts (with reasons), and the approved headline inside the brand brief so reviewers can verify the gate mechanically.

### Examples

- **Pass:** `"Now you can inspect private network captures inside your browser without uploading a single byte."`
- **Pass (trimmed):** `"Inspect private captures without uploading a byte."`
- **Fail:** `"Next-generation zero-egress WebAssembly packet forensics."` (jargon, category puffery, no clear human action)
- **Fail:** `"Pure Blood 0.0.25 metrics in 1.45 MiB."` (leaks implementation and raw memory figures above the fold)

## 5. Page-Zone Spec Budget

Separate human meaning from engineering receipts by page zone. This keeps first impressions readable for both executives and senior engineers while giving sceptics full proof one scroll down.

| Zone | Page Region | Allowed Content | Strictly Forbidden |
| --- | --- | --- | --- |
| **Zone A** | Above the fold (hero eyebrow, H1, lead copy, primary and secondary CTAs, hero figure caption) | Plain pain, `"Now you can..."` outcome, human verb CTAs, descriptive visual caption | Raw latency figures, `MiB`/`KiB`/`MB`/`GB` memory sizes, `pure-Blood`, `Pure Blood`, `zero-npm`, `0 npm`, `WASM`, `WebAssembly`, internal struct or type names, file paths, socket addresses |
| **Zone B** | Proof strip (immediately below the hero) | Verified counts, scoped benchmark figures, contrast ratios, egress guarantees, dependency counts, short caveats explaining conditions | Unqualified marketing superlatives, mixed transport claims (such as quoting in-process speed as network speed) |
| **Zone C** | Deep-dive and mechanism sections | Technical names, protocols, interactive playgrounds, comparison tables, architecture diagrams, honest baseline-versus-target security notes | Filler marketing fluff, hidden limitations, contradicting Zone B figures |
| **Zone D** | Close and verification band | Single concrete next step, local verification command, honest fit reminder, calm outbound link | Artificial urgency, countdowns, guilt-trip secondary links |

**Note on product names containing acronyms:** if a product name itself carries a technical acronym (such as a packet analyser wordmark), keep it in the page chrome and document title rather than repeating standalone technical acronyms in Zone A hero prose.

## 6. Punctuation, Voice, and Spelling Laws

All copy authored under this skill must meet every rule below:

- **Zero exclamation marks:** never use exclamation marks in headings, body prose, CTAs, captions, notes, or tables. Confidence sounds steady.
- **Australian English strictly:** `colour`, `analyser`, `behaviour`, `visualiser`, `summarise`, `tokenise`, `serialise`, `linearise`, `authorisation`, `stabilise`, `prioritise`, `organise`, `recognise`, `optimise`, `artefact`, `defence`, `centre`, `favour`, `licence` (noun), `license` (verb), `en-AU`. Zero US spelling drift.
- **Zero AI clichés:** ban buzzwords tracked in `docs/SLOPTOTAL_REPORT.md` (including `revolutionary`, `game-changing`, `seamless`, `unleash`, `next-level`, `delve`, `tapestry`, `synergy`, `cutting-edge`, `empower`, `harness`, `effortless`, `paradigm`, `elevate`, `transformative`, `robust`, `comprehensive`, `meticulous`, `streamline`, `beacon`, `testament`, `landscape`, `realm`, `unlock`, `supercharge`, `holistic`, `pivotal`, `paramount`, `utilise`, `leverage`, `foster`, `underscore`, `showcase`, `crucial`, `vital`, `curated`, `bespoke`, `frictionless`, `turnkey`, `best-in-class`, `world-class`, `state-of-the-art`, `groundbreaking`, `innovative`, `end-to-end`).
- **Zero em-dashes:** use colons, commas, parentheses, or full stops instead.
- **Zero filler hedges:** drop `designed to`, `built to`, `allows you to`, `enables you to`, `helps you`, `ensures that`, `in order to`, `straight from`, `right in`, `without hauling`, and `without dragging`.
- **Zero negative parallelism templates:** avoid stacked `no X, no Y` or `zero X, zero Y` cadences and `not X, Y` slogans.
- **Zero middot slogan stacking:** write proper sentences in prose rather than chaining fragments with middots.
- **Sentence rhythm:** mix short declarative statements with medium explanatory sentences so reading feels human.
- **SlopTotal targets:** keep prose at or below `15.0` average and `25.0` peak per `docs/REQUIREMENTS.md`.

## 7. Brand Brief Schema

Each `.agents/brands/<slug>/product-marketing.md` file uses these seven sections:

1. **Product Summary and Best-Fit Reader**
2. **April Dunford Positioning Chain** (`Alternative -> Attribute -> Capability -> Outcome -> Category`)
3. **Hormozi and Haines Offer Framing** (Core offer, Value Equation table, honest caveats, low-friction first step)
4. **Headline Gate** (`Now you can...` draft, rejected drafts with reasons, approved Zone A headline)
5. **Page-Zone Copy Spec** (Zone A above the fold, Zone B proof strip receipts, Zone C mechanism and caveats, Zone D close)
6. **Current Site Migration Notes** (specific lines in `src/sites/<slug>.blood` that belong in Zone B or Zone C rather than Zone A)
7. **Pre-Publish Gate Checklist**

## 8. Pre-Publish Audit Checklist

Run this audit before approving any brand brief or landing-page diff:

- [ ] Dunford chain covers all five links in order (`Alternative -> Attribute -> Capability -> Outcome -> Category`).
- [ ] Offer framing addresses all four Value Equation levers plus honest caveats and one clear first step.
- [ ] Headline passes the `"Now you can..."` gate with rejected drafts documented.
- [ ] Zone A contains zero raw latency figures, zero `MiB`/`KiB`/`MB`/`GB`, zero `pure-Blood`, zero `zero-npm`, zero standalone `WASM`/`WebAssembly`, and zero struct or type nouns.
- [ ] Every quantitative claim lives in Zone B or Zone C with scope and caveats attached.
- [ ] Zero exclamation marks appear anywhere in the file.
- [ ] Zero em-dashes appear anywhere in prose.
- [ ] Australian English spelling verified with zero US drift.
- [ ] Voice stays plain and human with zero banned clichés, hedges, or slogan stacking.
- [ ] Non-blank line count stays under 600 LOC per file.
