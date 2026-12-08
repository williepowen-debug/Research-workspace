#!/usr/bin/env python3
"""Text around a phrase in a company's latest filings of given forms (D:L1537).
    python3 ai_route_filing_context.py CIK FORM[,FORM] SINCE PHRASE [WIDTH]"""
import html, json, re, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from sec_contact import sec_ua  # noqa: E402
UA = sec_ua("REGINALD research {}")
def get(u):
    time.sleep(0.25)
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=90).read().decode("utf-8", "replace")
cik, forms, since, phrase = int(sys.argv[1]), sys.argv[2].split(","), sys.argv[3], sys.argv[4]
w = int(sys.argv[5]) if len(sys.argv) > 5 else 400
s = json.loads(get(f"https://data.sec.gov/submissions/CIK{cik:010d}.json"))["filings"]["recent"]
for i, f in enumerate(s["form"]):
    if f in forms and s["filingDate"][i] >= since:
        adsh, doc = s["accessionNumber"][i], s["primaryDocument"][i]
        txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", get(f"https://www.sec.gov/Archives/edgar/data/{cik}/{adsh.replace('-', '')}/{doc}"))))
        hits = list(re.finditer(re.escape(phrase), txt, re.I))
        print(f"\n### CIK {cik} {f} filed {s['filingDate'][i]} {adsh} {doc} hits={len(hits)}")
        for m in hits[:12]:
            print(f"  ...{txt[max(0, m.start()-w):m.end()+w]}...")
