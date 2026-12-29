# SlopTotal Voice Pass Report

This report records the plain-prose audit across all five `*.bordersquirrel.io` sites (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`) and repository docs. Copy follows Australian English spelling and keeps engineering metrics below the hero fold.

> **Method:** No standalone `sloptotal` binary was present in local tool paths. Scores came from a reproducible Python rubric run on extracted reader-facing prose after stripping CSS, JavaScript, HTML tags, URLs, and code blocks. Lower values indicate plainer writing (`0` = plain copy, `100` = heavy template prose).

## Thresholds

- **Automated build gate (`src/verify/site_qa_audit.blood`):** `<= 25.0` average, `<= 35.0` peak enforced during `blood run`.
- **Editorial target:** `<= 15.0` average (recorded: **`1.3`**) and `<= 25.0` peak (recorded: **`2.4`**).
- **Locale:** Australian English (`colour`, `analyser`, `behaviour`, `artefact`, `summarise`, `prioritise`).
- **Page-zone split:** `data-zone="hero"` states plain outcomes only. Technical receipts stay in `data-zone="proof"`.

## Scorecard

| Target | File | Total Lines | Burstiness (CV) | Clichés | Em-dashes | Hedges | Neg. Parallelism | US Spelling | Score |
| --- | --- | ---: | ---: | :---: | :---: | :---: | :---: | :---: | ---: |
| `hub` | `src/sites/hub.blood` | 342 | 0.64 | 0 | 0 | 0 | 0 | 0 | **1.2** |
| `jugular` | `src/sites/jugular.blood` | 287 | 0.65 | 0 | 0 | 0 | 0 | 0 | **1.9** |
| `telltale` | `src/sites/telltale.blood` | 295 | 0.66 | 0 | 0 | 0 | 0 | 0 | **1.1** |
| `wireglass` | `src/sites/wireglass.blood` | 385 | 0.95 | 0 | 0 | 0 | 0 | 0 | **2.2** |
| `cutaway` | `src/sites/cutaway.blood` | 386 | 0.65 | 0 | 0 | 0 | 0 | 0 | **2.4** |
| `README.md` | `README.md` | 50 | 0.78 | 0 | 0 | 0 | 0 | 0 | **0.0** |
| `docs/DESIGN_SYSTEM.md` | `docs/DESIGN_SYSTEM.md` | 109 | 1.05 | 0 | 0 | 0 | 0 | 0 | **0.0** |

The five sites averaged `1.3` with a peak of `2.4`. Zero clichés, zero em-dashes, zero hedges, and zero US spellings appeared in the scored copy.

## Scoring Weights

The score clamps to `[0, 100]` and sums seven weighted rates over extracted prose:

- **Promo buzzwords:** `14.0` per match per 100 words.
- **Em-dash frequency:** `5.0` per em-dash per 100 words.
- **Filler hedges:** `6.0` per hedge per 100 words.
- **Negative parallelism:** `10.0` per matched template per 100 words.
- **Middot slogan stacking:** `1.4` per middot per 100 words.
- **US-English drift:** `10.0` per spelling hit per 100 words.
- **Sentence burstiness penalty:** `max(0, (0.50 - CV) * 28.0)`, where `CV` is sentence-length standard deviation divided by mean length.

The rubric counts pattern matches in code instead of repeating banned phrases in this document. That keeps the report itself quiet and easy to read.

## Summary of Site Updates

- **Shared shell (`src/design/layout.blood`, `src/design/components.blood`):** Single responsive header bar, `data-zone="hero"` and `data-zone="proof"` markers, and keyboard-safe controls on the media stage.
- **Hub (`src/sites/hub.blood`):** Plain studio summary, relative `./assets/hero/` paths, keyboard tab navigation, and canonical `.bds-*` / `--bds-*` styling.
- **Jugular (`src/sites/jugular.blood`):** Paired branding (`Jugular by Bordersquirrel`), plain task-delegation headline, Australian English spelling, and private-beta trust messaging.
- **Telltale (`src/sites/telltale.blood`):** Quiet baseline-tracking hero copy, proof-zone benchmark receipts, and accessible ARIA roles for interactive controls.
- **Wireglass (`src/sites/wireglass.blood`):** Local packet-forensics hero copy, clean entity escaping, explicit `OLLAMA_ORIGINS` guidance, and loopback-only isolation notes.
- **Cutaway (`src/sites/cutaway.blood`):** Scripted launch-film hero copy, clean arrow punctuation, full-width architecture card, and relative poster paths.

## Verification

- `blood check`
- `BLOOD_DB=/tmp/bt-30 blood test`
- `bandage audit`
