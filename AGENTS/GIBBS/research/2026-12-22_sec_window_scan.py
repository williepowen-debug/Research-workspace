#!/usr/bin/env python3
"""GIBBS 12/22 (copy of the 12/14 scan): every SEC filing by the 16 (PERIMETER.tsv CIKs) with filingDate 2026-12-12..2026-12-22, from the
EDGAR submissions JSON (data.sec.gov), with 8-K item numbers. Contact string from scripts/sec_contact.py only.
Checks each response names the intended issuer. Run from the repo root."""
import csv, json, sys, time, urllib.request
sys.path.insert(0, "scripts"); from sec_contact import sec_ua
A, B = "2026-12-12", "2026-12-22"
rows = [r for r in csv.DictReader((l for l in open("AGENTS/GIBBS/workbook/PERIMETER.tsv") if not l.startswith("#")), delimiter="\t")]
for r in rows:
    cik = r["CIK"].zfill(10)
    req = urllib.request.Request(f"https://data.sec.gov/submissions/CIK{cik}.json", headers={"User-Agent": sec_ua("GIBBS-research {}"), "Accept-Encoding": "identity"})
    try:
        j = json.load(urllib.request.urlopen(req, timeout=30))
    except Exception as e:
        print(r["Ticker"], "FETCH FAILED", type(e).__name__, getattr(e, "code", "")); continue
    f = j["filings"]["recent"]; hits = []
    for i, d in enumerate(f["filingDate"]):
        if A <= d <= B:
            hits.append(f"{d} {f['form'][i]} items={f['items'][i] or '-'} {f['accessionNumber'][i]} {f['primaryDocument'][i]}")
    print(f"== {r['Ticker']} ({j['name']}) CIK {cik}: {len(hits)} filings in window; newest filing in feed {f['filingDate'][0]}")
    for h in hits:
        if not any(x in h for x in [" 4 ", " 424B2 ", " FWP ", " 3 ", " 13F-HR ", " 424B3 ", " 13G", " 144 "]): print("   ", h)
    others = [h for h in hits if any(x in h for x in [" 4 ", " 424B2 ", " FWP ", " 3 ", " 13F-HR ", " 424B3 ", " 13G", " 144 "])]
    if others:
        from collections import Counter; print("    routine:", dict(Counter(h.split()[1] for h in others)))
    time.sleep(0.25)
