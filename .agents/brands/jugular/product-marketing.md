# Brand Positioning Brief v2: Jugular

- **Property:** `jugular.bordersquirrel.io` (`jugular`)
- **Role:** Product site for the autonomous software factory
- **Routes:** `/` (What and Why), `/docs` (How), `/trust` (Receipts and Live-vs-Wave-2 Status)
- **Voice:** Direct, disciplined, calm Australian English suited to sceptical staff engineers

## 1. Product Summary and Best-Fit Reader

Jugular turns a repository, an explicit set of owned files, and strict automated checks into reviewed patches without endless coding-agent retries. Every task stays scoped, faces independent review, and stops on red checks instead of quietly waiving them.

- **Best-fit reader:** Tech leads, solo builders, and platform engineers running coding agents on real repositories who are tired of rambling diffs, regressions, and edits outside assigned files.
- **Trigger moment:** An agent broke `main`, ignored a failing check, burned tokens looping on the same disagreement, or touched unrelated files during a simple change.
- **Not for:** Quick throwaway prototypes where nobody wants test gates, file ownership, or written audit trails.

## 2. April Dunford Positioning Chain

| Link | Positioning Statement |
| --- | --- |
| **Alternative** | Unbounded coding-agent loops in shared worktrees, constant prompt babysitting, and ad-hoc review where one session both writes and approves its own patch. |
| **Attribute** | Scoped file ownership per task, strict separation between author and reviewer, hard mechanical gates, and a two-cycle ceiling before tie-break escalation. |
| **Capability** | Delegate well-defined tasks, force every patch past independent adversarial review plus automated checks, and resolve deadlocks with a single written ruling. |
| **Outcome** | Less babysitting, predictable token spend, clean diffs that stay inside scope, and main branches that block busted builds automatically. |
| **Category** | Autonomous software factory with hard mechanical gates. |

## 3. Hormozi and Haines Offer Framing

**Core Offer:** Hand over a repository, owned files, and acceptance criteria. Receive reviewed, tested, audit-passing patches inside a bounded two-cycle loop where shortcuts fail closed.

| Value Equation Lever | How Jugular Moves It |
| --- | --- |
| **Dream Outcome** | Mergeable code produced asynchronously, backed by passing checks and a clear ruling whenever reviewers disagree. |
| **Perceived Likelihood** | Author, Critic, and tie-breaker permissions stay separated structurally; failing checks keep the merge gate closed. |
| **Time Delay** | Walk the bounded review flow in under a minute; run the same local check command from your terminal immediately. |
| **Effort & Sacrifice** | Clear split between planning and execution means you define scope once instead of rewriting guardrails in every prompt. |

- **Honest caveats:** Jugular expects disciplined inputs. Vague tasks without clear acceptance criteria or disjoint owned files get held or re-sliced instead of pushed through blindly. OS-level kernel sandboxing is deferred to Wave 2 and is not active today.
- **Low-friction first step:** Step through the review flow to see clean passes and tie-breaker rulings before adopting the workflow.

## 4. Headline Gate (`Now you can...`)

- **Gate draft:** `Now you can delegate coding tasks without waking up to broken builds or out-of-scope diffs.`
- **Rejected draft 1:** `Ship code through hard gates, not guesswork.` (Uses negative parallelism and hides what the reader delegates.)
- **Rejected draft 2:** `Signed warrant orchestration for autonomous workers.` (Leads with internal plumbing instead of human relief.)
- **Approved `/` H1 (8 words):** `Delegate coding tasks without waking to broken builds.`

## 5. Three-Surface Content Boundary

Each route carries one distinct job. Material must stay inside its assigned surface.

### Surface 1: `/` (What and Why Only)

Plain outcomes, clear problem framing, unboxed ledger figures, and verb-first CTAs. Zero kernel or cryptographic jargon, zero setup commands, zero visible prompt captions, and zero trailing arrow characters on CTAs.

- **Eyebrow (3 words, budget `<= 4`):** `Autonomous software factory`
- **H1 (8 words, budget `5-9`):** `Delegate coding tasks without waking to broken builds.`
- **Subtitle (23 words, budget `18-28`):** `Assign a clear goal, exact owned files, and strict automated checks. Every patch faces independent review, capped retries, and clean stops for judgement.`
- **Primary CTA (3 words, verb-first):** `Walk review loop`
- **Secondary CTA (3 words, verb-first):** `Read trust receipts`
- **Quiet route link:** `Open setup docs` (`/docs`)
- **Hero artwork note:** Screen-reader `alt` description only (`Jugular autonomous factory visual showing gated task review.`). Keep visible prompt captions and raw file paths off the rendered page.

#### Unboxed Ledger Figures (4 items, budget `3-4`)

Render as a clean typographic ledger separated by thin hairlines, never inside bordered cards or boxes.

| Figure | Label | Plain Scope |
| --- | --- | --- |
| `2 cycles` | Review ceiling | Maximum Builder and Critic rounds before tie-breaker ruling |
| `0 overrides` | Bypassed red gates | Failing checks halt merge until fixed |
| `3 checks` | Required local gates | Type check, test suite, and static audit |
| `<= 600` | LOC ceiling | Non-blank production lines allowed per file |

#### `/` Section Scope

