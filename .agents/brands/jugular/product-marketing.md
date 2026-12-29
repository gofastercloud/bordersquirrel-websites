# Brand Positioning Brief: Jugular

- **Property:** `jugular.bordersquirrel.io` (`jugular`)
- **Role:** Product site for the autonomous software factory
- **Primary Action:** Walk the two-cycle review flow
- **Secondary Action:** Read security and separation rules
- **Voice:** Direct, disciplined, calm Australian English suited to sceptical staff engineers

## 1. Product Summary and Best-Fit Reader

Jugular turns a repository, a scoped goal, and strict automated checks into merged code without asking you to babysit endless coding-agent retries. Every task runs inside an isolated sandbox, faces an independent review, and stops on red checks instead of quietly waiving them.

- **Best-fit reader:** Tech leads, solo builders, and platform engineers running coding agents on real repositories who are tired of reviewing rambling diffs, chasing regressions, or watching agents edit outside their assigned files.
- **Trigger moment:** An agent broke `main`, ignored a failing check, burned tokens looping on the same disagreement, or touched unrelated files during a simple change.
- **Not for:** Quick throwaway prototypes where nobody cares about test gates, file ownership, or audit trails.

## 2. April Dunford Positioning Chain

| Link | Positioning Statement |
| --- | --- |
| **Alternative** | Unbounded coding-agent loops in shared worktrees, manual prompt babysitting, and ad-hoc PR review where the same session both writes and approves its own patch. |
| **Attribute** | OS-enforced per-task isolation, short-lived signed capability warrants, strict separation between author and reviewer, and a hard two-cycle ceiling before tie-break escalation. |
| **Capability** | Delegate scoped tasks with explicit owned files, force every patch past independent adversarial review plus mechanical checks, and resolve deadlocks with a single binding ruling. |
| **Outcome** | Less babysitting, predictable token spend, clean diffs that stay inside scope, and main branches that refuse busted builds automatically. |
| **Category** | Autonomous software factory with hard mechanical gates. |

## 3. Hormozi and Haines Offer Framing

**Core Offer:** Hand over a repo, owned files, and clear acceptance criteria. Get reviewed, tested, audit-passing patches inside a bounded two-cycle loop where shortcuts fail closed.

| Value Equation Lever | How Jugular Moves It |
| --- | --- |
| **Dream Outcome** | Mergeable code produced while you sleep, backed by passing checks and a written ruling whenever reviewers disagree. |
| **Perceived Likelihood** | Author, Critic, and tie-breaker permissions are separated structurally; red checks stay shut with zero manual overrides. |
| **Time Delay** | Walk the interactive five-stage review explorer in under a minute; run the exact same local check sequence immediately from your terminal. |
| **Effort & Sacrifice** | Clear split between planning and execution means you define scope once instead of rewriting guardrails in every prompt. |

- **Honest caveats:** Jugular enforces discipline on inputs too. Vague tasks without clear acceptance criteria or disjoint owned files get held or re-sliced instead of pushed through blindly.
- **Low-friction first step:** Step through the two-cycle review explorer below to see what happens on both clean passes and deadlocks before adopting the workflow.

## 4. Headline Gate (`Now you can...`)

- **Gate draft:** `Now you can hand coding tasks to autonomous workers without waking up to broken builds or out-of-scope diffs.`
- **Rejected draft 1:** `Ship code through hard gates, not guesswork.` (Uses negative parallelism and does not say what the reader delegates.)
- **Rejected draft 2:** `Ed25519-warranted Seatbelt and Landlock agent orchestration.` (Leaks cryptographic and kernel nouns above the fold instead of human relief.)
- **Approved Zone A headline:** `Now you can delegate coding tasks without waking up to broken builds.`

## 5. Page-Zone Copy Spec

### Zone A: Above the Fold

Zone A speaks strictly in outcomes and human trust. Zero raw latency figures, memory sizes, stack names, package claims, or internal struct/security nouns.

