# Brand Positioning Brief v2: Jugular

- **Property:** `jugular.bordersquirrel.io` (`jugular`)
- **Role:** Product site for the proprietary autonomous software factory (source-closed initially; early access only)
- **Licence:** Proprietary, source-closed initially. No public GitHub repository link.
- **Routes:** `/` (What and Why), `/docs` (How), `/trust` (Receipts and Launch Readiness)
- **Voice:** Direct, disciplined, calm Australian English suited to sceptical staff engineers

## 1. Product Summary and Best-Fit Reader

Jugular turns a clear engineering goal, defined change boundaries, and strict automated checks into independently reviewed patches without endless coding-agent retries. Every task stays inside its assigned scope, faces separate review, and halts on failing checks instead of quietly waiving them.

- **Best-fit reader:** Tech leads, solo builders, and platform engineers running coding agents on real repositories who are tired of rambling diffs, regressions, and edits outside assigned scope.
- **Trigger moment:** An agent broke `main`, ignored a failing check, burned tokens looping on the same disagreement, or touched unrelated files during a simple change.
- **Not for:** Quick throwaway prototypes where nobody wants verification gates, clear change boundaries, or written review rulings.

## 2. April Dunford Positioning Chain

| Link | Positioning Statement |
| --- | --- |
| **Alternative** | Unbounded coding-agent loops in shared directories, constant prompt babysitting, and ad-hoc review where one session both writes and approves its own patch. |
| **Attribute** | Strict change boundaries per task, structural separation between author and reviewer, fail-closed automated checks, and a two-cycle ceiling before a binding escalation ruling. |
| **Capability** | Delegate well-defined tasks, require every patch to clear independent review plus automated pass checks, and settle deadlocks cleanly with one written decision. |
| **Outcome** | Less babysitting, predictable spend, clean diffs that stay inside scope, and main branches that reject broken changes automatically. |
| **Category** | Proprietary autonomous software factory with fail-closed quality gates. |

## 3. Hormozi and Haines Offer Framing

**Core Offer:** Hand over a repository goal, explicit scope boundaries, and acceptance criteria. Receive independently reviewed, check-passing patches inside a bounded two-cycle workflow where shortcuts fail closed.

| Value Equation Lever | How Jugular Moves It |
| --- | --- |
| **Dream Outcome** | Mergeable code produced asynchronously, backed by passing checks and a clear ruling whenever reviewers disagree. |
| **Perceived Likelihood** | Author, reviewer, and escalation approver roles remain strictly separated; failing checks keep merge gates closed. |
| **Time Delay** | Inspect the bounded review workflow in under a minute, then request early access to evaluate it on real repository tasks. |
| **Effort & Sacrifice** | Define scope and acceptance criteria once instead of rewriting guardrails inside every agent prompt. |

- **Honest caveats:** Jugular expects disciplined inputs. Vague tasks without clear acceptance criteria or clean scope boundaries get held for clarification instead of pushed through blindly. Jugular is proprietary and source-closed initially, available via early access rather than public download.
- **Low-friction first step:** Select `Inspect Workflow` to step through clean passes and escalation rulings, then select `Request Early Access`.

## 4. Headline Gate (`Now you can...`)

- **Gate draft:** `Now you can delegate coding tasks without waking up to broken builds or out-of-scope diffs.`
- **Rejected draft 1:** `Ship code through hard gates, not guesswork.` (Uses negative parallelism and hides what the reader delegates.)
- **Rejected draft 2:** `Autonomous multi-agent patch orchestration engine.` (Leads with category jargon instead of human relief.)
- **Approved `/` H1 (8 words):** `Delegate coding tasks without waking to broken builds.`

## 5. Three-Surface Content Boundary

Each route carries one distinct job. Material must stay inside its assigned surface.

### Surface 1: `/` (What and Why Only)

Plain buyer outcomes, clear problem framing, unboxed ledger figures, and verb-first CTAs. Zero internal implementation details, zero source-repository links, zero setup commands, zero visible prompt captions, and zero trailing arrow characters on CTAs.

- **Eyebrow (3 words, budget `<= 4`):** `Autonomous software factory`
- **H1 (8 words, budget `5-9`):** `Delegate coding tasks without waking to broken builds.`
- **Subtitle (23 words, budget `18-28`):** `Set a clear goal, explicit scope boundaries, and automated pass checks. Every patch faces independent review, capped retries, and clean stops for judgement.`
- **Primary CTA (3 words, verb-first):** `Request Early Access`
- **Secondary CTA (2 words, verb-first):** `Inspect Workflow`
- **Quiet route link:** `Read trust receipts` (`/trust`)
- **Hero artwork note:** Screen-reader `alt` description only (`Jugular autonomous factory visual showing gated task review.`). Keep visible prompt captions and raw asset paths off the rendered page.

#### Unboxed Ledger Figures (4 items, budget `3-4`)

Render as a clean typographic ledger separated by thin hairlines, never inside bordered cards or boxes.

| Figure | Label | Plain Scope |
| --- | --- | --- |
| `2 cycles` | Review ceiling | Maximum author and reviewer rounds before escalation |
| `0 overrides` | Bypassed red gates | Failing checks halt progress until fixed |
| `Strict scope` | Change boundaries | Unrelated files stay untouched per task |
| `Closed source` | Access model | Proprietary software via early access |

#### `/` Section Scope

