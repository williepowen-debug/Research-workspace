#!/usr/bin/env python3
"""RED S83, CHG-RED-059 re-review. Read-only on AGENTS/OTTO/workbook/PANEL_10D.tsv. Run from the repo root.
Question (OTTO's): does the newer Santander deal's higher cumulative loss mean its better 60+ DQ at the same age is faster charge-off?
Test: compare the loss ADDED over the same ages with the move in the DQ gap, not only the level. Balances are implied, so ratios are estimates."""
L=[l.split("\t") for l in open("AGENTS/OTTO/workbook/PANEL_10D.tsv",encoding="utf-8").read().splitlines()]
h={c:i for i,c in enumerate(L[0])}
d={}
for c in L[1:]:
    if c[h["status"]]!="OK": continue
    f=lambda k: float(c[h[k]]) if c[h[k]] not in("","-") else None
    d.setdefault(c[h["deal"]],{})[int(c[h["months_seasoned"]])]=(c[h["collection_period"]][:7],f("dq_60plus_pct"),f("cnl_pct"),None,f("anl_pct"))
if __name__=="__main__":
    for new,old in (("SDART 2024-1","SDART 2023-1"),("EART 2024-1","EART 2023-1"),("EART 2023-1","EART 2022-2")):
        ages=sorted(set(d[new])&set(d[old])); print(f"{new} vs {old}, ages {ages[0]}-{ages[-1]} (n={len(ages)})")
        for a in ages:
            n,o=d[new][a],d[old][a]
            s=f"  age {a} {o[0]}->{n[0]} DQ {n[1]:.2f}/{o[1]:.2f} {n[1]-o[1]:+.2f} | CNL {n[2]:.2f}/{o[2]:.2f} {n[2]-o[2]:+.2f}"
            print(s)
        a,b=ages[0],ages[-1]
        xn,xo=d[new][b][2]-d[new][a][2],d[old][b][2]-d[old][a][2]
        # Balance left, as a share of the original pool, IMPLIED from loss flow / annualized loss on current balance (not read from the exhibits).
        bal=lambda q,x: x/100/sum(d[q][k][4]/12/100 for k in ages[1:])
        bn,bo=bal(new,xn),bal(old,xo); g0,g1=d[new][a][1]-d[old][a][1],d[new][b][1]-d[old][b][1]
        print(f"  loss ADDED age {a} to {b}, pp of original: new {xn:+.2f}, old {xo:+.2f}, extra {xn-xo:+.2f}")
        print(f"  implied average balance left: new {100*bn:.0f}%, old {100*bo:.0f}% of original")
        print(f"  extra loss as pp of the new deal's current balance: {(xn-xo)/bn:+.2f}; DQ gap moved {g0:+.2f} -> {g1:+.2f} = {g1-g0:+.2f}")
        print(f"  level at age {b}, pp of original: CNL gap {d[new][b][2]-d[old][b][2]:+.2f} + DQ gap about {d[new][b][1]*bn-d[old][b][1]*bo:+.2f}\n")
