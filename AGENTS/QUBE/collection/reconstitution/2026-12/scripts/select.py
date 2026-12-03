"""4A selection: apply HAND_CHECKS.tsv to the build's ranking, select per the methodology, then weights, flows and the cap test.
Run from the repository root AFTER build.py: .venv/bin/python -I AGENTS/QUBE/collection/reconstitution/2026-12/scripts/select.py
Proxies (README § QUBE's method): full value stands in for modified value except where HAND_CHECKS says otherwise.
"""
import pathlib, datetime as dt
import pandas as pd, yfinance as yf

D = pathlib.Path(__file__).resolve().parents[1]
g = pd.read_csv(D / "out/ranking_all.csv")
hand = pd.read_csv(D / "sources/HAND_CHECKS.tsv", sep="\t").set_index("ticker")
a2 = pd.read_csv(D.parents[1] / "2026-12-02_A2_holdings/holdings_nport.csv")
REF = "2026-11-30"

def has(t): return g.tickers.str.split().apply(lambda s: t in s)
def close_on(t, day=REF):
    h = yf.download(t, start="2026-11-01", end="2026-12-03", auto_adjust=False, progress=False)
    h.index = pd.to_datetime(h.index).strftime("%Y-%m-%d")
    return float(h.loc[day, "Close"].iloc[0] if hasattr(h.loc[day, "Close"], "iloc") else h.loc[day, "Close"])

g["value"] = g.mcap_ref
g["decision"] = ""
g["eligible"] = g.eligible_auto
for t, h in hand.iterrows():
    m = has(t)
    if not m.any(): continue
    g.loc[m, "decision"] = h.decision
    if h.decision.startswith("RANK_IN"): g.loc[m, "eligible"] = True
    if h.decision in ("EXCLUDE_UNMEASURED", "ON_THE_LINE"): g.loc[m, "eligible"] = False
    if h.decision == "RANK_IN_SCREENER_VALUE": g.loc[m, "value"] = g.loc[m, "mcap_scr"]
    if h.decision == "RERANK_ADR_VALUE": g.loc[m, "value"] = 177.9e6 * close_on(t)

el = g[g.eligible].sort_values("value", ascending=False).reset_index(drop=True)
el["rank"] = el.index + 1
sel, how = [], {}
def take(rows, step):
    for c in rows:
        if len(sel) >= 100: return
        if c not in sel: sel.append(c); how[c] = step
take(el[el["rank"] <= 75].co, "1 top 75")
take(el[(el["rank"] <= 100) & el.member].co, "2 member 76-100")
take(el[el["rank"].between(101, 125) & el.member].co, "3 member 101-125 (prior-top-100 leg ASSUMED)")
take(el[(el["rank"] <= 100) & ~el.member].co, "4 non-member top 100")
el["selected"] = el.co.isin(sel)
el["step"] = el.co.map(how).fillna("")
line_add = el[el.selected].value.min()                # the smallest company selected
v100 = el.loc[el["rank"] == 100, "value"].iloc[0]
v125 = el.loc[el["rank"] == 125, "value"].iloc[0]
el["margin_vs_smallest_selected_pct"] = (el.value / line_add - 1) * 100
el["margin_vs_rank100_pct"] = (el.value / v100 - 1) * 100
el["margin_vs_rank125_pct"] = (el.value / v125 - 1) * 100

mem_cos = set(g[g.member].co)
adds = el[el.selected & ~el.member].copy()
drops = g[g.co.isin(mem_cos - set(sel))].merge(el[["co", "rank", "margin_vs_rank125_pct"]], on="co", how="left", suffixes=("_auto", ""))

# weight per $ of value, from the fund's own (drift-estimated) weights of uncapped, full-float common-stock members
a2m = a2.merge(g[["tickers", "mcap_scr"]].assign(symbol=g.tickers.str.split().str[0]), on="symbol", how="inner")
a2m = a2m[(a2m.w_est_now_pct < 4.0) & ~a2m.symbol.isin(["SPCX", "GOOG", "GOOGL", "ASML", "ARM", "PDD", "CCEP", "FER"])]
k = (a2m.w_est_now_pct / a2m.mcap_scr)
kmed, kq1, kq3 = k.median(), k.quantile(.25), k.quantile(.75)
aum = {t: yf.Ticker(t).info.get("totalAssets") for t in ["QQQ", "QQQM"]}
AUM = sum(v for v in aum.values() if v)
ant_close = close_on("ANT")
def modval(r):
    if "ANT" in r.tickers.split(): return 3 * 0.980e9 * ant_close   # 3x the 980M IPO shares (greenshoe excluded)
    return r.value
