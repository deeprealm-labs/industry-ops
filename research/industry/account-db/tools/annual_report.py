#!/usr/bin/env python3
"""annual_report.py - extract R&D and revenue disclosures from annual-report PDFs.

Python 3 standard library only; PDF text comes from the `pdftotext` binary (poppler).

Subcommands
  fetch-url <url> [<out.pdf>]   polite download into the ar/ directory next to tools/
  links <file.html> [regex]     list hrefs in a saved HTML page (to find the PDF link)
  rd  <pdf> [--context N]       R&D / technology-absorption / scientists / patent lines with page numbers
  rev <pdf>                     'Revenue from operations' lines, tagged standalone / consolidated

Exit codes: 0 ok, 1 error, 2 BLOCKED (bot check / 403 / 429 / login wall). A blocked source is
recorded as blocked; this tool never retries with other headers and never disguises itself.
"""
import os
import re
import subprocess
import sys
import time
import json
import urllib.request
import urllib.error
import urllib.parse
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
AR_DIR = os.path.join(os.path.dirname(HERE), "ar")
USER_AGENT = "DeepRealm-Labs-research/1.0 (+contact: investor-research; honest client, no scraping evasion)"
MIN_GAP_S = 3.0
RATE_FILE = os.path.join(AR_DIR, ".rate_limit.json")

BOT_MARKERS = [
    "captcha", "g-recaptcha", "hcaptcha", "cf-challenge", "just a moment",
    "verify you are human", "verify you are a human", "are you a robot",
    "access denied", "request unsuccessful", "incapsula", "akamai",
    "unusual traffic", "bot detection", "enable javascript and cookies",
    "attention required", "pardon our interruption",
]
LOGIN_MARKERS = ["type=\"password\"", "type='password'", "please log in", "please sign in", "sign in to continue", "login required"]


def blocked(status, why):
    print("BLOCKED status=%s reason=%s" % (status, why))
    print("Recorded as blocked; not retrying. Find another legitimate source (company IR page, other exchange).")
    sys.exit(2)


# ---------------------------------------------------------------- rate limit
def _load_rate():
    try:
        with open(RATE_FILE) as f:
            return json.load(f)
    except Exception:
        return {}


def _wait_for_host(host):
    os.makedirs(AR_DIR, exist_ok=True)
    state = _load_rate()
    last = state.get(host, 0)
    wait = MIN_GAP_S - (time.time() - last)
    if wait > 0:
        time.sleep(wait)


def _mark_host(host):
    state = _load_rate()
    state[host] = time.time()
    try:
        with open(RATE_FILE, "w") as f:
            json.dump(state, f)
    except Exception:
        pass


# ---------------------------------------------------------------- fetch-url
def cmd_fetch_url(args):
    if not args:
        sys.exit("usage: fetch-url <url> [<out.pdf>]")
    url = args[0]
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in ("http", "https"):
        sys.exit("only http/https URLs")
    host = parsed.netloc.lower()
    os.makedirs(AR_DIR, exist_ok=True)

    _wait_for_host(host)
    req = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT,
        "Accept": "application/pdf,text/html;q=0.9,*/*;q=0.5",
    })
    try:
        resp = urllib.request.urlopen(req, timeout=120)
    except urllib.error.HTTPError as e:
        _mark_host(host)
        if e.code in (401, 403, 429, 451, 503):
            blocked(e.code, "HTTP %s %s" % (e.code, e.reason))
        print("ERROR HTTP %s %s" % (e.code, e.reason))
        sys.exit(1)
    except Exception as e:
        _mark_host(host)
        if "CERTIFICATE_VERIFY_FAILED" in str(e):
            print("ERROR TLS verification failed for %s (often an incomplete server cert chain). "
                  "Certificate checking is NOT bypassed. Use another legitimate host for the same file "
                  "(e.g. the company's S3/CDN copy linked from its IR page, or the exchange copy)." % host)
        else:
            print("ERROR %s" % e)
        sys.exit(1)

    # a redirect to a different host (e.g. a login page) is checked below via final URL
    final = resp.geturl()
    data = resp.read()
    _mark_host(host)
    ctype = (resp.headers.get("Content-Type") or "").lower()
    is_pdf = data[:5] == b"%PDF-"

    if not is_pdf:
        text = data[:200000].decode("utf-8", "replace").lower()
        low = text
        for m in BOT_MARKERS:
            if m in low and len(data) < 60000:
                blocked(resp.status, "bot-check marker %r in response (%d bytes)" % (m, len(data)))
        if re.search(r"/(login|signin|sign-in)\b", urllib.parse.urlparse(final).path.lower()):
            blocked(resp.status, "redirected to login page %s" % final)
        for m in LOGIN_MARKERS:
            if m in low and len(data) < 60000:
                blocked(resp.status, "login wall marker %r" % m)

    if len(args) > 1:
        out = args[1]
        if not os.path.isabs(out):
            out = os.path.join(AR_DIR, out)
    else:
        name = os.path.basename(urllib.parse.unquote(parsed.path)) or "index"
        name = re.sub(r"[^A-Za-z0-9._-]", "_", name)
        if not is_pdf and not name.lower().endswith((".html", ".htm")):
            name += ".html"
        out = os.path.join(AR_DIR, name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "wb") as f:
        f.write(data)
    print("OK saved=%s bytes=%d type=%s kind=%s final_url=%s" % (out, len(data), ctype or "?", "pdf" if is_pdf else "html/other", final))
    if is_pdf:
        try:
            info = subprocess.run(["pdfinfo", out], capture_output=True, text=True).stdout
            m = re.search(r"Pages:\s+(\d+)", info)
            if m:
                print("pages=%s" % m.group(1))
        except Exception:
            pass
    elif len(args) > 1 and out.lower().endswith(".pdf"):
        print("WARNING: response is not a PDF but saved as .pdf; check the file")
        sys.exit(1)


