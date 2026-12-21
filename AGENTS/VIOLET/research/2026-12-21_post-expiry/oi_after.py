#!/usr/bin/env python3
# Copied 2026-12-21 from ../2026-12-18_expiry-micron/oi_rolloff.py; only the spot inputs changed (12/21 vendor closes, SPX 7349.16, SPY 731.48).
"""Open interest by expiry for SPX (with SPXW) and SPY from the VENDOR chain (Yahoo).
Yahoo's OI is the prior night's clearing count. No dealer sign is assumed or computed:
open interest does not say who is long or short."""
import datetime as d, json, sys, warnings
from concurrent.futures import ThreadPoolExecutor
from zoneinfo import ZoneInfo
import yfinance as yf
warnings.filterwarnings("ignore")
E = ZoneInfo("America/New_York")
out = {"pull_et": d.datetime.now(E).isoformat(timespec="seconds")}
def one(a):
    t, e, spot, mult = a
    try:
        c = yf.Ticker(t).option_chain(e)
        co, po = c.calls.openInterest.fillna(0), c.puts.openInterest.fillna(0)
        near = lambda x, o: int(o[(x.strike / spot - 1).abs() <= .05].sum())
        soq = lambda x, o: int(o[~x.contractSymbol.str.startswith("SPXW")].sum())
        return e, int(co.sum()), int(po.sum()), near(c.calls, co), near(c.puts, po), soq(c.calls, co) + soq(c.puts, po), None
    except Exception as x:
        return e, 0, 0, 0, 0, 0, repr(x)[:80]
for t, spot in (("^SPX", 7349.16), ("SPY", 731.48)):
    exps = list(yf.Ticker(t).options)
    with ThreadPoolExecutor(4) as p:
        rows = list(p.map(one, [(t, e, spot, 100) for e in exps]))
    tot = sum(r[1] + r[2] for r in rows); near = sum(r[3] + r[4] for r in rows)
    out[t] = {"expiries": len(exps), "errors": [(r[0], r[6]) for r in rows if r[6]], "total_oi": tot, "near5_oi": near, "spot": spot, "rows": rows}
    print(t, "expiries", len(exps), "first", exps[:3], "total OI", f"{tot:,}", "notional $tn", round(tot * 100 * spot / 1e12, 2), "errors", out[t]["errors"])
    for r in sorted(rows, key=lambda r: -(r[1] + r[2]))[:9]:
        n = r[1] + r[2]
        print(f"  {r[0]} C {r[1]:>10,} P {r[2]:>10,} share {n/tot:6.1%} | within 5% of spot {r[3]+r[4]:>9,} share {(r[3]+r[4])/max(near,1):6.1%} | not SPXW {r[5]:,}")
json.dump(out, open(sys.argv[1], "w"), indent=0)
print(out["pull_et"])
