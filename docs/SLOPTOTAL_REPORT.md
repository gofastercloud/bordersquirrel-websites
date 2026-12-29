# SlopTotal Voice Pass Report

This report records the plain-prose audit across all seven `*.bordersquirrel.io` sites (`hub`, `jugular`, `telltale`, `wireglass`, `cutaway`, `sightline`, `bloodpool`) and repository docs. Copy follows Australian English spelling and keeps engineering metrics below the hero fold.

> **Method:** No standalone `sloptotal` binary was present in local tool paths. Scores came from a reproducible Python rubric run on extracted reader-facing prose after stripping CSS, JavaScript, HTML tags, URLs, and code blocks. Lower values indicate plainer writing (`0` = plain copy, `100` = heavy template prose).

## Thresholds

- **Automated build gate (`src/verify/site_qa_audit.blood`):** `<= 25.0` average, `<= 35.0` peak enforced during `blood run`.
- **Editorial target:** `<= 15.0` average (recorded: **`0.4`** across the seven rendered pages) and `<= 25.0` peak (recorded: **`1.1`** across the seven rendered pages).
- **Locale:** Australian English (`colour`, `analyser`, `behaviour`, `artefact`, `summarise`, `prioritise`).
- **Page-zone split:** `data-zone="hero"` states plain outcomes only. Technical receipts stay in `data-zone="proof"`.

## Scorecard

| Target | File | Total Lines | Burstiness (CV) | Clichés | Em-dashes | Hedges | Neg. Parallelism | US Spelling | Score |
| --- | --- | ---: | ---: | :---: | :---: | :---: | :---: | :---: | ---: |
| `hub` | `src/sites/hub.blood` | 356 | 0.87 | 0 | 0 | 0 | 0 | 0 | **1.1** |
| `jugular` | `src/sites/jugular.blood` | 287 | 0.67 | 0 | 0 | 0 | 0 | 0 | **1.0** |
| `telltale` | `src/sites/telltale.blood` | 345 | 0.73 | 0 | 0 | 0 | 0 | 0 | **0.6** |
| `wireglass` | `src/sites/wireglass.blood` | 385 | 0.81 | 0 | 0 | 0 | 0 | 0 | **0.0** |
| `cutaway` | `src/sites/cutaway.blood` | 386 | 0.83 | 0 | 0 | 0 | 0 | 0 | **0.0** |
| `sightline` | `src/sites/sightline.blood` | 415 | 0.72 | 0 | 0 | 0 | 0 | 0 | **0.0** |
| `bloodpool` | `src/sites/bloodpool.blood` | 418 | 0.68 | 0 | 0 | 0 | 0 | 0 | **0.0** |
| `README.md` | `README.md` | 51 | 0.56 | 0 | 0 | 0 | 0 | 0 | **0.0** |
| `docs/DESIGN_SYSTEM.md` | `docs/DESIGN_SYSTEM.md` | 113 | 2.65 | 1 | 0 | 0 | 0 | 0 | **2.0** |

The seven rendered sites averaged `0.4` with a peak of `1.1`. Zero em-dashes, zero hedges, zero negative parallelism, and zero US spellings appeared across all seven rendered pages.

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
- **Sightline (`src/sites/sightline.blood`):** Outcome-first visual verification copy, pending benchmark caveats below the fold, MIT neutrality receipts, and Australian English spelling.
- **Bloodpool (`src/sites/bloodpool.blood`):** Outcome-first bounded pooling copy, backpressure state explorer, pending benchmark caveats below the fold, and Australian English spelling.

## Verification

- `blood check`
- `BLOOD_DB=/tmp/bt-32 blood test`
- `blood run`
- `bandage audit`
