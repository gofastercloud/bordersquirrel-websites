+++
title = "Wireglass: Private Packet Analyser | BorderSquirrel"
slug = "index"
date = "2026-12-30"
status = "published"
author = "Dave Barton"
locale = "en-AU"
template = "home"
eyebrow = "Private packet forensics"
og_image = "https://wireglass.bordersquirrel.io/hero/wireglass_poster.jpg"
canonical_url = "https://wireglass.bordersquirrel.io/"
tags = ["packet-analyser", "ja4", "security", "open-source"]
description = "MIT open-source browser packet analyser (v0.1.1): zero-upload capture inspection, JA4 filter syntax, SSLKEYLOGFILE decryption, and loopback Ollama triage."
+++

# Inspect private captures without uploading a byte.

Open sensitive traffic logs on your own machine, filter conversations cleanly, decrypt sessions in memory, and keep optional assistant help offline.

[Try filter examples](#filter-playground)
[Review trust receipts](#trust)
[MIT source on GitHub](https://github.com/gofastercloud/wireglass)

![Wireglass packet inspection visual highlighting local analysis.](hero/wireglass_poster.jpg)

## Privacy Invariants

- **v0.1.1 current release:** MIT open source at `github.com/gofastercloud/wireglass`.
- **0 bytes packet egress:** Captures stay inside volatile browser memory.
- **0 external packages:** Static delivery without heavy client frameworks.
- **Tab RAM session keys:** Cleared automatically when the browser tab closes.
- **Loopback optional triage:** Local model only, fails cleanly offline.

## JA4 and Display Filter Examples {#filter-playground}

Draft Wireshark display filters and inspect JA4 TLS fingerprint structure locally. Tokenising and validation run offline with zero network requests.

- **JA4 TLS 1.3:** `tls.handshake.ja4 == "t13d1516h2_8daaf6152771_e5627efa2ab1"` decodes as TCP, TLS 1.3, Domain SNI, 15 ciphers, 16 extensions, ALPN `h2`.
- **TLS ClientHello SNI:** `tls.handshake.type == 1 && tls.handshake.extensions_server_name contains "bordersquirrel"` matches ClientHello frames carrying that SNI.
- **TCP SYN scan:** `tcp.flags.syn == 1 && tcp.flags.ack == 0` isolates SYN packets without ACK.
- **HTTP and DNS errors:** `http.response.code >= 400 || dns.flags.rcode != 0` highlights HTTP faults and DNS error codes.
- **JA4 QUIC and HTTP3:** `tls.handshake.ja4 == "q13d0311h3_55b375c5d22e_4117e2a0290d"` decodes as QUIC, TLS 1.3, Domain SNI, 3 ciphers, 11 extensions, ALPN `h3`.

**Filter reference note:** Expressions follow standard Wireshark display filter syntax for TLS, JA4, TCP, HTTP, and DNS fields. Supported field tables and operator grammar live in [gofastercloud/wireglass](https://github.com/gofastercloud/wireglass).

**Not for:** distributed fleet capture storage or multi-terabyte archival PCAP indexing.

## Local Data Flow and Loopback Model Setup

Every stage stays inside your workstation boundary. Wireglass v0.1.1 is MIT open source under [gofastercloud/wireglass](https://github.com/gofastercloud/wireglass) and requires no collector server.

1. **Capture:** Read PCAP and PCAPNG files directly via the File API into volatile linear browser memory.
2. **Decrypt:** Match `CLIENT_RANDOM` secrets from `SSLKEYLOGFILE` in RAM to unwrap TLS 1.2 and 1.3 frames.
3. **Fingerprint:** Compute deterministic JA4 hashes and filter flows with zero server round-trips.
4. **Triage:** Optional POST to `http://127.0.0.1:11434` to summarise anomalies offline via a local Ollama daemon.

When enabling optional local triage, pin `OLLAMA_ORIGINS` strictly to `https://wireglass.bordersquirrel.io` (never wildcard `*`). If Ollama is stopped or absent, capture inspection continues cleanly offline.

### Local WASM Launch Snippet

Clone the repository and serve the local static bundle with zero backend collectors:

```sh
git clone https://github.com/gofastercloud/wireglass
python3 -m http.server 8080 --directory wireglass/dist
```

Open `http://127.0.0.1:8080` in your browser to run the local WASM analyser offline; point `--directory` at your build output if compiling from source.

## Trust Dossier and Launch Readiness {#trust}

Auditable browser boundaries, zero-egress guarantees, and current launch readiness for Wireglass v0.1.1.

- **Licence:** MIT open source at `github.com/gofastercloud/wireglass` (release v0.1.1).
- **Packet egress:** 0 bytes. PCAP and PCAPNG bytes stay in volatile tab memory with zero remote collector.
- **Session keys:** Tab RAM only. `SSLKEYLOGFILE` secrets are never serialised to `localStorage`, `sessionStorage`, or `IndexedDB`.
- **Script policy:** `script-src 'self'`, strict CSP, and zero inline script execution.
- **Analytics beacon:** Strict CSP blocks external analytics beacons, keeping pages free of visitor tracking.
- **Per-site `connect-src`:** Loopback Ollama access (`http://127.0.0.1:11434`) is isolated exclusively to `wireglass.bordersquirrel.io`.
- **Cross-origin headers:** Same-origin COOP and CORP headers emitted on HTML documents and script assets.
- **External packages:** 0 packages, with zero `node_modules` tree or third-party tracker scripts.
- **Launch ready:** Volatile in-tab parsing, strict script policy, loopback isolation, same-origin headers, and MIT release v0.1.1.
- **Planned:** `COEP: require-corp` for future threaded worker memory.

Honest caveat: HTTP headers cannot defend against a compromised endpoint or malicious browser extensions holding broad host permissions. Local model triage relies on a user-managed Ollama daemon.

[MIT Source](https://github.com/gofastercloud/wireglass)
[BorderSquirrel Hub](https://bordersquirrel.io/)
