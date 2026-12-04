"""Q29, run exactly as defined in collection/QUESTIONS.md (df89312b0e). Prices through 2026-12-03 only (settled)."""
import pathlib, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; S = D / "source"
P = pd.read_csv(D / "panel.csv", parse_dates=["settlementDate"])
A = pd.read_csv(S / "yahoo_adjclose.csv", index_col=0, parse_dates=True).loc[:"2026-12-03"]
C = pd.read_csv(S / "yahoo_close.csv", index_col=0, parse_dates=True).loc[:"2026-12-03"]
H = 19; eps = []; summ = []
for t, g in P.groupby("ticker"):
    g = g.sort_values("settlementDate").reset_index(drop=True); a = A[t].dropna(); idx = a.index
    g["thr"] = [np.quantile(g.ratio[:i], .9) if i >= 24 else np.nan for i in range(len(g))]
    g["high"] = g.ratio >= g.thr
    pos = idx.searchsorted(g.settlementDate, side="right") - 1 + 10   # 10th session after the settlement date
    g["epos"] = pos
    elig = g[g.thr.notna()]
    if elig.empty: continue
    first = int(elig.epos.iloc[0]); r19 = a.shift(-H) / a - 1; r63 = a.shift(-63) / a - 1
    drift19 = r19.iloc[first:].dropna().mean(); drift63 = r63.iloc[first:].dropna().mean()
    last = -10**9
    for _, row in g[g.high == True].iterrows():
        p = int(row.epos)
        if p <= last + H or p + H >= len(idx): continue   # de-cluster; complete window only
        last = p
        e = {"ticker": t, "settle": row.settlementDate.date(), "entry": idx[p].date(), "ratio": round(row.ratio, 1), "thr": round(row.thr, 1),
             "x19": r19.iloc[p] - drift19, "x63": (r63.iloc[p] - drift63) if p + 63 < len(idx) else np.nan}
        if t == "KRE":
            c = C[t].dropna(); e["lineA"] = bool((c.iloc[p+1:p+H+1] <= c.iloc[p] * 0.97).any())
        eps.append(e)
    summ.append((t, len(elig), int(elig.high.sum()), round(drift19*100, 2)))
E = pd.DataFrame(eps); E.to_csv(D / "q29_episodes.csv", index=False)
def stat(x):
    x = x.dropna(); n = len(x); m = x.mean(); sd = x.std(ddof=1); return n, m*100, (m / (sd/np.sqrt(n)) if n > 1 else np.nan)
n, m, tv = stat(E.x19); hb = E[pd.to_datetime(E.entry) >= "2024-01-01"]; n2, m2, t2 = stat(hb.x19); n1, m1, t1 = stat(E[pd.to_datetime(E.entry) < "2024-01-01"].x19)
print("funds: eligible readings, HIGH readings, 19-session drift %"); [print(*s) for s in summ]
print(f"\nPOOLED 19-session excess: n {n}, mean {m:+.2f} pts, t {tv:+.2f}")
print(f"  before 2024: n {n1}, mean {m1:+.2f}, t {t1:+.2f}   |   held-back 2024+: n {n2}, mean {m2:+.2f}, t {t2:+.2f}")
if n < 30: lab = "TOO FEW TO SAY"
elif abs(tv) >= 3 and np.sign(m2) == np.sign(m) and abs(m2) >= abs(m) / 2: lab = "TESTED, INFORMATIVE"
elif abs(tv) < 2: lab = "TESTED, NO EDGE"
else: lab = "INCONCLUSIVE"
print("LABEL:", lab)
n63, m63, t63 = stat(E.x63); print(f"descriptive 63-session excess: n {n63}, mean {m63:+.2f}, t {t63:+.2f}")
print("\nby fund (19-session excess):"); print(E.groupby("ticker").x19.agg(["count", "mean"]).assign(mean=lambda d: (d["mean"]*100).round(2)).to_string())
k = E[E.ticker == "KRE"]; print("\nKRE episodes:"); print(k.assign(x19=(k.x19*100).round(2), x63=(k.x63*100).round(2)).to_string(index=False))
c = C["KRE"].dropna(); first = k.index.min()
allA = [(c.iloc[i+1:i+H+1] <= c.iloc[i]*0.97).any() for i in range(c.index.searchsorted(pd.Timestamp("2019-01-01")), len(c)-H)]
print(f"KRE line A (further 3% fall within 19): HIGH {k.lineA.sum()} of {len(k)} vs all days since 2019 {np.mean(allA)*100:.1f}%")
g = P[P.ticker == "KRE"].sort_values("settlementDate"); thr = np.quantile(g.ratio.iloc[:-1], .9)
print(f"\nNOW: KRE 11/13 reading {g.ratio.iloc[-1]:.1f}% vs its prior 90th percentile {thr:.1f}% -> HIGH = {g.ratio.iloc[-1] >= thr}")
