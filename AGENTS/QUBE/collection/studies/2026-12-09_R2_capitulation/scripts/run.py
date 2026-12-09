#!/usr/bin/env python3
"""Overnight R2 Q-E: capitulation signs at QQQ correction lows. Definition ../README.md (11de11bd0d). Reads R1's saved inputs.
Run (repo root): .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-09_R2_capitulation/scripts/run.py"""
import json, glob, pathlib, pandas as pd, numpy as np
H = pathlib.Path(__file__).resolve().parents[1]; R1 = H.parent / "2026-12-09_R1_positioning-census"; C = H.parents[1]
q = pd.read_csv(R1 / "inputs/QQQ.csv", index_col=0, parse_dates=True).Close
si = pd.read_csv(R1 / "short_interest_QQQ.csv", parse_dates=["settlementDate"]).set_index("settlementDate").currentShortPositionQuantity
nav = pd.Series({pd.Timestamp(r['date']): r['value'] for r in json.load(open(glob.glob(str(R1/'inputs/invesco/*nav_history.json'))[0]))['lineChartData'][0]['data']}).sort_index()
na = pd.read_csv(C/'2026-12-02_A4_flows/net_assets_nport.csv', parse_dates=['period_end']).set_index('period_end').net_assets_usd
sh = pd.Series({d: a / nav[:d].iloc[-1] for d, a in na.items()})
mf = pd.read_csv(C/'2026-12-02_A4_flows/monthly_flows_nport.csv'); mf['m'] = pd.PeriodIndex(mf.month, freq='M'); mf = mf.set_index('m').net_creation
# episodes: ATH close to lowest close before the next new ATH, depth >= 10%
eps = []; hi = q.iloc[0]; hd = q.index[0]; lo = hi; ld = hd
for d, v in q.items():
    if v > hi:
        if lo / hi - 1 <= -0.10: eps.append((hd, hi, ld, lo))
        hi, hd, lo, ld = v, d, v, d
    elif v < lo: lo, ld = v, d
cur = (hd, hi, ld, lo)
def on_or_before(s, d): x = s[:d]; return (x.index[-1], x.iloc[-1]) if len(x) else (None, np.nan)
def row(pk, lowd):
    s0d, s0 = on_or_before(si, pk); s1d, s1 = on_or_before(si, lowd)
    q0d, sh0 = on_or_before(sh, pk); q1d, sh1 = on_or_before(sh, lowd)
    p0 = s0 / sh0 if not np.isnan(sh0) else np.nan; p1 = s1 / sh1 if not np.isnan(sh1) else np.nan
    m0, m1 = pd.Period(pk, 'M'), pd.Period(lowd, 'M')
    fl = mf[(mf.index >= m0) & (mf.index <= m1)]
    flow = fl.sum() if len(fl) and m0 >= mf.index[0] and m1 <= mf.index[-1] else np.nan
    na0 = on_or_before(na, pk)[1]
    return dict(si0=s0, si1=s1, p0=p0, p1=p1, flow=flow, flowpct=flow / na0 if not np.isnan(flow) else np.nan, s0d=s0d, s1d=s1d)
print(f"QQQ correction episodes (ATH close -> lowest close before next ATH, >=10%), peak on/after 2017-12-29; current episode placed separately")
print(f"{'peak':10} {'low':10} {'depth':>7} {'SI peak->low (M)':>18} {'SI % of fund':>16} {'net flow peak..low month':>26}  capitulation sign?")
n = 0; signs = []
for pk, h, lowd, l in eps:
    if pk < pd.Timestamp("2017-12-29"): continue
    r = row(pk, lowd); n += 1
    pp = "UNKNOWN" if np.isnan(r['p0']) or np.isnan(r['p1']) else f"{r['p0']:.1%} -> {r['p1']:.1%}"
    ff = "UNKNOWN" if np.isnan(r['flow']) else f"${r['flow']/1e9:+.1f}B ({r['flowpct']:+.1%})"
    a = None if np.isnan(r["p0"]) or np.isnan(r["p1"]) else bool(r["p1"] - r["p0"] > 0.01)
    b = None if np.isnan(r["flow"]) else bool(r["flow"] < 0)
    sign = "UNKNOWN" if a is None and b is None else ("YES" if (a or b) else ("NO" if (a is False and b is False) else "NO on the readable leg"))
    signs.append(sign)
    if pk.year == 2026 and pk.month == 6: ff += " ⚠️ incl. UNVERIFIED July 2026 creations (A4)"
    print(f"{pk.date()} {lowd.date()} {l/h-1:+7.1%} {r['si0']/1e6:7.1f} -> {r['si1']/1e6:5.1f} ({r['si1']/r['si0']-1:+.0%}) {pp:>16} {ff:>26}  {sign}  [SI rose >1pt: {a}; redemptions: {b}]")
print(f"cases: {n}; signs: " + ", ".join(f"{k} {signs.count(k)}" for k in sorted(set(signs))))
print(f"\nCURRENT: peak {cur[0].date()} {cur[1]:.2f}; low close so far {cur[2].date()} {cur[3]:.2f} ({cur[3]/cur[1]-1:+.1%})")
for lbl, d in (("at the 11/20 low", pd.Timestamp("2026-11-20")), ("at 12/08", pd.Timestamp("2026-12-08"))):
    s0d, s0 = on_or_before(si, cur[0]); s1d, s1 = on_or_before(si, d)
    print(f"  {lbl}: short interest {s0d.date()} {s0/1e6:.1f}M ({s0/sh.iloc[-1]:.1%} of 9/30 shares) -> {s1d.date()} {s1/1e6:.1f}M ({s1/sh.iloc[-1]:.1%} of 9/30 shares; {s1/691.90e6:.1%} of 12/07 issuer shares)")
print("  shares: 9/30 quarter-end 674.6M -> 12/07 issuer 691.9M (+2.56%, net CREATIONS); at 11/20: UNKNOWN (no daily share count)")
