+++
title = "HistoryBuff v0.1.0 - Causal Worldbuilding Engine in Pure Blood"
slug = "index"
date = "2026-12-30"
status = "published"
author = "Dave Barton"
locale = "en-AU"
template = "home"
og_image = "https://historybuff.bordersquirrel.io/hero/hub_hero.jpg"
canonical_url = "https://historybuff.bordersquirrel.io/"
tags = ["historybuff", "open-source", "pure-blood"]
description = "MIT open-source offline-first worldbuilding engine (v0.1.0) in pure Blood with strict TOML frontmatter, dual-era calendars, Maps P0 coordinate validation, content-addressed media ledgers, and story/campaign brief generation."
+++

# Build fictional worlds that remember their history.

HistoryBuff is a standalone, offline-first worldbuilding engine in pure Blood. Keep settings, custom calendars, interactive maps, and media ledgers in Git with zero Python or Node runtime dependencies.

![Obsidian studio controls and cloth-bound world ledger plate.](hero/hub_hero.jpg)

## Current Receipts

- **v0.1.0 current release:** MIT open source at [gofastercloud/historybuff](https://github.com/gofastercloud/historybuff).
- **114/114 tests passing:** Covers dual-era calendar arithmetic, causal graph cycle detection, Maps P0 bounds, readability, and media manifests.
- **Strict two-repo split:** The engine never stores live worlds or generated media; worlds live in clean external repositories.
- **Content-addressed assets:** SHA-256 asset registry and `request_id`-deduped Fal.ai OAuth MCP cost ledger.

## Key Capabilities

- **Causal integrity:** Flags impossible chronologies, cycles, and broken cross-references fail-closed.
- **Maps P0 cartography:** Enforces explicit CRS (`cartesian`, `equirectangular`, `hex`), bounds, typed layers, and era visibility windows.
- **Story and campaign studio:** Generates spoiler-free short-story briefs, D&D 5e campaign briefs, compiled chapters, and readability scores.
- **Local atlas & MCP:** Builds self-contained 7-view HTML viewers and serves read-only JSON-RPC MCP tools over stdio.
