# SlopTotal Voice Pass Report

Results from the H2H offer-copywriting and voice pass across all five `*.bordersquirrel.io` sites (rewritten from `.agents/brands/*/product-marketing.md` using `skills/h2h-offer-copywriting/SKILL.md`) and both repository docs.

> **Tooling note:** No standalone `sloptotal` CLI binary was installed on this machine (`/usr/local/bin`, `/opt/homebrew/bin`, `~/.local/bin`). Scoring used a reproducible local SlopTotal-compatible Python rubric over extracted human-facing prose (skipping CSS, JS, HTML tags, URLs, and code blocks). Lower scores are better: `0` = plain human prose, `100` = heavy AI slop.

## Target Thresholds

- **Average score:** `<= 15.0` (achieved: **`1.3`**)
- **Peak score:** `<= 25.0` (achieved: **`2.4`**)
- **Australian English:** zero US spelling drift (`colour`, `analyser`, `behaviour`, `artefact`, `tokenising`, `summarise`, `stabilises`, `prioritise`)
- **Page-Zone Spec Budget:** `data-zone="hero"` contains plain human outcomes only (zero latency/MiB/zero-npm/pure-Blood/WASM/protocol jargon); engineering receipts live below the fold in `data-zone="proof"`

## Before vs After Scorecard

| Target | File | Words | Burstiness (CV) | Clichés | Em-dashes | Hedges | Neg. Parallelism | US Spelling | Previous | Current |
| --- | --- | ---: | ---: | :---: | :---: | :---: | :---: | :---: | ---: | ---: |
| `hub` | `src/sites/hub.blood` | 837 | 0.64 | 0 | 0 | 0 | 0 | 0 | 2.4 | **1.2** |
| `jugular` | `src/sites/jugular.blood` | 1030 | 0.65 | 0 | 0 | 0 | 0 | 0 | 2.2 | **1.9** |
| `pacemaker` | `src/sites/pacemaker.blood` | 929 | 0.66 | 0 | 0 | 0 | 0 | 0 | 2.4 | **1.1** |
| `wasmshark` | `src/sites/wasmshark.blood` | 831 | 0.95 | 0 | 0 | 0 | 0 | 0 | 2.4 | **2.2** |
| `demo` | `src/sites/demo.blood` | 758 | 0.65 | 0 | 0 | 0 | 0 | 0 | 2.7 | **2.4** |
| `README.md` | `README.md` | 141 | 0.78 | 0 | 0 | 0 | 0 | 0 | 0.0 | **0.0** |
| `docs/DESIGN_SYSTEM.md` | `docs/DESIGN_SYSTEM.md` | 457 | 1.05 | 0 | 0 | 0 | 0 | 0 | 0.0 | **0.0** |

**Summary:** Average **`1.7` → `1.3`** (budget `<= 15.0`). Peak **`2.7` → `2.4`** (budget `<= 25.0`). Zero clichés, zero em-dashes, zero hedges, zero negative-parallelism templates, and zero US spelling drift across all seven targets.

## Scoring Rubric

Composite score clamped to `[0, 100]` from extracted prose:

- **AI cliché / buzzword density:** `14.0 × hits per 100 words` (`revolutionar*`, `game-chang*`, `seamless*`, `unleash*`, `next-level`, `delv*`, `tapestry`, `synerg*`, `cutting-edge`, `empower*`, `harness*`, `effortless*`, `paradigm*`, `elevat*`, `transformativ*`, `robust`, `comprehensive`, `meticulous*`, `streamlin*`, `beacon`, `testament`, `landscape`, `realm`, `unlock*`, `supercharg*`, `holistic`, `pivotal`, `paramount`, `utiliz*`/`utilis*`, `leverag*`, `foster*`, `underscor*`, `showcas*`, `crucial`, `vital`, `curated`, `bespoke`, `frictionless`, `turnkey`, `best-in-class`, `world-class`, `state-of-the-art`, `groundbreaking`, `innovativ*`, `end-to-end`)
- **Em-dash density:** `5.0 × em-dashes per 100 words`
- **Hedge / filler phrases:** `6.0 × hits per 100 words` (`designed to`, `built to`, `allows you to`, `enables you to`, `helps you`, `ensures that`, `in order to`, `straight from`, `right in`, `without hauling`, `without dragging`)
- **Negative parallelism:** `10.0 × matches per 100 words` (`no X, no Y`, `zero X, zero Y`, `not X, Y`)
- **Middot slogan stacking:** `1.4 × middots per 100 words`
- **US-English drift:** `10.0 × hits per 100 words`
- **Burstiness penalty:** `max(0, (0.50 − CV) × 28.0)` where `CV = stddev(sentence_len) / mean(sentence_len)`

## Changes Made

- **`src/design/layout.blood` & `src/design/components.blood`:** Collapsed double-bar sticky header into a single responsive bar (switching to toggle drawer below `66rem`), added `data-zone="hero"` and `data-zone="proof"` markers, and fixed `Space` key bubbling in the video stage controller.
- **`src/sites/hub.blood`:** Category+Audience eyebrow, `"Now you can find sharp engineering tools and consistent worlds in one quiet place."`, plain hero figure caption, `< 100 KiB` payload budget receipt in `data-zone="proof"`, `./assets/hero/` relative paths, `Home`/`End` tab keyboard nav, trimmed to `369` total lines (`352` non-blank).
- **`src/sites/jugular.blood`:** Category+Audience eyebrow, `"Now you can delegate coding tasks without waking up to broken builds."`, removed debug poster strip from hero, `./assets/hero/` relative poster, Australian English `artefact`, `Home`/`End` tab keyboard nav, trimmed to `390` total lines (`373` non-blank).
- **`src/sites/pacemaker.blood`:** Category+Audience eyebrow, `"Now you can catch real service drift without running a heavy metrics cluster."`, moved interactive ECG simulation bar below `data-zone="proof"`, removed debug poster strip and negative parallelism, fixed `role="listbox"` / `role="option"` ARIA nesting with roving `tabindex` and arrow/`Home`/`End`/`Space`/`Enter` handlers, trimmed to `370` total lines (`352` non-blank).
- **`src/sites/wasmshark.blood`:** Category+Audience eyebrow, `"Now you can inspect private captures without uploading a single byte."`, fixed all literal `&amp;` double-escaping bugs, removed the remaining inline-JS em-dash, removed debug poster strip, added `SDR-001` baseline-vs-target CSP note and `OLLAMA_ORIGINS` caveat, trimmed to `383` total lines (`366` non-blank).
- **`src/sites/demo.blood`:** Category+Audience eyebrow, `"Now you can script product demos that verify cleanly before launch."`, fixed literal `-&gt;` double-escaping bug (`→`), removed duplicate `.bsq-dm-flow` trio, spanned `#arch-contract` full width to eliminate the orphan grid slot, switched all posters to `./assets/hero/`, trimmed to `363` total lines (`348` non-blank).

## Verification

- `blood check` (`ok: check`)
- `BLOOD_DB=/tmp/bt-14 blood test` (`62 passed, 0 failed`)
- `bandage audit` (`no new findings`)
