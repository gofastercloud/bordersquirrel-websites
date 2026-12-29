# Brand Positioning Brief v3: Jugular by Bordersquirrel

- **Property:** `jugular.bordersquirrel.io` (`jugular`)
- **Brand:** `Jugular by Bordersquirrel`
- **Role:** Product site for the proprietary private-beta autonomous software factory
- **Licence:** Proprietary / Private Beta (source-closed initially; no public GitHub repository link)
- **Routes:** `/` (What and Why), `/trust` (Receipts and Launch Readiness)
- **Voice:** Direct, disciplined, calm Australian English suited to sceptical staff engineers

## 1. Product Summary and Best-Fit Reader

Jugular by Bordersquirrel turns a clear engineering goal, defined change boundaries, and strict automated checks into independently reviewed patches without endless coding-agent retries. Every task stays inside its assigned scope, faces separate review, and halts on failing checks instead of quietly waiving them.

- **Best-fit reader:** Tech leads, solo builders, and platform engineers running coding agents on real repositories who are tired of rambling diffs, regressions, and edits outside assigned scope.
- **Trigger moment:** An agent broke `main`, ignored a failing check, burned tokens looping on the same disagreement, or touched unrelated files during a simple change.
- **Not for:** Quick throwaway prototypes where nobody wants verification gates, clear change boundaries, or written review rulings.

## 2. April Dunford Positioning Chain

| Link | Positioning Statement |
| --- | --- |
| **Alternative** | Unbounded coding-agent loops in shared directories, constant prompt babysitting, and ad-hoc review where one session both writes and approves its own patch. |
| **Attribute** | Strict change boundaries per task, structural separation between author and reviewer, fail-closed automated checks, and a two-cycle ceiling before one written escalation ruling. |
| **Capability** | Delegate well-defined tasks, require every patch to clear independent review plus automated pass checks, and settle deadlocks cleanly with one recorded decision. |
| **Outcome** | Less babysitting, predictable spend, clean diffs that stay inside scope, and main branches that reject broken changes automatically. |
| **Category** | Proprietary private-beta autonomous software factory with fail-closed quality gates. |

## 3. Hormozi and Haines Offer Framing

**Core Offer:** Hand over a repository goal, explicit scope boundaries, and acceptance criteria. Receive independently reviewed, check-passing patches inside a bounded two-cycle workflow where shortcuts fail closed.

| Value Equation Lever | How Jugular by Bordersquirrel Moves It |
| --- | --- |
| **Dream Outcome** | Mergeable code produced asynchronously, backed by passing checks and a clear ruling whenever reviewers disagree. |
| **Perceived Likelihood** | Author, reviewer, and escalation approver roles remain strictly separated; failing checks keep merge gates closed. |
| **Time Delay** | Inspect the bounded review workflow in under a minute, then request early access to evaluate it on real repository tasks. |
| **Effort and Sacrifice** | Define scope and acceptance criteria once instead of rewriting guardrails inside every agent prompt. |

- **Honest caveats:** Jugular by Bordersquirrel expects disciplined inputs. Vague tasks without clear acceptance criteria or clean scope boundaries get held for clarification instead of pushed through blindly. It is proprietary, source-closed software available via guided private beta early access rather than public download.
- **Low-friction first step:** Select `Inspect Workflow` to step through both cycles and escalation rulings, then select `Request Early Access`.

## 4. Headline Gate (`Now you can...`)

- **Gate draft:** `Now you can delegate coding tasks without waking up to broken builds or out-of-scope diffs.`
- **Rejected draft 1:** `Ship code through hard gates, not guesswork.` (Uses negative parallelism and hides what the reader delegates.)
- **Rejected draft 2:** `Autonomous multi-agent patch orchestration engine.` (Leads with category jargon instead of human relief.)
- **Approved `/` H1 (8 words):** `Delegate coding tasks without waking to broken builds.`

## 5. Page-Zone Spec Budget

Each zone carries one distinct job. Copy stays strictly at the black-box buyer-outcome and high-level security-guarantee level, with zero internal mechanisms, contract schemas, or private product-line names.

### Zone A: Hero (`data-zone="hero"`, What and Why Only)

Plain buyer outcomes, clear problem framing, and verb-first CTAs. Zero source-repository links, zero setup commands, zero visible prompt captions, and zero trailing arrow characters on CTAs.

