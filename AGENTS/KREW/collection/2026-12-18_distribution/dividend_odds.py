"""How KREW's under-$60 rate and KRW-02 read with the dividend. Run from the repo root: .venv/bin/python -I <this file> [sessions] [dividend ...]
Three rates since 2012 from the latest stored settled close C, all 'some close within H sessions':
 A = THESIS rung 0: published closes, level 60.00 (ex-dates at their average frequency)
 B = the 12/17 memo's way: published closes, level 60.00 + D (slightly overstated: past windows already hold some ex-dates)
 C = dividends added back along each past path, level 60.00 + D (each window then pays exactly one dividend, before every close in it)
The gap between C at 60+D and C at 60 is the share of paths where the dividend alone makes the difference."""
import sys, pathlib, numpy as np, pandas as pd
R = next(p for p in pathlib.Path(__file__).resolve().parents if (p / ".git").exists())
H = int(sys.argv[1]) if len(sys.argv) > 1 else 8; DV = [float(x) for x in sys.argv[2:]] or [0.36, 0.41, 0.43]
q = pd.read_csv(R / "AGENTS/KREW/collection/prices/KRE.csv", index_col=0, parse_dates=True); c = q.Close.dropna(); last = c.iloc[-1]
tr = ((c + q.Dividends) / c.shift(1)).fillna(1).cumprod()
rv = c.pct_change().rolling(21).std(); m = (rv / rv.iloc[-1] - 1).abs() <= .25
def rate(x, level):
    s = x["2012":]; v = s.values; n = len(v); d = level / last - 1
    h = np.array([v[i+1:i+H+1].min() / v[i] - 1 <= d for i in range(n - H)]); mm = m["2012":].values[:n-H]
    return f"{h.mean():.1%} ({h[mm].mean():.1%} volatility-matched, {mm.sum()} of {len(h)})"
print(f"close {last:.2f} on {c.index[-1].date()}, {H} sessions"); print(" A  published, 60.00:", rate(c, 60)); print(" C0 dividends added back, 60.00:", rate(tr, 60))
for D in DV: print(f" dividend {D:.2f}: ex-date close at or under 60.00 needs a fall of {60+D-last:+.2f} before the dividend ({(60+D)/last-1:+.2%}); B {rate(c, 60+D)}; C {rate(tr, 60+D)}")
one = tr["2012":].pct_change().dropna(); print(f" next session alone, D 0.41: close <= 60.00 {(one <= 60.41/last-1).mean():.1%}; close <= 60.00 even with the dividend added back {(one <= 60/last-1).mean():.1%}")
