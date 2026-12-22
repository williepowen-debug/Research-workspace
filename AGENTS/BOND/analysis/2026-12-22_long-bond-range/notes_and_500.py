import sys,csv,re,statistics as st
from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path.insert(0,str(R/"FORGE/tools/market-data")); import fetch
import numpy as np
def S(sid,l):
    s=sorted((r["date"],float(r["value"])) for r in fetch.fred_fetch(sid,limit=20000) if r["value"] not in (".",None,""))
    return s+([("2026-12-21",l)] if s[-1][0]<"2026-12-21" else [])
t=S("DGS10",5.02); w=S("DGS20",5.44); y=S("DGS30",5.41); W=dict(w);Y=dict(y); wd=[d for d,_ in w]
print("10Y runs over 5.00, 2026: first close | 2nd close? | 20Y,30Y change from 2nd close, 24 sessions on")
r=0
for i,(d,x) in enumerate(t):
    r=r+1 if x>5.0 else 0
    if d<"2026": continue
    if r==1:
        two=i+1<len(t) and t[i+1][1]>5.0
        if two:
            d2=t[i+1][0]; j=wd.index(d2)
            L=0
            while i+L<len(t) and t[i+L][1]>5.0: L+=1
            f=wd[j+24] if j+24<len(wd) else None
            print(d,x,"2nd",d2,"run",L, (round((W[f]-W[d2])*100),round((Y[f]-Y[d2])*100)) if f else "not matured")
        else: print(d,x,"no 2nd close")
print("first close >=5.10 with prior 10 sessions below, 2026:")
for i,(d,x) in enumerate(t):
    if d>="2026" and x>=5.10 and max(v for _,v in t[i-10:i])<5.10:
        j=wd.index(d); f=wd[j+24] if j+24<len(wd) else None
        print(d,x,(round((W[f]-W[d])*100),round((Y[f]-Y[d])*100)) if f else "not matured")
frn=set(re.findall(r"[0-9A-Z]{9}",(R/"AGENTS/BOND/data/frn_cusips_ta_ws.json").read_text()))
rows=[r for r in csv.DictReader(open(R/"AGENTS/BOND/data/auction_history_v2_prome-spawned.csv")) if r["is_tips"]=="False" and r["is_reopening"]=="False" and r["cusip"] not in frn]
F={}
for tn in("2Y","5Y","7Y"):
    h=[]
    for r in sorted((r for r in rows if r["tenor"]==tn),key=lambda r:r["auction_date"]):
        x=float(r["indirect_pct_of_competitive"])
        if len(h)>=12: F.setdefault(r["auction_date"][:7],[]).append((r["auction_date"],tn,bool(x<np.percentile(h[-12:],15))))
        h.append(x)
# Oct and Nov 2026 I' outcomes from STATUS table
F["2026-10"]=[("2026-10-26","2Y",True),("2026-10-27","5Y",False),("2026-10-29","7Y",False)]
F["2026-11"]=[("2026-11-23","2Y",True),("2026-11-24","5Y",True),("2026-11-25","7Y",False)]
print("month-end clusters",len(F),"complete",sum(len(f)==3 for f in F.values()))
for nm,M in(("20Y",W),("30Y",Y)):
    for k in(0,1,2):
        o=[]
        for f in F.values():
            n=sum(z for *_,z in f)
            if len(f)==3 and (n==k if k<2 else n>=2):
                d=max(a for a,*_ in f)
                if d in wd and wd.index(d)+21<len(wd): o.append((M[wd[wd.index(d)+21]]-M[d])*100)
        if o: print(nm,k,"misses" if k<2 else "or more","N",len(o),"higher>=10 %.0f%% lower>=10 %.0f%% median %+.0f"%(100*sum(a>=9.5 for a in o)/len(o),100*sum(a<=-9.5 for a in o)/len(o),st.median(o)))
