"""N2: DIS option open interest snapshot (yfinance; open interest is as of the prior session's clearing, quotes after hours).
A SNAPSHOT only: no history of open interest or implied volatility from this source. Realized volatility history from daily closes."""
import yfinance as yf, pandas as pd, numpy as np, datetime as dt
t = yf.Ticker("DIS"); spot = 129.72
rows = []
for e in t.options:
    ch = t.option_chain(e)
    for side, df in (("call", ch.calls), ("put", ch.puts)):
        df = df.copy(); df["side"] = side; df["expiry"] = e; rows.append(df)
oc = pd.concat(rows); oc.to_csv("raw_n2_option_chain_snapshot.csv", index=False)
print("pulled", dt.datetime.now().isoformat(), "expiries", len(t.options))
g = oc.groupby(["expiry", "side"])["openInterest"].sum().unstack().fillna(0)
g["put_call_oi"] = g["put"] / g["call"]; print(g.to_string())
tot = oc.groupby("side")["openInterest"].sum(); print("\nTOTAL OI", tot.to_dict(), "put/call", round(tot["put"] / tot["call"], 3))
print("OI in shares equivalent (x100):", int(tot.sum() * 100), "= % of float", round(tot.sum() * 100 / 1705330981 * 100, 2))
vv = oc.groupby("side")["volume"].sum(); print("15 Dec option volume", vv.to_dict())
# where puts sit
p = oc[oc.side == "put"]; c = oc[oc.side == "call"]
print("\nPut OI by moneyness: below 110:", int(p[p.strike < 110].openInterest.sum()), " 110-125:", int(p[(p.strike >= 110) & (p.strike < 125)].openInterest.sum()), " >=125:", int(p[p.strike >= 125].openInterest.sum()))
print("Call OI: below 125:", int(c[c.strike < 125].openInterest.sum()), " 125-140:", int(c[(c.strike >= 125) & (c.strike < 140)].openInterest.sum()), " >=140:", int(c[c.strike >= 140].openInterest.sum()))
print("\nTop 10 strikes by OI:"); print(oc.sort_values("openInterest", ascending=False).head(10)[["expiry","side","strike","openInterest","volume","impliedVolatility"]].to_string())
# at-the-money IV per expiry (average of call and put nearest spot)
atm = []
for e in t.options[:12]:
    sub = oc[oc.expiry == e]; k = sub.iloc[(sub.strike - spot).abs().argsort()].strike.iloc[0]
    iv = sub[sub.strike == k].groupby("side")["impliedVolatility"].mean()
    atm.append((e, k, round(iv.get("call", np.nan), 3), round(iv.get("put", np.nan), 3)))
print("\nATM IV (yfinance model; distorted near the ex-dividend date):"); [print(a) for a in atm]
# realized volatility history
h = yf.download("DIS", start="2014-01-01", end="2026-12-16", auto_adjust=True, progress=False)["Close"].squeeze().dropna()
lr = np.log(h).diff()
rv = lr.rolling(21).std() * np.sqrt(252) * 100; rv63 = lr.rolling(63).std() * np.sqrt(252) * 100
print("\nRealized vol 21d now", round(rv.iloc[-1], 1), "pctile since 2014", round((rv < rv.iloc[-1]).mean() * 100, 1), "median", round(rv.median(), 1))
print("Realized vol 63d now", round(rv63.iloc[-1], 1), "pctile since 2014", round((rv63 < rv63.iloc[-1]).mean() * 100, 1), "median", round(rv63.median(), 1))
pd.DataFrame({"close": h, "rv21": rv, "rv63": rv63}).loc["2025-01-01":].to_csv("raw_n2_dis_realized_vol.csv", float_format="%.3f")
print("last close date", h.index[-1].date(), h.iloc[-1])
