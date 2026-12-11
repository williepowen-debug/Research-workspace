"""Final 12/11 futures bars, read after the 17:00 ET COMEX/NYMEX close (Friday: no evening
session until Sun 18:00 ET, so the 12/11 bar is the 12/11 session's last trade, MIRROR vendor,
not the 13:30 ET exchange settle; CME is never contacted). Run from the repo root."""
import sys, json, datetime, pathlib
sys.path.insert(0, "FORGE/tools/market-data"); import fetch
here = pathlib.Path(__file__).parent
T = ["GCG27.CMX", "GCH27.CMX", "SIH27.CMX", "PLF27.NYM", "PAH27.NYM", "HGH27.CMX", "GLD", "SLV", "PPLT", "PALL"]
h = fetch.price_history(T, days=12)
out = {"read_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds")}
for t in T:
    rows = h[t]["history"]
    out[t] = {r["date"]: [r["close"], r.get("volume")] for r in rows if r["date"] in ("2026-12-04", "2026-12-10", "2026-12-11")}
g, s = out["GCH27.CMX"]["2026-12-11"][0], out["SIH27.CMX"]["2026-12-11"][0]
out["GSR_march_1211"] = round(g / s, 2)
print(json.dumps(out, indent=1))
json.dump(out, open(here / "final_bars.json", "w"), indent=1)
