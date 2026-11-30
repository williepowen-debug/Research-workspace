"""Curve 11/25, 11/27, 11/30 from Treasury's own daily par and real curves (saved CSVs, read 2026-11-30 17:45 ET)."""
import csv
def load(fn):
    with open(fn) as f: return {r["Date"]: r for r in csv.DictReader(f)}
nom = load("daily_treasury_yield_curve_2026_read-2026-11-30.csv")
real = load("daily_treasury_real_yield_curve_2026_read-2026-11-30.csv")
days = ["11/25/2026", "11/27/2026", "11/30/2026"]
rows = []
for d in days:
    n, r = nom[d], real[d]
    v = {k: float(n[k]) for k in ("3 Mo", "2 Yr", "5 Yr", "10 Yr", "30 Yr")}
    v["R5"], v["R10"], v["R30"] = float(r["5 YR"]), float(r["10 YR"]), float(r["30 YR"])
    v["2s10s"] = round((v["10 Yr"] - v["2 Yr"]) * 100)
    v["5s30s"] = round((v["30 Yr"] - v["5 Yr"]) * 100)
    v["BE10"] = round(v["10 Yr"] - v["R10"], 2)
    v["BE5"] = round(v["5 Yr"] - v["R5"], 2)
    rows.append((d, v))
keys = ["3 Mo", "2 Yr", "5 Yr", "10 Yr", "30 Yr", "2s10s", "5s30s", "R5", "R10", "R30", "BE5", "BE10"]
print("date        " + "  ".join(f"{k:>6}" for k in keys))
for d, v in rows: print(f"{d}  " + "  ".join(f"{v[k]:>6}" for k in keys))
for (d0, a), (d1, b) in zip(rows, rows[1:]):
    ch = []
    for k in keys:
        x = b[k] - a[k]
        ch.append(f"{(x if k in ('2s10s','5s30s') else round(x*100)):>+6}")
    print(f"chg {d0[:5]}->{d1[:5]} (bp)  " + "  ".join(ch))
