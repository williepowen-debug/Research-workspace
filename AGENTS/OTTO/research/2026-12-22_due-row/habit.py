"""Filing-day habit of the Bridgecrest trusts: acceptance date of every 10-D against the 15th (next business day). SEC submissions feed."""
import sys, json, urllib.request, datetime as dt, time, re
sys.path.insert(0, 'scripts')
from sec_contact import sec_ua
UA = {"User-Agent": sec_ua("Research OTTO {}")}
for name, cik in (("BLAST 2023-1", 1993328), ("BLAST 2024-1", 2006743)):
    with urllib.request.urlopen(urllib.request.Request(f"https://data.sec.gov/submissions/CIK{cik:010d}.json", headers=UA), timeout=60) as r:
        f = json.load(r)["filings"]["recent"]
    rows = [(f["filingDate"][i], f["reportDate"][i], f["form"][i]) for i in range(len(f["form"])) if "10-D" in f["form"][i]]
    print(name, "10-D filings", len(rows)); late = []
    for fd, rd, form in rows:
        d = dt.date.fromisoformat(fd); e = dt.date(d.year, d.month, 15)
        while e.weekday() > 4: e += dt.timedelta(1)
        if d != e: late.append((form, fd, rd, (d - e).days))
    print("   not on the 15th / next weekday:", late)
    print("   first", rows[-1], "latest", rows[0])
    time.sleep(0.4)
def idx(day):
    u = f"https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/form.{day}.idx"
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r: return r.read().decode("latin-1").splitlines()
for day in ("20261110", "20261112", "20261113", "20261117", "20261015"):
    try: L = idx(day)
    except Exception as e: print(day, "FAILED", e); continue
    h = [" ".join(x.split())[:110] for x in L if re.match(r"(NT )?10-D", x) and re.search("carvana|bridgecrest", x, re.I)]
    print(day, len(h), h[:4]); time.sleep(0.4)
