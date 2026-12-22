"""Second Carvana-related filer: the Carvana Auto Receivables Trusts (self-filed). Filing lag after the distribution date, and December status."""
import sys, json, urllib.request, datetime as dt, time, re, collections
sys.path.insert(0, 'scripts')
from sec_contact import sec_ua
UA = {"User-Agent": sec_ua("Research OTTO {}")}
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r: return r.read()
print(dt.datetime.now().astimezone().strftime("%F %H:%M:%S %Z"))
L = get("https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/form.20261113.idx").decode("latin-1").splitlines()
tr = sorted({(m.group(1), int(m.group(2))) for x in L if (m := re.search(r"10-D\s+(Carvana Auto Receivables Trust \S+)\s+(\d+)", x))})
print("Carvana trusts filing 2026-11-13:", len(tr), [t[0].split()[-1] for t in tr])
time.sleep(.3)
for name, cik in tr:
    f = json.loads(get(f"https://data.sec.gov/submissions/CIK{cik:010d}.json"))["filings"]["recent"]
    rows = [(f["filingDate"][i], f["reportDate"][i], f["form"][i]) for i in range(len(f["form"])) if "10-D" in f["form"][i]]
    days = collections.Counter(int(r[0][8:]) for r in rows)
    print(name.split()[-1], "n", len(rows), "latest three", rows[:3], "day-of-month filed", dict(sorted(days.items())))
    time.sleep(.3)
