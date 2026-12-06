"""2026-12-05 catch-up reads: Treasury par and real curves 12/1 to 12/4 (new endpoints), the OLD
daily-treasury-rates.csv link tested once per type (nominal, real) for PROME's MIDAS packet, and FRED
first-published cells (custody WMTSECL1, VIXCLS). Run: ../../../../.venv/bin/python reads.py"""
import csv, io, sys, json, urllib.request, urllib.error, datetime
sys.path.insert(0, "../../../../FORGE/tools/market-data"); import fetch
stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
UA = {"User-Agent": "Mozilla/5.0 BOND research"}
B = "https://home.treasury.gov/resource-center/data-chart-center/interest-rates"
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40) as r:
            return r.status, r.headers.get("Content-Type"), r.read().decode(errors="replace")
    except urllib.error.HTTPError as e: return e.code, e.headers.get("Content-Type"), ""
    except Exception as e: return None, str(e), ""
print(f"run {stamp} local")
# 1. old link form, one try per type
for t in ("daily_treasury_yield_curve", "daily_treasury_real_yield_curve"):
    for q in (f"type={t}&_format=csv", f"type={t}&field_tdr_date_value=2026&page&_format=csv"):
        u = f"{B}/daily-treasury-rates.csv/2026/all?{q}"
        st, ct, body = get(u); first = body.splitlines()[0][:60] if body else ""
        last = body.splitlines()[1][:12] if body.count("\n") > 1 else ""
        print(f"OLD {t:34s} {q[len('type=')+len(t)+1:]:40s} HTTP {st} {ct} first-row-date {last!r} header {first!r}")
# 2. new endpoints
SRC = {"par": ("par-yield-curve", "par-yield-curve-rates"), "real": ("par-real-yield-curve", "par-real-yield-curve-rates")}
data = {}
for k, (slug, arch) in SRC.items():
    d = {}
    for u, fn in ((f"{B}/daily-treasury-rate-archives/{arch}-2026.csv", f"{k}_archive2026_read-{stamp}ET.csv"),
                  (f"{B}/current-month/{slug}/csv/current-month.csv", f"{k}_currentmonth_read-{stamp}ET.csv")):
        st, ct, body = get(u); print(f"NEW {k} {u.split('/')[-1]} HTTP {st}")
        if body: open(fn, "w").write(body); d.update({r["Date"]: r for r in csv.DictReader(io.StringIO(body))})
    data[k] = d
days = ["11/30/2026", "12/01/2026", "12/02/2026", "12/03/2026", "12/04/2026"]
keys = ["2 Yr", "5 Yr", "10 Yr", "20 Yr", "30 Yr"]
print("date        2Y    5Y   10Y   20Y   30Y | R5   R10  R30 | BE10  2s10s 5s30s")
prev = None
for d in days:
    n, r = data["par"].get(d), data["real"].get(d)
    if not n or not r: print(d, "NOT POSTED par", bool(n), "real", bool(r)); continue
    v = [float(n[x]) for x in keys]; rr = [float(r[x]) for x in ("5 YR", "10 YR", "30 YR")]
    be10 = v[2] - rr[1]; s210 = (v[2]-v[0])*100; s530 = (v[4]-v[1])*100
    print(f"{d} " + " ".join(f"{x:5.2f}" for x in v) + " | " + " ".join(f"{x:4.2f}" for x in rr) + f" | {be10:4.2f} {s210:5.0f} {s530:5.0f}")
    if prev: print("   chg bp  " + " ".join(f"{(a-b)*100:+5.0f}" for a, b in zip(v + rr, prev)))
    prev = v + rr
# 3. FRED first-published
for s in ("WMTSECL1", "WSEFINTL1", "VIXCLS", "DGS10", "DGS30", "DFII10", "ACMTP10"):
    try:
        r = fetch.fred_fetch_vintage(s, limit=6, basis="first-published", observation_start="2026-11-04")
        print(s, [(x["date"], x["value"], x["first_published"]) for x in r.get("rows", [])], r.get("error", ""))
    except Exception as e: print(s, "ERR", e)
