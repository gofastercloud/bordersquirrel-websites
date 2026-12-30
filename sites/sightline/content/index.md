+++
title = "Sightline: Polyglot AST Symbol-Graph | BorderSquirrel"
slug = "index"
date = "2026-12-30"
status = "published"
author = "Dave Barton"
locale = "en-AU"
template = "home"
eyebrow = "Polyglot AST symbol-graph"
og_image = "https://sightline.bordersquirrel.io/hero/sightline_poster.jpg"
canonical_url = "https://sightline.bordersquirrel.io/"
tags = ["ast", "symbol-graph", "code-intelligence", "open-source"]
description = "MIT open-source polyglot AST symbol-graph (v0.1.1), change-scope closure, sub-2 KiB signature capsule, and AST ChangeContract verifier with zero language lock-in."
+++

# Give coding agents exact code scope before they edit.

Index polyglot syntax trees into one local symbol-graph, compute minimal change-scope closures, pack compact signature capsules, and verify edits with AST ChangeContracts. Zero language lock-in.

[Explore capabilities](#profiles)
[View MIT source](https://github.com/gofastercloud/sightline)
[Measurement scope](#benchmarks)

![Precision optical glass prism and machined lens on a dark measurement grid refracting cyan and amber light beams.](hero/sightline_poster.jpg)

## Core Guarantees

- **5 supported languages:** Blood, Rust, Go, TypeScript/JavaScript, and Python.
- **v0.1.1 current release:** MIT open source at `github.com/gofastercloud/sightline`.
- **Under 2 KiB signature capsule:** Strict byte cap for compact contract context.
- **Offline execution posture:** Local syntax parsing without running build scripts.
- **Zero language lock-in:** Works across mixed-language repositories without an LSP.

## Capability Profiles {#profiles}

Read exact symbols and contracts, never bloated file dumps. Every pass runs offline against local syntax trees with zero language plugin server required.

- **Symbol-graph:** Parses mixed-language source trees into one local graph of symbols, types, traits, imports, and call edges. Fails closed when syntax errors break strict indexing.
- **Scope closure:** Computes transitive change-scope closures from target symbols or diff hunks before edits start. Returns a bounded deterministic dependency set.
- **Signature capsule:** Packs public signatures, types, and immediate graph edges into a payload under 2 KiB. Trims non-essential body tokens cleanly.
- **ChangeContracts:** Compares edited syntax trees against declared AST ChangeContracts. Halts CI when an edit violates a declared structural rule.
- **Local posture:** Runs strictly offline without executing repository build scripts. Rejects symlink escapes and stops immediately on unauthorised traversal.

### Quickstart (Install and Build)

```sh
git clone https://github.com/gofastercloud/sightline && cd sightline && blood build --release
```

### Example Invocations (CLI Contract)

```sh
sightline index --repo . --out ./graph
sightline closure --diff HEAD~1 --depth 2
sightline capsule --symbol auth::verify --max-bytes 2048
sightline verify --contract ./change-contract.json
sightline check --offline --no-follow-symlinks .
```

### Sample Signature Capsule Output

Illustrative output shape for `sightline capsule --symbol auth::verify --max-bytes 2048` (strictly capped below 2 KiB):

```text
symbol: auth::verify (fn, pub)
sig:    verify(token: &str, clock_s: u64) -> Result<Claims, AuthError>
file:   src/auth/verify.rs:42
calls:  auth::decode_header, auth::check_expiry, crypto::verify_sig
called: http::middleware::require_auth, cli::whoami
bytes:  290 / 2048 (truncated: false)
```

## Zero Runtime Lock-In

Sightline stays independent of your application language. Keep your existing compiler, test runner, and CI host.

1. **Index:** Parse mixed-language source trees into one deterministic symbol-graph without running untrusted build scripts.
2. **Slice:** Compute tight change-scope closures and emit signature capsules under 2 KiB for focused agent or reviewer context.
3. **Verify:** Gate pull requests and automated edits against structural syntax contracts with plain exit codes.

**Not for:** replacing runtime integration tests, fuzzing, or human review of business logic.

## Benchmark Plan and Scope {#benchmarks}

No synthetic or estimated timings sit on this page. Each workload below will record hardware specs, commit SHA, and cold versus warm conditions once published at [gofastercloud/sightline](https://github.com/gofastercloud/sightline).

- **Workstation caveats:** Local runs reflect dedicated CPU cores, warm filesystem cache, and fast NVMe reads. Never extrapolate laptop timings directly to shared CI runners.
- **Shared CI runner caveats:** Virtualised CI runners add noisy neighbours, cold repository clones, and disk throttling. Report median and p95 together with core count.

Planned workloads (all pending run):

- Cold polyglot AST index across mixed languages.
- Incremental change-scope closure after a single-file diff.
- Signature capsule packing enforcing the 2 KiB payload ceiling.
- AST ChangeContract verification against declared contract rules.

## Trust Dossier and Launch Readiness

- **Licence:** MIT open source at `github.com/gofastercloud/sightline` (release v0.1.1).
- **Stack lock-in:** None. Indexes polyglot repositories locally with zero runtime framework dependency.
- **Data handling:** Symbol graphs, capsules, and cached artefacts stay on your workstation or CI runner.
- **Site policy:** `script-src 'self'`, strict CSP, and zero third-party trackers.
- **Launch ready:** Polyglot AST symbol-graph, change-scope closure, sub-2 KiB signature capsule, AST ChangeContract verifier, and MIT release v0.1.1.
- **Planned:** Published AST benchmark suite with reproducible hardware receipts.

Honest caveat: AST symbol-graphs and ChangeContracts catch structural scope breaks quickly. They do not replace runtime tests, fuzzing, or human review of business logic.

[MIT Source](https://github.com/gofastercloud/sightline)
[BorderSquirrel Hub](https://bordersquirrel.io/)
