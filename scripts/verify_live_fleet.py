#!/usr/bin/env python3
"""Verify all nine live *.bordersquirrel.io properties (HTTP, headers, fonts, 390px Chromium).

Uses Python 3 standard library plus local headless Chromium over loopback CDP.
Zero npm, Playwright, or pip dependencies. Fail-closed: exits non-zero on any finding.
"""

from __future__ import annotations

import argparse
import base64
from dataclasses import dataclass, field
import hashlib
import json
import os
import re
import selectors
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, urlopen

USER_AGENT = "BorderSquirrel-FleetVerifier/1.0 (+https://bordersquirrel.io)"
CORE_FONT_FAMILIES = ("Bricolage Grotesque", "Instrument Sans", "Commit Mono")
MOBILE_VIEWPORT_WIDTH = 390
WOFF2_MAGIC = b"wOF2"
_WS_GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"

_STYLESHEET_HREF_RE = re.compile(
    r"""<link\b[^>]*rel=["'][^"']*\bstylesheet\b[^"']*["'][^>]*href=["']([^"']+)["']""",
    re.IGNORECASE,
)
_STYLESHEET_HREF_ALT_RE = re.compile(
    r"""<link\b[^>]*href=["']([^"']+)["'][^>]*rel=["'][^"']*\bstylesheet\b[^"']*["']""",
    re.IGNORECASE,
)
_FONT_FACE_BLOCK_RE = re.compile(r"@font-face\s*\{([^}]*)\}", re.IGNORECASE | re.DOTALL)
_CSS_URL_RE = re.compile(r"""url\(\s*["']?([^"')\s]+)["']?\s*\)""", re.IGNORECASE)
_STYLE_BLOCK_RE = re.compile(r"<style\b[^>]*>(.*?)</style>", re.IGNORECASE | re.DOTALL)


@dataclass(frozen=True)
class SiteTarget:
    slug: str
    url: str
    allows_ollama: bool = False
    allows_wasm_eval: bool = False


FLEET: tuple[SiteTarget, ...] = (
    SiteTarget("hub", "https://bordersquirrel.io/"),
    SiteTarget("jugular", "https://jugular.bordersquirrel.io/"),
    SiteTarget("telltale", "https://telltale.bordersquirrel.io/"),
    SiteTarget("wireglass", "https://wireglass.bordersquirrel.io/", True, True),
    SiteTarget("cutaway", "https://cutaway.bordersquirrel.io/"),
    SiteTarget("sightline", "https://sightline.bordersquirrel.io/"),
    SiteTarget("bloodpool", "https://bloodpool.bordersquirrel.io/"),
    SiteTarget("pulpcms", "https://pulpcms.bordersquirrel.io/"),
    SiteTarget("historybuff", "https://historybuff.bordersquirrel.io/"),
)


@dataclass
class SiteReport:
    slug: str
    url: str
    status: int | None = None
    fonts_checked: list[str] = field(default_factory=list)
    fonts_loaded: list[str] = field(default_factory=list)
    scroll_width: int | None = None
    inner_width: int | None = None
    h1_count: int | None = None
    findings: list[str] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return not self.findings


def _add(report: SiteReport, check: str, detail: str) -> None:
    report.findings.append(f"{check}: {detail}")


def _origin(url: str) -> str:
    p = urlsplit(url)
    return f"{p.scheme}://{p.netloc}"


def _fetch_bytes(url: str, timeout: float) -> tuple[int, str, dict[str, str], bytes]:
    req = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
    try:
        with urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.geturl(), {k.lower(): v for k, v in resp.headers.items()}, resp.read()
    except HTTPError as err:
        hdrs = {k.lower(): v for k, v in err.headers.items()} if err.headers else {}
        return err.code, err.geturl(), hdrs, b""


def _parse_csp(raw: str) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for part in raw.split(";"):
        toks = part.strip().split()
        if toks:
            out[toks[0].lower()] = toks[1:]
    return out


