"""CARL 2026-12-16 wake: every DERIVED figure in REPORT.md, recomputed from FRED.
Run from the repository root: .venv/bin/python3 AGENTS/CARL/research/2026-12-16_wake-disney-household/derive.py
Prints each input observation (series, date, value, FRED last_updated) and each derived figure."""
import json, os, urllib.request, urllib.parse
ROOT = os.path.dirname(os.path.abspath(__file__)).rsplit("/AGENTS/", 1)[0]
def key():
    if os.environ.get("FRED_API_KEY"): return os.environ["FRED_API_KEY"]
    for line in open(os.path.join(ROOT, "FORGE/tools/market-data/.env")):
        if line.startswith("FRED_API_KEY="): return line.split("=", 1)[1].strip().strip('"')
K = key()
def get(path, **p):
    p.update(api_key=K, file_type="json")
    u = "https://api.stlouisfed.org/fred/" + path + "?" + urllib.parse.urlencode(p)
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
        return json.load(r)
cache = {}
def v(sid, date):
    if sid not in cache:
        meta = get("series", series_id=sid)["seriess"][0]
        obs = get("series/observations", series_id=sid, observation_start="2024-01-01")["observations"]
        cache[sid] = (meta["last_updated"], {o["date"]: o["value"] for o in obs})
    upd, d = cache[sid]
    val = float(d[date]); print(f"  IN  {sid} {date} = {val}  (FRED last_updated {upd})"); return val
def pct(a, b): return (a / b - 1) * 100
def out(label, x): print(f"  OUT {label}: {x:+.2f}%")

print("1. Retail sales, November 2026 advance (Census via FRED)")
def control(m):
    return v("RSAFS", m) - v("RSMVPD", m) - v("RSBMGESD", m) - v("RSGASS", m) - v("RSFSDP", m)
cN, cO, cS, cN25 = control("2026-11-01"), control("2026-10-01"), control("2026-09-01"), control("2025-11-01")
print(f"  control group $M: Nov {cN:,.0f} Oct {cO:,.0f} Sep {cS:,.0f} Nov-25 {cN25:,.0f}")
out("control m/m November", pct(cN, cO)); out("control m/m October (revised)", pct(cO, cS)); out("control y/y November", pct(cN, cN25))
out("headline m/m November", pct(v("RSAFS", "2026-11-01"), v("RSAFS", "2026-10-01")))
out("headline y/y November", pct(v("RSAFS", "2026-11-01"), v("RSAFS", "2025-11-01")))
out("food services and drinking places m/m", pct(v("RSFSDP", "2026-11-01"), v("RSFSDP", "2026-10-01")))
out("food services and drinking places y/y", pct(v("RSFSDP", "2026-11-01"), v("RSFSDP", "2025-11-01")))
out("gasoline stations m/m", pct(v("RSGASS", "2026-11-01"), v("RSGASS", "2026-10-01")))
out("nonstore m/m", pct(v("RSNSR", "2026-11-01"), v("RSNSR", "2026-10-01")))
out("sporting goods, hobby, music, books m/m", pct(v("RSSGHBMS", "2026-11-01"), v("RSSGHBMS", "2026-10-01")))

print("2. PPI final demand foods, November 2026 (BLS via FRED)")
out("final demand foods m/m SA (PPIDFS)", pct(v("PPIDFS", "2026-11-01"), v("PPIDFS", "2026-10-01")))
out("final demand foods y/y NSA November (PPIFDF)", pct(v("PPIFDF", "2026-11-01"), v("PPIFDF", "2025-11-01")))
out("final demand foods y/y NSA October (PPIFDF)", pct(v("PPIFDF", "2026-10-01"), v("PPIFDF", "2025-10-01")))
out("finished consumer foods m/m SA (WPSFD4111)", pct(v("WPSFD4111", "2026-11-01"), v("WPSFD4111", "2026-10-01")))
out("final demand m/m SA (PPIFIS)", pct(v("PPIFIS", "2026-11-01"), v("PPIFIS", "2026-10-01")))
out("final demand less foods, energy, trade m/m SA (WPSFD49116)", pct(v("WPSFD49116", "2026-11-01"), v("WPSFD49116", "2026-10-01")))

print("3. Trip prices, CPI November 2026 (BLS via FRED, NSA)")
for sid, name in (("CUUR0000SETG01", "airline fares"), ("CUUR0000SEHB", "lodging away from home")):
    out(name + " y/y (Nov-26 vs Nov-25)", pct(v(sid, "2026-11-01"), v(sid, "2025-11-01")))
    out(name + " two-year (Nov-26 vs Nov-24)", pct(v(sid, "2026-11-01"), v(sid, "2024-11-01")))
    out(name + " Nov-25 vs Nov-24 (the base)", pct(v(sid, "2025-11-01"), v(sid, "2024-11-01")))
out("CPI-U all items y/y NSA November (CPIAUCNS)", pct(v("CPIAUCNS", "2026-11-01"), v("CPIAUCNS", "2025-11-01")))

print("4. Real PCE recreation services (BEA via FRED, chained 2017 $, SAAR, quarterly)")
out("Q3-26 vs Q2-26 (not annualized)", pct(v("DRCARX1Q020SBEA", "2026-07-01"), v("DRCARX1Q020SBEA", "2026-04-01")))
out("Q2-26 vs Q1-26 (not annualized)", pct(v("DRCARX1Q020SBEA", "2026-04-01"), v("DRCARX1Q020SBEA", "2026-01-01")))
out("Q3-26 vs Q3-25", pct(v("DRCARX1Q020SBEA", "2026-07-01"), v("DRCARX1Q020SBEA", "2025-07-01")))

print("5. S&P 500 (S&P Dow Jones via FRED SP500) against the 10/6 record close 7,818.93")
for d in ("2026-12-14", "2026-12-15"):
    out(f"close {d} vs 7,818.93", pct(v("SP500", d), 7818.93))
