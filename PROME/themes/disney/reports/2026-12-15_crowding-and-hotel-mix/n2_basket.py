"""N2: what rose alongside Disney since 2026-10-06. Universe = SPY holdings as of 2026-12-14 (State Street file).
Adjusted daily closes from yfinance (one vendor). Writes raw_n2_basket_returns.csv, raw_n2_style_etfs.csv, raw_n2_dis_volume.csv."""
import pandas as pd, numpy as np, yfinance as yf
START, BASE, END = "2026-01-02", "2026-10-06", "2026-12-16"
d = pd.read_excel("dl/spy.xlsx", header=4); d = d[d["Ticker"].notna() & (d["Ticker"] != "-")]
names = dict(zip(d["Ticker"].str.replace(".", "-", regex=False), d["Name"]))
wts = dict(zip(d["Ticker"].str.replace(".", "-", regex=False), d["Weight"]))
styles = ["SPY","RSP","XLK","XLC","XLP","XLV","XLU","XLY","XLF","XLE","XLI","USMV","SPLV","QUAL","MTUM","VIG","DGRO","SCHD","NOBL","IVE","IVW","VTV","IWD","SPHD","SPYD"]
tick = sorted(set(names) | set(styles))
px = yf.download(tick, start=START, end=END, auto_adjust=True, progress=False, threads=True)
close, vol = px["Close"], px["Volume"]
close.to_csv("raw_n2_closes_2026.csv")
last = close.index[-1]; print("last date", last.date(), "base", BASE)
b = close.loc[BASE]
ret = (close.iloc[-1] / b - 1) * 100
ret_1214 = (close.loc["2026-12-14"] / b - 1) * 100
r = close.pct_change().loc[BASE:].iloc[1:]
corr = r.corrwith(r["DIS"])
out = pd.DataFrame({"name": pd.Series(names), "spy_weight_pct": pd.Series(wts), "ret_1006_to_1214_pct": ret_1214,
                    "ret_1006_to_last_pct": ret, "daily_corr_with_DIS_since_1006": corr})
out.index.name = "ticker"
eq = out[out.index.isin(names)].sort_values("ret_1006_to_1214_pct", ascending=False)
eq.to_csv("raw_n2_basket_returns.csv", float_format="%.3f")
print("DIS rank:", list(eq.index).index("DIS") + 1, "of", eq["ret_1006_to_1214_pct"].notna().sum())
print("\nTop 30 by return 10/06-12/14:"); print(eq.head(30).round(2).to_string())
print("\nTop 25 by correlation with DIS daily returns since 10/06:"); print(eq.sort_values("daily_corr_with_DIS_since_1006", ascending=False).head(26).round(2).to_string())
big = eq[eq["spy_weight_pct"] >= 0.25]
print("\nLarge (SPY weight >= 0.25%) top 20 by return:"); print(big.head(20).round(2).to_string())
print("share of SPY names up since 10/06:", (eq["ret_1006_to_1214_pct"] > 0).mean().round(3), "median", eq["ret_1006_to_1214_pct"].median().round(2))
st = out.loc[styles, ["ret_1006_to_1214_pct", "ret_1006_to_last_pct", "daily_corr_with_DIS_since_1006"]]
st.to_csv("raw_n2_style_etfs.csv", float_format="%.3f"); print("\nStyle funds:"); print(st.round(2).to_string())
# Disney volume against its own history
v = vol["DIS"].dropna(); c = close["DIS"].dropna()
avg_pre = v.loc["2026-01-02":"2026-10-03"].mean()
win = v.loc[BASE:]
dv = pd.DataFrame({"close": c, "volume": v, "vol_50d_avg": v.rolling(50).mean()})
dv.loc["2026-09-01":].to_csv("raw_n2_dis_volume.csv", float_format="%.2f")
print("\nDIS avg daily volume 2026-01-02..10-03:", int(avg_pre), " 10/06..last:", int(win.mean()), " ratio", round(win.mean()/avg_pre, 3))
for a, z in [("2026-10-06","2026-11-13"),("2026-11-16","2026-11-20"),("2026-11-23","2026-12-14")]:
    print(a, z, "avg vol", int(v.loc[a:z].mean()), "price", round(c.loc[a:z].iloc[0],2), "->", round(c.loc[a:z].iloc[-1],2))
up = r["DIS"] > 0
print("DIS up days since 10/06:", int(up.sum()), "of", len(up), "avg vol up days", int(v.loc[r.index][up.values].mean()), "down days", int(v.loc[r.index][~up.values].mean()))
