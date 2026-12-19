#!/usr/bin/env python3
"""Offline test of polymarket.py's prices-history repair (2026-12-19). Run: python3 scripts/test_history.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import polymarket as pm
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)
DAY, NOW = 86400, 1_800_000_000            # 2027-01-15T08:00Z
calls = []
def full(tok, a, b):
    calls.append((a, b))
    return [{"timestamp": t, "price": t / 2e9} for t in range(a, b + 1, DAY // 2)]
s = pm.clob_history("t", now=NOW, fetch=full, pause=0)
check("no window over 15 days, 7 calls", len(calls) == 7 and max(b - a for a, b in calls) <= 15 * DAY)
check("windows join with no hole and end now", all(x[1] == y[0] for x, y in zip(calls, calls[1:])) and calls[-1][1] == NOW)
check("one row per UTC date, ordered, final row = latest price", len(s) == len({d for d, _ in s}) and s == sorted(s) and s[-1] == ("2027-01-15", NOW / 2e9))
# NOW is 08:00Z and the fixture steps 12h from there, so each earlier day has points at 08:00Z and 20:00Z.
check("earlier days carry the day's FIRST price", s[-2] == ("2027-01-14", (NOW - DAY) / 2e9))
check("reaches 90 days back", pm._val_days_ago(s, 90) is not None)
new = pm.clob_history("t", now=NOW, fetch=lambda t, a, b: full(t, a, b) if b == NOW else [], pause=0)
check("market younger than the window: empty early windows allowed", 14 <= len(new) <= 16)
def raises(f):
    try: pm.clob_history("t", now=NOW, fetch=f, pause=0)
    except Exception: return True
    return False
def gone(t, a, b): raise RuntimeError("410")
check("410 raises", raises(gone)); check("wholly empty raises", raises(lambda t, a, b: []))
old = [("m","M","2025-09-30","0.44"), ("m","M","2026-11-26","0.02"), ("e","E","2026-11-26","0.9"), ("gone","G","2026-08-01","0.1")]
fresh = [("m","M","2026-11-26","0.03"), ("m","M","2026-12-19","0.01"), ("e","E","2026-12-19","0.4")]
m = pm.merge_history(old, fresh, {"e"})
check("merge keeps old dates, new wins, retired slug kept", ("m","M","2025-09-30","0.44") in m and ("m","M","2026-11-26","0.03") in m and ("gone","G","2026-08-01","0.1") in m and len([r for r in m if r[0]=="m"]) == 3)
check("event pin replaced whole, never spliced", [r for r in m if r[0] == "e"] == [("e","E","2026-12-19","0.4")])
check("event pin that failed to fetch keeps its old rows", ("e","E","2026-11-26","0.9") in pm.merge_history(old, [r for r in fresh if r[0] != "e"], {"e"}))
print("ALL PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
