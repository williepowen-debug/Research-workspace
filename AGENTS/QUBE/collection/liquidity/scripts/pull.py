#!/usr/bin/env python3
"""4D pull: saves the issuer's (Invesco's) published QQQ and QQQM figures, plus Yahoo daily bars for QQQM.

Run from the repository root:
    .venv/bin/python -I AGENTS/QUBE/collection/liquidity/scripts/pull.py

Every file is written to AGENTS/QUBE/collection/liquidity/sources/ with the pull time (UTC) in its name,
and one manifest row per request (URL, HTTP status, bytes, sha256, pull time).

Conduct: one plain client string ("QUBE research script"), no browser imitation, no proxy, no retry loop.
A refusal by Invesco (HTTP 403, 406 or 429, or a bot-challenge / CAPTCHA page) stops every further request
to that site in this run; it is recorded in the manifest and printed, never worked around.
"""
import datetime as dt
import hashlib
import json
import pathlib
import sys
import time
import urllib.error
import urllib.request

HERE = pathlib.Path(__file__).resolve().parents[1]
SRC = HERE / "sources"
SRC.mkdir(exist_ok=True)
UA = "QUBE research script"
STAMP = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%MZ")

FUNDS = {"QQQ": "46090E103", "QQQM": "46138G649"}
API = "https://dng-api.invesco.com/cache/v1/accounts/en_US/shareclasses"
PAGES = {
    "QQQ": "https://www.invesco.com/us/en/financial-products/etfs/invesco-qqq-trust-series-1.html",
    "QQQM": "https://www.invesco.com/us/en/financial-products/etfs/invesco-nasdaq-100-etf.html",
}
# Endpoints are the ones the issuer's own product pages call (read from the page configuration, 2026-12-03).
ENDPOINTS = {
    "prices": "{api}/{c}/prices?idType=cusip&variationType=priceListing&productType=ETF",
    "funddetails": "{api}/{c}?expand=nav&idType=cusip&variationType=fundDetails&productType=ETF",
    "premdisc_history": "{api}/{c}/navs?idType=cusip&productType=ETF&variationType=premiumDiscounts",
    "premdisc_frequency": "{api}/{c}/frequencyPremiumDiscounts?idType=cusip&productType=ETF",
    "nav_history": "{api}/{c}/navs?idType=cusip&productType=ETF&inceptionDate={inc}",
}
INCEPTION = {"QQQ": "1999-03-10", "QQQM": "2020-10-13"}
REFUSAL_CODES = {403, 406, 429}
CHALLENGE_WORDS = ("captcha", "are you a robot", "challenge-platform", "access denied", "bot detection")

manifest = []
invesco_stopped = None


def fetch(url, name):
    """One plain GET. Returns bytes or None; records the outcome."""
    global invesco_stopped
    if invesco_stopped and "invesco.com" in url:
        manifest.append(dict(file="", url=url, status="NOT REQUESTED (Invesco stopped earlier this run)",
                             bytes=0, sha256="", pulled_utc=STAMP))
        return None
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    pulled = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            status, body = r.status, r.read()
    except urllib.error.HTTPError as e:
        status, body = e.code, e.read() if hasattr(e, "read") else b""
    except Exception as e:  # network error: recorded, not retried
        manifest.append(dict(file="", url=url, status=f"ERROR {type(e).__name__}: {e}", bytes=0,
                             sha256="", pulled_utc=pulled))
        return None
    low = body[:20000].decode("utf-8", "replace").lower()
    challenged = (not low.lstrip().startswith(("{", "["))) and any(w in low for w in CHALLENGE_WORDS) \
        and len(body) < 50000
    if status in REFUSAL_CODES or challenged:
        if "invesco.com" in url:
            invesco_stopped = f"HTTP {status}{' + challenge page' if challenged else ''} at {url}"
        manifest.append(dict(file="", url=url, status=f"REFUSED {status}", bytes=len(body), sha256="",
                             pulled_utc=pulled))
        print(f"STOP: {url} refused (HTTP {status}{', challenge page' if challenged else ''}).")
        return None
    fn = f"{STAMP}_{name}"
    (SRC / fn).write_bytes(body)
    manifest.append(dict(file=fn, url=url, status=status, bytes=len(body),
                         sha256=hashlib.sha256(body).hexdigest(), pulled_utc=pulled))
    return body


def main():
    for tk, c in FUNDS.items():
        for key, tmpl in ENDPOINTS.items():
            url = tmpl.format(api=API, c=c, inc=INCEPTION[tk])
            fetch(url, f"invesco_{tk}_{key}.json")
            time.sleep(1.0)
        fetch(PAGES[tk], f"invesco_{tk}_product_page.html")
        time.sleep(1.0)

    # Yahoo daily bars for QQQM (QQQ's bars come from collection/prices/QQQ.csv). Not the issuer's.
    try:
        import yfinance as yf
        pulled = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        df = yf.download("QQQM", start="2020-10-01", end="2026-12-03", auto_adjust=False,
                         progress=False, multi_level_index=False)
        fn = f"{STAMP}_yahoo_QQQM_daily.csv"
        df.to_csv(SRC / fn)
        body = (SRC / fn).read_bytes()
        manifest.append(dict(file=fn, url="yfinance download QQQM 2020-10-01..2026-12-02 auto_adjust=False",
                             status="OK" if len(df) else "EMPTY", bytes=len(body),
                             sha256=hashlib.sha256(body).hexdigest(), pulled_utc=pulled))
    except Exception as e:
        manifest.append(dict(file="", url="yfinance QQQM", status=f"ERROR {e}", bytes=0, sha256="",
                             pulled_utc=STAMP))

    mf = SRC / f"{STAMP}_MANIFEST.json"
    mf.write_text(json.dumps(dict(pull_stamp=STAMP, client_string=UA, invesco_stopped=invesco_stopped,
                                  requests=manifest), indent=1))
    for m in manifest:
        print(f"{m['status']!s:>8}  {m['bytes']:>9,}  {m['file'] or '-'}  {m['url']}")
    print(f"pull stamp {STAMP}; manifest {mf.relative_to(HERE.parents[3])}")
    if invesco_stopped:
        print(f"INVESCO STOPPED: {invesco_stopped}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
