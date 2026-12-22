"""Empirical N-session changes in 20Y/30Y par yields (FRED DGS20/DGS30 + Treasury 12/21 close). bp."""
import sys, math, statistics as st, datetime as dt
from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path.insert(0,str(R/"FORGE/tools/market-data"))
import fetch
HOL={dt.date(2026,12,25),dt.date(2027,1,1),dt.date(2027,1,18),dt.date(2027,2,15)}
def sess(end):
    d=dt.date(2026,12,21);n=0
    while d<end:
        d+=dt.timedelta(1); n+= d.weekday()<5 and d not in HOL
    return n
H={"1/15":sess(dt.date(2027,1,15)),"2/19":sess(dt.date(2027,2,19))}; print("sessions",H)
q=lambda x,p: sorted(x)[min(len(x)-1,int(p*len(x)))]
for sid,last in (("DGS20",5.44),("DGS30",5.41)):
    raw=fetch.fred_fetch(sid,limit=20000)
    s=sorted((r["date"],float(r["value"])) for r in raw if r["value"] not in (".",None,""))
    if s[-1][0]<"2026-12-21": s.append(("2026-12-21",last))
    print("\n",sid,"tail",s[-8:]); y26=[v for v in s if v[0]>="2026"]
    print(" 2026 hi",max(y26,key=lambda t:t[1]),"since 10/01 lo",min((v for v in s if v[0]>="2026-10-01"),key=lambda t:t[1]))
    v=[x for _,x in s]; d1=[(b-a)*100 for a,b in zip(v,v[1:])]
    print(" daily sd bp: 20d %.1f 60d %.1f 250d %.1f"%tuple(st.pstdev(d1[-n:]) for n in(20,60,250)))
    for name,n in H.items():
        for start in ("2022-01-01","2024-01-01","2026-01-01"):
            i0=next(i for i,(d,_) in enumerate(s) if d>=start)
            c=[(v[i+n]-v[i])*100 for i in range(i0,len(v)-n)]
            up=[(max(v[i+1:i+n+1])-v[i])*100 for i in range(i0,len(v)-n)]
            dn=[(min(v[i+1:i+n+1])-v[i])*100 for i in range(i0,len(v)-n)]
            pr=lambda x,k: 100*sum((a>=k-1e-6) if k>0 else (a<=k+1e-6) for a in x)/len(x)
            print(f" {name} n={n} {start[:4]} N={len(c)} (~{len(c)//n} indep) mean {st.mean(c):+.0f} sd {st.pstdev(c):.0f} p10/25/50/75/90",*(round(q(c,p)) for p in(.1,.25,.5,.75,.9)),
              "| end>=+20 %.0f <=-20 %.0f"%(pr(c,20),pr(c,-20)),"| touch +20 %.0f +30 %.0f -20 %.0f -30 %.0f"%(pr(up,20),pr(up,30),pr(dn,-20),pr(dn,-30)))
            if start[:4]=="2022":
                j=[k for k in range(i0,len(v)-n) if k>=5 and (v[k]-v[k-5])*100>=15]
                e=[(v[k+n]-v[k])*100 for k in j]
                if e: print(f"   after a 5-session rise >=15bp: N={len(e)} median {q(e,.5):.0f} p10/p90 {q(e,.1):.0f}/{q(e,.9):.0f} share up {100*sum(a>0 for a in e)/len(e):.0f}%")
