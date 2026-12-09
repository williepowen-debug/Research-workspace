#!/usr/bin/env python3
"""Overnight R1 Q-A measures 2 (short interest) and 4 (short-sale share of volume), from files the A5 copy wrote here.
Run (repo root): .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-09_R1_positioning-census/scripts/qa_measures_2_4.py"""
import pathlib, pandas as pd
H = pathlib.Path(__file__).resolve().parents[1]
SH = 691.90e6  # 12/07 shares, Invesco TNA / NAV (QA_measures_1_3.txt)
si = pd.read_csv(H / "short_interest_QQQ.csv"); s = si.currentShortPositionQuantity; L = si.iloc[-1]
p = lambda x, v: 100 * (x < v).mean()
print(f"2. SHORT INTEREST: {len(si)} settlements {si.settlementDate.iloc[0]}..{L.settlementDate}")
for _, x in si.tail(6).iterrows(): print(f"   {x.settlementDate}: {x.currentShortPositionQuantity/1e6:.1f}M short, days to cover {x.daysToCoverQuantity}")
print(f"   latest {L.currentShortPositionQuantity/1e6:.1f}M = {L.currentShortPositionQuantity/SH:.1%} of shares (denominator: 12/07 issuer shares 691.9M; settlement {L.settlementDate})")
print(f"   percentile of shares short: {p(s, L.currentShortPositionQuantity):.0f}th; of days to cover {L.daysToCoverQuantity}: {p(si.daysToCoverQuantity, L.daysToCoverQuantity):.0f}th; max {s.max()/1e6:.1f}M on {si.settlementDate[s.idxmax()]}")
pk = si[si.settlementDate <= "2026-10-06"].iloc[-1]
print(f"   over the correction: {pk.settlementDate} {pk.currentShortPositionQuantity/1e6:.1f}M -> {L.settlementDate} {L.currentShortPositionQuantity/1e6:.1f}M ({L.currentShortPositionQuantity/pk.currentShortPositionQuantity-1:+.1%})")
v = pd.read_csv(H / "short_sale_volume_QQQ_daily.csv"); v["r20"] = v.short_volume_ratio_pct.rolling(20).mean()
yr = v.tail(253)
print(f"4. SHORT-SALE SHARE OF FINRA-REPORTED VOLUME (a flow, not a position): {len(v)} days {v.date.iloc[0]}..{v.date.iloc[-1]}; percentiles against the last {len(yr)} sessions (KREW's form)")
for _, x in v[v.date >= "2026-12-01"].iterrows():
    print(f"   {x.date}: {x.short_volume_ratio_pct:.1f}% ({p(yr.short_volume_ratio_pct, x.short_volume_ratio_pct):.0f}th)")
r = v.r20.iloc[-1]; print(f"   20-day mean {r:.1f}% ({p(yr.r20.dropna(), r):.0f}th of {yr.r20.notna().sum()}); one-year median {yr.short_volume_ratio_pct.median():.1f}%")
c = v[v.date >= "2026-10-06"]; print(f"   over the correction: mean {c.short_volume_ratio_pct.mean():.1f}% vs one-year mean {yr.short_volume_ratio_pct.mean():.1f}%")
# 2b. short interest as % of shares, at the 29 N-PORT quarter-ends (shares = N-PORT net assets / Invesco NAV; nearest settlement on or before)
import json, glob
C = H.parents[1]
nav = pd.Series({pd.Timestamp(r['date']): r['value'] for r in json.load(open(glob.glob(str(H/'inputs/invesco/*nav_history.json'))[0]))['lineChartData'][0]['data']}).sort_index()
na = pd.read_csv(C/'2026-12-02_A4_flows/net_assets_nport.csv', parse_dates=['period_end'])
si['d'] = pd.to_datetime(si.settlementDate); out = []
for _, r in na.iterrows():
    x = si[si.d <= r.period_end]
    if len(x) and len(nav[:r.period_end]): out.append((r.period_end.date(), x.currentShortPositionQuantity.iloc[-1] / (r.net_assets_usd / nav[:r.period_end].iloc[-1])))
o = pd.DataFrame(out, columns=['q', 'pct']); now = L.currentShortPositionQuantity / SH
print(f"2b. short interest % of shares at {len(o)} quarter-ends {o.q.iloc[0]}..{o.q.iloc[-1]}: median {o.pct.median():.1%}, max {o.pct.max():.1%} ({o.q[o.pct.idxmax()]}); latest {now:.1%} sits at the {p(o.pct, now):.0f}th percentile (COARSE: quarter-end points only)")
