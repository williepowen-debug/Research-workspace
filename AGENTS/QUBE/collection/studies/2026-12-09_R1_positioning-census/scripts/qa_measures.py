#!/usr/bin/env python3
"""Overnight R1 Q-A: QQQ positioning measures 1 and 3 (share count; put open interest and put volume).
Run (repo root): .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-09_R1_positioning-census/scripts/qa_measures.py
Definitions: ../README.md (committed 1848527c27 before this script existed). Reads saved files only."""
import json, glob, re, pathlib, pandas as pd, numpy as np
H = pathlib.Path(__file__).resolve().parents[1]; C = H.parents[1]
q = pd.read_csv(C / "prices/QQQ.csv", index_col=0, parse_dates=True).Close
w = q.iloc[-252:]; pk = w.idxmax()
print(f"CORRECTION: 252-session high close {w.max():.2f} on {pk.date()}; 12/08 close {q.iloc[-1]:.2f} ({q.iloc[-1]/w.max()-1:+.2%}); low close since {q.loc[pk:].min():.2f} on {q.loc[pk:].idxmin().date()}")
# 1. share count = total net assets / NAV (same effective date)
nav = {pd.Timestamp(r['date']): r['value'] for r in json.load(open(glob.glob(str(H/'inputs/invesco/*nav_history.json'))[0]))['lineChartData'][0]['data']}
nav = pd.Series(nav).sort_index()
pts = []
for f in [C/'liquidity/sources/20261203T1432Z_invesco_QQQ_funddetails.json'] + sorted(glob.glob(str(H/'inputs/invesco/*funddetails.json'))):
    d = json.load(open(f)); t = pd.Timestamp(d['shareclassTotalNetAssetsEffectiveDate']); a = d['shareclassTotalNetAssets']
    pts.append((t, a, nav[t], a / nav[t])); print(f"  shares {t.date()}: TNA ${a/1e9:,.2f}B / NAV {nav[t]:.4f} = {a/nav[t]/1e6:,.2f}M  ({pathlib.Path(f).name})")
ch = pts[-1][3] / pts[0][3] - 1
print(f"1. SHARE COUNT {pts[0][0].date()} -> {pts[-1][0].date()}: {ch:+.2%} ({(pts[-1][3]-pts[0][3])/1e6:+,.2f}M shares; about ${(pts[-1][3]-pts[0][3])*pts[-1][2]/1e9:+,.2f}B at NAV)")
na = pd.read_csv(C/'2026-12-02_A4_flows/net_assets_nport.csv', parse_dates=['period_end'])
qs = []
for _, r in na.iterrows():
    n = nav[:r.period_end]
    if len(n): qs.append((r.period_end.date(), r.net_assets_usd / n.iloc[-1]))
qs = pd.DataFrame(qs, columns=['quarter_end', 'shares']); last = pts[-1][3]
print(f"   level vs {len(qs)} N-PORT quarter-ends {qs.quarter_end.iloc[0]}..{qs.quarter_end.iloc[-1]} (net assets / NAV): {(qs.shares < last).mean()*100:.0f}th percentile; quarter-end max {qs.shares.max()/1e6:,.1f}M ({qs.quarter_end[qs.shares.idxmax()]}), 2026-09-30 {qs.shares.iloc[-1]/1e6:,.1f}M. COARSE: 29 points, quarter-ends only")
q930 = qs.shares.iloc[-1]
print(f"   since the last quarter-end before the correction (2026-09-30, {q930/1e6:,.1f}M) to {pts[-1][0].date()}: {last/q930-1:+.2%} ({(last-q930)/1e6:+,.1f}M shares, about ${(last-q930)*pts[-1][2]/1e9:+,.1f}B at the 12/07 NAV): net CREATIONS through the correction")
print("   cross-check: Yahoo sharesOutstanding read 2026-12-02 was 393.1M (A4 summary.txt); it disagrees with the issuer's own assets/NAV by ~43% and is not used")
mf = pd.read_csv(C/'2026-12-02_A4_flows/monthly_flows_nport.csv')
print(f"   newest monthly N-PORT: {mf.month.iloc[-1]} net creation ${mf.net_creation.iloc[-1]/1e9:+,.2f}B (before the correction; Oct-Nov file about end of Feb 2027)")
# 3. put open interest (Yahoo chain, prior-session OCC vintage) from QUBE's snapshots
print("3. PUT OPEN INTEREST (QUBE snapshots; OI is the prior session's OCC figure; weekly expiries roll off, so totals are not a pure flow)")
rows = []
for s in sorted(glob.glob(str(C/'options/2026-12-*_*/summary.txt'))):
    ln = next((l for l in open(s) if l.startswith('OPEN INT')), '')
    m = re.search(r'calls ([\d,]+)\s+puts ([\d,]+).*?put/call ([\d.]+)', ln)
    if m: rows.append((pathlib.Path(s).parent.name, int(m[1].replace(',', '')), int(m[2].replace(',', '')), float(m[3])))
for r in rows: print(f"   {r[0]}: calls {r[1]:,} puts {r[2]:,} put/call {r[3]}")
print(f"   first -> last: puts {rows[-1][2]-rows[0][2]:+,} ({rows[-1][2]/rows[0][2]-1:+.1%}); put/call {rows[0][3]} -> {rows[-1][3]}. Percentile: UNKNOWN (no OI history before 2026-12-02)")
o = pd.read_csv(sorted(glob.glob(str(C/'options/occ_history_*/qqq_options_volume_daily_occ.csv')))[-1], parse_dates=['date']).set_index('date')
o['pc20'] = o.put.rolling(20).sum() / o.call.rolling(20).sum(); o['put20'] = o.put.rolling(20).mean()
def pct(s, v): s = s.dropna(); return 100 * (s <= v).mean(), len(s)
L = o.iloc[-1]
print(f"3b. PUT VOLUME (OCC side-count, a flow; history {o.index[0].date()}..{o.index[-1].date()}, n={len(o)})")
print(f"   12/08 put/call volume {L.pc_ratio:.2f}: {pct(o.pc_ratio, L.pc_ratio)[0]:.0f}th pctile; 20-day put/call {L.pc20:.2f}: {pct(o.pc20, L.pc20)[0]:.0f}th (n {pct(o.pc20, L.pc20)[1]}); 20-day mean put volume {L.put20/1e6:.2f}M: {pct(o.put20, L.put20)[0]:.0f}th")
c = o.loc[pk:]
print(f"   over the correction ({pk.date()}..): mean put/call {c.put.sum()/c.call.sum():.2f} vs whole history {o.put.sum()/o.call.sum():.2f}; max daily put volume {c.put.max()/1e6:.2f}M on {c.put.idxmax().date()} = {pct(o.put, c.put.max())[0]:.0f}th pctile of all days")
