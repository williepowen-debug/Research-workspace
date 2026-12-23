"""Follow-up AFTER seeing out.txt (exploratory): does the low-COR1M lead survive other cut-offs, windows, horizons, and matching
on recent S&P movement as well as VIX? Also the benchmark: how much VIX itself says about the next 21 sessions."""
import io, contextlib, numpy as np, pandas as pd
with contextlib.redirect_stdout(io.StringIO()): import test as t
d, V, post, rng = t.d, t.V, t.post, np.random.default_rng(11)
def run(cut, win, h, up, rv, em, name):
    p = d.COR1M.rolling(win, min_periods=int(win * .9)).rank(pct=True).values; st = p <= cut
    k = (t.f(d.VIX, h, "max") / d.VIX * 100 - 100).values; y = np.where(np.isnan(k), np.nan, k >= up); E = []; last = -99
    for i in np.flatnonzero(st):
        if i - last > h and not np.isnan(y[i]) and em[i]: E.append(i)
        last = i
    ok = ~st & ~np.isnan(p) & ~np.isnan(y); R = d.RV.values
    P = [np.flatnonzero(ok & (post == post[i]) & (abs(V / V[i] - 1) <= .1) & ((abs(R / R[i] - 1) <= .25) if rv else True)) for i in E]
    K = [j for j, q in enumerate(P) if len(q) >= 10]; z = y[np.array([rng.choice(P[j], 10000) for j in K])].mean(0); o = y[[E[j] for j in K]].mean()
    print(f" {name:44s} n={len(K):2d} {o:4.0%} v {z.mean():4.0%} (one-sided p {np.mean(z >= o):.3f})")
A = np.ones(len(d), bool)
for em, e in ((A, "all"), (~post, "before 2018"), (post, "since 2018")): run(.1, 504, 21, 30, True, em, f"base, also matched on realized vol, {e}")
run(.1, 504, 21, 30, False, ~post, "base, before 2018")
for c in (.05, .2): run(c, 504, 21, 30, True, A, f"lowest {c:.0%}")
for w in (252, 1008): run(.1, w, 21, 30, True, A, f"rank over {w} sessions")
for u in (15, 50): run(.1, 504, 21, u, True, A, f"VIX up {u}%+")
run(.1, 504, 60, 50, True, A, "60 sessions, VIX up 50%+")
for y in t.Y: q = pd.concat([d.VIX, t.Y[y]], axis=1).dropna().iloc[::5]; print(f" benchmark: rank correlation of VIX alone with next-21 {y}: {q.corr('spearman').iloc[0,1]:+.2f}")
w = d.COR1M.rolling(504, min_periods=450).quantile(.1).iloc[-1]; print(f" COR1M lowest-tenth line on 12/21: {w:.2f}; reading {d.COR1M.iloc[-1]:.2f}; last session in the zone: {d.index[(d.COR1M.rolling(504,min_periods=450).rank(pct=True)<=.1)][-1].date()}")
