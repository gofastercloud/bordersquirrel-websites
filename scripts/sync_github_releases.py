#!/usr/bin/env python3
"""Sync public MIT GitHub release metadata into `src/sites/github_releases_gen.blood`.

Strictly queries the allowlisted public MIT repositories only (telltale, sightline,
bloodpool, wireglass, and cutaway). Never queries private repositories or attaches
authentication tokens.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


@dataclass(frozen=True)
class RepoConfig:
    slug: str
    owner: str
    fallback_description: str


PUBLIC_MIT_REPOS: tuple[RepoConfig, ...] = (
    RepoConfig(
        slug="telltale",
        owner="gofastercloud",
        fallback_description=(
            "Host flight recorder and agent-first metrics engine. Catch token spirals, "
            "swap pressure, and runaway loops before they stall your run."
        ),
    ),
    RepoConfig(
        slug="sightline",
        owner="gofastercloud",
        fallback_description=(
            "Fast polyglot code-graph daemon for AI agents. Query exact symbols, "
            "call graphs, and change contracts across five languages without an LSP."
        ),
    ),
    RepoConfig(
        slug="bloodpool",
        owner="gofastercloud",
        fallback_description=(
            "Local multi-provider LLM router for coding agents. Automatic failover, "
            "rate-limit pacing, and zeroised credential custody."
        ),
    ),
    RepoConfig(
        slug="wireglass",
        owner="gofastercloud",
        fallback_description=(
            "Browser-native packet analyser that inspects PCAPs and live frames "
            "locally with zero cloud upload."
        ),
    ),
    RepoConfig(
        slug="cutaway",
        owner="gofastercloud",
        fallback_description=(
            "Code-driven 3D product film studio. Turn a prompt and a URL into "
            "captioned 1080p60 launch videos from the terminal."
        ),
    ),
)

_ALLOWED_TAG_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._+-]{0,63}$")
_ISO_DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})(?:T.*)?$")
_DEFAULT_OUTPUT = Path("src/sites/github_releases_gen.blood")


@dataclass(frozen=True)
class ReleaseMeta:
    slug: str
    repo_url: str
    homepage: str
    description: str
    release_tag: str
    release_url: str
    published_date: str


def _has_unsafe_url_chars(candidate: str) -> bool:
    return any(ch.isspace() or ord(ch) < 32 or ch == "\\" for ch in candidate)


def sanitize_homepage(slug: str, raw_homepage: object) -> str:
    """Validate a GitHub homepage URL against the exact site origin and path boundary."""
    expected_prefix = f"https://{slug}.bordersquirrel.io"
    default_url = f"{expected_prefix}/"
    if not isinstance(raw_homepage, str):
        return default_url
    candidate = raw_homepage.strip()
    if not candidate or _has_unsafe_url_chars(candidate):
        return default_url
    if not (candidate == expected_prefix or candidate.startswith(expected_prefix + "/")):
        return default_url
    if candidate.startswith(expected_prefix + "//"):
        return default_url
    parsed = urlsplit(candidate)
    if parsed.scheme != "https" or parsed.netloc != f"{slug}.bordersquirrel.io":
        return default_url
    return default_url if candidate == expected_prefix else candidate


def sanitize_release_url(slug: str, owner: str, raw_url: object) -> str:
    """Validate a GitHub release URL against the exact repository path boundary."""
    if not isinstance(raw_url, str):
        return ""
    candidate = raw_url.strip()
    if not candidate or _has_unsafe_url_chars(candidate):
        return ""
    expected_prefix = f"https://github.com/{owner}/{slug}"
    if not (candidate == expected_prefix or candidate.startswith(expected_prefix + "/")):
        return ""
    if candidate.startswith(expected_prefix + "//"):
        return ""
    parsed = urlsplit(candidate)
    if parsed.scheme != "https" or parsed.netloc != "github.com":
        return ""
    return candidate


def sanitize_release_tag(raw_tag: object) -> str:
    """Accept only conservative release tag strings."""
    if not isinstance(raw_tag, str):
        return ""
    candidate = raw_tag.strip()
    return candidate if _ALLOWED_TAG_RE.match(candidate) else ""


def sanitize_published_date(raw_published: object) -> str:
    """Extract an ISO YYYY-MM-DD date from a GitHub timestamp."""
    if not isinstance(raw_published, str):
        return ""
    match = _ISO_DATE_RE.match(raw_published.strip())
    return match.group(1) if match else ""


def sanitize_description(raw_description: object, fallback: str) -> str:
    """Normalise repository description text to a single clean line."""
    if not isinstance(raw_description, str):
        return fallback
    cleaned = re.sub(r"[\x00-\x1f\x7f]+", " ", raw_description)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned if cleaned else fallback


def escape_blood_str(value: str) -> str:
    """Escape a string safely for a double-quoted Blood string literal."""
    out = value.replace("\\", "\\\\")
    out = out.replace('"', '\\"')
    out = out.replace("\r", "")
    out = out.replace("\n", "\\n")
    out = out.replace("\t", "\\t")
    return out.replace("$", "\\$")


def build_release_meta(
    cfg: RepoConfig,
    repo_data: dict[str, object],
    release_data: dict[str, object] | None,
) -> ReleaseMeta:
    """Validate and construct one public MIT repository release record."""
    if repo_data.get("private") is not False:
        raise ValueError(f"Refusing non-public repository: {cfg.owner}/{cfg.slug}")
    licence = repo_data.get("license")
    spdx_id = licence.get("spdx_id") if isinstance(licence, dict) else None
    if spdx_id != "MIT":
        raise ValueError(
            f"Refusing repository without MIT SPDX licence: {cfg.owner}/{cfg.slug} ({spdx_id!r})"
        )

    homepage = sanitize_homepage(cfg.slug, repo_data.get("homepage"))
    description = sanitize_description(repo_data.get("description"), cfg.fallback_description)
    release_tag = ""
    release_url = ""
    published_date = ""
    if isinstance(release_data, dict):
        tag = sanitize_release_tag(release_data.get("tag_name"))
        url = sanitize_release_url(cfg.slug, cfg.owner, release_data.get("html_url"))
        if tag and url:
            release_tag = tag
            release_url = url
            published_date = sanitize_published_date(release_data.get("published_at"))

    return ReleaseMeta(
        slug=cfg.slug,
        repo_url=f"https://github.com/{cfg.owner}/{cfg.slug}",
        homepage=homepage,
        description=description,
        release_tag=release_tag,
        release_url=release_url,
        published_date=published_date,
    )


def fetch_public_json(url: str, timeout: float = 15.0) -> dict[str, object] | None:
    """Fetch public unauthenticated GitHub REST JSON; returns None on HTTP 404."""
    req = Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "bordersquirrel-websites-sync",
        },
        method="GET",
    )
    try:
        with urlopen(req, timeout=timeout) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except HTTPError as exc:
        if exc.code == 404:
            return None
        raise RuntimeError(f"GitHub API error {exc.code} for {url}") from exc
    except URLError as exc:
        raise RuntimeError(f"Network error fetching {url}: {exc.reason}") from exc
    if not isinstance(payload, dict):
        raise RuntimeError(f"Unexpected non-object JSON payload from {url}")
    return payload


def fetch_all_releases(timeout: float = 15.0) -> list[ReleaseMeta]:
    """Fetch live metadata strictly for `PUBLIC_MIT_REPOS`."""
    items: list[ReleaseMeta] = []
    for cfg in PUBLIC_MIT_REPOS:
        repo_url = f"https://api.github.com/repos/{cfg.owner}/{cfg.slug}"
        repo_data = fetch_public_json(repo_url, timeout=timeout)
        if repo_data is None:
            raise RuntimeError(f"Public repository not found: {cfg.owner}/{cfg.slug}")
        release_data = fetch_public_json(f"{repo_url}/releases/latest", timeout=timeout)
        items.append(build_release_meta(cfg, repo_data, release_data))
    return items


def render_blood_module(entries: list[ReleaseMeta]) -> str:
    """Render deterministic pure-Blood source for `bds.sites.releases`."""
    lines = [
        "/// Auto-generated public MIT GitHub release metadata for `bordersquirrel.io`.",
        "///",
        "/// Generated by `scripts/sync_github_releases.py`. Never queries private repositories.",
        "namespace bds.sites.releases",
        "",
        "/// Public MIT repository release metadata synced from GitHub.",
        "pub struct GithubReleaseMeta {",
        "    pub slug: str",
        "    pub repo_url: str",
        "    pub homepage: str",
        "    pub description: str",
        "    pub release_tag: str",
        "    pub release_url: str",
        "    pub published_date: str",
        "}",
        "",
        "/// Returns synced metadata for the five public MIT repositories only.",
        "pub fn github_public_releases() -> Vec<GithubReleaseMeta> {",
        "    [",
    ]
    for item in entries:
        lines.extend(
            [
                "        GithubReleaseMeta {",
                f'            slug: "{escape_blood_str(item.slug)}",',
                f'            repo_url: "{escape_blood_str(item.repo_url)}",',
                f'            homepage: "{escape_blood_str(item.homepage)}",',
                f'            description: "{escape_blood_str(item.description)}",',
                f'            release_tag: "{escape_blood_str(item.release_tag)}",',
                f'            release_url: "{escape_blood_str(item.release_url)}",',
                f'            published_date: "{escape_blood_str(item.published_date)}",',
                "        },",
            ]
        )
    lines.extend(
        [
            "    ]",
            "}",
            "",
            "/// Looks up synced metadata for a single public MIT repository slug.",
            "pub fn github_release_for(slug: str) -> GithubReleaseMeta {",
            "    for entry in github_public_releases() {",
            "        if entry.slug == slug {",
            "            return entry.clone()",
            "        }",
            "    }",
            "    GithubReleaseMeta {",
            "        slug: slug.clone(),",
            '        repo_url: "",',
            '        homepage: "https://${slug}.bordersquirrel.io/",',
            '        description: "",',
            '        release_tag: "",',
            '        release_url: "",',
            '        published_date: "",',
            "    }",
            "}",
            "",
        ]
    )
    return "\n".join(lines)


def write_atomic(path: Path, content: str) -> None:
    """Write file atomically inside the target directory."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=".sync_gh_", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
        os.replace(tmp_name, path)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def run_self_tests() -> None:
    """Run offline regression checks including hostile homepage and release boundaries."""
    slugs = [cfg.slug for cfg in PUBLIC_MIT_REPOS]
    assert slugs == ["telltale", "sightline", "bloodpool", "wireglass", "cutaway"]
    assert "jugular" not in slugs

    hostile_homepages = [
        "https://telltale.bordersquirrel.io.attacker.example/",
        "https://telltale.bordersquirrel.io.evil.com/docs",
        "https://telltale.bordersquirrel.io@attacker.example/",
        "https://telltale.bordersquirrel.io:8443/",
        "https://telltale.bordersquirrel.io?next=https://evil.example",
        "https://telltale.bordersquirrel.io#frag",
        "https://telltale.bordersquirrel.io//evil.example",
        "https://telltale.bordersquirrel.io\\evil",
        "http://telltale.bordersquirrel.io/",
        "javascript:alert(1)",
        "",
        None,
    ]
    for hostile in hostile_homepages:
        assert sanitize_homepage("telltale", hostile) == "https://telltale.bordersquirrel.io/", (
            f"Hostile homepage was not rejected: {hostile!r}"
        )

    assert sanitize_homepage("telltale", "https://telltale.bordersquirrel.io") == (
        "https://telltale.bordersquirrel.io/"
    )
    assert sanitize_homepage("telltale", "https://telltale.bordersquirrel.io/") == (
        "https://telltale.bordersquirrel.io/"
    )
    assert sanitize_homepage("telltale", "https://telltale.bordersquirrel.io/docs") == (
        "https://telltale.bordersquirrel.io/docs"
    )

    assert sanitize_release_url(
        "telltale", "gofastercloud", "https://github.com/gofastercloud/telltale.evil.example/releases/tag/v1.0.0"
    ) == ""
    assert sanitize_release_url(
        "telltale", "gofastercloud", "https://github.com/gofastercloud/telltale-fork/releases/tag/v1.0.0"
    ) == ""
    assert sanitize_release_url(
        "telltale", "gofastercloud", "https://github.com/gofastercloud/telltale/releases/tag/v0.1.0"
    ) == "https://github.com/gofastercloud/telltale/releases/tag/v0.1.0"

    assert sanitize_release_tag("v0.1.0") == "v0.1.0"
    assert sanitize_release_tag("v0.1.0\n<script>") == ""
    assert sanitize_published_date("2026-12-29T22:46:40Z") == "2026-12-29"
    assert sanitize_published_date("not-a-date") == ""
    assert escape_blood_str('a"b\\c$d\n') == 'a\\"b\\\\c\\$d\\n'

    cfg = PUBLIC_MIT_REPOS[0]
    try:
        build_release_meta(cfg, {"private": True, "license": {"spdx_id": "MIT"}}, None)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected private repository to be rejected")

    try:
        build_release_meta(cfg, {"private": False, "license": {"spdx_id": "NOASSERTION"}}, None)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected non-MIT repository to be rejected")

    meta = build_release_meta(
        cfg,
        {
            "private": False,
            "license": {"spdx_id": "MIT"},
            "homepage": "https://telltale.bordersquirrel.io.attacker.example/",
            "description": "Line one\n\tline two.",
        },
        {
            "tag_name": "v0.1.0",
            "html_url": "https://github.com/gofastercloud/telltale/releases/tag/v0.1.0",
            "published_at": "2026-12-29T22:46:40Z",
        },
    )
    assert meta.homepage == "https://telltale.bordersquirrel.io/"
    assert meta.description == "Line one line two."
    rendered = render_blood_module([meta])
    assert "namespace bds.sites.releases" in rendered
    assert "attacker.example" not in rendered
    assert "jugular" not in rendered.lower()
    print("ok: sync_github_releases self-tests passed")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=_DEFAULT_OUTPUT)
    parser.add_argument("--timeout", type=float, default=15.0)
    parser.add_argument("--check", action="store_true", help="Verify generated output matches disk.")
    parser.add_argument("--self-test", action="store_true", help="Run offline security/boundary tests.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.self_test:
        run_self_tests()
        return 0
    entries = fetch_all_releases(timeout=args.timeout)
    rendered = render_blood_module(entries)
    if args.check:
        if not args.output.exists():
            print(f"missing generated file: {args.output}", file=sys.stderr)
            return 1
        existing = args.output.read_text(encoding="utf-8")
        if existing != rendered:
            print(f"out of date: {args.output}", file=sys.stderr)
            return 1
        print(f"ok: {args.output} is up to date")
        return 0
    write_atomic(args.output, rendered)
    print(f"wrote {args.output} ({len(entries)} public MIT repos)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
