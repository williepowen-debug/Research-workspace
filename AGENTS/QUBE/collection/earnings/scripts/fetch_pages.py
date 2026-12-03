#!/usr/bin/env python3
"""QUBE 4E: save the company pages that confirm a date (raw, whole), so the reading can be checked later.

Rule: AGENTS/QUBE/collection/earnings/README.md (committed fa79f19369 before any data).
Run from the repository root:
  .venv/bin/python -I AGENTS/QUBE/collection/earnings/scripts/fetch_pages.py

First request: Python urllib under the plain client string "QUBE research script".
If that client is refused (403, 406 or 429) the same open public page is asked for ONCE with curl under curl's
own name, under the standing ruling WILL_QUEUE row 820 A (2026-12-03 09:32 ET: KREW and QUBE only; an open public
file with no login; any challenge page, CAPTCHA or refusal of curl is a full stop for that site, named to Will).
No identity string is changed, no address rotated, no proxy used. A body that looks like a challenge page
(captcha, "verify you are human", cf-challenge, "access denied") is treated as a refusal.
Raw bodies go to out/raw/pages/ with MANIFEST.tsv (file, url, client, status, read time, sha256, bytes);
refusals to out/raw/pages/REFUSALS.tsv.
"""
import hashlib, pathlib, re, subprocess, time, urllib.error, urllib.request

HERE = pathlib.Path(__file__).resolve().parents[1]
RAW = HERE / "out" / "raw" / "pages"; RAW.mkdir(parents=True, exist_ok=True)
PAGES_DONE_0943 = [
    ("COST_q1fy27_event", "https://investor.costco.com/events-and-presentations/events/event-details/2026/Q1-2027-Earnings-Call/default.aspx"),
    ("AVGO_q4fy26_announce_ir", "https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announce-fourth-quarter-and-fiscal-year-2026"),
    ("MU_q1fy27_announce_gnw", "https://www.globenewswire.com/news-release/2026/11/19/3407102/14450/en/micron-technology-to-report-fiscal-first-quarter-results-on-december-17-2026.html"),
]
PAGES = [  # second pass 2026-12-03: Broadcom main site (a different host from the refused investors.broadcom.com)
    ("AVGO_q4fy26_announce_www", "https://www.broadcom.com/company/news/financial-releases/64841"),
]
# Challenge test reads the page TITLE only (corrected 2026-12-03 09:46 ET): the first version matched anywhere in the
# body and flagged www.broadcom.com's normal page, which carries a contact-form "captcha" string and Cloudflare's
# passive "challenge-platform" script, as a refusal; that false flag caused one unneeded curl request (logged).
CHALLENGE = re.compile(rb"<title>[^<]*(just a moment|attention required|access denied|captcha|are you a robot|verify you are human)", re.I)
REFUSE = {403, 406, 429}


def now():
    return subprocess.run(["date", "+%Y-%m-%d %H:%M:%S %Z"], capture_output=True, text=True).stdout.strip()


def log(fname, url, client, status, body):
    t = now()
    (RAW / fname).write_bytes(body)
    with open(RAW / "MANIFEST.tsv", "a") as m:
        m.write(f"{fname}\t{url}\t{client}\t{status}\t{t}\t{hashlib.sha256(body).hexdigest()}\t{len(body)}\n")
    refused = status in REFUSE or status != 200 or bool(CHALLENGE.search(body[:20000]))
    if refused:
        with open(RAW / "REFUSALS.tsv", "a") as f:
            f.write(f"{t}\t{url}\t{client}\t{status}\tchallenge_text={bool(CHALLENGE.search(body[:20000]))}\n")
    print(f"{t}  {client:12s} {status}  {'REFUSED' if refused else 'ok'}  {url}")
    return not refused


def by_python(name, url):
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "QUBE research script"}), timeout=30)
        status, body = r.status, r.read()
    except urllib.error.HTTPError as e:
        status, body = e.code, e.read()
    return log(f"{name}.python.html", url, "python", status, body)


def by_curl(name, url):  # WILL_QUEUE row 820 A: curl under its own name, once, after the script client was refused
    out = RAW / f"{name}.curl.html"
    p = subprocess.run(["curl", "-sS", "-L", "--max-time", "30", "-o", str(out), "-w", "%{http_code}", url],
                       capture_output=True, text=True)
    status = int(p.stdout or 0)
    return log(out.name, url, "curl(row820)", status, out.read_bytes() if out.exists() else b"")


for name, url in PAGES:
    if not by_python(name, url):
        time.sleep(1)
        by_curl(name, url)
    time.sleep(1)