- **Why bounded loops matter:** Short comparison of unbounded agent retries versus strict scope boundaries and capped two-cycle escalation.
- **Role separation overview:** Plain explanation that the author writing a patch never holds the approval stamp.
- **Access posture:** State clearly that Jugular is proprietary and source-closed initially. Provide `Request Early Access` instead of any public repository link.
- **Launch film link:** Link out to the rendered Jugular cut on `demo.bordersquirrel.io` rather than duplicating `blood.demo` or `bdd` studio docs here.

### Surface 2: `/docs` (How)

Buyer-facing workflow documentation strictly describing black-box inputs, outcomes, and review steps. Do not expose internal architecture, scheduling mechanics, sandboxing internals, or proprietary contract schemas.

- **Interactive workflow explorer:** Five keyboard-accessible tabs (`Cycle 1 Author`, `Cycle 1 Reviewer`, `Cycle 2 Author`, `Cycle 2 Reviewer`, `Escalation Ruling`) showing each role's responsibility, buyer-visible deliverable, exit condition, and stop behaviour.
- **Scoping effective tasks:** Plain guide to writing clear goals, explicit change boundaries, concrete acceptance criteria, and expected pass checks so teams get predictable results.
- **Verification expectations:** How type checks, automated tests, and static quality checks gate every patch before review concludes.
- **Early access onboarding:** How to submit a `Request Early Access` enquiry and what to expect during guided onboarding. Demo film authoring lives on `demo.bordersquirrel.io/docs`.

### Surface 3: `/trust` (Receipts and Launch Readiness)

High-level security guarantees, separation-of-duties posture, licensing clarity, and launch-readiness status.

#### High-Level Security Guarantees and Receipts

| Check | Guarantee / Receipt | Scope / Caveat |
| --- | --- | --- |
| **Access and licence** | Proprietary (source-closed) | Distributed under commercial/early-access terms initially; no public GitHub repository. |
| **Review ceiling** | `2 cycles` | Hard cap on author and reviewer rounds before a written escalation ruling. |
| **Role separation** | Independent roles | Author, reviewer, and escalation approver hold separate authority; zero self-approval. |
| **Verification gates** | Fail closed | Failing checks block merge readiness automatically with zero manual waivers. |
| **Scope containment** | Per-task boundary | Each task executes inside an isolated boundary restricted to its assigned scope. |
| **Product site headers** | `script-src 'self'`, `style-src 'self'` | External BLAKE3-hashed JS bundles, extracted CSS, COOP/CORP `same-origin`, `connect-src 'self'`. |

#### Launch Readiness and Planned Items

| Capability | Status | Scope |
| --- | --- | --- |
| Scoped task boundaries and isolated execution | **Launch ready** | Changes remain confined to assigned scope inside isolated task environments. |
| Two-cycle independent review and escalation ruling | **Launch ready** | Caps retries and produces a binding written decision on deadlock. |
| Fail-closed automated verification gates | **Launch ready** | Failing checks halt progress automatically with zero manual overrides. |
| Proprietary early-access onboarding (`Request Early Access`) | **Launch ready** | Public site directs prospects to early access and workflow inspection with no public repo link. |
| Static site security headers (`script-src 'self'`, `style-src 'self'`, COOP/CORP) | **Launch ready** | Per-site `_headers` restrict `connect-src` to `'self'` on Jugular. |
| Expanded OS-enforced runtime isolation profiles | **Planned** | Post-sprint platform hardening beyond current task isolation boundaries. |

## 6. Migration Notes (`src/sites/jugular.blood`)

- **Eyebrow & H1:** Keep `Autonomous software factory` and `Delegate coding tasks without waking to broken builds.` (`8` words).
- **Subtitle:** Use the approved `23`-word sentence above.
- **CTAs and licence boundary:** Remove any public GitHub repo link or open-source phrasing. Set primary CTA to `Request Early Access` and secondary CTA to `Inspect Workflow` with zero trailing arrow characters.
- **Unboxed ledger:** Render four black-box ledger figures (`2 cycles`, `0 overrides`, `Strict scope`, `Closed source`) separated by hairlines.
- **IP scrubbing:** Remove any internal engineering jargon, contract field names, code-size thresholds, or private product-line names from all routes. Keep every claim strictly at the buyer-outcome and high-level security-guarantee level.
- **Hero caption:** Remove visible caption text and raw asset paths from the hero figure; keep concise screen-reader `alt` text only.
- **Route split:** Keep the five-tab workflow explorer, task scoping guide, and early-access onboarding in `/docs`; keep the security guarantees, licence statement, and launch-readiness status in `/trust`.

## 7. Pre-Publish Gate Checklist

- [x] Strict IP and licence boundary enforced: Jugular labelled proprietary and source-closed initially, zero public GitHub repo link, CTAs set to `Request Early Access` and `Inspect Workflow`.
- [x] Internal mechanisms, contract schemas, and private product lines scrubbed; descriptions stay strictly black-box buyer outcomes and high-level security guarantees.
- [x] Three-Surface Content Boundary enforced (`/` What & Why, `/docs` How, `/trust` Receipts & Launch Readiness).
- [x] Hard word budgets verified: eyebrow `3` (`<= 4`), H1 `8` (`5-9`), subtitle `23` (`18-28`), `4` unboxed ledger items (`3-4`), CTAs `2-3` words verb-first with zero trailing arrows.
- [x] Written for end-of-sprint launch readiness with only genuinely post-sprint work marked `Planned`.
- [x] Zero compiler versions, zero visible prompt captions, and demo studio links point to `demo.bordersquirrel.io`.
- [x] Free of exclamation marks, em-dashes, clichés, filler hedges, and negative parallelism.
- [x] Australian English verified (`behaviour`, `judgement`, `practitioner`, `licence`, `enquiry`).
