+++
title = "Bloodpool: Agent & LLM Multiplexer | BorderSquirrel"
slug = "index"
date = "2026-12-30"
status = "published"
author = "Dave Barton"
locale = "en-AU"
template = "home"
eyebrow = "Agent and LLM multiplexer"
og_image = "https://bloodpool.bordersquirrel.io/hero/bloodpool_poster.jpg"
canonical_url = "https://bloodpool.bordersquirrel.io/"
tags = ["llm-router", "multiplexer", "dlp", "open-source"]
description = "MIT open-source warm multi-provider agent and LLM multiplexer daemon (v0.1.1) with local credential zeroisation, Layer-1 DLP, SSRF, and residency guards, prefix-cache pinning, failover, optional Telltale telemetry, and zero Blood lock-in."
+++

# Multiplex agent traffic with local credential zeroisation, Layer-1 DLP/SSRF, and pinned prefix caches.

Route warm agent calls behind one local daemon. Zeroise credentials in memory, screen outbound payloads at Layer 1, pin shared prefix caches, and fail over without language lock-in.

[Inspect daemon states](#pool-model)
[View MIT source](https://github.com/gofastercloud/bloodpool)
[Measurement scope](#benchmarks)
[Trust dossier](#trust)

![Precision machined metallic manifold routing emerald and copper channels through a central valve junction.](hero/bloodpool_poster.jpg)

## Core Guarantees

- **v0.1.1 current release:** MIT open source at `github.com/gofastercloud/bloodpool`.
- **Local credential zeroisation:** API keys stay inside daemon custody and wipe cleanly on release.
- **Layer-1 local guard:** DLP, SSRF, and residency screening run before outbound dispatch.
- **Warm prefix caching:** Canonicalised prompts pin repeat turns to warm provider routes.
- **Zero lock-in:** Standard HTTP endpoints fit any coding agent, CLI, or service.

## Daemon Routing States {#pool-model}

These states illustrate routing and Layer-1 guard behaviour under changing provider conditions. They are conceptual views, not measured benchmark output.

- **Prefix-cache hit (cache pinned):** Warm routes hold. Canonicalised system prompts and shared tool definitions pin repeat turns onto the same cached provider slot, skipping redundant cold context uploads across long sessions.
- **Layer-1 guard block (blocked locally):** Stopped on host. Outbound prompts carrying credentials, disallowed regional targets, or loopback and cloud metadata URLs halt locally with a redacted audit reason.
- **Rate-limit backoff (adaptive pacing):** Provider throttling triggers immediate multiplicative backoff. Once responses steady, concurrency climbs back additively to smooth concurrent agent bursts without retry storms.
- **Provider failover (fallback active):** Outages drain eligible requests onto a healthy fallback that satisfies the same residency rule. Optional Telltale counters record every switch.

## Run One Daemon Beside Any Agent Stack

Bloodpool shares a workshop name, yet clients never adopt a new language. Standard HTTP endpoints and plain policy rules fit any coding agent, CLI, or service.

- **Layer-1 guard:** Screen outbound prompts for secrets, drop private metadata URLs, and enforce regional routing before packets leave the host.
- **Warm routing:** Pin canonical prefixes to warm provider caches, pace bursts with adaptive throttling, and fail over cleanly.
- **Optional telemetry:** Emit optional health, cache-hit, and guard-block counters to Telltale when enabled. Standalone runs work with zero collector.

### Quickstart (3 Commands)

Clone, build, and bind the daemon on loopback only. See [gofastercloud/bloodpool](https://github.com/gofastercloud/bloodpool) for full policy config flags and release notes.

```sh
git clone https://github.com/gofastercloud/bloodpool && cd bloodpool
blood build --release
./bloodpool --listen 127.0.0.1:8080
```

Send one local smoke-test request against the loopback endpoint:

```sh
curl -sf http://127.0.0.1:8080/v1/chat/completions \
  -H "content-type: application/json" \
  -d '{"model":"default","messages":[{"role":"user","content":"ping"}]}'
```

**OS support matrix:**

- **macOS (Apple Silicon, arm64):** Primary development target. Run the loopback smoke test above before wiring live providers.
- **Linux (x86_64 and arm64):** Supported target. Validate DLP, SSRF, and residency policies on your host kernel prior to production cutover.

**Not for:** replacing upstream model safety evaluations or catching secrets leaked outside the daemon boundary.

## Benchmark Plan and Scope {#benchmarks}

No estimated throughput or tail-latency numbers appear here. Verified runs at [gofastercloud/bloodpool](https://github.com/gofastercloud/bloodpool) will record hardware, commit SHA, concurrency, and upstream provider conditions.

- **Local daemon caveats:** Same-host tests isolate Layer-1 DLP, SSRF, and prefix-pinning overhead without remote TLS handshakes or model queueing. Never quote local numbers as live provider latency.
- **Live provider caveats:** Remote LLM calls add regional latency, provider rate limits, and prompt cache expiry variance. Always inspect p50, p95, p99, and fallback counts side by side.

Planned workloads (all pending run):

- Layer-1 DLP and SSRF inspection before outbound dispatch.
- Canonical prefix-cache pinning across concurrent multi-turn agent sessions.
- Adaptive pacing under provider throttling and burst load.
- Failover and optional Telltale metric emission.

## Trust Dossier and Launch Readiness {#trust}

- **Licence:** MIT open source at `github.com/gofastercloud/bloodpool` (release v0.1.1).
- **Language lock-in:** None. Any coding agent or HTTP client connects with zero Blood lock-in.
- **Credential custody:** Local credential zeroisation wipes key buffers on release inside daemon scope.
- **Guard posture:** Fail-closed Layer 1 DLP, SSRF, and residency policies reject non-compliant calls locally.
- **Telemetry:** Optional native Telltale export when configured. Standalone runs need no collector.
- **Site policy:** `script-src 'self'`, strict CSP, and zero third-party trackers.
- **Launch ready:** Layer-1 guard, canonical prefix-cache pinning, adaptive pacing, failover, optional Telltale telemetry, and MIT release v0.1.1.
- **Planned:** Published local and multi-provider benchmark suite with reproducible runs.

Honest caveat: a local multiplexer cannot fix weak upstream models or leaked secrets sent outside its boundary. Test DLP and residency policies against real payload behaviour before production cutover.

[Trust dossier](#trust)
[MIT Source](https://github.com/gofastercloud/bloodpool)
[BorderSquirrel Hub](https://bordersquirrel.io/)