- **Eyebrow (3 words, budget `<= 4`):** `Autonomous software factory`
- **H1 (8 words, budget `5-9`):** `Delegate coding tasks without waking to broken builds.`
- **Subtitle (23 words, budget `18-28`):** `Set a clear goal, explicit scope boundaries, and automated pass checks. Every patch faces independent review, capped retries, and clean stops for judgement.`
- **Primary CTA (3 words, verb-first):** `Request Early Access`
- **Secondary CTA (2 words, verb-first):** `Inspect Workflow`
- **Quiet route links:** `Read trust receipts` (`./trust/index.html`), `Watch launch film` (`https://cutaway.bordersquirrel.io/#film-jugular`)
- **Hero artwork note:** Screen-reader `alt` description only (`Jugular autonomous factory visual showing gated task review.`). Keep visible prompt captions and raw asset paths off the rendered page.

### Zone B: Unboxed Proof Ledger (`data-zone="proof"`, 4 items, budget `3-4`)

Rendered as a clean typographic ledger separated by thin hairlines, never inside bordered cards or boxes.

| Figure | Label | Plain Scope |
| --- | --- | --- |
| `2 cycles` | Review ceiling | Maximum author and reviewer rounds before escalation |
| `0 overrides` | Bypassed red gates | Failing checks halt progress until fixed |
| `Strict scope` | Change boundaries | Unrelated files stay untouched per task |
| `Private beta` | Access model | Proprietary software via early access |

### Zone C: Workflow, Guarantees, Early Access, and Trust Dossier

- **Interactive workflow explorer (`#workflow`):** Five keyboard-accessible tabs (`1. Cycle 1 Author`, `2. Cycle 1 Reviewer`, `3. Cycle 2 Author`, `4. Cycle 2 Reviewer`, `5. Escalation Ruling`) showing role, deliverable, exit condition, and stop behaviour.
- **High-level security guarantees (`#guarantees`):** Strict per-task scope, independent review, fail-closed quality gates, and capped two-cycle retries, paired with the role separation matrix (`Author`, `Reviewer`, `Escalation approver`, `Gate enforcement`).
- **Early access invitation (`#early-access`):** States clearly that Jugular by Bordersquirrel is proprietary, source-closed software available via guided private beta early access (`mailto:hello@bordersquirrel.io?subject=Jugular%20Early%20Access`), with zero public repository link.
- **Trust dossier (`#trust` and `/trust/index.html`):** High-level guarantees, access posture, and launch-readiness status.
- **Launch film link:** Points strictly out to `https://cutaway.bordersquirrel.io/#film-jugular` rather than duplicating demo-studio docs here.

## 6. High-Level Security Guarantees and Launch Readiness

| Check | Guarantee / Receipt | Scope / Caveat |
| --- | --- | --- |
| **Access and licence** | Proprietary / Private Beta | Source-closed initially under early-access terms; no public GitHub repository. |
| **Review ceiling** | `2 cycles` | Hard cap on author and reviewer rounds before a written escalation ruling. |
| **Role separation** | Independent roles | Author, reviewer, and escalation approver hold separate authority with zero self-approval. |
| **Verification gates** | Fail closed | Failing checks halt progress automatically with zero manual overrides. |
| **Scope containment** | Per-task boundary | Each task stays inside an isolated boundary restricted to its assigned scope. |
| **Site policy** | `script-src 'self'` | External hashed bundles, same-origin COOP/CORP, and `connect-src 'self'`. |

| Capability | Status | Scope |
| --- | --- | --- |
| Scoped task boundaries and isolated execution | **Launch ready** | Changes stay confined to assigned task scope. |
| Two-cycle independent review and escalation ruling | **Launch ready** | Caps retries and records one written decision on deadlock. |
| Fail-closed automated verification gates | **Launch ready** | Failing checks halt progress with zero manual overrides. |
| Proprietary private-beta onboarding (`Request Early Access`) | **Launch ready** | Enquiries route through early access with zero public repository link. |
| Expanded OS-enforced runtime isolation profiles | **Planned** | Post-sprint platform hardening beyond current task boundaries. |

## 7. Pre-Publish Gate Checklist

- [x] Paired brand naming enforced: `Jugular by Bordersquirrel` labelled `Proprietary / Private Beta` with zero public repository link.
- [x] Zero proprietary IP leaks: internal implementation details, scheduling mechanics, contract schemas, and private product-line names scrubbed completely.
- [x] Page-Zone Spec Budget verified: eyebrow `3` (`<= 4`), H1 `8` (`5-9`), subtitle `23` (`18-28`), `4` unboxed ledger items (`3-4`), CTAs `2-3` words verb-first with zero trailing arrows.
- [x] Launch film links strictly to `cutaway.bordersquirrel.io` with zero legacy names.
- [x] Free of exclamation marks, em-dashes, middots, AI clichés, filler hedges, and negative parallelism.
- [x] Australian English verified (`behaviour`, `judgement`, `licence`, `enquiries`).
