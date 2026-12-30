+++
title = "PulpCMS: Git-Native Static CMS | BorderSquirrel"
slug = "index"
date = "2026-12-30"
status = "published"
author = "Dave Barton"
locale = "en-AU"
template = "home"
eyebrow = "Git-native static CMS"
og_image = "https://pulpcms.bordersquirrel.io/hero/pulpcms_hero.jpg"
canonical_url = "https://pulpcms.bordersquirrel.io/"
tags = ["pulpcms", "static-cms", "markdown", "open-source"]
description = "MIT open-source Git-native static CMS (v0.1.3) compiling TOML-frontmatter Markdown into fast HTML, strict security headers, feeds, sitemaps, llms.txt, and automated a11y, SEO, Lighthouse, and SlopTotal gates."
+++

# Publish fast static sites straight from Git.

Write pages in TOML-frontmatter Markdown and compile them into static HTML, strict security headers, RSS feeds, `sitemap.xml`, `llms.txt`, and `404.html` pages. Every build runs automated quality checks before anything deploys.

[Quickstart commands](#quickstart)
[Explore capabilities](#capabilities)
[Trust dossier](#trust)
[MIT source on GitHub](https://github.com/gofastercloud/pulpcms)
[BorderSquirrel Hub](https://bordersquirrel.io/)

![Anodised dark metal type blocks arranged along milled brass tracks converging at a red-lit junction on matte obsidian.](hero/pulpcms_hero.jpg)

## Current Receipts

- **v0.1.3 release:** MIT open source at [gofastercloud/pulpcms](https://github.com/gofastercloud/pulpcms).
- **89/89 unit tests passing:** Covers TOML parsing, template safety, symlink confinement, SEO and accessibility checks, and SlopTotal scoring.
- **Powers nine properties:** Drives every public BorderSquirrel site from one shared token file (`design/tokens.toml`).
- **Automated build gate:** Checks colour contrast, metadata tags, JSON-LD, byte budgets, LCP estimates, and prose quality on every run.

## Key Capabilities {#capabilities}

Most static site generators grow brittle plugin trees before the first draft ships. PulpCMS keeps authoring, design tokens, security headers, and launch checks inside one predictable workflow.

- **Strict frontmatter:** One shared TOML `+++` parser rejects duplicate keys and unknown fields immediately. Typos fail the build instead of silently dropping metadata.
- **Security by default:** Emits Cloudflare `_headers` carrying strict CSP, HSTS, COOP, and CORP rules, while confining `--repo` reads against symlink escapes.
- **Quality gates built in:** `pulpcms gate` audits WCAG contrast, OpenGraph and Twitter cards, JSON-LD, HTML and CSS byte budgets, LCP estimates, and SlopTotal prose scores.
- **Single-source design tokens:** Shares colour, typography, spacing, and motion tokens across multi-site workspaces without shipping runtime CSS-in-JS.
- **Agent and operator workflows:** Serves JSON-RPC 2.0 MCP tools over stdio alongside a local approval Web UI for reviewing staged releases.
- **Zero hosting lock-in:** Deploy plain static bundles directly to Cloudflare Workers Static Assets or GitHub Pages.

## Init and Quickstart {#quickstart}

Clone the repository, build the release binary, and scaffold a new content repo targeting Cloudflare or GitHub Pages. Add `--multi-site` when managing several sibling properties from one shared design token file.

```sh
git clone https://github.com/gofastercloud/pulpcms && cd pulpcms
blood build --release
pulpcms init my-site --deploy cloudflare
pulpcms --repo my-site build
pulpcms --repo my-site gate
```

Swap `--deploy cloudflare` for `--deploy gh-pages` when publishing on GitHub Pages. Run `pulpcms --repo my-site serve` to open the local operator and approval UI, or `pulpcms --repo my-site mcp` to expose tools to a coding assistant over stdio.

**Not for:** dynamic user-generated forums, e-commerce checkouts, or database-backed web apps.

## Trust Dossier and Launch Readiness {#trust}

- **Runtime footprint:** Single pure-Blood binary (`v0.1.3`) with zero `node_modules` tree and zero runtime client framework.
- **Licence:** MIT open source at [gofastercloud/pulpcms](https://github.com/gofastercloud/pulpcms).
- **Test coverage:** 89/89 unit tests passing across TOML parsing, template safety, symlink confinement, SEO and accessibility checks, and SlopTotal scoring.
- **Security posture:** Strict CSP (`script-src 'self'`), HSTS, same-origin COOP/CORP, and symlink-confined `--repo` roots.
- **Production proof:** Compiles all nine public BorderSquirrel properties from one shared `design/tokens.toml`.
- **Site policy:** Zero inline executable scripts and zero third-party analytics beacons.
- **Launch ready:** Strict frontmatter parsing, multi-site builds, `_headers` generation, feeds, `sitemap.xml`, `llms.txt`, `gate` checks, local approval Web UI, and stdio MCP.

Honest caveat: automated gates catch broken metadata, weak contrast, bloated payloads, and stock prose. A human still owns editorial judgement and factual accuracy before release.

[MIT Source](https://github.com/gofastercloud/pulpcms)
[BorderSquirrel Hub](https://bordersquirrel.io/)
