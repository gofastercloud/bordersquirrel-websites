+++
title = "HistoryBuff: Causal Worldbuilding Engine | BorderSquirrel"
slug = "index"
date = "2026-12-30"
status = "published"
author = "Dave Barton"
locale = "en-AU"
template = "home"
eyebrow = "Causal worldbuilding engine"
og_image = "https://historybuff.bordersquirrel.io/hero/historybuff_hero.jpg"
canonical_url = "https://historybuff.bordersquirrel.io/"
tags = ["historybuff", "worldbuilding", "cartography", "open-source"]
description = "MIT open-source offline-first worldbuilding engine (v0.1.0) with custom dual-era calendars, causal timeline validation, bounded map layers, content-addressed media tracking, and spoiler-free story or campaign briefs."
+++

# Build fictional worlds that remember their history.

Keep settings, custom calendars, interactive maps, and story assets inside plain Git repositories. Catch broken timelines, impossible travel dates, and stray cross-references before they sneak into chapter one or session zero.

[Quickstart commands](#quickstart)
[Explore capabilities](#capabilities)
[Trust dossier](#trust)
[MIT source on GitHub](https://github.com/gofastercloud/historybuff)
[BorderSquirrel Hub](https://bordersquirrel.io/)

![Machined brass astrolabe and magnetic compass resting on matte obsidian beside layered dark slate contour plates.](hero/historybuff_hero.jpg)

## Current Receipts

- **v0.1.0 release:** MIT open source at [gofastercloud/historybuff](https://github.com/gofastercloud/historybuff).
- **114/114 tests passing:** Covers dual-era calendar arithmetic, causal cycle detection, map bounds, readability, and media manifests.
- **Two-repo split:** The engine never stores live worlds or generated media. Your canon stays in its own clean repository.
- **Offline first:** Edit locally, diff changes in pull requests, and inspect everything without a cloud account.

## Key Capabilities {#capabilities}

Long campaigns and multi-book series collapse when lore lives in scattered notes. HistoryBuff checks every link, date, and map pin fail-closed so the setting holds together as it grows.

- **Causal integrity:** Flags impossible chronologies, dependency cycles, and broken cross-references immediately. Run `why` to trace why an event happened and `impact` to list every downstream place, faction, or character affected.
- **Custom dual-era calendars:** Model irregular months, era transitions, and historical offsets without spreadsheets or hand arithmetic.
- **Bounded cartography:** Define explicit coordinate systems (`cartesian`, `equirectangular`, or `hex`), map bounds, typed layers, and era visibility windows so borders and towns appear only when they exist.
- **Content-addressed media tracking:** Registry hashes (SHA-256) tie portraits, regional maps, and audio cues directly to canonical entries. Generation spend tracking stops duplicate requests from billing twice or losing provenance.
- **Story and campaign studio:** Generates spoiler-free short-story briefs, D&D 5e campaign briefs, compiled Markdown or HTML chapters, and readability scores that flag flat prose.
- **Local atlas and agent tools:** Builds a self-contained seven-view HTML viewer, serves a loopback Web UI, and exposes read-only JSON-RPC MCP tools over stdio for coding assistants.

## Init and Quickstart {#quickstart}

Clone the engine, build the release binary, and scaffold a fresh world repository outside the engine directory. See [gofastercloud/historybuff](https://github.com/gofastercloud/historybuff) for full manifest schemas and agent options.

```sh
git clone https://github.com/gofastercloud/historybuff && cd historybuff
blood build --release
historybuff init my-world
historybuff validate my-world
historybuff viewer my-world --out my-world-atlas
```

Open `my-world-atlas/index.html` to inspect timelines, causal links, and maps locally. Run `historybuff serve my-world` for the loopback Web UI, or `historybuff why <id> my-world` and `historybuff impact <id> my-world` to inspect history graphs from your terminal.

**Not for:** collaborative real-time wiki editing or hosting live multiplayer tabletop sessions.

## Trust Dossier and Launch Readiness {#trust}

- **Runtime footprint:** Standalone pure-Blood binary (`v0.1.0`) with zero Python or Node runtime dependencies.
- **Licence:** MIT open source at [gofastercloud/historybuff](https://github.com/gofastercloud/historybuff).
- **Test coverage:** 114/114 unit tests passing across calendars, causal graphs, map bounds, readability, and media manifests.
- **Repository boundary:** Strict two-repo split keeps live worlds, drafts, and generated artwork completely separate from engine source.
- **Asset hygiene:** SHA-256 content-addressed registry and duplicate-safe spend tracking prevent untracked media drift.
- **Site policy:** `script-src 'self'`, strict CSP, HSTS, same-origin COOP/CORP, and zero visitor tracking.
- **Launch ready:** Strict TOML frontmatter, dual-era calendars, causal checks, bounded maps, spoiler-free brief generation, local seven-view atlas, and read-only stdio MCP.

Honest caveat: automated checks catch structural contradictions, impossible dates, and broken references. They cannot judge pacing, voice, or whether your villain's motive feels earned.

[MIT Source](https://github.com/gofastercloud/historybuff)
[BorderSquirrel Hub](https://bordersquirrel.io/)
