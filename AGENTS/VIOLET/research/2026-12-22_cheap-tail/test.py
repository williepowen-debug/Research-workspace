#!/usr/bin/env python3
"""Cheap-tail alert: does it predict, and would buying have paid? Design fixed before the first run (12/22 evening).
Prior work: KB-VIO-207 (edge at 50%+ in 60 sessions, pooled) and KB-VIO-211 (edge gone after 2018, unmatched comparison).
  Signal      VVIX <= 90, VIX <= 16, SKEW >= 140 on Cboe closes. The event leg has no history; some CPI, payrolls or Fed date is
              nearly always within 21 days, so leaving it out changes little.
  Unit        the FIRST day of an episode (a new one needs more than 5 sessions without a fire): the day Will would be asked.
  Comparison  days with no fire, one drawn per episode, 10,000 times. A any day | B VIX within 10%, same era | C the other two legs
              met (VIX <= 16, VVIX <= 90) but SKEW under 140, same era: isolates what SKEW adds. Eras split at 2018-01-01.
  Part 1      VIX closing peak over 21 and 60 sessions, 15 / 30 / 50% up.
  Part 2      money, 2013 on, entered at the NEXT session's settle on the VX contract with 30 to 60 days left (nearest 45):
              future held 21 sessions | future held to its last settle | call spread 1.15F / 1.50F and call 1.25F, held to the
              last settle, or sold the first day worth 2x cost. Options are MODELLED: Black-76 at that day's VVIX, plus 10% cost.
              Real quotes differ; judge the signal-v-comparison gap, not the level. Sensitivity: vol x0.85 and x1.15.
One-sided p = share of comparison draws at or above the signal's figure. Primary cells: 60 sessions 50%+ (B, C, since 2018) and the
call spread sold at 2x (B, C, all years). Everything else is description."""
import numpy as np, pandas as pd
from pathlib import Path
from math import erf
H = Path(__file__).resolve().parent; W = H.parents[1]; P = H.parent / "2026-12-22_coiled-spring"; rng = np.random.default_rng(20261222)
def rd(n):
    d = pd.read_csv(P / f"{n}.csv"); d.columns = [c.strip().upper() for c in d.columns]
    return pd.Series(d["CLOSE" if "CLOSE" in d else n].astype(float).values, index=pd.to_datetime(d["DATE"]), name=n)
df = pd.concat([rd(n) for n in ("VIX", "VVIX", "SKEW")], axis=1).dropna(); D = df.index; N = len(df)
V, VV, SK = df.VIX.values, df.VVIX.values, df.SKEW.values
low = (V <= 16) & (VV <= 90); fire = low & (SK >= 140); post = np.asarray(D >= "2018-01-01")
idx = np.flatnonzero(fire); first = np.array([i for k, i in enumerate(idx) if k == 0 or i - idx[k-1] > 5])
peak = {h: np.array([V[i+1:i+1+h].max() / V[i] * 100 - 100 if i + h < N else np.nan for i in range(N)]) for h in (21, 60)}
# --- money
T = pd.read_csv(W / "workbook/VX_TERM_HISTORY.tsv", sep="\t", parse_dates=["trade_date", "expiry"])
path = {e: g.set_index("trade_date").settle.sort_index() for e, g in T.groupby("expiry")}; days = {d: g for d, g in T.groupby("trade_date")}; lastd = T.trade_date.max()
cdf = np.vectorize(lambda x: .5 * (1 + erf(x / 2 ** .5)))
def call(F, K, s, t):
    if t <= 0: return np.maximum(F - K, 0.)
    a = s * t ** .5; d1 = np.log(F / K) / a + a / 2; return F * cdf(d1) - K * cdf(d1 - a)