def _check_csp(target: SiteTarget, csp_raw: str, report: SiteReport) -> None:
    csp = _parse_csp(csp_raw)
    script = [t.lower() for t in csp.get("script-src", csp.get("default-src", []))]
    if "'self'" not in script:
        _add(report, "headers-csp", "script-src missing 'self'")
    for bad in ("'unsafe-inline'", "'unsafe-eval'"):
        if bad in script:
            _add(report, "headers-csp", f"script-src contains forbidden {bad}")
    has_wasm = "'wasm-unsafe-eval'" in script
    if has_wasm != target.allows_wasm_eval:
        msg = "wireglass script-src missing 'wasm-unsafe-eval'" if target.allows_wasm_eval else "unexpected 'wasm-unsafe-eval' outside wireglass"
        _add(report, "headers-csp", msg)
    has_ollama = any("127.0.0.1:11434" in t for t in csp.get("connect-src", csp.get("default-src", [])))
    if has_ollama != target.allows_ollama:
        msg = "wireglass connect-src missing http://127.0.0.1:11434" if target.allows_ollama else "unexpected 127.0.0.1:11434 in connect-src"
        _add(report, "headers-csp", msg)
    font_src = [t.lower() for t in csp.get("font-src", csp.get("default-src", []))]
    if "'self'" not in font_src or "*" in font_src:
        _add(report, "headers-csp", "font-src must restrict fonts to 'self'")
    for directive in ("object-src", "frame-ancestors"):
        if [t.lower() for t in csp.get(directive, [])] != ["'none'"]:
            _add(report, "headers-csp", f"{directive} must be 'none'")


def _check_headers(target: SiteTarget, headers: dict[str, str], report: SiteReport) -> None:
    csp_raw = headers.get("content-security-policy", "")
    if not csp_raw:
        _add(report, "headers-csp", "missing Content-Security-Policy header")
    else:
        _check_csp(target, csp_raw, report)
    if urlsplit(target.url).scheme == "https":
        hsts = headers.get("strict-transport-security", "")
        m = re.search(r"max-age=(\d+)", hsts, re.IGNORECASE)
        if not m or int(m.group(1)) < 31536000:
            _add(report, "headers-hsts", "missing or weak Strict-Transport-Security")
    for name, want in (
        ("x-content-type-options", "nosniff"),
        ("x-frame-options", "deny"),
        ("cross-origin-opener-policy", "same-origin"),
        ("cross-origin-resource-policy", "same-origin"),
    ):
        got = headers.get(name, "").strip().lower()
        if got != want:
            _add(report, "headers", f"{name} expected '{want}', got '{got or '<missing>'}'")
    for name in ("referrer-policy", "permissions-policy"):
        if not headers.get(name, "").strip():
            _add(report, "headers", f"missing {name} header")


def _extract_woff2_urls(css_sources: list[tuple[str, str]]) -> list[str]:
    found: list[str] = []
    seen: set[str] = set()
    for base, css in css_sources:
        for block in _FONT_FACE_BLOCK_RE.findall(css):
            for raw_url in _CSS_URL_RE.findall(block):
                if ".woff2" in raw_url.lower():
                    resolved = urljoin(base, raw_url)
                    if resolved not in seen:
                        seen.add(resolved)
                        found.append(resolved)
    return found


