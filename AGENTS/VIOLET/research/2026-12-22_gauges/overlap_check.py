"""CATO's point (12/22): comparison picks could come from the same market episode. Redo with every pick in a draw more than 21 sessions
from every other pick. 2,000 draws; one-sided p."""
import io, contextlib, numpy as np
with contextlib.redirect_stdout(io.StringIO()): import test as t
V, post, rng = t.V, t.post, np.random.default_rng(5)
def go(g, hi, key, em, name):
    p = t.G[g].rolling(504, min_periods=450).rank(pct=True).values; st = (p >= .9) if hi else (p <= .1); y = t.ev[key]; E = []; last = -99
    for i in np.flatnonzero(st):
        if i - last > 21 and not np.isnan(t.ev["S&P -5%"][i]) and em[i]: E.append(i)
        last = i
    ok = ~st & ~np.isnan(p) & ~np.isnan(t.ev["S&P -5%"]); P = [np.flatnonzero(ok & (post == post[i]) & (abs(V / V[i] - 1) <= .1)) for i in E]
    P = [(i, q) for i, q in zip(E, P) if len(q) >= 20]; o = y[[i for i, _ in P]].mean(); z = []; short = 0
    for _ in range(2000):
        got = []
        for k in rng.permutation(len(P)):
            q = P[k][1]
            for _ in range(40):
                c = q[rng.integers(len(q))]
                if all(abs(c - x) > 21 for x in got): got.append(c); break
        short += len(P) - len(got); z.append(y[got].mean())
    z = np.array(z); print(f" {name:46s} n={len(P)} {o:.0%} v {z.mean():.0%}, one-sided p {min(np.mean(z >= o), np.mean(z <= o)):.3f} (picks dropped per draw {short/2000:.1f})")
A = np.ones(len(V), bool)
go("COR1M", False, "VIX +30%", A, "low COR1M, VIX +30%, all"); go("COR1M", False, "VIX +30%", post, "low COR1M, VIX +30%, since 2018")
go("3M/VIX", False, "S&P -5%", post, "low 3M/VIX, S&P -5%, since 2018"); go("SKEW", True, "S&P -5%", A, "high SKEW, S&P -5%, all")
