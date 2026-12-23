"""Context for the 12/23 5Y TIPS reopening, and what a clean 5Y TIPS sale has said about the next
2Y/5Y/7Y nominal auctions. Post-hoc context, not a registered test. Run from AGENTS/BOND/."""
import sys, statistics as st, datetime as dt
sys.path.insert(0, "monitors")
import grade_auction as g
r = g.load(); r = r[0] if isinstance(r, tuple) else r
t = sorted((x for x in r if x["tips"] and x["term"] == "5-Year"), key=lambda x: x["date"])
now, prior = t[-1], t[:-1]; w = prior[-12:]
print("n prior", len(prior), prior[0]["date"], "to", prior[-1]["date"])
for k in ("btc", "ind", "dir", "dlr"):
    v = [x[k] for x in w]; a = [x[k] for x in prior]; ro = [x[k] for x in prior if x["reopening"]]
    print(f"{k} {now[k]:.2f} | t12 med {st.median(v):.2f} min {min(v):.2f} max {max(v):.2f} below {sum(x<now[k] for x in v)}/12"
          f" | all below {sum(x<now[k] for x in a)}/{len(a)} | reopenings med {st.median(ro):.2f} n={len(ro)}")
print("stop", now["hy"], "prior max", max(float(x["hy"]) for x in prior))
for o, p in zip(t, t[1:]):
    if p["reopening"] and o["cusip"] == p["cusip"]:
        print("reopening minus original, indirect pp", p["date"], round(p["ind"] - o["ind"], 2))
def p15(v):
    v = sorted(v); i = .15 * (len(v) - 1); j = int(i); return v[j] + (i - j) * (v[min(j+1, len(v)-1)] - v[j])
nom = {T: sorted((x for x in r if not x["tips"] and x["term"] == T), key=lambda x: x["date"]) for T in ("2-Year", "5-Year", "7-Year")}
fires = {}
for T, L in nom.items():
    f = [(x["date"], x["ind"] < p15([y["ind"] for y in L[i-12:i]]), x["btc"] < min(y["btc"] for y in L[i-12:i])) for i, x in enumerate(L) if i >= 12]
    fires[T] = f
    print(T, "n", len(f), "indirect<trailing p15:", sum(x[1] for x in f), "cover<min:", sum(x[2] for x in f), "| last 6", f[-6:])
m = {}
for T, f in fires.items():
    for d, a, c in f: m.setdefault(d[:7], {})[T] = a
full = {k: v for k, v in m.items() if len(v) == 3}
print("months with all three", len(full), "no fire", sum(not any(v.values()) for v in full.values()))
for x in t[:-1]:
    d0 = dt.date.fromisoformat(x["date"]); nx = [(T, d, a) for T, f in fires.items() for d, a, c in f if 0 < (dt.date.fromisoformat(d) - d0).days <= 12]
    if nx: print("after 5Y TIPS", x["date"], round(x["ind"], 1), nx)