- **Eyebrow:** `Autonomous software factory`
- **Headline (H1):** `Now you can delegate coding tasks without waking up to broken builds.`
- **Subtitle:** `Give your coding workers a clear goal, an exact set of files, and hard checks they cannot waive. Each patch faces independent review, caps retries so loops never spin forever, and halts cleanly when human judgement is needed.`
- **Primary CTA:** `Walk the review loop`
- **Secondary CTA:** `Read the safety rules`
- **Hero figure caption:** `Thirty-second product walkthrough poster showing isolated task execution and review gates.`

### Zone B: Below-the-Fold Proof Strip

Technical receipts and hard boundaries sit directly below the fold with exact scope.

| Metric | Receipt | Scope / Caveat |
| --- | --- | --- |
| **Review ceiling** | `2 cycles` | Maximum Builder and Critic rounds before escalation to the CTO Tie-Breaker. |
| **OS isolation** | Kernel enforced | Seatbelt profiles on macOS and Landlock rules on Linux; writes pinned to the task worktree. |
| **Warrant signing** | `Ed25519` scoped | Short-lived capability grants listing exact paths, tools, and expiry; out-of-scope calls fail closed. |
| **Hand-cranking** | `0 overrides` | Red gates remain closed until code passes `blood check`, `blood test`, and `bandage audit`. |
| **Asset provenance** | `MediaAssetWarrant` | Generated posters and hero frames require verified hash, origin, and target path before merge. |
| **Launch capture** | `30s` video | Lazy `WebM` and `MP4` streams with `en-AU` captions from `demo.bordersquirrel.io`. |

### Zone C: Mechanism and Deep-Dive Sections

- **Interactive 2-Cycle Explorer:** Five keyboard-accessible tabs (`Cycle 1 Builder`, `Cycle 1 Critic`, `Cycle 2 Builder`, `Cycle 2 Critic`, `CTO Tie-Breaker`) listing authority, output artefact, exit gate, and block behaviour.
- **Security and Separation of Duties (SoD) Bento:** Seatbelt and Landlock sandboxing, short-lived `Ed25519` warrants, `MediaAssetWarrant` provenance checks, and zero hand-cranking enforcement.
- **SoD Permission Matrix:** Plain table proving `Builder`, `Critic`, `CTO Tie-Breaker`, and `Control Plane` never hold both the pen and the merge stamp.
- **FactoryOps vs PMOps Envelopes:** Shows the narrow contract seam (`owned files`, `acceptance criteria`, `signed warrant`, `exit verdict`) separating planning from execution.
- **Stack note:** Mention pure Blood `0.0.25` tooling and complexity/LOC rules (`<= 600` non-blank LOC, `<= 25` cognitive complexity) here in the deep dive.

### Zone D: Close and Verification Action

- **Command card:** `blood check && blood test && bandage audit`
- **Fit reminder:** Run the same local checks before handing a branch to the factory. Tasks stay paused cleanly rather than shipping partial work.

## 6. Current Site Migration Notes (`src/sites/jugular.blood`)

- **Eyebrow:** Replace `Jugular · Autonomous Software Factory · Pure Blood 0.0.25` with `Autonomous software factory`. Move `Pure Blood 0.0.25` into Zone C.
- **H1:** Replace `Ship code through hard gates, not guesswork.` with the approved `"Now you can..."` headline above.
- **Hero subtitle:** Move `Seatbelt`, `Landlock`, and `Ed25519` out of Zone A into Zone B/C, and drop stacked negative parallelism (`No hand-cranking, no quiet waivers, no busted builds`).
- **Hero note bar:** Remove raw asset path `/assets/hero/jugular_poster.jpg` and `blood.demo`/`bloodshot` tool names from the Zone A strip; keep video metadata tucked below the player in Zone B.

## 7. Pre-Publish Gate Checklist

- [x] Dunford chain complete (`Alternative -> Attribute -> Capability -> Outcome -> Category`).
- [x] Hormozi/Haines offer covers all four Value Equation levers and honest caveats.
- [x] Headline passes `"Now you can..."` gate with rejected drafts recorded.
- [x] Zone A free of raw latency, `MiB`/`KiB`, `pure-Blood`, `zero-npm`, `WASM`, and struct nouns.
- [x] Receipts placed strictly in Zone B/C with explicit scope.
- [x] Zero exclamation marks and zero em-dashes.
- [x] Australian English verified (`artefact`, `behaviour`, `judgement`).
