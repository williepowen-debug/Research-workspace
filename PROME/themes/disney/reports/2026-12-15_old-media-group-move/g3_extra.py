"""Post-hoc additions (written AFTER g2 results were seen; labelled as such in REPORT.md).
Usage: /home/willi/Research-workspace/.venv/bin/python g3_extra.py <dir>
1. SKYD (Paramount Skydance history under its new ticker) and VSNT (Versant) returns.
2. Disney's 10-06 to 12-14 return split: results days, other days over 3%, the rest.
3. Average pairwise correlation among basket members (excess over RSP): long, pre, episode.
4. Basket B1 excess over SPY and RSP with known company-event days removed member by member,
   and with the common day 2026-11-04 (day after the midterm elections) removed.
5. Disney and basket excess over XLP (consumer staples) and RSP for the episode, by leg."""
import sys, itertools
import numpy as np, pandas as pd
d = sys.argv[1] if len(sys.argv) > 1 else "."
px = pd.read_csv(f"{d}/raw_g1_closes.csv", index_col=0, parse_dates=True).dropna(how="all")
r = px.pct_change(); B0, E0, E1, P0, P1 = "2026-10-06", "2026-10-07", "2026-12-14", "2026-07-02", "2026-10-06"
ep = r.loc[E0:E1]
out = []
def p(*a): s = " ".join(str(x) for x in a); print(s); out.append(s)
p("## 1. SKYD and VSNT")
for t in ["SKYD", "VSNT"]:
    p(t, "10-06 to 12-14 %.1f%%" % (100*(px.loc[E1, t]/px.loc[B0, t]-1)),
      "| 07-01 to 10-06 %.1f%%" % (100*(px.loc[P1, t]/px.loc["2026-07-01", t]-1)),
      "| top days:", "; ".join(f"{i.strftime('%m-%d')} {100*v:+.1f}" for i, v in ep[t].reindex(ep[t].abs().sort_values(ascending=False).index[:5]).items()))
p("## 2. Disney split, 10-06 to 12-14")
dis = np.log1p(ep["DIS"]); spy = np.log1p(ep["SPY"]); rsp = np.log1p(ep["RSP"])
res = pd.to_datetime(["2026-11-17", "2026-11-18"])
big = dis[(ep["DIS"].abs() > 0.03) & ~dis.index.isin(res)].index
rest = dis.index.difference(res).difference(big)
for lab, idx in [("results days 11-17 and 11-18", res), ("other days over 3%: " + ",".join(i.strftime('%m-%d') for i in big), big), ("the other %d days" % len(rest), rest), ("whole", dis.index)]:
    p(f"{lab}: DIS {100*dis[idx].sum():+.1f} log pts | over SPY {100*(dis[idx]-spy[idx]).sum():+.1f} | over RSP {100*(dis[idx]-rsp[idx]).sum():+.1f}")
p("DIS days over +2%:", "; ".join(f"{i.strftime('%m-%d')} {100*v:+.1f}" for i, v in ep['DIS'][ep['DIS'] > 0.02].items()))
p("DIS days below -2%:", "; ".join(f"{i.strftime('%m-%d')} {100*v:+.1f}" for i, v in ep['DIS'][ep['DIS'] < -0.02].items()))
p("## 3. Average pairwise correlation, daily excess over RSP")
B1 = ["CMCSA","CHTR","FOXA","NWSA","NXST","SIRI","AMCX","TKO"]
xr = r.sub(r["RSP"], axis=0)
for lab, a0, a1 in [("long 2024-01-03 to 2026-10-06", "2024-01-03", P1), ("pre 07-02 to 10-06", P0, P1), ("episode 10-07 to 12-14", E0, E1)]:
    c = xr.loc[a0:a1, B1 + ["DIS"]].corr()
    pairs = [c.loc[a, b] for a, b in itertools.combinations(B1, 2)]
    p(f"{lab}: basket members mean pairwise {np.mean(pairs):.2f}; DIS with each member mean {c.loc['DIS', B1].mean():.2f}; "
      + ", ".join(f"{m} {c.loc['DIS', m]:.2f}" for m in B1))
p("## 4. Basket B1 excess with company-event days removed (post hoc)")
# member-specific event days found tonight (sources in REPORT.md); zeroed for that member only
ev = {"CMCSA": ["2026-10-22", "2026-12-07", "2026-12-08"], "CHTR": ["2026-11-06", "2026-11-10", "2026-12-07", "2026-12-08"],
      "FOXA": ["2026-11-02", "2026-11-03"], "NWSA": ["2026-11-05"]}
for bench in ["SPY", "RSP"]:
    x = ep[B1].sub(ep[bench], axis=0)
    base = x.mean(axis=1).sum()
    x2 = x.copy()
    for m, ds in ev.items():
        for dd in ds:
            if pd.Timestamp(dd) in x2.index: x2.loc[pd.Timestamp(dd), m] = 0.0
    no_ev = x2.mean(axis=1).sum()
    no_ev_no_1104 = x2.drop(pd.Timestamp("2026-11-04")).mean(axis=1).sum()
    only_1104 = x.loc["2026-11-04"].mean()
    p(f"over {bench}: basket excess sum {100*base:+.1f} pts | known company-event days removed {100*no_ev:+.1f} | also 11-04 removed {100*no_ev_no_1104:+.1f} | 11-04 alone {100*only_1104:+.1f}")
    xd = ep["DIS"] - ep[bench]
    p(f"   DIS over {bench}: {100*xd.sum():+.1f} | minus results days {100*xd.drop(res).sum():+.1f} | minus results days and 11-04 {100*xd.drop(res).drop(pd.Timestamp('2026-11-04')).sum():+.1f}")
p("## 5. Over XLP (consumer staples), by leg")
legs = [("10-06 to 11-13", "2026-10-07", "2026-11-13"), ("11-13 to 11-20", "2026-11-16", "2026-11-20"), ("11-20 to 12-14", "2026-11-23", E1), ("whole", E0, E1)]
for lab, a0, a1 in legs:
    g = lambda s: 100*((1+s.loc[a0:a1]).prod()-1)
    p(f"{lab}: DIS {g(ep['DIS']):+.1f}% | B1 {g(ep[B1].mean(axis=1)):+.1f}% | XLP {g(ep['XLP']):+.1f}% | RSP {g(ep['RSP']):+.1f}% | XLK {g(ep['XLK']):+.1f}% | SKYD {g(ep['SKYD']):+.1f}% | VSNT {g(ep['VSNT']):+.1f}% | NFLX {g(ep['NFLX']):+.1f}%")
# daily corr DIS with XLP, RSP, B1 excess? simple daily correlations in the episode and pre
for lab, a0, a1 in [("pre", P0, P1), ("episode", E0, E1)]:
    s = r.loc[a0:a1]; b = s[B1].mean(axis=1)
    p(f"{lab} raw daily corr: DIS-B1 {s['DIS'].corr(b):.2f} | DIS-RSP {s['DIS'].corr(s['RSP']):.2f} | DIS-XLP {s['DIS'].corr(s['XLP']):.2f} | B1-XLP {b.corr(s['XLP']):.2f} | B1-RSP {b.corr(s['RSP']):.2f}")
open(f"{d}/raw_g3_output.txt", "w").write("\n".join(out) + "\n")
