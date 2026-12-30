# Performance, First-Party Adoption, Idioms, and LOC Plan

Read-only audit of all 19 non-test `src/**/*.blood` files under Blood `0.0.28` (`#43475fb3`), with zero `.blood` edits. Baseline figures below were measured on this worktree; post-change figures are clearly marked as projections to confirm via `blood profile --compare` and `blood bench --compare`.

## 1. Baselines: non-test LOC, `blood bench`, `blood profile --alloc`, and gates

### 1.1 Exact LOC counts

| Scope | Files | Total lines | Non-blank LOC | Code-only LOC (no `//`) |
| --- | ---: | ---: | ---: | ---: |
| `src/main.blood` | 1 | 549 | 520 | 483 |
| `src/site_meta.blood` | 1 | 220 | 210 | 204 |
| `src/design/*.blood` | 6 | 2,123 | 1,999 | 1,842 |
| `src/sites/*.blood` | 9 | 3,148 | 3,002 | 2,905 |
| `src/verify/*.blood` | 2 | 982 | 918 | 881 |
| **`src/` production subtotal** | **19** | **7,022** | **6,649** | **6,315** |
| `src/*_tests.blood` | 13 | 2,254 | 2,102 | 2,085 |
| `packages/bordersquirrel_design/src/*.blood` (prod) | 5 | 1,221 | 1,137 | 1,033 |
| `packages/bordersquirrel_design/src/*_tests.blood` | 2 | 251 | 238 | 234 |

Per-file non-blank `src/` LOC (19 files, all `<= 600` non-blank LOC):
`main.blood` 520, `site_qa_audit.blood` 498, `trust_pages.blood` 448, `tokens.blood` 436, `site_qa.blood` 420, `bloodpool.blood` 397, `sightline.blood` 395, `components.blood` 380, `hub.blood` 378, `css.blood` 367, `cutaway.blood` 365, `wireglass.blood` 349, `assets.blood` 332, `telltale.blood` 314, `jugular.blood` 275, `media_stage.blood` 249, `layout.blood` 235, `site_meta.blood` 210, `github_releases_gen.blood` 81.

### 1.2 Baseline checks and benchmarks

- `BLOOD_DB=/tmp/bt-60 blood check`: exit `0` (`ok: check`).
- `BLOOD_DB=/tmp/bt-60 blood test`: exit `0` (`picked=90 executed=90 passed=90 failed=0 skipped=0 refused=0`).
- `BLOOD_DB=/tmp/bt-60 blood bench`: exit `0` (`bench: no benchmark functions found`). Zero `pub fn bench_*(mut b: std.perf.Bencher) -> u64` harnesses exist yet.
- `BLOOD_DB=/tmp/bt-60 blood lint`: exit `1` with **434** findings across `src/`: `362 needless_clone` (advice), `43 clone_in_loop` (warning), `17 unwired_export` (warning), `6 swappable_str_params` (advice), `2 unsafe_text_push_byte` (warning), `2 unmarked_copy` (advice), `1 bool_param_flag` (advice), `1 unused_fails` (advice).
- `BLOOD_DB=/tmp/bt-60 blood lint --dead`: exit `0`; `0` strictly dead definitions, `113` test-only definitions (`1,638` lines), `17 unwired_export` warnings.
- `.clone()` grep density across non-test `src/`: **443** occurrences (`main.blood` 72, `site_qa_audit.blood` 66, `site_qa.blood` 56, `trust_pages.blood` 47, `components.blood` 41, `assets.blood` 33, `bloodpool.blood` 31, `sightline.blood` 27, `cutaway.blood` 25, `media_stage.blood` 25).

### 1.3 `blood profile bds.web.main --alloc` baseline

Command: `BLOOD_DB=/tmp/bt-60 blood profile bds.web.main --alloc --runs 6 --warmup 1 --no-checksum` (exit `0`).

