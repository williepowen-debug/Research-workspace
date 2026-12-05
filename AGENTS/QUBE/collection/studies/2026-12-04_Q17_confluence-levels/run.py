"""Q17 (defined in collection/QUESTIONS.md, commit eb18951353, before this run): do daily pivot levels that a
DIFFERENT-event weekly pivot or the 200-day average confirms (within 1%) break less often than single levels?"""
import numpy as np, pandas as pd
from pathlib import Path
from scipy.stats import fisher_exact
A1 = Path(__file__).resolve().parents[2] / "2026-12-02_A1_price-history" / "sources"
px = pd.read_csv(A1 / "yahoo_NDX.csv", index_col=0, parse_dates=True)["Close"].dropna()
c, dates, n = px.values, px.index, len(px)
sma200 = px.rolling(200).mean().values
K, KW, LOOK, FWD = 10, 8, 252, 21
# daily pivots, usable from p+K
dpiv = []
for p in range(K, n - K):
    w = c[p - K:p + K + 1]
    if c[p] == w.min(): dpiv.append((p, "S", c[p]))
    if c[p] == w.max(): dpiv.append((p, "R", c[p]))
# weekly pivots on Friday-week closes, usable 8 weeks after
wk = px.groupby(px.index.to_period("W-FRI")).agg(["last"]).iloc[:, 0]
wkend = px.groupby(px.index.to_period("W-FRI")).apply(lambda s: s.index[-1])
wv, we = wk.values, list(wkend.values)
wpiv = []
for i in range(KW, len(wv) - KW):
    w = wv[i - KW:i + KW + 1]
    for kind, ok in (("S", wv[i] == w.min()), ("R", wv[i] == w.max())):
        if ok: wpiv.append((pd.Timestamp(we[i]), pd.Timestamp(we[i + KW]), kind, wv[i]))
wp = pd.DataFrame(wpiv, columns=["date", "usable", "kind", "lvl"])
def confluent(t, pdate, kind, L):
    d = dates[t]
    m = wp[(wp.kind == kind) & (wp.usable <= d) & ((wp.date - pdate).abs() >= pd.Timedelta(days=28)) & ((wp.lvl / L - 1).abs() <= 0.01)]
    sma_ok = not np.isnan(sma200[t]) and abs(sma200[t] / L - 1) <= 0.01
    return (len(m) > 0) or sma_ok, len(m) > 0, sma_ok
tests = []
for p, kind, L in dpiv:
    u = p + K; armed = False
    for t in range(u, min(p + LOOK, n - 1) + 1):
        if kind == "S":
            if not armed and c[t] >= L * 1.03: armed = True; continue
            if armed and c[t] <= L * 1.01: tests.append((t, p, kind, L)); break
        else:
            if not armed and c[t] <= L * 0.97: armed = True; continue
            if armed and c[t] >= L * 0.99: tests.append((t, p, kind, L)); break
T = pd.DataFrame(tests, columns=["t", "p", "kind", "L"])
def in_years(d, primary):
    if d < pd.Timestamp("1987-01-01") or d > pd.Timestamp("2026-09-30"): return False
    if primary: return not (pd.Timestamp("1999-01-01") <= d <= pd.Timestamp("2003-12-31"))
    return d >= pd.Timestamp("2004-01-01")
def episodes(primary):
    rows = []
    for kind in ("S", "R"):
        x = T[(T.kind == kind) & T.t.map(lambda t: in_years(dates[t], primary)) & (T.t + FWD < n)].sort_values("t")
        last = -10**9
        for t, g in x.groupby("t"):
            if t - last <= K: continue
            last = t
            g = g.assign(dist=(g.L / c[t] - 1).abs()).sort_values("dist").iloc[0]
            L, pdate = g.L, dates[int(g.p)]
            conf, by_w, by_sma = confluent(t, pdate, kind, L)
            f = c[t + 1:t + FWD + 1]
            brk = (f <= L * 0.97).any() if kind == "S" else (f >= L * 1.03).any()
            rows.append(dict(date=dates[t].date(), side=kind, level=round(L, 2), pivot=pdate.date(), close=round(c[t], 2),
                             label="CONFLUENT" if conf else "SINGLE", by_weekly=by_w, by_200d=by_sma, BREAK=bool(brk)))
    return pd.DataFrame(rows)
def drift(primary):
    out = {}
    for kind in ("S", "R"):
        hits = []
        for t in range(n - FWD):
            if not in_years(dates[t], primary): continue
            f = c[t + 1:t + FWD + 1]
            hits.append((f <= c[t] * 0.96).any() if kind == "S" else (f >= c[t] * 1.04).any())
        out[kind] = np.mean(hits)
    return out
def report(primary, label):
    E, dr = episodes(primary), drift(primary)
    print(f"\n== {label} ==")
    rows = []
    for side in ("S", "R", "ALL"):
        e = E if side == "ALL" else E[E.side == side]
        for lab in ("CONFLUENT", "SINGLE"):
            x = e[e.label == lab]
            rows.append(dict(side=side, arm=lab, episodes=len(x), breaks=int(x.BREAK.sum()), break_rate=round(x.BREAK.mean(), 3) if len(x) else np.nan))
    print(pd.DataFrame(rows).to_string(index=False))
    nS, nR = (E.side == "S").sum(), (E.side == "R").sum()
    dpool = (nS * dr["S"] + nR * dr["R"]) / (nS + nR)
    print(f"drift arm: support {dr['S']:.3f}, resistance {dr['R']:.3f}, pooled by side weights {dpool:.3f}")
    C, S_ = E[E.label == "CONFLUENT"], E[E.label == "SINGLE"]
    rc, rs = C.BREAK.mean(), S_.BREAK.mean()
    p = fisher_exact([[C.BREAK.sum(), (~C.BREAK).sum()], [S_.BREAK.sum(), (~S_.BREAK).sum()]])[1]
    if len(C) < 20 or len(S_) < 20: v = f"TOO FEW TO SAY (CONFLUENT {len(C)}, SINGLE {len(S_)})"
    elif rs - rc >= 0.10 and rc < dpool: v = "TESTED, INFORMATIVE"
    else: v = "TESTED, NO EDGE"
    print(f"pooled: CONFLUENT {rc:.3f} (n {len(C)}) vs SINGLE {rs:.3f} (n {len(S_)}); gap {rs - rc:+.3f} (rule >= +0.10 and CONFLUENT < drift {dpool:.3f}); Fisher p {p:.3f} [not part of the rule]")
    print("VERDICT:", v); return E
E = report(True, "PRIMARY ^NDX 1987-2026-09 ex 1999-2003")
report(False, "SECONDARY 2004-2026-09 (separately labelled)")
print("\nConfluent by source (primary):", E[E.label == "CONFLUENT"][["by_weekly", "by_200d"]].sum().to_dict())
print("\nEpisodes (primary):"); print(E.to_string(index=False))
