#!/usr/bin/env python3
"""KREW Q2, as defined in collection/QUESTIONS.md at commit 5ac027a5a5 (definition committed 2026-12-02 21:39 ET).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-02_Q2/run.py

IMPLEMENTATION CHOICES, written 2026-12-02 22:4x ET and committed BEFORE the first run (the commit of this file is the
receipt). The definition leaves these open; each is fixed here without reading any outcome:
 1. Prices: KRE regular-session closes, unadjusted (CHART_MARKS basis), collection/prices/KRE.csv (Yahoo; bars to 12/02).
 2. Turning-point low at session j: close[j] is the lowest close of sessions j-10..j+10. CONFIRMED only: usable on day i
    when j+10 <= i (no look-ahead). The chart ledger allows a provisional pivot; this study does not.
 3. Zone on day i: two or more confirmed pivot lows whose first anchor is within the prior 252 sessions, all within 1.5%
    of each other (highest/lowest <= 1.015). Zone low L = lowest anchor close, zone top U = highest.
    Held: no close below L from the first anchor through day i-1. If several zones qualify, use the one with the highest L.
 4. Retest on day i: L <= close[i] <= U * 1.01 (inside the zone or within 1% above its top; a close below L is a break).
 5. Decline: close[i] <= 0.92 * highest close of sessions i-63..i-1.
 6. Participation on day i: share of KRE's 2026-12-01 members (State Street file, 167 banks; 170 ticker files, STEL empty)
    whose close that day is above their own 50-session simple average of unadjusted closes (average includes the day).
    Counted over members with a close that day and at least 50 sessions of history. The 12/01 list is applied backwards
    to every date (survivorship: failed or merged banks are missing; banks not then in the index are present).
    Arms: LOW <= 20%; HIGH >= 50%; MID between (reported, not graded). Days with fewer than 100 members counted: excluded.
 7. Outcome within 21 sessions after day i, whichever comes first: DOWN = a close <= 0.95 * L; UP = a close >= 1.05 *
    close[i]; NEITHER. Same session hitting both is impossible on closes (one close, two thresholds on opposite sides).
    Also the 21-session close-to-close return.
 8. DRIFT: every eligible day, DOWN = a close <= 0.95 * close[i], UP = a close >= 1.05 * close[i], first wins. Note: a
    retest's DOWN line sits 5.0% to about 7.6% below its close, so it is slightly harder to reach than DRIFT's.
    ALL-RETESTS: every retest regardless of participation.
 9. Episodes: first qualifying day, then nothing for 20 sessions (Q1's rule). n quoted = episodes; days printed beside.
    Eligible days: from the first day participation exists (50 sessions after 2016-01-04) to 21 sessions before the last bar.
10. Pre-stated reading (Q1's convention): participation is INFORMATIVE only if the DOWN-first rate of LOW differs from
    HIGH by 15 points or more AND each arm has at least 8 episodes; otherwise TESTED, NO EDGE, or TOO FEW TO SAY with
    the counts. Comparison with DRIFT is reported either way. Today's case is in no outcome count.
"""
import pathlib, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists()); C = ROOT / "AGENTS/KREW/collection"
c = pd.read_csv(C / "prices/KRE.csv", index_col=0, parse_dates=True).Close.astype(float).dropna()
c = c[~c.index.duplicated(keep="last")]
# participation
P = C / "relationships/2026-12-02/constituents"
h = pd.read_csv(C / "2026-12-02_holdings/holdings_2026-12-01.csv", dtype=str)
tick = sorted(t for t in h.Ticker.dropna() if t != "-" and (P / f"{t}.csv").exists())
cl = {}
for t in tick:
    s = pd.read_csv(P / f"{t}.csv", index_col=0, parse_dates=True).Close.astype(float).dropna()
    if len(s): cl[t] = s[~s.index.duplicated(keep="last")]
M = pd.DataFrame(cl).reindex(c.index)
avg = M.rolling(50, min_periods=50).mean()
valid = avg.notna() & M.notna()
above = (M > avg) & valid
nmem = valid.sum(axis=1); part = (above.sum(axis=1) / nmem * 100).where(nmem >= 100)
# pivots, zones, retests
v = c.values; n = len(v); idx = c.index
piv = np.array([j >= 10 and j + 10 < n and v[j] == v[j - 10:j + 11].min() for j in range(n)])
hi63 = c.shift(1).rolling(63).max().values
first = int(np.flatnonzero(part.notna().values)[0]); last_ok = n - 1 - 21
retest = np.zeros(n, bool); zlow = np.full(n, np.nan); ztop = np.full(n, np.nan)
for i in range(first, n):
    P_ = [j for j in np.flatnonzero(piv[max(0, i - 252):i - 9]) + max(0, i - 252) if j + 10 <= i]
    best = None
    for a in range(len(P_)):
        for b in range(a + 1, len(P_)):
            grp = [P_[a], P_[b]]; L = min(v[grp]); U = max(v[grp])
            if U / L > 1.015: continue
            if v[P_[a]:i].min() < L: continue
            if not (L <= v[i] <= U * 1.01): continue
            if best is None or L > best[0]: best = (L, U)
    if best: retest[i] = True; zlow[i], ztop[i] = best
