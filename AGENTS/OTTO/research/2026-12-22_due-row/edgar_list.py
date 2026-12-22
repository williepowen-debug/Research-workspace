"""List the newest filings for the two Bridgecrest trusts (read-only). Contact comes from scripts/sec_contact.py, never printed."""
import sys, json, urllib.request, datetime
sys.path.insert(0, 'scripts')
from sec_contact import sec_ua
UA = {"User-Agent": sec_ua("Research OTTO {}")}
for name, cik in (("BLAST 2023-1", 1993328), ("BLAST 2024-1", 2006743)):
    url = f"https://data.sec.gov/submissions/CIK{cik:010d}.json"
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        d = json.load(r); code = r.status
    f = d["filings"]["recent"]
    print(datetime.datetime.now().astimezone().strftime("%F %H:%M:%S %Z"), name, "HTTP", code, d["name"])
    for i in range(min(4, len(f["form"]))):
        print("   ", f["form"][i], "filed", f["filingDate"][i], "period", f["reportDate"][i], f["accessionNumber"][i], f["acceptanceDateTime"][i])