| Metric | Measured baseline | Notes |
| --- | --- | --- |
| Wall time (median of 6 + 1 warmup) | `1,251.22 ms` | Host load `24.08/10`; re-run idle before claiming wall-time deltas |
| RSS / binary size | `4.3 MiB` RSS, `707.9 KiB` text, `988.3 KiB` stripped | `cpu=apple-arm64`, `mode=hybrid` |
| Total allocations | **`13.7K` allocs** | **`41.8 MiB`** total (`3,190.6 B/alloc`) |
| Buffer copies | **`172` buf-copies** | `runtime-sites=15`, `static-relocs=15` |
| Top static function | `bds.verify.collect_files_recursive` | `8,256 B`, `frame=1,632 B`, `spills=207`, `traps=32` |
| Top loop trap finding | `collect_files_recursive` (`__blood_trap_bounds`) | `count=30` (`fn_bir_checked=0`) |

Top runtime allocation sites (41.8 MiB total):

| Bytes | Calls | Call site | Cause |
| ---: | ---: | --- | --- |
| `4.7 MiB` | `576x` | `clone<Str> <- std.text.split` (`std/text/split.blood:116`) | Splits strings into owned `Vec<str>` for counting and tag stripping |
| `3.9 MiB` | `522x` | `clone<Str> <- bds.verify.count_list_hits` (`site_qa_audit.blood:215`) | Clones full `lower` text per term (29 terms per file) |
| `3.0 MiB` | `144x` | `Bytes.with_capacity <- std.read_to_end` | Reads `dist/` + `docs/` plus repeated font/hero reads |
| `2.6 MiB` | `316x` | `clone<Str> <- bds.verify.contains_word_ci` (`site_qa_audit.blood:74`) | Clones `lower` and `needle` inside loop iterations |
| `1.7 MiB` | `341x` | `clone<Str> <- std.ascii_case_str` | Repeated ASCII lowercasing of the same file content |
| `1.6 MiB` | `216x` | `clone<Str> <- bds.verify.count_word_hits` (`site_qa_audit.blood:223`) | Clones `lower` per US-spelling term (12 terms per file) |
| `1.5 MiB` | `32x` | `std.bytes_reserve_slow <- std.push_str_range_slow` | Un-reserved `str` growth |
| `1.4 MiB` | `81x` | `std.bytes_reserve_slow <- std.push_str_slow` | Un-reserved `out.push(...)` CSS/HTML/JS growth |
| `1.3 MiB` | `207x` | `std.ascii_case_str <- std.text.ascii_lower_str` | Re-lowercases already lowercased documents |
| `1.0 MiB` | `39x` | `Bytes.with_capacity <- std.replace_grow` | Chained `.replace(...)` passes |
| `937.3 KiB` | `98x` | `clone<Str> <- bds.verify.audit_one_file` (`site_qa_audit.blood:297`) | Clones full file before read-only checks |
| `784.2 KiB` | `21x` | `std.text.split_once <- bds.design.extract_one_style` | Copies HTML/CSS tails per `<style>` tag |
| `768.9 KiB` | `33x` | `std.text.split <- bds.verify.strip_tag_block` | Allocates `Vec<str>` twice per HTML doc |
| `673.4 KiB` | `29x` | `std.split_single_byte <- std.text.split` | Line splits inside `strip_markdown_code` |
| `532.6 KiB` | `84x` | `Bytes.with_capacity <- std.sys.write_text` | Output write buffers across 84 emitted files |

Static alloc relocs are led by `bds.web.render_llms_txt` (17), `std.text.split` (9 alloc, 6 copy), `bds.verify.audit_one_file` (9), `bds.web.all_sites` (8), `bds.sites.trust.trust_receipts_for` (7), `bds.sites.trust.trust_status_rows_for` (7), `bds.verify.audit_dist_and_docs` (7), `bds.verify.score_sloptotal_prose` (6), and `bds.web.render_asset_manifest_json` (5).

## 2. High-impact (10x allocation) hot-path gains

Pure string cloning, splitting, lowercasing, and un-reserved growth account for **~22.9 MiB of 41.8 MiB (~55%)** of all heap bytes, before counting redundant disk I/O. Target after Wave 3B (projected, unverified): `~3–5 MiB` total bytes, `~1–2K` allocs (**8–12x fewer bytes**), and `<= 15` buffer copies.

