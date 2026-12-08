"""2026-12-08 due-row reads: Treasury par and real curves 12/4 to 12/7 (current-month endpoints) and
FRED first-published cells (HY/CCC/IG OAS, VIXCLS) for 12/04 to 12/07.
Run from this directory: ../../../../.venv/bin/python reads.py"""
import csv, io, sys, urllib.request, urllib.error, datetime, json
stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
UA = {"User-Agent": "Mozilla/5.0 BOND research"}
B = "https://home.treasury.gov/resource-center/data-chart-center/interest-rates"
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40) as r:
            return r.status, r.read().decode(errors="replace")
    except urllib.error.HTTPError as e: return e.code, ""
    except Exception as e: return None, str(e)
print(f"run {stamp} local")
SRC = {"par": "par-yield-curve", "real": "par-real-yield-curve"}
data = {}
for k, slug in SRC.items():
    st, body = get(f"{B}/current-month/{slug}/csv/current-month.csv"); print(f"{k} current-month HTTP {st}")
    data[k] = {r["Date"]: r for r in csv.DictReader(io.StringIO(body))} if st == 200 else {}
    if body and st == 200: open(f"{k}_currentmonth_read-{stamp}ET.csv", "w").write(body)
days = ["12/04/2026", "12/07/2026", "12/08/2026"]
keys = ["2 Yr", "5 Yr", "10 Yr", "20 Yr", "30 Yr"]
print("date        2Y    5Y   10Y   20Y   30Y | R5   R10  R30 | BE10  2s10s 5s30s")
prev = None
for d in days:
    n, r = data["par"].get(d), data["real"].get(d)
    if not n or not r: print(d, "NOT POSTED par", bool(n), "real", bool(r)); continue
    v = [float(n[x]) for x in keys]; rr = [float(r[x]) for x in ("5 YR", "10 YR", "30 YR")]
    print(f"{d} " + " ".join(f"{x:5.2f}" for x in v) + " | " + " ".join(f"{x:4.2f}" for x in rr)
          + f" | {v[2]-rr[1]:4.2f} {(v[2]-v[0])*100:5.0f} {(v[4]-v[1])*100:5.0f}")
    if prev: print("   chg bp  " + " ".join(f"{(a-b)*100:+5.0f}" for a, b in zip(v + rr, prev)))
    prev = v + rr
# FRED first-published via fredgraph csv (no key)
for s in ("BAMLH0A0HYM2", "BAMLH0A3HYC", "BAMLC0A0CM", "VIXCLS"):
    st, body = get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}&cosd=2026-11-30")
    rows = [l for l in body.splitlines()[1:] if l]
    print(f"FRED {s:13s} HTTP {st} " + " | ".join(rows[-6:]))
