"""Build the short-interest ratio panel (descriptive part A). Writes panel.csv and prints the comparison tables."""
import json, pathlib, pandas as pd
D = pathlib.Path(__file__).resolve().parent; S = D / "source"
T = ["KRE","KBE","XLF","XRT","XBI","XHB","XOP","XME","SPY","XLE","XLK","XLV","XLY","XLP","XLI"]
rows = []
for t in T:
    si = pd.DataFrame(json.loads((S / f"finra_si_{t}.json").read_text()))
    si = si[["settlementDate","currentShortPositionQuantity","daysToCoverQuantity"]].copy()
    si["settlementDate"] = pd.to_datetime(si.settlementDate); si = si.sort_values("settlementDate").drop_duplicates("settlementDate", keep="last")
    nh = pd.read_excel(S / f"navhist_{t}.xlsx", header=3).iloc[:, :4]; nh.columns = ["Date","NAV","Shares","TNA"]
    nh["Date"] = pd.to_datetime(nh.Date, errors="coerce"); nh = nh.dropna(subset=["Date"]).sort_values("Date")
    nh["Shares"] = pd.to_numeric(nh.Shares, errors="coerce")
    m = pd.merge_asof(si, nh[["Date","Shares"]], left_on="settlementDate", right_on="Date", direction="backward")
    m["ticker"] = t; m["ratio"] = 100 * m.currentShortPositionQuantity / m.Shares
    rows.append(m[["ticker","settlementDate","currentShortPositionQuantity","Shares","ratio","daysToCoverQuantity"]])
P = pd.concat(rows); P.to_csv(D / "panel.csv", index=False)
last = P.settlementDate.max()
g = P.groupby("ticker").agg(n=("ratio","size"), median=("ratio","median"), p90=("ratio", lambda s: s.quantile(.9)), max=("ratio","max"),
    share_ge100=("ratio", lambda s: round((s >= 100).mean()*100, 1)), dtc_median=("daysToCoverQuantity","median"))
cur = P[P.settlementDate == last].set_index("ticker")
g["latest"] = cur.ratio; g["latest_dtc"] = cur.daysToCoverQuantity
g["latest_own_pctile"] = [round((P[P.ticker==t].ratio < cur.ratio.get(t)).mean()*100) for t in g.index]
g["max_date"] = [P[P.ticker==t].set_index("settlementDate").ratio.idxmax().date() for t in g.index]
print("latest settlement:", last.date()); print(g.sort_values("latest", ascending=False).round(1).to_string())
W = P.pivot(index="settlementDate", columns="ticker", values="ratio")
rk = W.rank(axis=1, ascending=False)["KRE"]
print("\nKRE rank among 15 (1 = most shorted vs its shares), by year: median rank, share of dates ranked 1st")
print(pd.DataFrame({"median_rank": rk.groupby(rk.index.year).median(), "pct_first": (rk==1).groupby(rk.index.year).mean().mul(100).round(0)}).to_string())
print("\nwho ranks first, count of dates:"); print(W.idxmax(axis=1).value_counts().to_string())
print("\nyearly median ratio by fund:"); print(W.groupby(W.index.year).median().round(0).T.to_string())