1. **Lowercase once, scan zero-copy in `src/verify/site_qa_audit.blood` (cuts ~12+ MiB):**
   - Compute `lower = std.text.ascii_lower_str(content)` **once** per file in `audit_one_file`, not inside `find_legacy_tokens`, `find_jugular_ip_leaks`, `contains_word_ci`, and `score_sloptotal_prose`.
   - Pass `lower` by read borrow (`str`, zero `.clone()`) into `count_list_hits`, `count_word_hits`, and `contains_word_ci`.
   - Replace `count_substring` (which calls `text.split(needle)` and allocates a `Vec<str>`) with `std.text.count(text, needle)`.
   - Replace `strip_tag_block` (two `.split()` calls per document) and `strip_markdown_code` (`.split("\n")`) with cursor loops over a single `let bytes: [u8] = text` view writing into one reused `std.bytes.Bytes` buffer.
   - Expected impact on `site_qa_audit.blood`: removes `4.7 + 3.9 + 2.6 + 1.6 + 0.94 + 0.77 + 0.67 + 1.7 + 1.3 = 18.2 MiB` of churn (most of the entire program's footprint).
2. **Cache WOFF2 font bytes and shared hero images once per `build_all_sites` run (cuts redundant disk reads and hashes by 5–7x):**
   - `src/main.blood:470` calls `bds.design.copy_font_assets` inside `build_site`, reading and hashing all 5 WOFF2 fonts **7 times** (35 reads and 35 hashes instead of 5).
   - Shared hero posters (`jugular_poster.jpg`, `telltale_poster.jpg`, `wireglass_poster.jpg`) are read and hashed twice each (their own site plus `cutaway`).
   - Pre-load and hash into a `Map<str, (Vec<u8>, str)>` once in `build_all_sites`, then write copies per site (or pass views straight to `audit_dist_and_docs`).
3. **Audit generated `dist/` artefacts in memory:**
   - `bds.web.main` writes HTML/CSS/JS/meta files to `dist/`, then immediately re-reads them in `audit_dist_and_docs`. Keeping the rendered outputs in memory for QA leaves disk I/O strictly for `docs/` and `README.md`.
4. **Eliminate `blake3_hex_str` whole-string copy (`src/design/assets.blood:40`):**
   - Currently runs `std.text.into_bytes(text.clone())`, duplicating every CSS and JS bundle before hashing. Borrow `[u8]` once (`let b: [u8] = text`) and hash `b` directly.
5. **Single-pass tag extraction and `Bytes.with_capacity` (`src/main.blood`, `src/design/assets.blood`):**
   - Replace `raw_html.split("<script")` / `split("<style")` and `split_once` tail copies (`784.2 KiB`) with one `find_from` cursor helper over `[u8]` writing into `std.bytes.Bytes.with_capacity(raw_html.len())`.
   - Replace the 5 chained `.replace(...)` passes in `encode_json_ld_string` and `escape_json_ld_script` (`src/sites/trust_pages.blood:193-209`) with one pass using `std.json.push_str_with` or a single `Bytes` scan.
6. **Shrink `bds.verify.collect_files_recursive` frame and traps:**
   - Move recursive directory state into a small iterative work-stack (`Vec<str>`) so the frame drops from `1,632 B` (`207 spills`, `32 traps`) and removes the `LoopTrap` finding.

## 3. Replace hand-rolled code with 1P `std.*` and `pkg/*`

From `blood guide packages`, `blood map`, and `blood pkg search` (zero third-party deps required):

| Current hand-rolled code | Location | 1P replacement | Gain |
| --- | --- | --- | --- |
| `count_substring` (`text.split(needle)`) | `site_qa_audit.blood:153` | `std.text.count(text, needle)` | Zero `Vec<str>` alloc |
| `count_patterns` (`text.split(pat)`) | `site_qa.blood:204` | `std.text.count(text, pat)` | Zero `Vec<str>` alloc |
| `hex_nibble(b: u8) -> i64` | `site_qa_audit.blood:395` | `std.enc.hex_nibble(b) -> Option<u8>` | Removes hand-rolled ASCII math |
| `skip_ascii_ws(text, start)` | `site_qa_audit.blood:417` | `std.text.skip_bytes(text, start, ...)` | Fewer loop traps and LOC |
| `read_bds_var_name` (`push_byte` loop) | `site_qa_audit.blood:427` | `std.text.skip_bytes` + `text[start..end]` slice | Clears `unsafe_text_push_byte` |
| `slice_ascii(s, from, to)` | `site_qa.blood:33` | Direct slice `s[from..to]` (with `floor_char_boundary`) | Zero per-byte loop |
| `take_ascii_prefix(s, n)` | `assets.blood:46` | `s[0..std.text.floor_char_boundary(s, n)]` | Fixes silent non-ASCII drop |
| `extract_https_host` (`push_byte` loop) | `site_qa.blood:174` | Slice + `std.text.ascii_lower_str` (or `std.url`) | Clears `unsafe_text_push_byte` |
| `path.replace("\\", "/")` | `site_qa_audit.blood:45` | `std.text.replace_ascii_byte(path, '\\', '/')` or `std.path.normalize` | Single-byte fast path |
| `.trim()` / `.trim_start()` / `.trim_end()` | `site_qa.blood`, `site_qa_audit.blood` | `std.text.trim_view` / `trim_start_view` / `trim_end_view` | Zero allocation |
| `.split(...)` read-only scans | `main.blood`, `assets.blood`, `site_qa.blood` | `std.text.split_views` or `find_from` cursor | Eliminates owned `Vec<str>` |
| `out.push(...)` CSS/HTML/JS builders | `css.blood`, `components.blood`, `main.blood`, `sites/*.blood` | `std.bytes.Bytes.with_capacity(...)` | Cuts `2.9 MiB` realloc churn |
| `encode_json_ld_string` (5x `.replace`) | `trust_pages.blood:193` | `std.json.push_str_with` (or single-pass `Bytes`) | Removes 4 extra string passes |
| Inline `<svg class="bds-monogram">` | `trust_pages.blood:62`, `bloodpool.blood:141`, `cutaway.blood:146`, `sightline.blood:142`, `wireglass.blood:103` | `bds.design.render_bds_monogram_svg` (`pkg/html` `html.escape_attr`) | Single canonical mark |
| `is_binary_asset_path` extension list | `site_qa_audit.blood:39` | `std.mime.from_path` (optional check) | Reuses std MIME table |
| Manual `rgb`/`oklch` maths in standalone pkg | `packages/bordersquirrel_design/` | Declared `color` and `ui.tokens` deps (currently unused) | Removes duplicated colour math |

### Cryptography and `awslc` note (`blood guide packages`)

`blood guide packages` explicitly warns:

> Blood's cryptography and TLS are early pre-alpha and unaudited: `std.crypto`, BLAKE3 in `std.hash`, `bls`, `kzg`, `merkle`, `secp256k1`, `tls`, and anything built on them, such as `jwt`. Don't use them in production.

Available alternatives in `blood pkg search`:
- **`crypto.awslc`** (`[ffi]`, early): AWS-LC and Argon2 implementation of `crypto.Crypto` (and `tls.awslc` for `tls.Tls`). Adding it requires an explicit `allow_ffi` grant in `package.blood` (currently zero FFI, `caps: [.Fs, .Stdio, .Clock]`).
- **`std.hash.xxh64` / `std.hash.crc32c`**: fast, non-cryptographic checksums suitable for filename cache-busting if manifests are not claimed as cryptographic integrity proofs.
- **Decision for Wave 3B:** keep `caps` FFI-free by default; either (a) document `std.hash.blake3` digests as cache-busting fingerprints only (not security integrity proofs), or (b) opt into `crypto.awslc` behind a dedicated grant if cryptographic SHA-256/BLAKE3 manifest attestation is required. Also check `pkg/html` (`html.Buffer`, `html.escape_attr`) is already used, and `pkg/md` exists if docs/content rendering moves into Blood (though PulpCMS owns markdown compilation for the 9-site fleet).

## 4. Idiomatic Blood and advanced features (`blood guide effects|perf|style`)

Current codebase usage check across `src/` and `packages/`: `Arena` (0), `linear struct` (0), `defer`/`errdefer` (0), `SecureMap` (0), `Secret` (0), `ensures` (0), `@budget` (0), `@derive(std.Json)` (8 structs across `src/` and `packages/`), `MemFs` (9 test blocks).

| Feature | Fit for this repo | Concrete adoption target |
| --- | --- | --- |
| `std.mem.Arena` | **High** (per-site scratch) | Scope temporary HTML/CSS extraction, token scanning, and audit slices inside `provide { std.mem.Arena }` per site build so scratch memory drops in one shot (no escapes: rule 10 `region_escape_return`). |
| `linear struct` + `defer`/`errdefer` | **Medium** (atomic writes) | Wrap staged output dir (`StagedSiteDir`) as a `linear struct` with `errdefer` cleanup so `build_site` stages into `assets.tmp`, validates all reads/hashes, then swaps atomically (fixes partial-`dist/` failure mode at `src/main.blood:468`). Note: `std.os.Fd` / `TempDir` already use linear semantics. |
| `needs` / `fails` / `layer` + `std.sys.MemFs` | **High** (already partial) | Keep `MemFs` in all 9 existing tests and expand to cover `build_all_sites` caching and `StagedSiteDir` rollback. Drop unused `std.sys.IoError` from `audit_one_file` (`lint[unused_fails]`). Use typed error enums instead of silent `("", [], [])` returns on unknown slugs. |
| `std.SecureMap` | **Low / N/A** | Keys are compile-time static slugs and trusted local filenames, not attacker-controlled HTTP input; `SecureMap.new()` also adds `needs { std.sys.Random }`. Reserve `SecureMap` for untrusted keys (e.g. Wireglass parser or server ingest). |
| `std.crypto.Secret` | **Low / N/A** | Static generator handles zero credentials, API tokens, or session keys (`caps: [.Fs, .Stdio, .Clock]`). Do not add `Secret` unnecessarily here; document it as a cross-repo rule if signing keys or deployment tokens ever enter Blood code. |
| `ensures { r => ... }` / `requires` | **Medium** | Add postconditions/preconditions on core pure helpers: `clamp_percent` (`ensures { r => r <= 100u64 }`), `take_ascii_prefix` (`ensures { r => r.len() <= n }`), `contrast_ratio` (`ensures { r => r >= 1.0 && r <= 21.0 }`), `format_oklch` (`requires c.l >= 0.0 && c.l <= 1.0`). |
| `@budget(max_heap_allocs: 0)` | **High** (regression gate) | Per `blood guide perf`, `@budget` blocks inlining, so place it on private **test wrappers** (`*_tests.blood`): assert `max_heap_allocs: 0` on `is_html_tag_boundary`, `hex_nibble` wrapper, `contrast_ratio`, `relative_luminance`, `srgb_channel_to_linear`, and `std.text.count` scans. |
| `@derive(std.Json)` | **High** (extend) | Already used on `ManifestEntry`, `AssetManifest`, `ThemeSurfacesJson`, `ThemeForegroundJson`, `ThemeBundleJson`. Add `@derive(std.Json)` to `JsonLdApp` (`trust_pages.blood:183`) with `@std.Json(rename: "@context")` / `"@type"` (or `std.json.push_str_with`) to replace manual JSON concatenation in `build_software_app_json_ld`. |
| `let .Some(v) = ... else` / `is` / `??` | **High** | Replace nested `match res { .Ok(p) => ..., .Err(_) => return ... }` boilerplate in `extract_one_script`, `extract_one_style`, `strip_marked_block`, `attr_value`, `parse_css_hex_rgb`, and `audit_one_file` with `let .Ok(p) = try { ... } else { return ... }`, `if x is .Some(v)`, and `??`. |
| Views & `.clear()` reuse | **High** | Pass read borrows (`str`, `[u8]`, `view str`), swap `.trim()` -> `trim_view()`, `.split()` -> `split_views()` or cursor loops, take `let b: [u8] = s` once before byte loops, and reuse one `std.bytes.Bytes` scratch buffer with `.clear()` across sites and files. |
| `blood lint` hygiene | **High** (zero-noise gate) | Add optional `blood-lint.json` only if needed for intentional rules; fix all 43 `clone_in_loop`, 2 `unsafe_text_push_byte`, 17 `unwired_export`, 6 `swappable_str_params` (group into `SiteBuildOptions` / `StepPanelSpec` / `TrustSectionSpec`), 2 `unmarked_copy` (`@derive(Copy)` on `AuditThresholds`, `BuildSummary`), 1 `bool_param_flag`, 1 `unused_fails`, and prune `needless_clone` (362 sites). |

## 5. `-25%..-40%` LOC reduction table and Wave 3B tasks

Baseline: **`6,649` non-blank `src/` LOC** (`19` files). Target window: **`-25%..-40%`** (`-1,662` to `-2,660` non-blank LOC, ending at `3,989–4,987` LOC).

### 5.1 Projected LOC savings (`src/` non-test non-blank)

| Area | Current nb LOC | Planned cut | Est. delta (nb LOC) | Primary lever |
| --- | ---: | --- | ---: | --- |
| `src/design/` (`layout`, `components`, `css`, `tokens`, `media_stage`; excl. `assets.blood`) | 1,667 | Resolve unwired parallel Obsidian shell (`layout.blood`, bypassed `components.blood` helpers, duplicate `render_stylesheet`, thin wrappers) | `-500` to `-700` | Delete bypassed shell/kit or unify onto one canonical module |
| `src/sites/` duplicated base CSS & chrome | 3,002 | Drop verbatim `bds_base_css()` copies (`cutaway.blood:111`, `wireglass.blood:59`), inline monogram SVGs (5 files), and duplicate header/footer/video JS | `-320` to `-450` | Call shared `bds.sites.trust` / `bds.design` helpers |
| `src/sites/` duplicate `*Receipt` / `*StatusRow` | (in 3,002) | Remove 4 duplicate struct pairs & 8 data functions (`bloodpool`, `sightline`, `wireglass`, `cutaway`) | `-160` to `-200` | Reuse `TrustReceipt`, `TrustStatusRow`, `trust_receipts_for`, `trust_status_rows_for` |
| `src/sites/` shared page shell & tab JS | (in 3,002) | Extract `render_site_page(SitePageSpec)` + `bds_tabs_js()` shared by all 7 sites | `-280` to `-380` | Replace repeated `<head>`, theme-toggle, and tab scripts |
| `src/verify/` (`site_qa`, `site_qa_audit`) | 918 | 1P `std.text`/`std.enc` replacements, `let .Ok/is/??`, wire `verify_all_sites_full_qa` and drop redundant wrappers | `-180` to `-260` | Delete hand-rolled scanners & duplicate entry points |
| `src/main.blood`, `src/design/assets.blood`, `src/site_meta.blood` | 1,062 | Generic `extract_tag_blocks`, remove `site_count` + `_headers_src`, table-drive `llms.txt`, `Bytes.with_capacity`, drop needless `.clone()` | `-260` to `-380` | Consolidate JS/CSS extractors & copy/meta boilerplate |
| **Total `src/` non-test non-blank** | **6,649** | **Post-Wave 3B: `4,279–4,949` nb LOC** | **`-1,700` to `-2,370`** | **`-25.6%` to `-35.6%`** |

Additional repo-wide upside (tracked outside `src/` so nothing is double-counted): `packages/bordersquirrel_design/src/` (`1,137` nb LOC, pinned to `toolchain: "0.0.26"`) overlaps **28** public symbols with `src/design/`. Upgrading it to `0.0.28` and consuming it via a `.Path` dependency can remove another `~400–600` nb LOC.

### 5.2 Wave 3B task breakdown (non-overlapping `owned_files`)

| Task | Title | Owned files | Key change & verification gate |
| --- | --- | --- | --- |
| **3B-1** | Add `blood bench` & `@budget` test suite | `src/perf_bench.blood`, `src/perf_budget_tests.blood` | Add `bench_*` harnesses for `build_all_sites` pure renderers, `extract_style_bundles`, `audit_dist_and_docs` scoring, and `contrast_ratio`; add `@budget(max_heap_allocs: 0)` test wrappers. Gate: `blood bench --save base`, `blood test`. |
| **3B-2** | `site_qa_audit.blood` 10x alloc & 1P rewrite | `src/verify/site_qa_audit.blood`, `src/verify/site_qa_tests.blood` | Single lowercase pass, borrow-only `count_list_hits`/`count_word_hits`/`contains_word_ci`, `std.text.count`, `std.enc.hex_nibble`, `std.text.skip_bytes`, `trim_view`, iterative `collect_files_recursive`, drop `unused_fails`, `@derive(Copy)` on `AuditThresholds`, `MemFs` tests. Gate: `blood profile --alloc --compare`, `blood lint` on file = 0 warnings. |
| **3B-3** | `site_qa.blood` 1P cleanup & QA wiring | `src/verify/site_qa.blood`, `src/verify/site_qa_tests.blood` | Replace `slice_ascii`, `extract_https_host` (`unsafe_text_push_byte`), and `count_patterns` with slices/`std.text.count`; fix `audit_scripts` `</script>` bound; remove redundant wrappers; `@budget` pure helpers. Gate: `blood lint`, `blood test`. |
| **3B-4** | `main.blood` & `assets.blood` caching, `Bytes`, atomic staging | `src/main.blood`, `src/design/assets.blood`, `src/build_tests.blood` | Pre-load/hash fonts and shared hero assets once; linear `StagedSiteDir` + `errdefer`; generic `extract_tag_blocks` using `find_from` + `Bytes.with_capacity`; zero-copy `blake3_hex_str`; remove `site_count` and `_headers_src`; wire `verify_all_sites_full_qa`; `@derive(Copy)` on `BuildSummary`. Gate: `blood profile --alloc --compare`, `blood test`. |
| **3B-5** | Unify `src/design/` shell & resolve 11 `unwired_export`s | `src/design/tokens.blood`, `src/design/css.blood`, `src/design/components.blood`, `src/design/layout.blood`, `src/design/media_stage.blood`, `src/design/*_tests.blood` | Fix circular Obsidian CSS custom properties (`css.blood:41-48`) and undefined `--bds-ob-*` vars (`media_stage.blood:253`); delete or wire bypassed `layout.blood`/`components.blood` exports; add `ensures`/`requires` on `contrast_ratio`, `clamp_percent`, `format_oklch`. Gate: `blood lint --dead`, `blood test`. |
| **3B-6** | Deduplicate `src/sites/` CSS, chrome, trust structs & JS | `src/sites/trust_pages.blood`, `src/sites/bloodpool.blood`, `src/sites/sightline.blood`, `src/sites/cutaway.blood`, `src/sites/wireglass.blood`, `src/sites/hub.blood`, `src/sites/jugular.blood`, `src/sites/telltale.blood`, `src/sites/*_tests.blood` | Delete verbatim `bds_base_css()` copies, 4 duplicate `*Receipt`/`*StatusRow` pairs, and inline monogram SVGs; extract `render_site_page` and `bds_tabs_js`; switch `build_software_app_json_ld` to `@derive(std.Json)`/`std.json.push_str_with`; group `swappable_str_params`. Gate: `blood test`, `bandage audit`, `pulpcms --repo . build && pulpcms --repo . gate`. |
| **3B-7** | Table-drive `site_meta.blood` & clear remaining `blood lint` | `src/site_meta.blood`, `src/site_meta_tests.blood` | Table-drive `llms.txt` product descriptors with `Bytes.with_capacity`, eliminate `needless_clone` and `swappable_str_params`; update stale `0.0.26` / legacy naming strings. Gate: `blood lint` (`0` warnings), `blood check`, `blood test`, `bandage audit`. |
| **3B-8** | Optional follow-up: `packages/bordersquirrel_design` unification | `packages/bordersquirrel_design/package.blood`, `package.blood` | Upgrade `bordersquirrel_design` from `0.0.26` to `0.0.28`, wire `color`/`ui.tokens`, and evaluate `.Path` reuse to eliminate 28 duplicate public symbols. Decide `std.hash.blake3` caveat vs `crypto.awslc` grant explicitly. |

## Verification sequence after Wave 3B

1. `blood check`, `blood test`, `blood lint` (`0` warnings), and `bandage audit` (`0` errors).
2. `blood profile bds.web.main --alloc --compare base` and `blood bench --compare base` on an idle host (confirm `41.8 MiB -> ~3–5 MiB`, `172 -> <= 15` buffer copies).
3. `pulpcms --repo . build && pulpcms --repo . gate` (fail-closed) before any Cloudflare deployment.