- **Why bounded loops matter:** Short comparison of unbounded agent retries versus scoped ownership and capped two-cycle escalation.
- **Role separation overview:** Plain explanation that the worker writing a patch never holds the merge stamp.
- **Launch film link:** Link out to the rendered Jugular cut on `demo.bordersquirrel.io` rather than embedding `blood.demo` or `bdd` studio docs here.

### Surface 2: `/docs` (How)

Task contracts, operational commands, and step-by-step review workflow live here.

- **Interactive two-cycle explorer:** Five keyboard-accessible tabs (`Cycle 1 Builder`, `Cycle 1 Critic`, `Cycle 2 Builder`, `Cycle 2 Critic`, `CTO Tie-Breaker`) listing authority, output artefact, exit gate, and block behaviour.
- **Task envelopes:** Document the contract seam (`owned files`, `acceptance criteria`, `verification command`, `exit verdict`) separating planning (PMOps) from execution (FactoryOps).
- **Local verification workflow:** How to run `blood check`, `blood test`, and `bandage audit` plus complexity limits (`<= 600` non-blank LOC, `<= 25` cognitive complexity).
- **Asset review workflow:** How staged imagery and demo links are checked for hash, origin, and target path before landing. Demo film authoring lives on `demo.bordersquirrel.io/docs`.

### Surface 3: `/trust` (Receipts and Live-vs-Wave-2 Honesty Table)

Separation-of-duties matrix, verification receipts, and candid boundaries distinguishing what runs today from Wave 2 OS isolation work.

#### Verified Receipts

| Check | Receipt | Scope / Caveat |
| --- | --- | --- |
| **Review ceiling** | `2 cycles` | Hard cap on Builder and Critic rounds before CTO Tie-Breaker ruling. |
| **Role separation** | Distinct roles | `Builder`, `Critic`, `CTO Tie-Breaker`, and `Control Plane` hold separate permissions. |
| **Static and test gates** | `0 errors` required | `blood check`, `blood test`, and `bandage audit` block red patches automatically. |
| **Script execution** | `script-src 'self'` | Product site ships external BLAKE3-hashed JS bundles and zero inline scripts. |
| **Asset checks** | Hash and path bound | Staged hero assets carry verified origin and destination checks before merge. |

#### Live Today vs Wave 2 Honesty Table

| Capability | Status | Honest Scope |
| --- | --- | --- |
| Scoped task ownership and isolated git worktrees | **Live today** | Each task edits an assigned file list inside a dedicated worktree. |
| Two-cycle Builder, Critic, and CTO Tie-Breaker loop | **Live today** | Caps retries and writes a binding ruling when reviewers deadlock. |
| Mechanical check gates (`check`, `test`, `audit`) | **Live today** | Failing checks keep the branch blocked with zero manual waivers. |
| Static site `script-src 'self'` and COOP/CORP headers | **Live today** | Per-site `_headers` restrict `connect-src` to `'self'` on Jugular. |
| macOS Seatbelt OS-level worker sandboxing | **Wave 2 (deferred)** | Not live today; kernel-enforced macOS process profiles are planned for Wave 2. |
| Linux Landlock OS-level worker sandboxing | **Wave 2 (deferred)** | Not live today; kernel-enforced Linux filesystem rules are planned for Wave 2. |
| Zero inline style attributes (`style-src 'self'`) | **Wave 2 (deferred)** | Product site still permits inline styles until stylesheet extraction finishes. |

## 6. Migration Notes (`src/sites/jugular.blood`)

- **Eyebrow & H1:** Keep `Autonomous software factory` and `Delegate coding tasks without waking to broken builds.` (`8` words).
- **Subtitle:** Trim to the approved `23`-word sentence above.
- **CTAs:** Remove any trailing arrow characters; use `Walk review loop` and `Read trust receipts`.
- **Unboxed ledger:** Swap boxed metric cards for an unboxed four-item hairline ledger listing only live facts (`2 cycles`, `0 overrides`, `3 checks`, `<= 600`).
- **Wave 2 honesty fix:** Remove any claim presenting macOS Seatbelt or Linux Landlock OS sandboxes as active today. Place them strictly in the `/trust` Wave 2 (deferred) rows.
- **Hero caption:** Remove visible caption text and raw asset paths from the hero figure; keep concise screen-reader `alt` text only.
- **Route split:** Move the five-tab explorer, task envelope docs, and check commands into `/docs`; move the SoD matrix and live-vs-Wave-2 honesty table into `/trust`.

## 7. Pre-Publish Gate Checklist

- [x] Three-Surface Content Boundary enforced (`/` What & Why, `/docs` How, `/trust` Receipts & Live-vs-Wave-2).
- [x] Hard word budgets verified: eyebrow `3` (`<= 4`), H1 `8` (`5-9`), subtitle `23` (`18-28`), `4` unboxed ledger items (`3-4`), CTAs `3` words verb-first with zero trailing arrows.
- [x] Deferred Wave 2 macOS Seatbelt and Linux Landlock clearly marked as not live today on `/trust` and absent from `/` promises.
- [x] Zero compiler versions, zero legacy internal jargon, zero visible prompt captions, and demo studio links point to `demo.bordersquirrel.io`.
- [x] Free of exclamation marks, em-dashes, clichés, filler hedges, and negative parallelism.
- [x] Australian English verified (`artefact`, `behaviour`, `judgement`, `practitioner`).
