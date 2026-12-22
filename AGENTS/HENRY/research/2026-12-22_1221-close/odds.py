"""Chance of at least one close under the line in the 7 sessions 12/22 to 12/31, from vendor closes through 12/21. Price-only for KRE: its next ex-date is March 2027, so no dividend is in the window (history windows with an ex-date are not removed; slight upward bias)."""
import pandas as pd, yfinance as yf
h=7
for t,line,st in (("KRE",60.0,"2006-06-22"),("^GSPC",7037.04,"1990-01-01")):
    c=yf.Ticker(t).history(start=st,end="2026-12-22",auto_adjust=False)["Close"].dropna(); c.index=c.index.tz_localize(None)
    need=line/c.iloc[-1]-1; v=c.pct_change().rolling(20).std()
    m=(pd.concat([c.shift(-i) for i in range(1,h+1)],axis=1).min(axis=1,skipna=False)/c-1).dropna(); vv=v.loc[m.index]
    for lab,k in (("all",vv>0),("since 2022",m.index>="2022-01-01"),("vol within 20% of now",(vv/v.iloc[-1]).between(.8,1.2))):
        print(t,c.index[-1].date(),round(c.iloc[-1],2),f"needs {100*need:.2f}% | 20d daily vol {100*v.iloc[-1]:.2f}% | {lab}: {100*(m[k]<need).mean():.0f}% (n={int(k.sum() if hasattr(k,'sum') else 0)})")
