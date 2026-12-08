#!/usr/bin/env python3
"""Print the text around each phrase hit listed by ai_route_8k_search.py (D:L1537)."""
import csv, html, re, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from sec_contact import sec_ua  # noqa: E402
UA = sec_ua("REGINALD research {}")
rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
seen = {}
for r in rows:
    seen.setdefault((r["cik"], r["adsh"], r["doc"]), (r["entity"], r["filed"], r["file_type"], set()))[3].add(r["phrase"].strip('"'))
for (cik, adsh, doc), (ent, filed, ft, phs) in seen.items():
    url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{adsh.replace('-', '')}/{doc}"
    try:
        raw = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read().decode("utf-8", "replace")
    except Exception as e:
        print(f"### {ent[:40]} {adsh} {doc} FETCH FAIL {e}"); continue
    txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw)))
    print(f"\n### {ent[:45]} | {filed} | {adsh} | {doc} | {ft}")
    for ph in phs:
        for mt in list(re.finditer(re.escape(ph), txt, re.I))[:4]:
            print(f"  [{ph}] ...{txt[max(0, mt.start()-260):mt.end()+260]}...")
    time.sleep(0.25)