def _verify_http_and_fonts(target: SiteTarget, timeout: float, report: SiteReport) -> None:
    try:
        status, final_url, headers, body = _fetch_bytes(target.url, timeout)
    except (URLError, OSError, ValueError) as exc:
        _add(report, "http", f"request failed: {exc}")
        return
    report.status = status
    if status != 200:
        _add(report, "http", f"expected HTTP 200, got {status}")
        return
    origin = _origin(target.url)
    if _origin(final_url) != origin:
        _add(report, "http", f"unexpected cross-origin redirect to {final_url}")
        return
    ctype = headers.get("content-type", "").lower()
    if "text/html" not in ctype:
        _add(report, "http", f"unexpected content-type '{ctype}'")
    _check_headers(target, headers, report)

    html = body.decode("utf-8", errors="replace")
    css_sources: list[tuple[str, str]] = [(final_url, m) for m in _STYLE_BLOCK_RE.findall(html)]
    seen_css: set[str] = set()
    for href in _STYLESHEET_HREF_RE.findall(html) + _STYLESHEET_HREF_ALT_RE.findall(html):
        css_url = urljoin(final_url, href)
        if css_url in seen_css:
            continue
        seen_css.add(css_url)
        if _origin(css_url) != origin:
            _add(report, "css", f"third-party stylesheet blocked: {css_url}")
            continue
        try:
            c_status, c_final, _, c_body = _fetch_bytes(css_url, timeout)
        except (URLError, OSError) as exc:
            _add(report, "css", f"stylesheet fetch failed ({css_url}): {exc}")
            continue
        if c_status != 200 or _origin(c_final) != origin:
            _add(report, "css", f"invalid stylesheet response (HTTP {c_status}): {css_url}")
            continue
        css_sources.append((c_final, c_body.decode("utf-8", errors="replace")))

    for font_url in _extract_woff2_urls(css_sources):
        if _origin(font_url) != origin:
            _add(report, "font-http", f"non-same-origin WOFF2 URL: {font_url}")
            continue
        report.fonts_checked.append(font_url)
        try:
            f_status, f_final, _, f_body = _fetch_bytes(font_url, timeout)
        except (URLError, OSError) as exc:
            _add(report, "font-http", f"font fetch failed ({font_url}): {exc}")
            continue
        if f_status != 200 or _origin(f_final) != origin:
            _add(report, "font-http", f"invalid font response (HTTP {f_status}): {font_url}")
        elif not f_body.startswith(WOFF2_MAGIC):
            _add(report, "font-http", f"invalid WOFF2 signature: {font_url}")


