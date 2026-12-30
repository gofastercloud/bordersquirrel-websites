+++
title = "PulpCMS v0.1.3 - Git-Native Static CMS in Pure Blood"
slug = "index"
date = "2026-12-30"
status = "published"
author = "Dave Barton"
locale = "en-AU"
template = "home"
og_image = "https://pulpcms.bordersquirrel.io/hero/design_system_specimen.jpg"
canonical_url = "https://pulpcms.bordersquirrel.io/"
tags = ["pulpcms", "open-source", "pure-blood"]
description = "MIT open-source Git-native static CMS (v0.1.3) compiling TOML-frontmatter Markdown into fast HTML, strict security headers, feeds, sitemaps, llms.txt, and automated a11y/SEO/Lighthouse/SlopTotal gates."
+++

# Publish fast static sites straight from Git.

PulpCMS compiles TOML-frontmatter Markdown into zero-runtime static HTML, strict Cloudflare security headers, RSS feeds, `sitemap.xml`, `llms.txt`, and `404.html` pages in a single pure-Blood binary.

![BorderSquirrel Obsidian and Ironbark design specimen plate.](hero/design_system_specimen.jpg)

## Current Receipts

- **v0.1.3 current release:** MIT open source at [gofastercloud/pulpcms](https://github.com/gofastercloud/pulpcms).
- **89/89 unit tests passing:** Covers TOML parsing, template safety, symlink confinement, SEO/a11y checks, and SlopTotal scoring.
- **Built-in quality gate:** Every build checks contrast, Twitter/OpenGraph tags, JSON-LD, byte budgets, LCP estimates, and prose slop.
- **Powers nine BorderSquirrel properties:** One shared token system (`design/tokens.toml`), zero `node_modules` tree.

## Key Capabilities

- **Strict frontmatter:** One shared TOML `+++` parser with duplicate-key and unknown-field rejection.
- **Security by default:** Emits `_headers` with strict CSP, HSTS, COOP, and CORP plus symlink-confined `--repo` roots.
- **Automated agent hooks:** Serves JSON-RPC 2.0 MCP tools over stdio alongside a local approval Web UI.
- **Zero lock-in:** Deploy outputs directly to Cloudflare Workers Static Assets or GitHub Pages.
