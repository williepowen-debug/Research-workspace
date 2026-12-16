"""Base rate: S&P closes at a new closing low of a correction (>=10% under its 252-session high close)
while VIX closes under 26 AND at least 5 points under that correction's own VIX peak close.
VIX: Cboe VIX_History.csv (path in argv[1]); S&P: yfinance ^GSPC close. First hit per episode (gap > 42 sessions)."""
import sys, pandas as pd, yfinance as yf
v = pd.read_csv(sys.argv[1]); v.index = pd.to_datetime(v.DATE); v = v.CLOSE
s = yf.Ticker("^GSPC").history(start="1989-01-01", end="2026-12-16", auto_adjust=False).Close
s.index = s.index.tz_localize(None).normalize()
d = pd.DataFrame({"s": s, "v": v}).dropna(); d = d[d.index <= "2026-12-15"]
hi = d.s.rolling(252, min_periods=60).max(); d["dd"] = d.s / hi - 1
hits = []
for i in range(252, len(d)):
    if d.dd.iloc[i] > -0.10 or d.v.iloc[i] >= 26: continue
    w = d.iloc[i-251:i+1]; pk = w.s.values.argmax(); ep = w.iloc[pk:]
    if ep.s.iloc[-1] <= ep.s.min() and ep.v.max() - ep.v.iloc[-1] >= 5: hits.append(i)
first = [h for k, h in enumerate(hits) if k == 0 or h - hits[k-1] > 42]
print("fire days", len(hits), "episodes", len(first))
for i in first:
    f = d.iloc[i+1:i+22]
    r = lambda n: f"{(d.s.iloc[i+n]/d.s.iloc[i]-1)*100:+.1f}%" if i+n < len(d) else "n/a"
    print(d.index[i].date(), f"dd {d.dd.iloc[i]*100:.1f}% VIX {d.v.iloc[i]:.2f} | S&P 5s {r(5)} 21s {r(21)} | VIX max next 21s {f.v.max():.2f}" if len(f) else f"dd {d.dd.iloc[i]*100:.1f}% VIX {d.v.iloc[i]:.2f} | live")
r1 = (v / v.shift(1) - 1) * 100; r1 = r1.dropna()
print("1-session VIX close change >= +41.3%:", (r1 >= 41.3).sum(), "of", len(r1), "| from a prior close of 20-30:", ((r1 >= 41.3) & (v.shift(1).reindex(r1.index).between(20, 30))).sum(), "of", v.shift(1).reindex(r1.index).between(20, 30).sum())
for x in ("2026-11-20", "2026-12-10", "2026-12-14", "2026-12-15"): print(x, d.loc[x].round(3).to_dict())