def find_chromium(explicit: str | None) -> str | None:
    if explicit:
        return explicit if os.path.isfile(explicit) and os.access(explicit, os.X_OK) else None
    candidates = [
        shutil.which("chromium"), shutil.which("google-chrome"), shutil.which("chromium-browser"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/usr/bin/chromium", "/usr/bin/google-chrome",
    ]
    return next((p for p in candidates if p and os.path.isfile(p) and os.access(p, os.X_OK)), None)


class CdpWebSocket:
    """Minimal loopback-only RFC 6455 WebSocket client for Chrome DevTools Protocol."""

    def __init__(self, ws_url: str, timeout: float) -> None:
        parsed = urlsplit(ws_url)
        if parsed.scheme != "ws" or parsed.hostname not in ("127.0.0.1", "localhost"):
            raise ValueError(f"refusing non-loopback CDP WebSocket URL: {ws_url}")
        port = parsed.port or 80
        path = (parsed.path or "/") + (f"?{parsed.query}" if parsed.query else "")
        self._sock = socket.create_connection((parsed.hostname, port), timeout=timeout)
        self._sock.settimeout(timeout)
        self._buf = bytearray()
        self._next_id = 0
        self.events: list[dict[str, object]] = []
        self._handshake(f"{parsed.hostname}:{port}", path)

    def _handshake(self, host_header: str, path: str) -> None:
        key = base64.b64encode(os.urandom(16)).decode("ascii")
        req = (
            f"GET {path} HTTP/1.1\r\nHost: {host_header}\r\nUpgrade: websocket\r\n"
            f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n"
        )
        self._sock.sendall(req.encode("ascii"))
        while b"\r\n\r\n" not in self._buf:
            chunk = self._sock.recv(4096)
            if not chunk:
                raise ConnectionError("CDP WebSocket handshake closed early")
            self._buf.extend(chunk)
        end = self._buf.index(b"\r\n\r\n") + 4
        hdr = bytes(self._buf[:end]).decode("iso-8859-1")
        del self._buf[:end]
        accept = base64.b64encode(hashlib.sha1((key + _WS_GUID).encode("ascii")).digest()).decode("ascii")
        if not hdr.startswith("HTTP/1.1 101") or accept not in hdr:
            raise ConnectionError(f"CDP handshake rejected: {hdr.splitlines()[0]}")

    def _read_exact(self, n: int) -> bytes:
        while len(self._buf) < n:
            chunk = self._sock.recv(max(4096, n - len(self._buf)))
            if not chunk:
                raise ConnectionError("CDP WebSocket stream ended unexpectedly")
            self._buf.extend(chunk)
        out = bytes(self._buf[:n])
        del self._buf[:n]
        return out

    def _send_frame(self, opcode: int, payload: bytes) -> None:
        mask = os.urandom(4)
        n = len(payload)
        hdr = bytearray([0x80 | opcode])
        if n < 126:
            hdr.append(0x80 | n)
        elif n < 65536:
            hdr.append(0x80 | 126)
            hdr.extend(struct.pack("!H", n))
        else:
            hdr.append(0x80 | 127)
            hdr.extend(struct.pack("!Q", n))
        hdr.extend(mask)
        self._sock.sendall(bytes(hdr) + bytes(b ^ mask[i % 4] for i, b in enumerate(payload)))

    def _recv_message(self) -> dict[str, object]:
        parts: list[bytes] = []
        while True:
            b1, b2 = self._read_exact(2)
            fin, opcode, masked, n = bool(b1 & 0x80), b1 & 0x0F, bool(b2 & 0x80), b2 & 0x7F
            if n == 126:
                n = struct.unpack("!H", self._read_exact(2))[0]
            elif n == 127:
                n = struct.unpack("!Q", self._read_exact(8))[0]
            mask = self._read_exact(4) if masked else b""
            data = self._read_exact(n)
            if masked:
                data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
            if opcode == 0x8:
                raise ConnectionError("CDP WebSocket closed by browser")
            if opcode == 0x9:
                self._send_frame(0xA, data)
                continue
            if opcode == 0xA:
                continue
            parts.append(data)
            if fin:
                return json.loads(b"".join(parts).decode("utf-8"))

    def call(self, method: str, params: dict[str, object] | None = None, session_id: str | None = None) -> dict[str, object]:
        self._next_id += 1
        req_id = self._next_id
        msg: dict[str, object] = {"id": req_id, "method": method}
        if params:
            msg["params"] = params
        if session_id:
            msg["sessionId"] = session_id
        self._send_frame(0x1, json.dumps(msg).encode("utf-8"))
        while True:
            reply = self._recv_message()
            if reply.get("id") == req_id:
                if "error" in reply:
                    raise RuntimeError(f"CDP {method} failed: {reply['error']}")
                res = reply.get("result")
                return res if isinstance(res, dict) else {}
            self.events.append(reply)

    def wait_for_event(self, event_name: str, session_id: str) -> dict[str, object]:
        while True:
            for idx, ev in enumerate(self.events):
                if ev.get("method") == event_name and ev.get("sessionId") == session_id:
                    return self.events.pop(idx)
            self.events.append(self._recv_message())

    def close(self) -> None:
        for fn in (lambda: self._send_frame(0x8, b""), self._sock.close):
            try:
                fn()
            except OSError:
                pass


_CSP_RECORDER_JS = """(() => {
  window.__bdsCspViolations = [];
  document.addEventListener("securitypolicyviolation", (e) => {
    window.__bdsCspViolations.push({ directive: e.violatedDirective || e.effectiveDirective || "unknown", blockedURI: e.blockedURI || "" });
  });
})();"""

_PAGE_AUDIT_JS = """(async () => {
  await document.fonts.ready;
  const innerWidth = window.innerWidth, scrollWidth = document.documentElement.scrollWidth;
  const targetWidth = 390;
  const offenders = [];
  if (scrollWidth > targetWidth || scrollWidth > innerWidth) {
    for (const el of document.querySelectorAll("body *")) {
      const r = el.getBoundingClientRect();
      if (r.width > 0 && r.right > Math.min(targetWidth, innerWidth) + 1) {
        offenders.push(el.tagName.toLowerCase() + (el.id ? "#" + el.id : "") + " right=" + Math.round(r.right));
        if (offenders.length >= 5) break;
      }
    }
  }
  const brokenImages = Array.from(document.querySelectorAll("img"))
    .filter((img) => !img.complete || img.naturalWidth === 0)
    .map((img) => img.getAttribute("src") || "<empty>");
  const loaded = new Set(), failed = new Set();
  for (const f of document.fonts) {
    const fam = f.family.replace(/^["']|["']$/g, "");
    if (f.status === "loaded") loaded.add(fam);
    else if (f.status === "error") failed.add(fam);
  }
  const usedFamilies = [document.body, document.querySelector("h1"), document.querySelector("code, pre")]
    .filter(Boolean).map((el) => getComputedStyle(el).fontFamily);
  return {
    lang: document.documentElement.lang || "", innerWidth, scrollWidth, overflowOffenders: offenders,
    h1Count: document.querySelectorAll("h1").length, brokenImages,
    fontsLoaded: Array.from(loaded).sort(), fontsFailed: Array.from(failed).sort(), usedFamilies,
    cspViolations: Array.isArray(window.__bdsCspViolations) ? window.__bdsCspViolations : []
  };
})()"""


def _start_browser(chrome_bin: str, user_data_dir: str, timeout: float) -> tuple[subprocess.Popen[bytes], str]:
    proc = subprocess.Popen(
        [
            chrome_bin, "--headless=new", "--disable-gpu", "--disable-dev-shm-usage",
            "--disable-background-networking", "--no-first-run", "--no-default-browser-check",
            "--remote-debugging-address=127.0.0.1", "--remote-debugging-port=0",
            "--window-size=390,844", f"--user-data-dir={user_data_dir}", "about:blank",
        ],
        stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, shell=False,
    )
    assert proc.stderr is not None
    deadline, sel, buf, lines = time.monotonic() + timeout, selectors.DefaultSelector(), b"", []
    sel.register(proc.stderr, selectors.EVENT_READ)
    try:
        while time.monotonic() < deadline:
            if not sel.select(timeout=max(0.05, deadline - time.monotonic())):
                continue
            chunk = os.read(proc.stderr.fileno(), 4096)
            if not chunk and proc.poll() is not None:
                break
            buf += chunk
            while b"\n" in buf:
                raw_line, buf = buf.split(b"\n", 1)
                line = raw_line.decode("utf-8", errors="replace").strip()
                lines.append(line)
                m = re.search(r"(ws://127\.0\.0\.1:\d+/devtools/browser/[^\s]+)", line)
                if m:
                    return proc, m.group(1)
    finally:
        sel.close()
    proc.terminate()
    raise RuntimeError(f"failed to obtain CDP endpoint from Chromium: {' | '.join(lines[-5:])}")


def _audit_cdp_events(events: list[dict[str, object]], session_id: str, report: SiteReport) -> None:
    for ev in events:
        if ev.get("sessionId") != session_id:
            continue
        method, params = ev.get("method"), ev.get("params")
        if not isinstance(params, dict):
            continue
        if method == "Runtime.exceptionThrown":
            details = params.get("exceptionDetails", {})
            _add(report, "console-exception", str(details.get("text", "uncaught exception") if isinstance(details, dict) else "uncaught exception"))
        elif method == "Runtime.consoleAPICalled" and params.get("type") == "error":
            args = params.get("args", [])
            msg = " ".join(str(a.get("value", a.get("description", ""))) for a in args if isinstance(a, dict))
            _add(report, "console-error", msg.strip() or "console.error emitted")
        elif method == "Log.entryAdded":
            entry = params.get("entry", {})
            if isinstance(entry, dict) and entry.get("level") == "error":
                if not str(entry.get("url", "")).endswith("/favicon.ico"):
                    _add(report, "log-error", f"{entry.get('source', 'browser')}: {entry.get('text', '')}")
        elif method == "Network.responseReceived":
            resp = params.get("response", {})
            if isinstance(resp, dict):
                status, res_url = int(resp.get("status", 0)), str(resp.get("url", ""))
                if status >= 400 and not res_url.endswith("/favicon.ico"):
                    _add(report, "network-http", f"HTTP {status} for {res_url}")
        elif method == "Network.loadingFailed" and not params.get("canceled"):
            _add(report, "network-fail", str(params.get("errorText", "loadingFailed")))


def _check_dom_audit(value: dict[str, object], report: SiteReport) -> None:
    report.inner_width = int(value.get("innerWidth", 0))
    report.scroll_width = int(value.get("scrollWidth", 0))
    report.h1_count = int(value.get("h1Count", 0))
    report.fonts_loaded = [str(f) for f in value.get("fontsLoaded", [])]
    if report.scroll_width > MOBILE_VIEWPORT_WIDTH or report.scroll_width > report.inner_width:
        offenders = ", ".join(str(x) for x in value.get("overflowOffenders", []))
        _add(report, "layout-390px", f"horizontal overflow scrollWidth={report.scroll_width} > {min(MOBILE_VIEWPORT_WIDTH, report.inner_width)}px (innerWidth={report.inner_width}) ({offenders})")
    if str(value.get("lang", "")).lower() != "en-au":
        _add(report, "a11y-lang", f"expected <html lang='en-AU'>, got '{value.get('lang', '')}'")
    if report.h1_count != 1:
        _add(report, "heading-h1", f"expected exactly 1 <h1>, found {report.h1_count}")
    for src in value.get("brokenImages", []):
        _add(report, "img-broken", f"image failed to load: {src}")
    for fam in value.get("fontsFailed", []):
        _add(report, "font-load", f"font failed in document.fonts: {fam}")
    loaded_lower = {f.lower() for f in report.fonts_loaded}
    used_blob = " ".join(str(x).lower() for x in value.get("usedFamilies", []))
    for core in CORE_FONT_FAMILIES:
        if core.lower() in used_blob and core.lower() not in loaded_lower:
            _add(report, "font-load", f"active core font '{core}' not loaded in document.fonts")
    for viol in value.get("cspViolations", []):
        if isinstance(viol, dict):
            _add(report, "csp-violation", f"{viol.get('directive')} blocked {viol.get('blockedURI')}")


def _verify_browser_site(cdp: CdpWebSocket, target: SiteTarget, report: SiteReport) -> None:
    target_id = str(cdp.call("Target.createTarget", {"url": "about:blank"})["targetId"])
    try:
        sid = str(cdp.call("Target.attachToTarget", {"targetId": target_id, "flatten": True})["sessionId"])
        for domain in ("Page.enable", "Runtime.enable", "Log.enable", "Network.enable"):
            cdp.call(domain, session_id=sid)
        cdp.call("Emulation.setDeviceMetricsOverride", {"width": 390, "height": 844, "deviceScaleFactor": 2, "mobile": True}, session_id=sid)
        cdp.call("Page.addScriptToEvaluateOnNewDocument", {"source": _CSP_RECORDER_JS}, session_id=sid)
        cdp.call("Page.navigate", {"url": target.url}, session_id=sid)
        cdp.wait_for_event("Page.loadEventFired", sid)
        res = cdp.call("Runtime.evaluate", {"expression": _PAGE_AUDIT_JS, "awaitPromise": True, "returnByValue": True}, session_id=sid)
        value = res.get("result", {}).get("value", {})
        if "exceptionDetails" in res or not isinstance(value, dict):
            _add(report, "browser-eval", str(res.get("exceptionDetails", "unexpected empty evaluation result")))
            return
        _check_dom_audit(value, report)
        _audit_cdp_events(cdp.events, sid, report)
        cdp.events = [ev for ev in cdp.events if ev.get("sessionId") != sid]
    finally:
        try:
            cdp.call("Target.closeTarget", {"targetId": target_id})
        except (OSError, RuntimeError):
            pass


def _select_targets(sites_arg: str | None, url_overrides: list[str]) -> list[SiteTarget]:
    overrides: dict[str, str] = {}
    for entry in url_overrides:
        if "=" not in entry:
            raise ValueError(f"invalid --url-override '{entry}', expected slug=url")
        slug, url = entry.split("=", 1)
        overrides[slug.strip()] = url.strip()
    wanted = {s.strip() for s in sites_arg.split(",") if s.strip()} if sites_arg else None
    if wanted:
        unknown = sorted(wanted - {t.slug for t in FLEET})
        if unknown:
            raise ValueError(f"unknown site slug(s): {', '.join(unknown)}")
    return [
        SiteTarget(t.slug, overrides.get(t.slug, t.url), t.allows_ollama, t.allows_wasm_eval)
        for t in FLEET
        if wanted is None or t.slug in wanted
    ]


def _run_browser_checks(chrome_bin: str, targets: list[SiteTarget], reports: list[SiteReport], timeout: float) -> None:
    with tempfile.TemporaryDirectory(prefix="bds-fleet-") as user_data_dir:
        proc: subprocess.Popen[bytes] | None = None
        cdp: CdpWebSocket | None = None
        try:
            proc, ws_url = _start_browser(chrome_bin, user_data_dir, timeout)
            cdp = CdpWebSocket(ws_url, timeout)
            for target, report in zip(targets, reports):
                try:
                    _verify_browser_site(cdp, target, report)
                except (OSError, RuntimeError, ConnectionError) as exc:
                    _add(report, "browser", str(exc))
        except (OSError, RuntimeError, ConnectionError) as exc:
            for report in reports:
                _add(report, "browser", str(exc))
        finally:
            if cdp is not None:
                cdp.close()
            if proc is not None:
                proc.terminate()
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    proc.kill()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify all nine live *.bordersquirrel.io sites.")
    parser.add_argument("--sites", help="Comma-separated subset of site slugs (default: all nine).")
    parser.add_argument("--url-override", action="append", default=[], help="Override URL as slug=url (repeatable).")
    parser.add_argument("--chrome", help="Explicit path to Chromium or Google Chrome executable.")
    parser.add_argument("--timeout", type=float, default=20.0, help="Per-request timeout in seconds.")
    parser.add_argument("--skip-http", action="store_true", help="Skip direct HTTP/header/WOFF2 checks.")
    parser.add_argument("--skip-browser", action="store_true", help="Skip headless Chromium 390px check.")
    parser.add_argument("--json", action="store_true", help="Emit JSON report to stdout.")
    try:
        args = parser.parse_args(sys.argv[1:] if argv is None else argv)
        targets = _select_targets(args.sites, args.url_override)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    reports = [SiteReport(slug=t.slug, url=t.url) for t in targets]
    if not args.skip_http:
        for target, report in zip(targets, reports):
            _verify_http_and_fonts(target, args.timeout, report)
    if not args.skip_browser:
        chrome_bin = find_chromium(args.chrome)
        if not chrome_bin:
            print("error: Chromium/Chrome binary not found; pass --chrome <path>", file=sys.stderr)
            return 1
        _run_browser_checks(chrome_bin, targets, reports, args.timeout)
    all_passed = all(r.passed for r in reports)
    if args.json:
        print(json.dumps({
            "passed": all_passed,
            "sites": [{
                "slug": r.slug, "url": r.url, "passed": r.passed, "status": r.status,
                "scroll_width": r.scroll_width, "inner_width": r.inner_width, "h1_count": r.h1_count,
                "fonts_checked": r.fonts_checked, "fonts_loaded": r.fonts_loaded, "findings": r.findings,
            } for r in reports],
        }, indent=2))
    else:
        for r in reports:
            dims = f"{r.scroll_width}/{r.inner_width}px" if r.scroll_width is not None else "n/a"
            print(f"{'PASS' if r.passed else 'FAIL'} {r.slug:12s} status={r.status or 'n/a'} 390px={dims} h1={r.h1_count if r.h1_count is not None else 'n/a'} fonts={len(r.fonts_loaded)} findings={len(r.findings)}")
            for finding in r.findings:
                print(f"  - {finding}")
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
