"""Did any Bridgecrest or Carvana trust file a 10-D (or NT 10-D) since 12/10? SEC daily form index, read-only. Control: 2026-11-16.
(A first version used the full-text search service: its control returned 0 for November, then HTTP 500, so it was dropped.)"""
import sys, urllib.request, datetime, time, re
sys.path.insert(0, 'scripts')
from sec_contact import sec_ua
UA = {"User-Agent": sec_ua("Research OTTO {}")}
days = ["20261116"] + [f"202612{d:02d}" for d in (10, 11, 14, 15, 16, 17, 18, 21)]
for day in days:
    u = f"https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/form.{day}.idx"
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r:
            t = r.read().decode("latin-1")
    except Exception as e:
        print(day, "FAILED", e); time.sleep(0.5); continue
    L = t.splitlines()
    td = [x for x in L if re.match(r"(NT )?10-D", x)]
    hit = [x for x in L if re.search(r"bridgecrest|carvana", x, re.I)]
    print(datetime.datetime.now().astimezone().strftime("%F %H:%M:%S %Z"), day, "lines", len(L), "10-D family", len(td), "santander/drive", sum(bool(re.search("santander|drive auto", x, re.I)) for x in td), "bridgecrest/carvana lines", len(hit))
    for x in hit: print("     ", " ".join(x.split())[:150])
    time.sleep(0.4)