adds["mod_value"] = adds.apply(modval, axis=1)
adds["w_entry_pct"] = adds.mod_value * kmed
adds["w_entry_range"] = adds.mod_value.map(lambda v: f"{v*kq1:.2f}-{v*kq3:.2f}")
adds["index_buy_bn"] = adds.w_entry_pct / 100 * AUM / 1e9
adds["days_of_dv20"] = adds.index_buy_bn * 1e9 / adds.dv20
dw = a2.set_index("symbol").w_est_now_pct
drops["w_exit_pct"] = drops.tickers.map(lambda s: sum(dw.get(t, 0) for t in s.split()))
drops["index_sell_bn"] = drops.w_exit_pct / 100 * AUM / 1e9
drops["days_of_dv20"] = drops.index_sell_bn * 1e9 / drops.dv20

# cap test (security level, at the reset): four largest full-float names against the selected total
selv = el[el.selected].copy()
selv["mod_value"] = selv.apply(modval, axis=1)
tot_full = selv.value.sum(); tot_mod = selv.mod_value.sum()
big4 = selv[selv.tickers.str.split().str[0].isin(["AAPL", "NVDA", "MSFT", "AMZN"])].value.sum()

el.to_csv(D / "out/ranking_selected.csv", index=False)
adds.to_csv(D / "out/predicted_additions.csv", index=False)
drops.to_csv(D / "out/predicted_removals.csv", index=False)
print(f"run {dt.datetime.now():%Y-%m-%d %H:%M} ET; eligible ranked {len(el)}; selected {len(sel)}")
print(f"line values at 11/30: rank 100 ${v100/1e9:.1f}B; rank 125 ${v125/1e9:.1f}B; smallest selected ${line_add/1e9:.1f}B")
print(f"AUM {aum} -> ${AUM/1e9:.1f}B (QQQ+QQQM, Yahoo totalAssets, read now)")
print(f"weight per $1B of value (median of {len(k)} uncapped members): {kmed*1e9:.4f} pct (IQR {kq1*1e9:.4f}-{kq3*1e9:.4f})")
pd.set_option("display.width", 250)
print("\nPREDICTED ADDITIONS\n" + adds.assign(value=(adds.value/1e9).round(1), mod_value=(adds.mod_value/1e9).round(1), dv20=(adds.dv20/1e9).round(2))
      [["rank", "tickers", "value", "mod_value", "step", "margin_vs_smallest_selected_pct", "w_entry_pct", "w_entry_range", "index_buy_bn", "dv20", "days_of_dv20"]].round(2).to_string(index=False))
print("\nPREDICTED REMOVALS\n" + drops.assign(value=(drops.value/1e9).round(1), dv20=(drops.dv20/1e9).round(2))
      [["rank", "tickers", "value", "decision", "margin_vs_rank125_pct", "w_exit_pct", "index_sell_bn", "dv20", "days_of_dv20"]].round(2).to_string(index=False))
print("\nSELECTED AT THE BOTTOM / NEXT IN LINE\n" + el[el["rank"].between(70, 130)].assign(value=(el.value/1e9).round(1))
      [["rank", "tickers", "value", "member", "selected", "step", "margin_vs_smallest_selected_pct", "margin_vs_rank125_pct"]].round(1).to_string(index=False))
print(f"\nCAP TEST: AAPL+NVDA+MSFT+AMZN = {big4/tot_full*100:.2f}% of the selected full-value total (${tot_full/1e12:.2f}T); "
      f"{big4/tot_mod*100:.2f}% with Anthropic at 3x float (${tot_mod/1e12:.2f}T). Five largest >= 40% binds the 38.5% cut.")
