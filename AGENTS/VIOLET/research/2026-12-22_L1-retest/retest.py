#!/usr/bin/env python3
"""L1 table (KB-VIO-079) with the comparison it never had. Design fixed before the first run:
  Statistic   the thesis's own: an episode hits if ANY of its fire days is followed, within 60 joint sessions, by a VIX close
              X% over that day's close. 'Any of several days' flatters the rate, so the comparison gets the same advantage:
  Comparison  each episode's exact pattern of fire days is moved to a random other start date with no fire in the pattern, and scored
              the same way; one draw per episode = one placebo history; 4,000 histories.
  Matching    A none | B VIX at the start within 10% of the episode's | C as B, and VIX and VVIX fell as much (that tier's own
              legs) but SKEW did not rise 10: isolates what SKEW adds.
  Split       after a spike (a VIX close >= 30 in the prior 25 sessions) or slow build, by the episode's first day; placebos keep
              the same split in B and C.
Cboe History files (../2026-12-22_coiled-spring), 2007 on. Episodes need a full 60-session window for every fire day."""
import numpy as np, pandas as pd
from pathlib import Path
P = Path(__file__).parent.parent / "2026-12-22_coiled-spring"; rng = np.random.default_rng(20261222)
def rd(n):
    d = pd.read_csv(P / f"{n}.csv"); d.columns = [c.strip().upper() for c in d.columns]
    return pd.Series(d["CLOSE" if "CLOSE" in d else n].astype(float).values, index=pd.to_datetime(d["DATE"]), name=n)
df = pd.concat([rd(n) for n in ("VIX", "VVIX", "SKEW")], axis=1).dropna().loc["2007-01-01":]
V = df.VIX.values; N = len(df); d = df - df.shift(20); dv, dvv, ds = d.VIX.values, d.VVIX.values, d.SKEW.values
strict = (ds >= 10) & (dv <= -5) & (dvv <= -15); diet = (ds >= 10) & (dv <= -2) & (dvv <= -10) & ~strict; anyf = strict | diet
pk = np.array([V[i+1:i+61].max() / V[i] - 1 if i + 60 < N else np.nan for i in range(N)]) * 100
spike = (df.VIX.shift(1).rolling(25).max() >= 30).values
def eps(m):
    out = []
    for i in np.flatnonzero(m & ~np.isnan(pk)):
        if out and (df.index[i] - df.index[out[-1][-1]]).days <= 31.5: out[-1].append(i)
        else: out.append([i])
    return out
last = N - 61
def placebo(e, tier, legs):
    off = np.array(e) - e[0]; s = np.arange(20, last - off[-1])
    ok = ~np.any([anyf[s + o] for o in off], axis=0)
    if tier != "A": ok &= (np.abs(V[s] / V[e[0]] - 1) <= .10) & (spike[s] == spike[e[0]])
    if tier == "C": ok &= (dv[s] <= legs[0]) & (dvv[s] <= legs[1]) & (ds[s] < 10)
    s = s[ok]
    return None if len(s) == 0 else np.max([pk[s + o] for o in off], axis=0)
def nclus(m): return len(eps(m))
print(f"joint sessions {N}, {df.index[0].date()} to {df.index[-1].date()}")
TH = (15, 30, 50); rows = []
for name, m, legs in (("STRICT", strict, (-5, -15)), ("DIET", diet, (-2, -10)), ("ANY FIRE", anyf, (-2, -10))):
    E = eps(m)
    for split, F in (("all", E), ("slow build", [e for e in E if not spike[e[0]]]), ("after a spike", [e for e in E if spike[e[0]]])):
        if not F: continue
        obs = np.array([np.max(pk[e]) for e in F])
        print(f"\n{name}, {split}: {len(F)} episodes, {sum(map(len, F))} fire days | actual " + " ".join(f">={t}%: {np.mean(obs>=t):.0%} ({int((obs>=t).sum())})" for t in TH))
        for tier in "ABC":
            pools = [placebo(e, tier, legs) for e in F]; k = [i for i, p in enumerate(pools) if p is not None and len(p) >= 5]
            if len(k) < 3: print(f"   {tier}: too few matches ({len(k)} episodes)"); continue
            draw = np.array([rng.choice(pools[i], 4000) for i in k]); o = obs[k]; txt = []
            for t in TH:
                sim = (draw >= t).mean(0); a = np.mean(o >= t)
                txt.append(f">={t}%: {a:.0%} v {sim.mean():.0%} (p {np.mean(sim >= a - 1e-9):.2f})")
            print(f"   {tier}: {len(k)} matched, median pool {int(np.median([len(pools[i]) for i in k]))} | " + "  ".join(txt))
