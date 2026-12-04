"""Funding stress and KRE: runs RULES.md as written. Run from the repo root with -I:
   .venv/bin/python -I PROME/reports/2026-12-03_funding-stress-and-kre/run.py"""
import sys, math, statistics as st
sys.path.insert(0, "FORGE/tools/market-data")
import fetch, yfinance as yf, pandas as pd

def fred(sid):
    r = fetch.fred_fetch(sid, limit=3000)
    obs = r if isinstance(r, list) else (r.get("observations") or r.get("data") or [])
    s = {}
    for o in obs:
        d = o.get("date"); v = o.get("value")
        try: s[d] = float(v)
        except Exception: pass
    return pd.Series(s).sort_index()

sofr, iorb, srf = fred("SOFR"), fred("IORB"), fred("RPONTSYD")
px = yf.download(["KRE", "SPY"], start="2021-07-01", progress=False, auto_adjust=True)["Close"].dropna()
px.index = [d.strftime("%Y-%m-%d") for d in px.index]
days = [d for d in px.index if d >= "2021-07-29"]
spread = ((sofr - iorb) * 100).dropna()
print("ranges: SOFR", sofr.index[0], sofr.index[-1], "| IORB", iorb.index[0], iorb.index[-1], "| SRF", srf.index[0], srf.index[-1], "| px", days[0], days[-1], "n", len(days))
pos = {d: i for i, d in enumerate(px.index)}
def fwd(d, n, col=None):
    i = pos[d]
    if i + n >= len(px): return None
    a, b = px.iloc[i], px.iloc[i + n]
    k = b["KRE"] / a["KRE"] - 1; s = b["SPY"] / a["SPY"] - 1
    return (k - s) * 100 if col is None else k * 100
def back(d, n):
    i = pos[d]
    if i - n < 0: return None
    a, b = px.iloc[i - n], px.iloc[i]
    return ((b["KRE"] / a["KRE"] - 1) - (b["SPY"] / a["SPY"] - 1)) * 100
def month_end_near(d):
    i = pos[d]
    for j in range(max(0, i - 2), min(len(px), i + 3)):
        a = px.index[j]; b = px.index[j + 1] if j + 1 < len(px) else None
        if b and a[:7] != b[:7] and abs(j - i) <= 2: return True
    return False
def episodes(sig_days):
    out, last = [], None
    for d in days:
        if d in sig_days:
            if last is None or pos[d] - pos[last] > 10: out.append(d)
            last = d
    return out
base = {n: [fwd(d, n) for d in days if fwd(d, n) is not None] for n in (5, 20)}
baseK = {n: [fwd(d, n, 1) for d in days if fwd(d, n, 1) is not None] for n in (5, 20)}
def report(name, eps):
    print(f"\n== {name}: {len(eps)} episodes")
    rows = []
    for d in eps:
        i = pos[d]
        if i + 1 >= len(px): continue
        e = px.index[i + 1]
        rows.append((d, e, spread.get(d), srf.get(d), month_end_near(d), back(d, 5), fwd(e, 5), fwd(e, 20), fwd(e, 5, 1), fwd(e, 20, 1)))
    print("  start       entry       spread  SRF$B  m-end  rel-5before  rel+5   rel+20  KRE+5   KRE+20")
    f = lambda x: "   n/a" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:+6.2f}"
    for r in rows: print(f"  {r[0]}  {r[1]}  {f(r[2])}  {f(r[3])}  {'Y' if r[4] else 'N'}     {f(r[5])}      {f(r[6])}  {f(r[7])}  {f(r[8])}  {f(r[9])}")
    for label, idx, b in (("rel+5", 6, base[5]), ("rel+20", 7, base[20]), ("KRE+5", 8, baseK[5]), ("KRE+20", 9, baseK[20]), ("rel-5before", 5, None)):
        for sub, sel in (("all", rows), ("not month-end", [r for r in rows if not r[4]]), ("month-end", [r for r in rows if r[4]])):
            v = [r[idx] for r in sel if r[idx] is not None]
            if len(v) < 2: print(f"  {label:12s} {sub:14s} n={len(v)}"); continue
            m, med = st.mean(v), st.median(v); se = st.stdev(v) / math.sqrt(len(v))
            bm = st.mean(b) if b else 0.0
            print(f"  {label:12s} {sub:14s} n={len(v):2d} mean {m:+6.2f} median {med:+6.2f} share<0 {sum(x<0 for x in v)/len(v):.0%} | baseline mean {bm:+5.2f} | t {(m-bm)/se:+5.2f}" + ("  TOO FEW" if len(v) < 8 else ""))
print("baseline: rel+5 mean %+.2f median %+.2f share<0 %.0f%% | rel+20 mean %+.2f median %+.2f share<0 %.0f%% (n %d)" % (st.mean(base[5]), st.median(base[5]), 100*sum(x<0 for x in base[5])/len(base[5]), st.mean(base[20]), st.median(base[20]), 100*sum(x<0 for x in base[20])/len(base[20]), len(base[20])))
s1 = set(d for d in spread.index if spread[d] >= 10.0 - 1e-9)
s2 = set(d for d in srf.index if srf[d] >= 5.0)
print("signal days: S1", len(s1 & set(days)), "S2", len(s2 & set(days)))
report("S1 spread SOFR-IORB >= +10bp", episodes(s1))
report("S2 facility >= $5B", episodes(s2))
print("\n-- late 2025 detail (spread bp, SRF $B, KRE close):")
for d in px.index:
    if "2025-10-08" <= d <= "2025-12-05":
        print(f"  {d} spread {spread.get(d, float('nan')):+6.1f} SRF {srf.get(d, float('nan')):6.2f} KRE {px.loc[d,'KRE']:.2f}")
