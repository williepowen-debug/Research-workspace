"""Grade 2: post-effective names and weights against the frozen list. Weights at the reset = Invesco units (12/21 file) x 12/18 closes.
Run from the repository root: .venv/bin/python -I <this file>"""
import json, pathlib, glob
import pandas as pd, yfinance as yf
D = pathlib.Path(__file__).resolve().parents[1]; S = D / "sources"
j = json.load(open(sorted(glob.glob(str(S / "invesco_qqq_holdings_2026-12-22_*.json")))[-1]))
h = pd.DataFrame(j["holdings"]); print("Invesco effective", j["effectiveDate"], "rows", len(h), "pct sum", round(h.percentageOfTotalNetAssets.sum(), 3))
print(h[~h.securityTypeCode.isin(["COM"])][["ticker", "issuerName", "units", "percentageOfTotalNetAssets", "securityTypeName"]].to_string())
new = json.load(open(sorted(glob.glob(str(S / "ndx_constituents_2026-12-22_*.json")))[-1]))["data"]
old = json.load(open(S / "ndx_constituents_2026-12-03_0917.json"))["data"]
N = {r["symbol"] for r in new["data"]["rows"]}; O = {r["symbol"] for r in old["data"]["rows"]}
print("Nasdaq list dated", new["date"], len(N), "| vs", old["date"], len(O)); print(" in:", sorted(N - O), " out:", sorted(O - N))
eq = h[h.percentageOfTotalNetAssets.notna() & h.ticker.notna()].copy(); eq["ticker"] = eq.ticker.str.strip()
F = set(eq.ticker); print("fund not list:", sorted(F - N), "| list not fund:", sorted(N - F))
eq = eq[eq.ticker.isin(N)].copy()
px = yf.download([t.replace(".", "-") for t in eq.ticker], start="2026-12-16", end="2026-12-22", auto_adjust=False, progress=False)["Close"]
eq["p18"] = eq.ticker.map(lambda t: px[t.replace(".", "-")].get("2026-12-18")); eq["p21"] = eq.ticker.map(lambda t: px[t.replace(".", "-")].get("2026-12-21"))
eq["file_px"] = eq.marketValueBase / eq.units; bad = eq[(eq.file_px / eq.p21 - 1).abs() > .002]
print("file price vs Yahoo 12/21 close, over 0.2% apart:", bad[["ticker", "file_px", "p21"]].values.tolist(), "| missing 12/18:", eq[eq.p18.isna()].ticker.tolist())
eq["w21"] = 100 * eq.marketValueBase / eq.marketValueBase.sum(); eq["mv18"] = eq.units * eq.p18; eq["w18"] = 100 * eq.mv18 / eq.mv18.sum()
eq = eq.sort_values("w18", ascending=False); eq["cum18"] = eq.w18.cumsum()
print(eq[["ticker", "units", "p18", "p21", "w18", "w21", "cum18", "percentageOfTotalNetAssets"]].head(16).round(3).to_string())
print(eq[eq.ticker.isin(["ANT", "HLT", "GM", "KMB", "MDLN", "NBIS", "CPRT", "AXON"])][["ticker", "w18", "w21"]].round(3).to_string())
print("equity value 12/21 $B", round(eq.marketValueBase.sum() / 1e9, 1), "| five largest at reset", round(eq.w18.head(5).sum(), 3), "| on 12/21", round(eq.w21.nlargest(5).sum(), 3))
eq.to_csv(D / "out/grade2_weights.csv", index=False)
