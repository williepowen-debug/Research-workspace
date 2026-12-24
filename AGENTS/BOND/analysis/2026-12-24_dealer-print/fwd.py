"""Unscored 12/31 view: overlapping DGS10 paths since 2022 and in 2026. Run from AGENTS/BOND/. Base 5.04 [12/24 Treasury], 4 sessions to 12/31."""
import sys; sys.path.insert(0, "../../FORGE/tools/market-data"); import fetch
v = [x for x in sorted((o["date"], float(o["value"])) for o in fetch.fred_fetch("DGS10", limit=20000) if "error" not in o and o["value"] not in (".", "")) if x[0] >= "2022"]
for start in ("2022", "2026"):
    w = [x[1] for x in v if x[0] >= start]; H = 4
    e = [round((w[i+H]-w[i])*100) for i in range(len(w)-H)]; m = [round((max(w[i+1:i+H+1])-w[i])*100) for i in range(len(w)-H)]
    n = len(e); print(start, "n", n, "above 5.00 (>=-3)", round(sum(x >= -3 for x in e)/n, 2), "BND-35 true (>=-7)", round(sum(x >= -7 for x in e)/n, 2), "false (<=-11)", round(sum(x <= -11 for x in e)/n, 2), "a close >=5.10 (max>=+6)", round(sum(x >= 6 for x in m)/n, 2))