dec = v <= 0.92 * hi63
sit = retest & dec
def outcome(i, down, up):
    w = v[i + 1:i + 22]
    for x in w:
        if x <= down: return "DOWN"
        if x >= up: return "UP"
    return "NEITHER"
def episodes(mask):
    days = [i for i in np.flatnonzero(mask) if first <= i <= last_ok]; ep = []; nxt = -1
    for i in days:
        if i >= nxt: ep.append(i); nxt = i + 21
    return days, ep
def arm(name, mask, zone=True):
    days, ep = episodes(mask)
    res = [outcome(i, 0.95 * zlow[i] if zone else 0.95 * v[i], 1.05 * v[i]) for i in ep]
    ret = [(v[i + 21] / v[i] - 1) * 100 for i in ep]
    k = len(ep); f = lambda s: round(100 * res.count(s) / k, 1) if k else None
    return {"arm": name, "days": len(days), "episodes": k, "down_first_pct": f("DOWN"), "up_first_pct": f("UP"), "neither_pct": f("NEITHER"),
            "ret21_median": round(float(np.median(ret)), 2) if k else None, "ret21_mean": round(float(np.mean(ret)), 2) if k else None}, \
           [(idx[i].date().isoformat(), round(part.iloc[i], 1), res[q], round(ret[q], 2)) for q, i in enumerate(ep)]
pv = part.values
arms = [("LOW participation <=20%", sit & (pv <= 20)), ("MID 20-50% (not graded)", sit & (pv > 20) & (pv < 50)),
        ("HIGH participation >=50%", sit & (pv >= 50)), ("ALL RETESTS (8% decline)", sit & ~np.isnan(pv))]
rows, eps = [], {}
for nm, m in arms:
    r_, e = arm(nm, m); rows.append(r_); eps[nm] = e
dd = np.zeros(n, bool); dd[first:last_ok + 1] = True; dd &= ~np.isnan(pv)
dres = [outcome(i, 0.95 * v[i], 1.05 * v[i]) for i in np.flatnonzero(dd)]; dret = [(v[i + 21] / v[i] - 1) * 100 for i in np.flatnonzero(dd)]
k = len(dres); rows.append({"arm": "DRIFT (every day, 5%/5% from the close, not de-clustered)", "days": k, "episodes": k,
    "down_first_pct": round(100 * dres.count("DOWN") / k, 1), "up_first_pct": round(100 * dres.count("UP") / k, 1), "neither_pct": round(100 * dres.count("NEITHER") / k, 1),
    "ret21_median": round(float(np.median(dret)), 2), "ret21_mean": round(float(np.mean(dret)), 2)})
T = pd.DataFrame(rows); T.to_csv(D / "results.csv", index=False)
out = [f"KRE bars {idx[first].date()} to {idx[-1].date()}; last eligible day {idx[last_ok].date()}; members with files {len(cl)}", T.to_string(index=False), ""]
for nm, e in eps.items(): out.append(f"{nm} episodes (date, participation %, outcome, 21-session return %): {e}")
t = n - 1
out.append(f"today's state ({idx[t].date()}): close {v[t]:.2f}; participation {pv[t]:.1f}% of {int(nmem.iloc[t])}; decline vs 63-session high {(v[t]/hi63[t]-1)*100:.1f}%; "
           f"confirmed-pivot retest {bool(retest[t])} (zone {zlow[t]}-{ztop[t]}); note the 11/20 anchor is provisional until 10 sessions pass")
lo, hi = rows[0], rows[2]
if lo["episodes"] >= 8 and hi["episodes"] >= 8:
    d = lo["down_first_pct"] - hi["down_first_pct"]; out.append(f"pre-stated reading: DOWN-first LOW minus HIGH {d:+.1f} points -> {'TESTED, INFORMATIVE' if abs(d) >= 15 else 'TESTED, NO EDGE'}")
else: out.append(f"pre-stated reading: TOO FEW TO SAY (LOW episodes {lo['episodes']}, HIGH episodes {hi['episodes']}; need 8 each)")
out.append("CAVEAT on every count: participation uses the 2026-12-01 membership applied backwards (survivorship); one vendor (Yahoo); forward windows of neighbouring episodes can overlap.")
(D / "RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
