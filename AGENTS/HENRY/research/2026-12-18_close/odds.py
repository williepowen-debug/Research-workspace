"""Base rates after the 12/18 close. Horizon to Thu 12/31 = 8 sessions (12/21,22,23,24,28,29,30,31). KRE path: dividend about 0.41 comes off on 12/21 (amount undeclared). One-driver inputs printed too."""
import io, subprocess, numpy as np, pandas as pd, yfinance as yf
def ser(t):
    c = yf.Ticker(t).history(period="max", auto_adjust=False)["Close"].dropna(); c.index = pd.to_datetime([i.date() for i in c.index]); return c
S, K = ser("^GSPC"), ser("KRE")
def p(c, need, h, ev=None):
    r = c.pct_change(); v = r.rolling(20).std(); k = v.iloc[-1]
    m = pd.concat([c.shift(-i) for i in range(1, h+1)], axis=1).min(axis=1, skipna=False)/c-1
    d = pd.DataFrame({"m": m, "v": v}).dropna(); vm = d[(d.v > .8*k) & (d.v < 1.25*k)]
    s = f"needs {100*need:+.2f}% in {h}: all {100*(d.m < need).mean():.0f}% (n={len(d)}), vol-matched {100*(vm.m < need).mean():.0f}% (n={len(vm)})"
    if ev is not None:
        q = d[ev.reindex(d.index).fillna(False)]; s += f", event {100*(q.m < need).mean():.0f}% (n={len(q)} days)"
    return s
l = S.iloc[-1]; print(S.index[-1].date(), round(l, 2), f"vs 7,037.04 {l-7037.04:+.2f} ({100*(l/7037.04-1):+.2f}%), vs 7,200 {l-7200:+.2f}, from peak 7,818.93 {100*(l/7818.93-1):.2f}%, 50d {S.tail(50).mean():.2f}, 200d {S.tail(200).mean():.2f}")
two = S.pct_change(3); dd = S/S.cummax()-1
ev = (two > .04) & (dd.shift(3) < -.10)
print(f"three-session gain {100*two.iloc[-1]:.2f}%; event = up 4%+ in 3 sessions from 10%+ below peak")
print("S&P under 7,037.04 by 12/31:", p(S, 7037.04/l-1, 8, ev)); print("S&P under 7,200 by 12/31:", p(S, 7200/l-1, 8, ev))
k = K.iloc[-1]; print("KRE", K.index[-1].date(), round(k, 2))
for nm, line in [("no dividend", 60.0), ("dividend 0.41 off", 60.41)]:
    print(f"KRE under 60, {nm}: Mon 12/21 {p(K, line/k-1, 1)} | by 12/31 {p(K, line/k-1, 8)}")
j = pd.concat([S.pct_change(), K.pct_change()], axis=1, keys=["s", "k"]).dropna()*100; q = j[(j.s > 1)]
print(f"S&P up over 1%: KRE down on {100*(q.k < 0).mean():.0f}% (n={len(q)}); last five such:", [(str(i.date()), round(a, 2), round(b, 2)) for i, (a, b) in q[q.k < 0].tail(5).iterrows()])
