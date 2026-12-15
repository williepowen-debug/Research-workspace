#!/usr/bin/env python3
"""Old panel (panel_before.tsv) against the rebuilt panel. Read-only. Run from AGENTS/OTTO."""
import collections, statistics as st
D="research/2026-12-15_santander-loss-reader/"
def load(p):
    L=[l.rstrip("\n").split("\t") for l in open(p)]
    return {(r[1],r[5]):dict(zip(L[0],r)) for r in L[1:]}, L[0]
a,h=load(D+"panel_before.tsv"); b,_=load("workbook/PANEL_10D.tsv")
assert a.keys()==b.keys()
ch=collections.Counter(); d=[]
for k in a:
    for c in h:
        if a[k][c]!=b[k][c]: ch[(k[0].split()[0],c)]+=1
    if k[0].startswith("SDART"): d.append((round(float(b[k]["cnl_pct"])-float(a[k]["cnl_pct"]),2),k))
print("cells changed by shelf and column:",dict(ch))
print("SDART rows",len(d),"changed",sum(x[0]!=0 for x in d),"all up",all(x[0]>0 for x in d),"min",min(d),"max",max(d),"mean %.3f median %.2f"%(st.mean(x[0] for x in d),st.median(x[0] for x in d)))
by=collections.defaultdict(list)
for k in b: 
    if k[0].startswith("SDART"): by[k[0]].append(k[1])
bad=[]; n=0
for dl,ps in by.items():
    ps.sort()
    for p,q in zip(ps,ps[1:]):
        n+=1; g=round(float(a[(dl,q)]["cnl_pct"])-float(b[(dl,p)]["cnl_pct"]),2)
        if abs(g)>0.005: bad.append((dl,p[:7],g))
print("A7: old opening(t+1) equals new closing(t) in",n-len(bad),"of",n,"; exceptions",bad)
print("same age, SDART 2024-1 minus 2023-1")
for m in range(29,36):
    r=[]
    for P in (a,b):
        x,y=[next(float(v["cnl_pct"]) for v in P.values() if v["deal"]==dl and v["months_seasoned"]==str(m)) for dl in ("SDART 2024-1","SDART 2023-1")]
        r.append((x,y,round(x-y,2),round(x/y,3)))
    print("  age",m,"old",r[0],"new",r[1])
