+++
title = "Jugular by Bordersquirrel: Autonomous Software Factory"
slug = "index"
date = "2026-12-30"
status = "published"
author = "Dave Barton"
locale = "en-AU"
template = "home"
og_image = "https://jugular.bordersquirrel.io/hero/jugular_poster.jpg"
canonical_url = "https://jugular.bordersquirrel.io/"
tags = ["autonomous-factory", "software-delivery", "private-beta"]
description = "Jugular by Bordersquirrel: proprietary private-beta autonomous software factory with scoped task boundaries, independent review, and fail-closed checks."
+++

# Delegate coding tasks without waking to broken builds.

Autonomous software factory.

Set a clear goal, explicit scope boundaries, and automated pass checks. Every patch faces independent review, capped retries, and clean stops for judgement.

[Request Early Access](#early-access)
[Inspect Workflow](#workflow)
[Launch film status](https://cutaway.bordersquirrel.io/#film-jugular)

![Jugular autonomous factory visual showing gated task review.](hero/jugular_poster.jpg)

## Review Guarantees

- **2 cycles:** Hard review ceiling covering maximum author and reviewer rounds before escalation.
- **0 overrides:** Failing checks halt progress until fixed, with zero bypassed red gates.
- **Strict scope:** Unrelated files stay untouched inside each task boundary.
- **Private beta:** Proprietary software available via guided early access.

## Bounded Workflow

Unbounded agent loops burn budget and drift off brief. Jugular by Bordersquirrel caps every task at two author and reviewer rounds before recording a single escalation ruling.

### 1. Cycle 1 Author

The author works inside an isolated task boundary, modifies only assigned files, and attaches focused verification tests. Exit requires all automated checks green. Blocked runs stay confined inside scope for repair.

### 2. Cycle 1 Reviewer

An independent read-only reviewer checks edge cases, clarity, and check output. Reviewers cannot edit files directly. Zero blocking findings clears the patch; otherwise numbered notes return to Cycle 2.

### 3. Cycle 2 Author

The author resolves Cycle 1 blockers specifically, adds regression checks where behaviour changed, and re-runs every verification gate. Failing gates hold progress with the full check log attached.

### 4. Cycle 2 Reviewer

The second review confirms Cycle 1 blockers are closed and no new regressions entered. If opinions still diverge, the packet escalates instead of looping.

### 5. Escalation Ruling

An independent escalation approver reviews the diff and both logs. One written ruling ends the deadlock: accept, re-slice, or stop, keeping the branch untouched until decided.

## High-Level Security Guarantees

No single role holds both the pen and the approval stamp. Automated checks stay mandatory from draft through merge readiness.

- **Strict per-task scope:** Each task stays inside its assigned set of files and an isolated working environment. Unrelated paths remain untouched when a change runs.
- **Independent review:** The role writing a patch never holds the approval stamp. Separate author, reviewer, and escalation roles prevent quiet self-approval.
- **Fail-closed quality gates:** Failing checks halt progress automatically until resolved. Red builds stay shut with zero manual waivers or skipped tests.
- **Capped two-cycle retries:** Tasks stop after two review rounds and produce one written escalation decision instead of looping endlessly over the same disagreement.

### Role Separation Matrix

- **Author:** Modifies assigned task files only. Cannot approve changes or break deadlocks.
- **Reviewer (read-only):** Cannot modify files. Approves patches only when checks pass.
- **Escalation approver:** Cannot modify files. Records the final written ruling on deadlocks.
- **Gate enforcement:** Cannot modify files. Blocks every failing check automatically.

## Proprietary Private Beta

Evaluate Jugular by Bordersquirrel on real tasks. This software is proprietary and source-closed initially, available via guided early access with no public source repository.

Bring a repository with clear acceptance criteria and strict verification checks. Vague tasks are held for clarification instead of pushed through blindly.

**Not for:** teams without automated tests or clear task definitions who want open-ended prototyping loops without review checkpoints.

[Request Early Access](mailto:hello@bordersquirrel.io?subject=Jugular%20Early%20Access)
[BorderSquirrel Hub](https://bordersquirrel.io/)

## Trust Dossier and Launch Readiness

- **Access and licence:** Proprietary private beta, source-closed initially under early-access terms, with no public source repository.
- **Review ceiling:** Two author and reviewer rounds maximum before a written escalation ruling.
- **Role separation:** Author, reviewer, and escalation approver hold separate authority with zero self-approval.
- **Verification gates:** Fail closed automatically on red checks with zero manual overrides.
- **Scope containment:** Each task stays inside an isolated boundary restricted to its assigned scope.
- **Site policy:** `script-src 'self'`, HSTS, same-origin COOP/CORP, and `connect-src 'self'`.
- **Analytics beacon:** Strict CSP blocks Cloudflare Insights, and Web Analytics should be switched off in the Cloudflare dashboard.

Readiness status:

- **Launch ready:** Scoped task boundaries, two-cycle independent review, fail-closed automated verification gates, and guided early-access onboarding.
- **Planned:** Expanded OS-enforced isolation profiles beyond current task boundaries.

Honest caveat: Jugular by Bordersquirrel expects clear goals, explicit scope boundaries, and concrete acceptance criteria. Vague tasks stop for clarification instead of guessing.
