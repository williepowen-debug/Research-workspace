# EDGAR full-text search for AI / data-center lending language in bank 10-Q filings (BROCK ask 12/08).
# Contact header from scripts/sec_contact.py (gitignored local setting); never printed.
import sys, json, urllib.request, urllib.parse, collections, time
sys.path.insert(0, "scripts")
from sec_contact import sec_ua
def q(phrase, forms="10-Q", start="2026-10-01", end="2026-12-08", page_from=0):
    p = {"q": f'"{phrase}"', "dateRange": "custom", "startdt": start, "enddt": end, "forms": forms, "from": page_from}
    url = "https://efts.sec.gov/LATEST/search-index?" + urllib.parse.urlencode(p)
    r = urllib.request.Request(url, headers={"User-Agent": sec_ua()})
    with urllib.request.urlopen(r, timeout=30) as f:
        return f.status, json.load(f)
BANK_SIC = {"6021", "6022", "6035", "6036"}
for phrase in sys.argv[1:]:
    hits = []; frm = 0
    while True:
        try:
            st, d = q(phrase, page_from=frm)
        except Exception as e:
            print(f"  page from {frm}: {e} (stopped paging)"); break
        hh = d.get("hits", {}).get("hits", [])
        total = d.get("hits", {}).get("total", {}).get("value")
        hits += hh
        if len(hh) < 100 or frm >= 900: break
        frm += 100; time.sleep(0.3)
    banks = collections.OrderedDict()
    for h in hits:
        s = h["_source"]; sics = set(s.get("sics") or [])
        if sics & BANK_SIC:
            banks.setdefault(", ".join(s.get("display_names", [])), []).append((s.get("file_date"), h["_id"]))
    print(f"\n## \"{phrase}\" 10-Q 2026-10-01..2026-12-08: HTTP {st}, total {total}, fetched {len(hits)}, bank-SIC filers {len(banks)}")
    for n, v in banks.items():
        print(" ", n, "|", v[0][0], "|", v[0][1])
    time.sleep(0.3)
