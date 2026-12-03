#!/usr/bin/env python3
"""SET 5B fetch: saves EDGAR and investor-relations sources to source/ (rules: RULES.md).

Run from the repository root:  .venv/bin/python -I AGENTS/KREW/collection/earnings/fetch.py [ir]
  (no argument)  EDGAR: company_tickers.json, submissions JSON for every name, one filing
                 index page for the UTC check.
  ir             the plain-request investor-relations pages listed in IR_PAGES.
A saved file is never fetched again. A site that refuses (401/403/429 or a bot page) is
written to source/BLOCKED.tsv and never requested again by this script.
The SEC User-Agent comes only from scripts/sec_contact.py; it is never printed or saved.
"""
import csv
import hashlib
import json
import pathlib
import subprocess
import sys
import time
import urllib.error
import urllib.request

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SRC = HERE / "source"
MANIFEST = HERE / "MANIFEST.tsv"
BLOCKED = SRC / "BLOCKED.tsv"
HOLDINGS = ROOT / "AGENTS/KREW/collection/rebalance/2026-12-18/source/holdings-daily-us-en-kre.xlsx"
LARGE = ["JPM", "BAC", "WFC", "C", "USB", "PNC"]
PLAIN_UA = "KREW-research-script/1.0 (python-urllib)"
SEC_SLEEP = 0.3
BOT_MARKERS = ("captcha", "are you a robot", "request rate threshold", "unusual traffic",
               "access denied", "bot detection", "undeclared automated tool", "cf-chl",
               "just a moment...")
# predecessor filers, added only after a current CIK showed no Q4 2025 item 2.02 8-K (see build.py)
EXTRA_CIKS = {}
# plain-request pages tried for an announced Q4 2026 date: (site, url, saved name)
# The URLs were found with a web search on 2026-12-03; only the company's own page is saved and cited.
IR_PAGES = [
    ("jpmorganchase.com", "https://www.jpmorganchase.com/ir/news/2025/jpmc-announces-conference-calls-to-review-first-quarter-second-quarter-third-quarter-and-fourth-quarter-2026-earnings", "ir_JPM_2026-calls.htm"),
    ("jpmorganchase.com", "https://www.jpmorganchase.com/ir/news/2026/jpmc-updates-2027-earnings-release-date-info", "ir_JPM_2027-update.htm"),
    ("newsroom.bankofamerica.com", "https://newsroom.bankofamerica.com/content/newsroom/press-releases/2026/03/bank-of-america-announces-fourth-quarter-2026-and-quarterly-2027.html", "ir_BAC_4Q26-and-2027-dates.htm"),
    ("newsroom.wf.com", "https://newsroom.wf.com/news-releases/news-details/2026/Wells-Fargo-Updates-2026-Earnings-Release-Date-Information/default.aspx", "ir_WFC_2026-dates-update.htm"),
    ("citigroup.com", "https://www.citigroup.com/global/news/press-release/2025/citi-third-fourth-quarter-2025-and-2026-earnings-calls", "ir_C_2025-2026-calls.htm"),
    ("citigroup.com", "https://www.citigroup.com/global/news/press-release/2026/citi-2027-quarterly-earnings-calls", "ir_C_2027-calls.htm"),
    ("s203.q4cdn.com", "https://s203.q4cdn.com/711684571/files/doc_news/U-S--Bancorp-Updates-Date-and-Time-of-Fourth-Quarter-Earnings-Conference-Call-2026.pdf", "ir_USB_4Q26-date-update.pdf"),
    ("ir.usbank.com", "https://ir.usbank.com/news-events/news/news-details/2026/U-S--Bancorp-Provides-Updated-Schedule-for-2027-Earnings-Conference-Calls/default.aspx", "ir_USB_2027-schedule-update.htm"),
    ("ir.regions.com", "https://ir.regions.com/news-events/press-releases/news-details/2026/Regions-Financial-Corp--Announces-Quarterly-Earnings-Release-Dates-for-2027/default.aspx", "ir_RF_2027-dates.htm"),
    ("ir.truist.com", "https://ir.truist.com/2025-05-01-Truist-provides-schedule-for-2026-earnings-conference-calls", "ir_TFC_2026-calls.htm"),
    ("ir.truist.com", "https://ir.truist.com/2026-02-13-Truist-provides-schedule-for-2027-earnings-conference-calls", "ir_TFC_2027-calls.htm"),
    ("ir.ozk.com", "https://ir.ozk.com/news-releases/news-release-details/bank-ozk-announces-fourth-quarter-and-full-year-2025-earnings", "ir_OZK_4Q25-release.htm"),
]


def now_stamp():
    return subprocess.run(["date", "-Iseconds"], capture_output=True, text=True).stdout.strip()


def blocked_sites():
    if not BLOCKED.exists():
        return set()
    return {l.split("\t")[1] for l in BLOCKED.read_text().splitlines()[1:] if l.count("\t") >= 3}


def manifest():
    if not MANIFEST.exists():
        return {}
    with MANIFEST.open() as f:
        return {r["path"]: r for r in csv.DictReader(f, delimiter="\t")}


