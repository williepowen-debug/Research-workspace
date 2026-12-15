#!/usr/bin/env python3
"""OTTO s062: same-deal YoY by tier, and same-age pairs on BOTH 60+ DQ and CNL.
Read-only on AGENTS/OTTO/workbook/PANEL_10D.tsv. Run from the repo root.
Pairing is RED's (CHG-RED-059): same issuer, same months_seasoned, 9-12 months apart."""
import collections
L=[l.split("\t") for l in open("AGENTS/OTTO/workbook/PANEL_10D.tsv",encoding="utf-8").read().splitlines()]
h={c:i for i,c in enumerate(L[0])}
d=collections.defaultdict(dict)
for c in L[1:]:
    if c[h["status"]]!="OK": continue
    f=lambda k: float(c[h[k]]) if c[h[k]] else None
    d[c[h["deal"]]][c[h["collection_period"]][:7]]=(int(c[h["months_seasoned"]]),f("dq_60plus_pct"),f("cnl_pct"),f("anl_pct"),c[h["tier"]],f("ext_rate_pct"))
ym=lambda s:int(s[:4])*12+int(s[5:7])
print("(1) same deal, same collection month, one year apart")
tot=w=0; by=collections.defaultdict(list)
for dl,o in d.items():
    for m in sorted(o):
        p=f"{int(m[:4])-1}{m[4:]}"
        if p in o:
            g=o[m][1]-o[p][1]; tot+=1; w+=g>0; by[(m,o[m][4])].append((dl,g))
print(f"  n={tot} worse={w}")
for k in sorted(by):
    print("  ",k,"mean %+.3f"%(sum(x[1] for x in by[k])/len(by[k]))," ".join("%s %+.2f"%x for x in by[k]))
print("(2) same issuer, same age, newer deal minus older: 60+ DQ | CNL | newer CNL / older CNL")
for a in d:
    for b in d:
        if a==b or a.split()[0]!=b.split()[0]: continue
        R=[]
        for m,x in d[a].items():
            for n,y in d[b].items():
                gap=ym(n)-ym(m)
                if x[0]==y[0] and 9<=gap<=12: R.append((x[0],m,n,y[1]-x[1],y[2]-x[2],y[2]/x[2],gap))
        if R:
            R.sort(); print(f"  {b} vs {a} (+{R[0][6]} months)")
            for r in R: print("    age %d %s->%s DQ %+.2f CNL %+.2f ratio %.3f"%r[:6])
