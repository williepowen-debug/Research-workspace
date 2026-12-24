"""FR2004 as-of 12/16 context. Run from AGENTS/BOND/: python3 analysis/2026-12-24_dealer-print/derive.py
Live NY Fed file (one past week, 10/21, is revised), so the base rates are descriptive, not the grade.
Yield changes run from the FRED close on the release day (as-of + 8 days) over later sessions; windows overlap."""
import sys, json, datetime as dt, statistics as st
sys.path.insert(0, "monitors"); sys.path.insert(0, "../../FORGE/tools/market-data")
import fr2004_fetch as f, fetch
print("read", dt.datetime.now().astimezone().isoformat(timespec="seconds"))
sb = f.current_seriesbreak(dt.date.today())
s = {n: f.fetch(k, sb) for k, n in f.BUCKETS}
json.dump({"seriesbreak": sb, "values_bn": s}, open("analysis/2026-12-24_dealer-print/fr2004_live.json", "w"), indent=0)
ds = sorted(set.intersection(*map(set, s.values()))); T = {d: round(sum(s[n][d] for n in s), 3) for d in ds}
last = ds[-1]
print(last, {n: round(s[n][last], 3) for n in s}, "total", T[last], "chg", {n: round(s[n][last]-s[n][ds[-2]], 3) for n in s})
print("weeks", len(ds), "rank from top", sum(v > T[last] for v in T.values())+1, "last higher", [d for d in ds if T[d] > T[last]][-1], "record", max(T.values()), "gap", round(max(T.values())-T[last], 3))
for n in s: print(n, "rank", sum(v > s[n][last] for v in s[n].values())+1, "last higher", ([d for d in ds if s[n][d] > s[n][last]] or ["none"])[-1])
ch = [None]+[round(T[b]-T[a], 3) for a, b in zip(ds, ds[1:])]
two = [i for i in range(2, len(ds)) if ch[i] > 0 and ch[i-1] > 0]
nx = [ch[i+1] for i in two if i+1 < len(ds)]
print("two builds running: n", len(two), "third build next", sum(x > 0 for x in nx), "of", len(nx))
first = [i for i in two if not (ch[i-2] and ch[i-2] > 0)]
nx = [ch[i+1] for i in first if i+1 < len(ds)]
print("exactly the second build: n", len(first), "third next", sum(x > 0 for x in nx), "of", len(nx))
def fred(x): return sorted((o["date"], float(o["value"])) for o in fetch.fred_fetch(x, limit=20000) if "error" not in o and o["value"] not in (".", ""))
g = {k: fred(k) for k in ("DGS10", "DGS30")}
for k, v in g.items():
    dates = [d for d, _ in v]
    def fwd(i, h):
        rel = (dt.date.fromisoformat(ds[i])+dt.timedelta(8)).isoformat()
        j = next((n for n, d in enumerate(dates) if d >= rel), None)
        return None if j is None or j+h >= len(v) else round((v[j+h][1]-v[j][1])*100)
    for h in (10, 20):
        a = [x for x in (fwd(i, h) for i in first) if x is not None]; b = [x for x in (fwd(i, h) for i in range(2, len(ds))) if x is not None]
        print(k, h, "sessions after a second build: n", len(a), "median", st.median(a), "share up", round(sum(x > 0 for x in a)/len(a), 2), "| all weeks n", len(b), "median", st.median(b), "share up", round(sum(x > 0 for x in b)/len(b), 2))
for k in ("PDPOSGSC-G3L6", "PDPOSGSC-G6L7"):
    q = f.fetch(k, sb); print(k, [(d, round(q[d], 3)) for d in sorted(q)[-3:]])
for k in ("SOFR", "EFFR", "IORB", "BAMLH0A0HYM2", "BAMLH0A1HYBB", "BAMLH0A2HYB", "BAMLH0A3HYC", "BAMLC0A0CM", "VIXCLS", "WMTSECL1", "DGS10", "T5YIFR", "T10YIE"): print(k, fred(k)[-3:])
