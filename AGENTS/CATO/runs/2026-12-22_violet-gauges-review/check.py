"""Read-only independent arithmetic checks on VIOLET's saved gauge inputs.

Run from the Git root with .venv/bin/python -B. No downloads or owner writes.
Forward outcomes use direct slices; matched comparison rates use pool means,
not Monte Carlo draws. This checks descriptive estimates, not valid inference.
"""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[4]
SOURCE = ROOT / "AGENTS/VIOLET/research/2026-12-22_gauges"
series = {}
for name in ("GSPC", "VIX", "SKEW", "VVIX", "MOVE", "VIX9D", "VIX3M", "OVX", "COR1M"):
    s = pd.read_csv(SOURCE / f"{name}.csv", index_col=0, parse_dates=True).iloc[:, 0]
    assert s.index.is_unique and s.index.is_monotonic_increasing, name
    series[name] = s
    valid = s.dropna()
    print(f"INPUT {name}: {len(s)} rows, {s.isna().sum()} nulls, {valid.index[0].date()} to {valid.index[-1].date()}")
d = pd.DataFrame(series)
d = d.loc[d.GSPC.notna() & d.VIX.notna()].loc[:"2026-12-21"]
v, sp = d.VIX.to_numpy(), d.GSPC.to_numpy()
peak, fall, future_rv = [np.full(len(d), np.nan) for _ in range(3)]
for i in range(len(d) - 21):
    peak[i] = max(v[i + 1:i + 22]) / v[i] - 1
    fall[i] = 1 - min(sp[i + 1:i + 22]) / sp[i]
    future_rv[i] = np.std(np.diff(np.log(sp[i:i + 22])), ddof=1) * np.sqrt(252) * 100
post = np.asarray(d.index >= "2018-01-01")
complete = np.isfinite(peak)
print(f"CALENDAR {len(d)} joint GSPC/VIX rows; final complete outcome {d.index[np.flatnonzero(complete)[-1]].date()}")
for label, y in (("realized volatility", future_rv), ("VIX peak", peak), ("worst closing fall", fall)):
    t = pd.DataFrame({"vix": v, "outcome": y}).dropna().iloc[::5]
    print(f"VIX rank correlation / {label}: {t.corr(method='spearman').iloc[0, 1]:.6f}, n={len(t)}")

def audit(name, gauge, low, window=504, since=False, match_rv=False):
    rank = gauge.rolling(window, min_periods=450 if window == 504 else int(window * .9)).rank(pct=True)
    state = np.asarray(rank <= .1 if low else rank >= .9)
    events = []
    prior = -99
    for i in np.flatnonzero(state):
        if i - prior > 21 and complete[i] and (post[i] or not since):
            events.append(i)
        prior = i
    eligible = ~state & np.isfinite(rank.to_numpy()) & complete
    rv = np.log(d.GSPC).diff().rolling(21).std().to_numpy() * np.sqrt(252) * 100
    retained, pools = [], []
    for i in events:
        mask = eligible & (post == post[i]) & (np.abs(v / v[i] - 1) <= .1)
        if match_rv:
            mask &= np.abs(rv / rv[i] - 1) <= .25
        pool = np.flatnonzero(mask)
        if len(pool) >= (10 if match_rv else 20):
            retained.append(i)
            pools.append(pool)
    print(f"EVENT {name}: n={len(retained)}, pre={sum(not post[i] for i in retained)}, post={sum(post[i] for i in retained)}")
    for label, y in (("VIX +30%", peak >= .3), ("S&P -5%", fall >= .05)):
        hits = int(y[retained].sum())
        base = np.mean([y[p].mean() for p in pools])
        print(f"  {label}: {hits}/{len(retained)}={hits/len(retained):.6f}; exact mean matched pool={base:.6f}")
    if name == "COR1M low 504":
        recent_state = pd.Series(state).shift(1).rolling(21, min_periods=1).max().fillna(0).to_numpy().astype(bool)
        print(f"  Mean control-pool share with a low-state day in prior 21 sessions: {np.mean([recent_state[p].mean() for p in pools]):.6f}")
        print(f"  Pools with adjacent candidate dates: {sum(np.any(np.diff(p) == 1) for p in pools)}/{len(pools)}")
        print(f"  Current {gauge.iloc[-1]:.2f}; rolling tenth {gauge.rolling(504,min_periods=450).quantile(.1).iloc[-1]:.6f}")

audit("SKEW high", d.SKEW, False)
audit("3M/VIX low since 2018", d.VIX3M / d.VIX, True, since=True)
audit("COR1M low 504", d.COR1M, True)
audit("COR1M low 252, matched RV", d.COR1M, True, window=252, match_rv=True)
print("Q1 comparison cells = 7 * 3 * 2 = 42; Q2 = 7 * 2 * 2 * 2 = 56; initial total = 98 (dependent).")