def write_manifest(rows):
    with MANIFEST.open("w", newline="") as f:
        w = csv.DictWriter(f, ["path", "sha256", "bytes", "url", "read_time"], delimiter="\t",
                           lineterminator="\n")
        w.writeheader()
        for k in sorted(rows):
            w.writerow(rows[k])


def log_blocked(site, url, detail):
    new = not BLOCKED.exists()
    with BLOCKED.open("a") as f:
        if new:
            f.write("time\tsite\turl\tresponse\n")
        f.write(f"{now_stamp()}\t{site}\t{url}\t{detail}\n")
    print(f"BLOCKED {site}: {detail} at {url}; site stopped", file=sys.stderr)


def fetch(site, url, fname, ua):
    rel = f"source/{fname}"
    rows = manifest()
    path = SRC / fname
    if path.exists() and rel in rows:
        return path
    if site in blocked_sites():
        print(f"skip {url}: {site} refused earlier", file=sys.stderr)
        return None
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept-Encoding": "identity"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read()
    except urllib.error.HTTPError as e:
        if e.code in (401, 403, 429):
            log_blocked(site, url, f"HTTP {e.code} {e.reason}")
        else:
            print(f"HTTP {e.code} for {url}; not saved", file=sys.stderr)
        return None
    except (urllib.error.URLError, TimeoutError) as e:
        print(f"network error for {url}: {e}; not saved", file=sys.stderr)
        return None
    head = body[:6000].decode("utf-8", "replace").lower()
    if not fname.endswith(".json") and any(m in head for m in BOT_MARKERS):
        log_blocked(site, url, "bot or challenge page in body")
        return None
    path.write_bytes(body)
    rows[rel] = {"path": rel, "sha256": hashlib.sha256(body).hexdigest(), "bytes": str(len(body)),
                 "url": url, "read_time": now_stamp()}
    write_manifest(rows)
    print(f"saved {fname} ({len(body)} bytes)")
    return path


def top30():
    d = pd.read_excel(HOLDINGS, header=4)
    d = d[d["Ticker"].notna() & (d["Ticker"].astype(str).str.strip() != "-") & d["Weight"].notna()]
    d = d.sort_values("Weight", ascending=False, kind="stable").head(30)
    return [(str(r.Ticker).strip().upper(), str(r.Name).strip(), float(r.Weight)) for r in d.itertuples()]


def fetch_sec():
    sys.path.insert(0, str(ROOT / "scripts"))
    import sec_contact  # noqa: E402
    ua = sec_contact.sec_ua("KREW research {}")
    if "\n" in ua:
        raise SystemExit("SEC_CONTACT missing: SEC not called")
    tk = fetch("SEC", "https://www.sec.gov/files/company_tickers.json", "sec_company_tickers.json", ua)
    time.sleep(SEC_SLEEP)
    tmap = {}
    for v in json.loads(tk.read_text()).values():
        tmap.setdefault(v["ticker"].upper(), str(v["cik_str"]).zfill(10))
    names = [t for t, _, _ in top30()] + LARGE
    ciks = {}
    for t in names:
        if t in tmap:
            ciks[t] = tmap[t]
        else:
            print(f"ticker {t} not in company_tickers.json", file=sys.stderr)
    ciks.update(EXTRA_CIKS)
    for t, cik in ciks.items():
        p = fetch("SEC", f"https://data.sec.gov/submissions/CIK{cik}.json", f"sec_sub_{t}_CIK{cik}.json", ua)
        time.sleep(SEC_SLEEP)
        if not p:
            continue
        d = json.loads(p.read_text())
        rec = d["filings"]["recent"]
        if rec["filingDate"] and min(rec["filingDate"]) > "2026-01-01":
            for fi in d["filings"].get("files", []):
                if fi.get("filingTo", "0000") >= "2026-01-01":
                    fetch("SEC", f"https://data.sec.gov/submissions/{fi['name']}", f"sec_sub_{t}_{fi['name']}", ua)
                    time.sleep(SEC_SLEEP)
    # filing index pages: the UTC check (SET 3B used a 2026-10-13 JPM filing; these are January
    # 2026 filings of this set), and what the WSBC 2026-01-05 item 2.02 filing is
    for t, cik, acc in TZ_CHECK:
        fetch("SEC", f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-', '')}/{acc}-index.htm",
              f"sec_index_{t}_{acc}.htm", ua)
        time.sleep(SEC_SLEEP)
    for t, cik, acc, doc in EXHIBITS:
        fetch("SEC", f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-', '')}/{doc}",
              f"sec_doc_{t}_{acc}_{doc}", ua)
        time.sleep(SEC_SLEEP)


TZ_CHECK = [  # (ticker, cik, accession)
    ("WSBC", "0000203596", "0001193125-26-002643"),
    ("WSBC", "0000203596", "0001193125-26-024588"),
]
EXHIBITS = [  # (ticker, cik, accession, document): read to identify a filing's subject
    ("WSBC", "0000203596", "0001193125-26-002643", "wsbc-ex99_1.htm"),
]


def fetch_ir():
    for site, url, fname in IR_PAGES:
        fetch(site, url, fname, PLAIN_UA)
        time.sleep(1)


if __name__ == "__main__":
    SRC.mkdir(exist_ok=True)
    if len(sys.argv) > 1 and sys.argv[1] == "ir":
        fetch_ir()
    else:
        fetch_sec()
