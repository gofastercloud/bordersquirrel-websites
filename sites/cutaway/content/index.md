+++
title = "Cutaway: Scripted Demo Studio | BorderSquirrel"
slug = "index"
date = "2026-12-30"
status = "published"
author = "Dave Barton"
locale = "en-AU"
template = "home"
eyebrow = "Scripted demo studio"
og_image = "https://cutaway.bordersquirrel.io/hero/cutaway_hero.jpg"
canonical_url = "https://cutaway.bordersquirrel.io/"
tags = ["demo-studio", "launch-films", "captions", "open-source"]
description = "MIT open-source scripted product demo studio (v0.1.3) delivering captioned launch films with two-stage visual QA and zero third-party embeds."
+++

# Script product demos that verify cleanly before launch.

Turn real app sessions into captioned launch films from versioned scripts. Adjust timing and callouts fast, then verify frames before visitors watch.

[Preview film slate](#launch-films)
[Open studio docs](#docs)
[MIT source on GitHub](https://github.com/gofastercloud/cutaway)

![Optical prism studio artwork reflecting crimson and cyan light.](hero/cutaway_hero.jpg)

## Studio Receipts

- **v0.1.3 current release:** MIT open source at `github.com/gofastercloud/cutaway`.
- **3 planned cuts:** Jugular, Telltale, and Wireglass films in production.
- **74s target runtime:** Matched streams with Australian-English captions queued.
- **2 review passes:** Fast authoring followed by deliberate visual QA.
- **0 third-party players:** Lazy native playback with explicit 1280x720 dimensions.

## Launch Film Slate {#launch-films}

Poster plates hold the exact 16:9 frame while final WebM, MP4, and Australian-English caption files are rendered for `cutaway.bordersquirrel.io`.

### Jugular: Autonomous build factory (30s cut, in production) {#film-jugular}

Proprietary early access. Shows task planning, isolated review cycles, and release checks running over real engineering work. [Open jugular](https://jugular.bordersquirrel.io/)

### Telltale: Low-overhead metrics engine (20s cut, in production)

MIT open source. Captures live anomaly ingest, baseline drift scoring, and local agent query responses inside a tight footprint. [Open telltale](https://telltale.bordersquirrel.io/)

### Wireglass: Private packet analyser (24s cut, in production)

MIT open source. Walks through local capture loading, JA4 fingerprint filtering, session-key decryption, and zero-egress browser analysis. [Open wireglass](https://wireglass.bordersquirrel.io/)

## Two-Stage Fast Authoring and Visual QA {#docs}

Cutaway v0.1.3 is MIT open source under [gofastercloud/cutaway](https://github.com/gofastercloud/cutaway). Split quick scene drafts from final visual inspection so updates ship without brittle timeline editors.

**Platform requirement:** Apple Silicon macOS (`arm64`) with `MetalRT` and `AVFoundation` for hardware-accelerated rendering and encoding.

### Minimal Scene Snippet and Verification

Author scenes in a versioned TOML script, then run `cutaway verify` to check contrast, framing, and caption sync before encoding. See [gofastercloud/cutaway](https://github.com/gofastercloud/cutaway) for the full schema.

```toml
[film]
slug = "demo"
size = "1280x720"
[[scene]]
title = "Opening"
duration_s = 4
```

```sh
cutaway verify scene.toml
```

### Stage 1: Fast Authoring

- Order scenes, callouts, and camera moves inside versioned scripts.
- Maintain Australian-English WebVTT captions alongside each cut.
- Iterate against lightweight contact sheets before final encoding.

### Stage 2: Visual QA

- Verify text contrast, font legibility, and zero clipped labels.
- Confirm poster framing matches the opening scene composition.
- Check caption timing sync across matched WebM and MP4 outputs.

### Shared Asset Contract (pending render)

Published cuts will follow a compact path layout under `cutaway.bordersquirrel.io`. Poster plates remain live until final encodes ship.

- `jugular/`: `launch-30s.webm`, `launch-30s.mp4`, `launch-30s.en-AU.vtt`
- `telltale/`: `launch-20s.webm`, `launch-20s.mp4`, `launch-20s.en-AU.vtt`
- `wireglass/`: `launch-24s.webm`, `launch-24s.mp4`, `launch-24s.en-AU.vtt`

**Not for:** live-action film editing or unscripted broadcast production.

## Trust Dossier and Launch Readiness

- **Licence:** MIT open source at `github.com/gofastercloud/cutaway` (release v0.1.3).
- **Rendered films:** Three cuts in production. Poster plates remain live until WebM, MP4, and en-AU WebVTT files publish.
- **Layout stability:** Explicit 1280x720 dimensions with lazy `preload="none"` playback.
- **Cross-origin media:** `CORP: cross-origin` set strictly on WebM, MP4, and VTT routes so sibling sites embed safely.
- **Platform support:** Apple Silicon macOS (`arm64`, `MetalRT` and `AVFoundation`).
- **Script policy:** `script-src 'self'`, strict CSP, and `connect-src 'self'` only.
- **Analytics beacon:** Strict CSP blocks external analytics beacons, keeping pages free of visitor tracking.
- **External packages:** 0 packages, with zero `node_modules` tree.
- **Launch ready:** Scripted scene authoring, two-stage visual QA, strict headers, and MIT release v0.1.3.
- **Planned:** Final film gallery encodes and a native desktop live-session capture engine.

Honest caveat: full release encodes require deliberate review during visual QA. Automated desktop capture remains planned.

[MIT Source](https://github.com/gofastercloud/cutaway)
[BorderSquirrel Hub](https://bordersquirrel.io/)
