#!/usr/bin/env python3
"""Do the gauges we track say anything the VIX level does not? Design fixed before the first run (12/22 evening).
Gauges  SKEW, VVIX, MOVE (yfinance), VIX9D/VIX, VIX3M/VIX, OVX, COR1M. Closes to 12/21. Yahoo S&P 500 closes.
Q1      Weekly data. Rank correlation of each gauge with what happens over the next 21 sessions, AFTER removing (log VIX, 21-session
        realized volatility). Outcomes: S&P realized volatility; VIX closing peak %; S&P deepest closing fall %. Two eras.
        p by circular shift of the gauge residual, 2,000 shifts (keeps the overlap in both series).
Q2      Extremes, as we use them: gauge in the top or bottom tenth of its own last 504 sessions. First day of an episode (gap over 21).
        Compared with days not in that state, VIX within 10%, same era (split 2018), one per episode, 10,000 draws. Outcomes within 21
        sessions: VIX closing peak 30%+; S&P closing fall of 5%+. Two-sided p.
Seven gauges give many cells: about 1 in 20 looks significant by luck. Credit a gauge only if it holds in both eras in Q1."""
import numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
H = Path(__file__).resolve().parent; rng = np.random.default_rng(7)
r = lambda n: pd.read_csv(H / f"{n}.csv", index_col=0, parse_dates=True).iloc[:, 0]
d = pd.DataFrame({n: r(n) for n in ("GSPC", "VIX", "SKEW", "VVIX", "MOVE", "VIX9D", "VIX3M", "OVX", "COR1M")}).sort_index()
d = d[d.GSPC.notna() & d.VIX.notna()].loc[:"2026-12-21"]
ret = np.log(d.GSPC).diff(); d["RV"] = ret.rolling(21).std() * 252 ** .5 * 100
f = lambda x, h, fn: getattr(x[::-1].rolling(h), fn)()[::-1].shift(-1)
Y = pd.DataFrame({"S&P realized vol": ret[::-1].rolling(21).std()[::-1].shift(-1) * 252 ** .5 * 100, "VIX peak %": f(d.VIX, 21, "max") / d.VIX * 100 - 100, "S&P worst fall %": -(f(d.GSPC, 21, "min") / d.GSPC * 100 - 100)})
G = pd.DataFrame({"SKEW": d.SKEW, "VVIX": d.VVIX, "MOVE": d.MOVE, "9D/VIX": d.VIX9D / d.VIX, "3M/VIX": d.VIX3M / d.VIX, "OVX": d.OVX, "COR1M": d.COR1M})
rk = lambda a: pd.Series(a).rank().values
def resid(a, X): X = np.c_[np.ones(len(a)), X]; return a - X @ np.linalg.lstsq(X, a, rcond=None)[0]
def q1(g, y, m):
    t = pd.concat([g, y, np.log(d.VIX), d.RV], axis=1)[m].dropna().iloc[::5]
    if len(t) < 150: return None
    X = np.c_[rk(t.iloc[:, 2]), rk(t.iloc[:, 3])]; X = np.c_[X, X ** 2]; a, b = resid(rk(t.iloc[:, 0]), X), resid(rk(t.iloc[:, 1]), X)
    c = np.corrcoef(a, b)[0, 1]; n = len(a); s = rng.integers(13, n - 13, 2000); z = np.array([np.corrcoef(np.roll(a, k), b)[0, 1] for k in s])
    return c, np.mean(abs(z) >= abs(c)), n
post = d.index >= "2018"
print("Q1: partial rank correlation with the next 21 sessions, beyond VIX and recent movement (p)")
for g in G:
    for y in Y:
        o = [q1(G[g], Y[y], m) for m in (~post, post)]
        print(f" {g:7s} {y:17s} " + " | ".join("n/a" if x is None else f"{e} {x[0]:+.2f} (p {x[1]:.2f}, n {x[2]})" for e, x in zip(("before 2018", "since 2018"), o)))
print("\nQ2: extremes v like-VIX days: VIX up 30%+ / S&P down 5%+ within 21 sessions")
V = d.VIX.values; ev = {"VIX +30%": np.where(Y["VIX peak %"].isna(), np.nan, Y["VIX peak %"] >= 30), "S&P -5%": np.where(Y["S&P worst fall %"].isna(), np.nan, Y["S&P worst fall %"] >= 5)}
for g in G:
    p = G[g].rolling(504, min_periods=450).rank(pct=True).values
    for nm, st in (("high", p >= .9), ("low", p <= .1)):
        for en, em in (("all", np.ones(len(d), bool)), ("since 2018", post)):
            E = []; last = -99
            for i in np.flatnonzero(st):
                if i - last > 21 and not np.isnan(ev["S&P -5%"][i]) and em[i]: E.append(i)
                last = i
            ok = ~st & ~np.isnan(p) & ~np.isnan(ev["S&P -5%"]); P = [np.flatnonzero(ok & (post == post[i]) & (abs(V / V[i] - 1) <= .1)) for i in E]
            K = [k for k, q in enumerate(P) if len(q) >= 20]; dr = np.array([rng.choice(P[k], 10000) for k in K]); s = ""
            for k, y in ev.items():
                o = y[[E[j] for j in K]].mean(); z = y[dr].mean(0); q = min(1, 2 * min(np.mean(z >= o), np.mean(z <= o))); s += f" | {k} {o:4.0%} v {z.mean():4.0%} (p {q:.2f})"
            print(f" {g:7s} {nm:4s} {en:10s} n={len(K):2d}{s}")
x = G.rolling(504, min_periods=450).rank(pct=True).iloc[-1]
print("\n12/21 readings and their rank in the last two years:", "; ".join(f"{k} {G[k].iloc[-1]:.2f} ({x[k]:.0%})" for k in G))
