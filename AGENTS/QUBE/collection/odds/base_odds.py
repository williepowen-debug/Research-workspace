#!/usr/bin/env python3
"""Rung 0 of THESIS.md § 2: QQQ's unconditional odds from the latest settled close (KREW's base_odds.py, adapted).
Usage (repo root): .venv/bin/python -I AGENTS/QUBE/collection/odds/base_odds.py H level [level ...] [--at H2 level2]
  touch lines: a close at or beyond `level` on at least one of the next H closes (below the base = a fall, above = a rise)
  --at H2 level2: the close exactly H2 sessions later at or beyond level2 (QUB-01's form: a point-in-time close)
Anchor: QQQ since 2004-01-01 (charter default excludes 1999-2003); volatility-matched = 21-session realized volatility within
+-25% of today's. Check only: ^NDX since 1987-01-01 excluding 1999-2003. Lines chosen first: collection/odds/LINES.md (734b53323c).
Windows overlap (one per session), so counts overstate independence."""
import sys, math, pathlib, numpy as np, pandas as pd
from statistics import NormalDist
N = NormalDist().cdf
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists())
P = ROOT / "AGENTS/QUBE/collection/prices"
a = sys.argv[1:]; at = None
if "--at" in a:
    i = a.index("--at"); at = (int(a[i + 1]), float(a[i + 2])); a = a[:i] + a[i + 3:]
H = int(a[0]); LV = [float(x) for x in a[1:]]

def load(name):
    return pd.read_csv(P / f"{name}.csv", index_col=0, parse_dates=True).Close.dropna()

def rates(c, start, excl, last, rv_now, label):
    rv = c.pct_change().rolling(21).std() * np.sqrt(252) * 100
    s = c.loc[start:]; v = s.values; n = len(v); idx = s.index
    keep = np.ones(n, bool)
    if excl: keep &= ~((idx >= "1999-01-01") & (idx <= "2003-12-31"))
    rvs = rv.reindex(idx).values
    def table(h):
        fmin = np.array([v[i + 1:i + h + 1].min() if i + h < n else np.nan for i in range(n)])
        fmax = np.array([v[i + 1:i + h + 1].max() if i + h < n else np.nan for i in range(n)])
        fend = np.array([v[i + h] if i + h < n else np.nan for i in range(n)])
        ok = ~np.isnan(fmin) & keep
        vm = ok & (np.abs(rvs - rv_now) <= 0.25 * rv_now)
        return fmin, fmax, fend, ok, vm
    fmin, fmax, fend, ok, vm = table(H)
    print(f"{label}: windows {ok.sum()} (volatility-matched {vm.sum()}), horizon {H} sessions")
    out = []
    for L in LV:
        d = L / last - 1
        hit = (fmin / v - 1 <= d) if d < 0 else (fmax / v - 1 >= d)
        print(f"  touch {L:.2f} ({d:+.2%}): unconditional {hit[ok].mean():.1%} | volatility-matched {hit[vm].mean():.1%}")
        out.append((f"touch {L:.2f}", hit[ok].mean(), hit[vm].mean(), L, "touch", H))
    if at:
        h2, L2 = at; fmin, fmax, fend, ok, vm = table(h2); d = L2 / last - 1
        hit = (fend / v - 1 >= d)   # QUB-01 form: the close at h2 is AT OR ABOVE the level
        print(f"  close at session {h2} >= {L2:.2f} ({d:+.2%}): unconditional {hit[ok].mean():.1%} | volatility-matched {hit[vm].mean():.1%} (windows {ok.sum()}, matched {vm.sum()})")
        out.append((f"close at session {h2} >= {L2:.2f}", hit[ok].mean(), hit[vm].mean(), L2, "close", h2))
    return out

def model_touch(S, L, h, sig):
    """Driftless lognormal (price a martingale), barrier shifted per Broadie-Glasserman-Kou for daily-close monitoring."""
    T = h / 252; nu = -0.5 * sig * sig; sh = 0.5826 * sig * math.sqrt(1 / 252)
    if L < S:
        b = math.log(L / S) - sh
        return N((b - nu * T) / (sig * math.sqrt(T))) + math.exp(2 * nu * b / sig ** 2) * N((b + nu * T) / (sig * math.sqrt(T)))
    u = math.log(L / S) + sh
    return N((-u + nu * T) / (sig * math.sqrt(T))) + math.exp(2 * nu * u / sig ** 2) * N((-u - nu * T) / (sig * math.sqrt(T)))

def model_close_above(S, L, h, sig):
    T = h / 252
    return N((math.log(S / L) - 0.5 * sig * sig * T) / (sig * math.sqrt(T)))

q = load("QQQ"); last, ld = q.iloc[-1], q.index[-1]
rv_now = (q.pct_change().rolling(21).std() * np.sqrt(252) * 100).iloc[-1]
print(f"QQQ settled close {last:.2f} on {ld.date()}; 21-session realized volatility {rv_now:.1f}% (annualized)")
lines = rates(q, "2004-01-01", False, last, rv_now, "ANCHOR QQQ since 2004")
n = load("NDX"); n_rv = (n.pct_change().rolling(21).std() * np.sqrt(252) * 100).iloc[-1]
rates(n, "1987-01-01", True, last, rv_now, f"CHECK ^NDX since 1987 ex 1999-2003 (distances from QQQ's close; NDX's own 21-session vol {n_rv:.1f}%)")

# THESIS.md § 2 anchor rule v1 (Will 2026-12-07 15:11 ET, "ok ay go with 1"): anchor = simple average of three views
vx = load("VXN")
if vx.index[-1] != ld:
    sys.exit(f"STOP: ^VXN last bar {vx.index[-1].date()} is not the QQQ base date {ld.date()}; no blend printed")
sig = float(vx.iloc[-1]) / 100
def rnd(p):
    p *= 100
    return f"{round(p):.0f}%" if p < 20 else f"{5 * round(p / 5):.0f}%"
print(f"\nANCHOR v1 = mean(unconditional, volatility-matched, model at ^VXN {sig*100:.2f} on {ld.date()}); model = driftless lognormal, Broadie-Glasserman-Kou daily-close correction")
for name, un, vm, L, kind, h in lines:
    mo = model_touch(last, L, h, sig) if kind == "touch" else model_close_above(last, L, h, sig)
    b = (un + vm + mo) / 3
    print(f"  {name}: unconditional {un:.1%} | matched {vm:.1%} | model {mo:.1%} -> anchor {b:.1%} (rounded {rnd(b)})")
