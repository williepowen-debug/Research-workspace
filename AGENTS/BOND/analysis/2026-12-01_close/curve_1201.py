"""12/1 official Treasury par and real curves vs 11/30: fetch Treasury's 2026 CSVs, save them dated, print levels and changes.
Run from this directory: ../../../../.venv/bin/python curve_1201.py   rc=0 printed, rc=3 12/01 row not yet posted in BOTH files."""
import csv, io, sys, urllib.request, datetime
# Treasury retired the old daily-treasury-rates.csv/2026/all?type=... URLs (404 at 13:4x ET 12/1, not a block).
# New endpoints, read from the TextView page's own dfu-textview JS: current-month and per-year archive CSVs.
B = "https://home.treasury.gov/resource-center/data-chart-center/interest-rates"
SRC = {"par": ("par-yield-curve", "par-yield-curve-rates"), "real": ("par-real-yield-curve", "par-real-yield-curve-rates")}
stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
def fetch(u, fn):
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 BOND research"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r: raw = r.read().decode()
    except Exception as e:
        print(f"FETCH FAIL {u}: {e}"); return {}
    open(fn, "w").write(raw)
    return {r["Date"]: r for r in csv.DictReader(io.StringIO(raw))}
def get(kind):
    slug, arch = SRC[kind]
    out = fetch(f"{B}/daily-treasury-rate-archives/{arch}-2026.csv", f"{kind}_archive2026_read-{stamp}ET.csv")
    out.update(fetch(f"{B}/current-month/{slug}/csv/current-month.csv", f"{kind}_currentmonth_read-{stamp}ET.csv"))
    return out
nom, real = get("par"), get("real")
d0, d1 = "11/30/2026", "12/01/2026"
if d1 not in nom or d1 not in real:
    print(f"NOT POSTED at {stamp}: par has 12/01={d1 in nom}, real has 12/01={d1 in real}"); sys.exit(3)
keys = ["2 Yr", "5 Yr", "10 Yr", "30 Yr"]
def row(d):
    n, r = nom[d], real[d]
    v = {k: float(n[k]) for k in keys}
    v["R5"], v["R10"], v["R30"] = float(r["5 YR"]), float(r["10 YR"]), float(r["30 YR"])
    v["BE5"], v["BE10"], v["BE30"] = v["5 Yr"]-v["R5"], v["10 Yr"]-v["R10"], v["30 Yr"]-v["R30"]
    v["2s10s"], v["5s30s"] = (v["10 Yr"]-v["2 Yr"]), (v["30 Yr"]-v["5 Yr"])
    return v
a, b = row(d0), row(d1)
cols = keys + ["R5", "R10", "R30", "BE5", "BE10", "BE30", "2s10s", "5s30s"]
print("date        " + " ".join(f"{k:>6}" for k in cols))
for d, v in ((d0, a), (d1, b)): print(f"{d}  " + " ".join(f"{v[k]:>6.2f}" for k in cols))
print("chg (bp)    " + " ".join(f"{round((b[k]-a[k])*100):>+6}" for k in cols))
print(f"10Y nominal {round((b['10 Yr']-a['10 Yr'])*100):+} = real {round((b['R10']-a['R10'])*100):+} + breakeven {round((b['BE10']-a['BE10'])*100):+} (bp, Treasury par minus par real, same file date)")