# ---------------------------------------------------------------- links
class _LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self._href = None
        self._text = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._href = dict(attrs).get("href")
            self._text = []

    def handle_data(self, data):
        if self._href is not None:
            self._text.append(data.strip())

    def handle_endtag(self, tag):
        if tag == "a" and self._href is not None:
            self.links.append((self._href, " ".join(t for t in self._text if t)))
            self._href = None


def cmd_links(args):
    if not args:
        sys.exit("usage: links <file.html> [regex]")
    with open(args[0], "rb") as f:
        html = f.read().decode("utf-8", "replace")
    pat = re.compile(args[1], re.I) if len(args) > 1 else None
    p = _LinkParser()
    p.feed(html)
    for href, text in p.links:
        if pat is None or pat.search(href) or pat.search(text):
            print("%s\t%s" % (href, text))


# ---------------------------------------------------------------- pdf text
def pdf_pages(pdf):
    """Return list of page texts (layout mode); cached next to the PDF as .layout.txt."""
    if not os.path.exists(pdf):
        sys.exit("no such file: %s" % pdf)
    cache = pdf + ".layout.txt"
    if not (os.path.exists(cache) and os.path.getmtime(cache) >= os.path.getmtime(pdf)):
        r = subprocess.run(["pdftotext", "-layout", pdf, cache], capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit("pdftotext failed: %s" % r.stderr.strip())
    with open(cache, encoding="utf-8", errors="replace") as f:
        txt = f.read()
    pages = txt.split("\f")
    if pages and not pages[-1].strip():
        pages.pop()
    return pages


RD_PATTERNS = [
    r"research\s+(and|&)\s+development",
    r"\bR\s?&\s?D\b",
    r"expenditure\s+on\s+R\s?&\s?D",
    r"technology\s+absorption",
    r"\bscientists?\b",
    r"\bpatents?\b",
]
RD_RE = re.compile("|".join(RD_PATTERNS), re.I)


def cmd_rd(args):
    ctx = 3
    pdf = None
    i = 0
    while i < len(args):
        if args[i] == "--context":
            ctx = int(args[i + 1])
            i += 2
        else:
            pdf = args[i]
            i += 1
    if not pdf:
        sys.exit("usage: rd <pdf> [--context N]")
    pages = pdf_pages(pdf)
    nhits = 0
    for pno, ptxt in enumerate(pages, 1):
        lines = ptxt.split("\n")
        hit = [j for j, l in enumerate(lines) if RD_RE.search(l)]
        if not hit:
            continue
        nhits += len(hit)
        # merge overlapping context windows within the page
        windows = []
        for j in hit:
            a, b = max(0, j - ctx), min(len(lines) - 1, j + ctx)
            if windows and a <= windows[-1][1] + 1:
                windows[-1][1] = max(windows[-1][1], b)
            else:
                windows.append([a, b])
        hitset = set(hit)
        for a, b in windows:
            print("=== page %d (lines %d-%d) ===" % (pno, a + 1, b + 1))
            for j in range(a, b + 1):
                print("%s %s" % (">>" if j in hitset else "  ", lines[j].rstrip()))
    print("\n[rd] %d matching lines across %d pages" % (nhits, len(pages)))


REV_RE = re.compile(r"revenue\s+from\s+operations", re.I)
STAND_RE = re.compile(r"standalone", re.I)
CONSOL_RE = re.compile(r"consolidated", re.I)
PL_HEAD_RE = re.compile(r"statement\s+of\s+profit\s+(and|&)\s+loss", re.I)


def cmd_rev(args):
    if not args:
        sys.exit("usage: rev <pdf> [--all]")
    show_all = "--all" in args
    pdf = [a for a in args if not a.startswith("--")][0]
    pages = pdf_pages(pdf)
    section = "unknown"
    n = 0
    for pno, ptxt in enumerate(pages, 1):
        lines = ptxt.split("\n")
        # update section from statement headings on this page (before the revenue line)
        for j, l in enumerate(lines):
            if PL_HEAD_RE.search(l):
                window = " ".join(lines[max(0, j - 3): j + 3])
                if CONSOL_RE.search(window) and not STAND_RE.search(window):
                    section = "consolidated"
                elif STAND_RE.search(window) and not CONSOL_RE.search(window):
                    section = "standalone"
                elif CONSOL_RE.search(window) and STAND_RE.search(window):
                    section = "standalone/consolidated?"
            if REV_RE.search(l):
                if not show_all and not re.search(r"\d[\d,]*\.?\d*", l.split("operations", 1)[-1] if "operations" in l.lower() else l):
                    continue
                n += 1
                print("[p%d | %s] %s" % (pno, section, re.sub(r"\s{2,}", "  ", l.strip())))
    print("\n[rev] %d lines. Section tag is a heuristic (last P&L heading seen); verify against the page." % n)
    print("      Pages in the MD&A/Directors' Report often quote revenue too; the statement lines are the ones tagged with a P&L section.")


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    cmd, rest = sys.argv[1], sys.argv[2:]
    {"fetch-url": cmd_fetch_url, "links": cmd_links, "rd": cmd_rd, "rev": cmd_rev}.get(
        cmd, lambda a: sys.exit("unknown subcommand %s" % cmd))(rest)


if __name__ == "__main__":
    main()
