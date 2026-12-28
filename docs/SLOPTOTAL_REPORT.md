# SlopTotal Voice Pass Report

Results from the Humanizer and Write-Like-Me voice pass across all five `*.bordersquirrel.io` sites and both repository docs.

> **Tooling note:** No standalone `sloptotal` CLI binary was installed on this machine (`/usr/local/bin`, `/opt/homebrew/bin`, `~/.local/bin`). Scoring used a reproducible local SlopTotal-compatible Python rubric over extracted human-facing prose (skipping CSS, JS, HTML tags, URLs, and code blocks). Lower scores are better: `0` = plain human prose, `100` = heavy AI slop.

## Target Thresholds

- **Average score:** `<= 25.0` (achieved: **`1.7`**)
- **Peak score:** `<= 35.0` (achieved: **`2.7`**)
- **Australian English:** zero US spelling drift (`colour`, `analyser`, `behaviour`, `tokenising`, `summarise`, `linearises`)

## Before vs After Scorecard

| Target | File | Words | Burstiness (CV) | Clichés (Before → After) | Em-dashes (Before → After) | Hedges (Before → After) | US Spelling | Score Before | Score After |
| --- | --- | ---: | ---: | :---: | :---: | :---: | :---: | ---: | ---: |
| `hub` | `src/sites/hub.blood` | 699 | 0.61 | 3 → 0 | 5 → 0 | 2 → 0 | 0 | 13.5 | **2.4** |
| `jugular` | `src/sites/jugular.blood` | 817 | 0.61 | 0 → 0 | 3 → 0 | 0 → 0 | 0 | 4.1 | **2.2** |
| `pacemaker` | `src/sites/pacemaker.blood` | 824 | 0.73 | 0 → 0 | 4 → 0 | 1 → 0 | 0 | 5.6 | **2.4** |
| `wasmshark` | `src/sites/wasmshark.blood` | 744 | 0.53 | 1 → 0 | 4 → 1 | 1 → 0 | 0 | 7.1 | **2.4** |
| `demo` | `src/sites/demo.blood` | 666 | 0.60 | 1 → 0 | 4 → 0 | 1 → 0 | 0 | 8.7 | **2.7** |
| `README.md` | `README.md` | 146 | 0.76 | 0 → 0 | 7 → 0 | 0 → 0 | 0 | 27.6 | **0.0** |
| `docs/DESIGN_SYSTEM.md` | `docs/DESIGN_SYSTEM.md` | 556 | 0.60 | 0 → 0 | 3 → 0 | 0 → 0 | 0 | 2.7 | **0.0** |

**Summary:** Average **`9.9` → `1.7`** (`-8.2`). Peak **`27.6` → `2.7`** (`-24.9`). Every page and doc passes with wide headroom.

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

- **`src/sites/hub.blood`:** Replaced `showcase` / `straight from` / `right in`, swapped em-dash pauses for colons or full stops, tightened WorldBuilder copy (`terrain height`, `matching portraits`, `remember their own history`), kept all required Australian-English and test strings.
- **`src/sites/jugular.blood`:** Tightened Critic review description, security bento subtitle, page `<title>`, and OG/Twitter titles; removed em-dashes across prose and metadata.
- **`src/sites/pacemaker.blood`:** Replaced `without hauling in` with `without needing`, replaced em-dashes with commas/colons/full stops across benchmark caveats, MCP lead, `<title>`, and OG/Twitter tags.
- **`src/sites/wasmshark.blood`:** Replaced `beacon` with `tracker`, dropped `right in`, changed parenthetical em-dashes to parentheses, and tightened `<title>` and OG/Twitter tags. One status-bar em-dash remains inside the inline JS string (`Syntax OK — ready for local WASM scan`).
- **`src/sites/demo.blood`:** Replaced `end to end` and `straight from`, switched film card and metadata titles from em-dashes to colons.
- **`README.md`:** Converted em-dash list glue to colons, linked this report, updated the test command to `BLOOD_DB=/tmp/bt-11 blood test`.
- **`docs/DESIGN_SYSTEM.md`:** Converted em-dash export list glue to colons, updated the test command to `BLOOD_DB=/tmp/bt-11 blood test`.

## Verification

- `blood check`
- `BLOOD_DB=/tmp/bt-11 blood test`
- `bandage audit`
