#!/usr/bin/env python3
"""How often the S&P moves less than 1% on the next session: unconditionally, after five straight
moves over 1%, and on the first session after a quarterly / December expiry. Vendor ^GSPC closes
(Yahoo), 1990 on; the 12/21/2026 bar is the vendor's own and is PROVISIONAL. Expiry = third Friday
of Mar/Jun/Sep/Dec or the last session before it. One historical frame; not a rule."""
import numpy as np, pandas as pd, yfinance as yf, warnings
warnings.filterwarnings("ignore")
g = yf.Ticker("^GSPC").history(start="1990-01-01", auto_adjust=False).Close
g.index = g.index.tz_localize(None).normalize()
r = g.pct_change().dropna(); a = r.abs()
print("data to", r.index[-1].date(), "last move", f"{r.iloc[-1]:+.3%}")
h = r.iloc[:-1]; ha = a.iloc[:-1]
nxt = ha.shift(-1)
def show(n, m):
    x = nxt[m].dropna(); print(f"{n:<52} n {len(x):>5} | next |move|<1%: {np.mean(x<.01):.0%} | median next |move| {x.median():.2%}")
show("every session", ha.notna())
five = (ha > .01).rolling(5).sum() == 5
show("after five straight |moves| over 1%", five)
def third(y, m):
    x = pd.Timestamp(y, m, 1); f = x + pd.Timedelta(days=(4 - x.weekday()) % 7 + 14)
    i = ha.index[ha.index <= f]; return i[-1]
q = [third(y, mo) for y in range(1990, 2027) for mo in (3, 6, 9, 12) if pd.Timestamp(y, mo, 1) + pd.Timedelta(days=21) < ha.index[-1]]
Q = pd.Series(False, index=ha.index); Q[q] = True
show("first session after a quarterly expiry", Q)
D = Q & (Q.index.month == 12); show("first session after a December expiry", D)
show("after a quarterly expiry that ended five straight >1% moves", Q & five)
rv = lambda n: float(np.sqrt((np.log(g).diff().iloc[-n:]**2).mean()*252)*100)
print(f"S&P realized vol, close-to-close, annualized: 20 sessions {rv(20):.1f} | 5 sessions {rv(5):.1f} | ending {g.index[-1].date()}")
print("last six moves:", " ".join(f"{d.strftime('%m/%d')} {v:+.2%}" for d, v in r.iloc[-6:].items()))
