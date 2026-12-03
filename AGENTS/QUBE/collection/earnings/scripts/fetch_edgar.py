#!/usr/bin/env python3
"""QUBE 4E: SEC EDGAR filing lists for the 25 largest QQQ holdings and Anthropic.

Rule: AGENTS/QUBE/collection/earnings/README.md (committed fa79f19369 before any data).
Run from the repository root:
  .venv/bin/python -I AGENTS/QUBE/collection/earnings/scripts/fetch_edgar.py

Fetches www.sec.gov/files/company_tickers.json (ticker -> CIK) and data.sec.gov/submissions/CIK##########.json
for each company, plus any older submissions page needed to reach 2025-01-01. These lists give every 8-K with its
items and EDGAR acceptance time: the results 8-Ks (Item 2.02) are the pattern dates and the timing evidence.
User-Agent: the declared SEC contact, read by scripts/sec_contact.py from FORGE/tools/market-data/.env, never
written to any file. Rate: at most 5 requests a second (SEC's limit is 10). A 403, 429 or non-JSON body is a refusal:
logged in out/raw/edgar/REFUSALS.tsv and every further request stops.
Raw responses are saved whole under out/raw/edgar/ with MANIFEST.tsv (file, url, status, read time, sha256, bytes).
"""
import hashlib, json, pathlib, subprocess, sys, time, urllib.error, urllib.request

HERE = pathlib.Path(__file__).resolve().parents[1]
ROOT = next(p for p in HERE.parents if (p / ".git").exists()); sys.path.append(str(ROOT / "scripts"))
from sec_contact import sec_ua  # noqa: E402
RAW = HERE / "out" / "raw" / "edgar"; RAW.mkdir(parents=True, exist_ok=True)
H = {"User-Agent": sec_ua("Research QUBE {}"), "Accept-Encoding": "identity"}
SYMS = ["AAPL", "NVDA", "MSFT", "GOOGL", "AMZN", "MU", "TSLA", "AMD", "META", "WMT", "SPCX", "AVGO", "COST", "PLTR",
        "CSCO", "INTC", "PANW", "AMAT", "TXN", "LRCX", "NFLX", "AMGN", "LIN", "CRWD", "GILD", "ANT"]


def now():
    return subprocess.run(["date", "+%Y-%m-%d %H:%M:%S %Z"], capture_output=True, text=True).stdout.strip()


def get(url, fname):
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=30)
        status, body = r.status, r.read()
    except urllib.error.HTTPError as e:
        status, body = e.code, e.read()
    t = now()
    (RAW / fname).write_bytes(body)
    with open(RAW / "MANIFEST.tsv", "a") as m:
        m.write(f"{fname}\t{url}\t{status}\t{t}\t{hashlib.sha256(body).hexdigest()}\t{len(body)}\n")
    time.sleep(0.2)
    if status == 404:
        print(f"{t}  404  {url}")
        return None
    try:
        assert status == 200
        return json.loads(body)
    except (AssertionError, ValueError):
        with open(RAW / "REFUSALS.tsv", "a") as f:
            f.write(f"{t}\t{url}\t{status}\t{body[:200]!r}\n")
        print(f"STOP: {url} -> {status} (logged in REFUSALS.tsv)")
        sys.exit(2)


tick = get("https://www.sec.gov/files/company_tickers.json", "company_tickers.json")
cik = {v["ticker"]: int(v["cik_str"]) for v in tick.values()}
for s in SYMS:
    if s not in cik:
        print(f"{s}: not in SEC company_tickers.json")
        continue
    sub = get(f"https://data.sec.gov/submissions/CIK{cik[s]:010d}.json", f"submissions_{s}.json")
    print(f"{s} CIK {cik[s]} {sub.get('name')}: recent filings back to {min(sub['filings']['recent']['filingDate'])}")
    if min(sub["filings"]["recent"]["filingDate"]) > "2025-01-01":
        for f in sub["filings"].get("files", []):
            if f["filingTo"] >= "2025-01-01":
                get(f"https://data.sec.gov/submissions/{f['name']}", f"submissions_{s}_{f['name']}")
                print(f"   + {f['name']} {f['filingFrom']}..{f['filingTo']}")
