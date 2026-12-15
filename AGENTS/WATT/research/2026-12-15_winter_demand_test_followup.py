#!/usr/bin/env python3
"""KB-WATT-222 follow-up: the P1 demand limb in a winter with price stress (January-February 2025).
Same rules, hours and thirds as 2026-11-19_winter_demand_test.py (imported, not copied).
Run from repo root:  python3 AGENTS/WATT/research/2026-12-15_winter_demand_test_followup.py
"""
import importlib.util, json
from datetime import datetime, timedelta
sp = importlib.util.spec_from_file_location("w", "AGENTS/WATT/research/2026-11-19_winter_demand_test.py")
w = importlib.util.module_from_spec(sp); sp.loader.exec_module(w)
rows = [r for r in w.items("2026-12-15/dm2-rt-hrl-verified-2025-2026.json") if r["datetime_beginning_ept"] < "2025-03-01"]
p = w.ept_to_utc(rows)
dm = w.demand("2026-11-19/eia930-pjm-demand-dec2024-feb2025.json")
t = w.table("jan_feb_2025", p, dm, (200, 300, 500))["jan_feb_2025"]["HB"]
print("hours", t["n"], "limb met", t["D"], round(t["D_rate"] * 100, 1), "% on", t["days_with_D"], "of", t["days"], "days")
for k in (">=200", ">=300", ">=500"):
    print(k, "hours", t[k]["spike_hours"], "met", t[k]["with_D"], "| highest-load hours at same count catch", t[k]["abs_load_topk_spikes"])
for c in ("HB", "HE"):
    for th in (200, 300):
        print(c, th, "peak hours, high-load third:", w.conditional(p, dm, th, c)["high"])
for h, v in sorted(p.items(), key=lambda x: -x[1])[:4]:
    print(h.astimezone(w.EPT).strftime("%b %d %H:00"), round(v, 2), "limb HB/HE", w.limb(dm, h, "HB"), w.limb(dm, h, "HE"))
print("--- November 2026 morning load climb, EIA-930 (stamp convention ambiguous by one hour)")
d26 = w.demand("2026-11-19/eia930-pjm-demand-1021-1119-2026.json")
for day in range(9, 20):
    s = datetime(2026, 11, day, 0, tzinfo=w.EPT)
    if s.weekday() > 4: continue
    L = {h: d26.get((s + timedelta(hours=h)).astimezone(w.UTC)) for h in range(3, 11)}
    if None in L.values(): continue
    st = {h: L[h] - L[h - 1] for h in range(4, 11)}
    b = max(st, key=st.get)
    print(s.strftime("%a %b %d"), "04:00", int(L[4]), "08:00", int(L[8]), "climb", int(L[8] - L[4]), "largest one-hour step", int(st[b]), "into", b)