vv = pd.Series(VV / 100, index=D)
def trade(i, m):
    if i + 1 >= N or D[i+1] not in days: return None
    g = days[D[i+1]]; g = g[(g.dte >= 30) & (g.dte <= 60)]
    if g.empty: return None
    r = g.iloc[(g.dte - 45).abs().argmin()]; e = r.expiry
    if e > lastd: return None
    p = path[e].loc[D[i+1]:]; F = p.iloc[0]; n = len(p); s = vv.reindex(p.index).ffill().bfill().values * m
    t = np.array([(e - x).days / 365 for x in p.index]); f = p.values
    out = {"fut21": f[min(21, n-1)] / F * 100 - 100, "futexp": f[-1] / F * 100 - 100}
    for nm, k1, k2 in (("spread", 1.15, 1.5), ("call", 1.25, None)):
        val = np.array([call(f[j], k1*F, s[j], t[j]) - (call(f[j], k2*F, s[j], t[j]) if k2 else 0) for j in range(n)], float)
        end = max(f[-1] - k1*F, 0) - (max(f[-1] - k2*F, 0) if k2 else 0); c = val[0] * 1.10
        hit = np.flatnonzero(val[1:-1] * .95 >= 2 * c)
        out[nm+"_hold"] = end / c * 100 - 100; out[nm+"_2x"] = (val[1:-1][hit[0]] * .95 if len(hit) else end) / c * 100 - 100
    return out
def table(m):
    rows = [trade(i, m) for i in range(N)]; k = ["fut21", "futexp", "spread_hold", "spread_2x", "call_hold", "call_2x"]
    return pd.DataFrame([r if r else dict.fromkeys(k, np.nan) for r in rows])
M = {m: table(m) for m in (1.0, .85, 1.15)}
def pools(E, y, tier):
    ok = ~fire & ~np.isnan(y)
    out = []
    for i in E:
        q = ok if tier == "A" else ok & (post == post[i])
        if tier == "B": q = q & (np.abs(V / V[i] - 1) <= .10)
        if tier == "C": q = q & low
        out.append(np.flatnonzero(q))
    return out
def comp(E, y, fn):
    E = [i for i in E if not np.isnan(y[i])]; o = fn(y[E]); s = []
    for tier in "ABC":
        pl = pools(E, y, tier); dr = np.array([y[rng.choice(q, 10000)] for q in pl]); sim = np.apply_along_axis(fn, 0, dr)
        s.append(f"{tier} {sim.mean():6.1f} (p {np.mean(sim >= o - 1e-9):.2f}, pool {int(np.median([len(q) for q in pl]))})")
    return len(E), o, " | ".join(s)
if __name__ == "__main__":
    print(f"{N} sessions {D[0].date()} to {D[-1].date()}; fire days {fire.sum()}; episodes {len(first)} ({(~post[first]).sum()} before 2018, {post[first].sum()} since)")
    eras = (("all", first), ("2006-17", first[~post[first]]), ("2018-26", first[post[first]]))
    print("\nPART 1: % of episodes whose VIX closing peak was at least X% higher")
    for h in (21, 60):
        for x in (15, 30, 50):
            for nm, E in eras:
                n, o, s = comp(E, peak[h], lambda a, x=x: 100 * np.mean(a >= x)); print(f" {h}d {x}%+ {nm:8s} n={n:2d} signal {o:5.1f} | {s}")
    print("\nPART 2: mean % return per trade (options: on premium, modelled)")
    for c in M[1.0]:
        for nm, E in eras:
            y = M[1.0][c].values
            if np.sum(~np.isnan(y[E])) < 5: continue
            n, o, s = comp(E, y, np.mean); z = y[E][~np.isnan(y[E])]
            print(f" {c:12s} {nm:8s} n={n:2d} signal {o:6.1f} (median {np.median(z):6.1f}, won {np.mean(z > 0):.0%}) | {s}")
    print("\nSensitivity, call spread sold at 2x, all years")
    for m in (.85, 1.15):
        n, o, s = comp(first, M[m]["spread_2x"].values, np.mean); print(f" vol x{m}: n={n} signal {o:.1f} | {s}")
    y = M[1.0]["spread_2x"].values
    print("\nEpisodes:"); print("\n".join(f" {D[i].date()} VIX {V[i]:.2f} VVIX {VV[i]:.1f} SKEW {SK[i]:.1f} | peak60 {peak[60][i]:.0f}% | spread_2x {y[i]:.0f}% | fut_exp {M[1.0]['futexp'][i]:.0f}%" for i in first))
