"""After a trigger day, does the 20Y/30Y END N sessions later >=10bp further the same way? bp, close-to-close."""
import sys, csv, json, urllib.request, statistics as st, random
from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path.insert(0,str(R/"FORGE/tools/market-data"))
import fetch
def S(sid,last):
    s=sorted((r["date"],float(r["value"])) for r in fetch.fred_fetch(sid,limit=20000) if r["value"] not in (".",None,""))
    if s[-1][0]<"2026-12-21": s.append(("2026-12-21",last))
    return s
u=f"https://api.stlouisfed.org/fred/release/dates?release_id=54&realtime_start=2010-01-01&limit=1000&file_type=json&api_key={fetch.FRED_API_KEY}"
pce={x["date"] for x in json.load(urllib.request.urlopen(u,timeout=20))["release_dates"]}
ten=S("DGS10",5.02)
def rep(lab,ev,v,ix,n):
    o=[(sg*(v[ix[d]+n]-v[ix[d]])*100) for d,sg in ev if d in ix and ix[d]+n<len(v)]
    if not o: print("  ",lab,"N=0"); return
    # clusters: events more than n sessions apart
    k=[];
    for d,_ in sorted(ev):
        if d in ix and ix[d]+n<len(v) and (not k or ix[d]-k[-1]>n): k.append(ix[d])
    print(f"   {lab:42} N={len(o):3} (~{len(k)} apart) ends>=+10 same way {100*sum(x>=9.5 for x in o)/len(o):3.0f}%  >=10 against {100*sum(x<=-9.5 for x in o)/len(o):3.0f}%  median {st.median(o):+.0f}")
for sid,last in (("DGS20",5.44),("DGS30",5.41)):
    s=S(sid,last); D=[d for d,_ in s]; v=[x for _,x in s]; ix={d:i for i,d in enumerate(D)}
    ch={D[i]:round((v[i]-v[i-1])*100) for i in range(1,len(v))}
    for y in ("2010","2022","2024"):
        print(sid,"since",y,"n=24")
        for sg,nm in ((1,"UP"),(-1,"DOWN")):
            rep(f"base, any day, {nm}",[(d,sg) for d in ch if d>=y],v,ix,24)
            for th in (5,8): rep(f"any day {nm} {th}+",[(d,sg) for d,c in ch.items() if d>=y and sg*c>=th],v,ix,24)
            rep(f"PCE day {nm} 4+",[(d,sg) for d,c in ch.items() if d>=y and d in pce and sg*c>=4],v,ix,24)
            rep(f"PCE day {nm} 5+",[(d,sg) for d,c in ch.items() if d>=y and d in pce and sg*c>=5],v,ix,24)
        t=[(d,x) for d,x in ten if d in ix]; a=[];b=[]
        for i in range(10,len(t)):
            for L in [k/4 for k in range(2,24)]:
                w=[x for _,x in t[i-10:i+1]]
                if w[-1]>L and w[-2]>L and w[-3]<=L: a.append((t[i][0],1))
                if w[-1]>=L+.10 and max(w[-6:-1])<L+.10 and min(w)<=L: b.append((t[i][0],1))
        rep("10Y 2nd close over a quarter-point level",[e for e in a if e[0]>=y],v,ix,24)
        rep("10Y first close 10bp over that level",[e for e in b if e[0]>=y],v,ix,24)
    # auctions: rolling strictly-prior trailing-12 p15 indirect, 2/5/7Y
    import numpy as np
    rows=[r for r in csv.DictReader(open(R/"AGENTS/BOND/data/auction_history_v2_prome-spawned.csv")) if r["is_tips"]=="False" and r["tenor"] in("2Y","5Y","7Y")]
    fires={}
    for tn in("2Y","5Y","7Y"):
        h=[]
        for r in sorted((r for r in rows if r["tenor"]==tn),key=lambda r:r["auction_date"]):
            x=float(r["indirect_pct_of_competitive"])
            if len(h)>=12: fires.setdefault(r["auction_date"][:7],[]).append((r["auction_date"],tn,x<np.percentile(h[-12:],15)))
            h.append(x)
    print(sid,"month-end 2/5/7Y, from the LAST sale's close, n=21, corpus to 9/2026")
    for k in (0,1,2):
        ev=[(max(d for d,_,_ in f),1) for f in fires.values() if len(f)==3 and (sum(z for *_,z in f)==k if k<2 else sum(z for *_,z in f)>=2)]
        rep(f"{k}{'+' if k==2 else ''} misses",ev,v,ix,21)
