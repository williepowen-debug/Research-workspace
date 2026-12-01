"""Derived stats from the saved Treasury 2026 par/real CSVs (12/1 read). Method stated per line."""
import csv, glob, sys, datetime as dt
def load(kind):
    rows = {}
    for f in sorted(glob.glob(f"{kind}_*ET.csv")):
        for r in csv.DictReader(open(f)): rows[r["Date"]] = r
    return dict(sorted(rows.items(), key=lambda kv: dt.datetime.strptime(kv[0], "%m/%d/%Y")))
nom, real = load("par"), load("real")
def series(d, k): return [(day, float(r[k])) for day, r in d.items() if r.get(k) not in (None, "", "N/A")]
def run(s, thr):
    n = 0
    for _, v in reversed(s):
        if v >= thr: n += 1
        else: break
    return n
for lab, d, k, thr in (("30Y", nom, "30 Yr", 5.00), ("10Y", nom, "10 Yr", 5.00), ("real 10Y", real, "10 YR", 2.50)):
    s = series(d, k)
    print(f"{lab}: {s[-1]} | 2026 sessions >= {thr}: {sum(v >= thr for _, v in s)} of {len(s)} | current run {run(s, thr)} (maximal trailing run, session closes, Treasury 2026 file)")
    mx = max(s, key=lambda x: x[1]); print(f"   2026 max {mx}")
s10 = series(nom, "10 Yr"); prev = [x for x in s10[:-1] if x[1] >= 5.06]
print("10Y last close >= 5.06 before 12/1:", prev[-1] if prev else None)
r10 = series(real, "10 YR"); prevr = [x for x in r10[:-1] if x[1] >= 2.88]
print("real 10Y last close >= 2.88 before 12/1:", prevr[-1] if prevr else None)
for k in ("1 Mo","3 Mo","1 Yr","2 Yr","3 Yr","5 Yr","7 Yr","10 Yr","20 Yr","30 Yr"):
    print(f"{k:>6} {nom['11/30/2026'][k]} -> {nom['12/01/2026'][k]}  {round((float(nom['12/01/2026'][k])-float(nom['11/30/2026'][k]))*100):+}")
