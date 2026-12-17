# run from AGENTS/BOND/
import sys; sys.path.insert(0,'../../FORGE/tools/market-data'); import fetch
import json,urllib.request,csv,io,statistics as st
def fred(s): return sorted((o['date'],float(o['value'])) for o in fetch.fred_fetch(s,limit=20000) if 'error' not in o and o['value'] not in ('.',''))
w=fred("WMTSECL1"); print("WMTSECL1 last",w[-4:])
last=2551187 if w[-1][0]<"2026-12-16" else w[-1][1]
base=[x for x in w if x[0]<="2026-12-09"]
new=last-base[-1][1]; print("w/w $M",new)
d=[(b[0],b[1]-a[1]) for a,b in zip(base,base[1:])]
for s in("2023","2025","2026"):
    q=[x for _,x in d if _>=s]; print(s,"n",len(q),"share of weeks with rise >= this",round(sum(x>=new for x in q)/len(q),3),"largest",sorted(q)[-3:])
# mid-month weeks: Wednesday falling on 15..21
mm=[x for a,x in d if a>="2023" and 15<=int(a[8:])<=21]; ot=[x for a,x in d if a>="2023" and not 15<=int(a[8:])<=21]
print("mid-month Wed 15-21 mean/median",round(st.mean(mm)),round(st.median(mm)),len(mm),"others",round(st.mean(ot)),round(st.median(ot)),len(ot))
print("since 11/25:",last-dict(base)["2026-11-25"],"vs year ago",[x for x in base if x[0].startswith("2025-12-1")])
g=fred("DGS10"); v=[x for _,x in g]
import math
for h,lab in((3,"12/22"),(9,"12/31")):
    for s in("2022","2026"):
        idx=[i for i,(a,_) in enumerate(g) if a>=s and i+h<len(g)]
        c=[round((g[i+h][1]-g[i][1])*100) for i in idx]
        print(lab,s,"n",len(c),"sd",round(st.pstdev(c),1),"P(>=+2, above 5.00)",round(sum(x>=2 for x in c)/len(c),2),"P(<=-15)",round(sum(x<=-15 for x in c)/len(c),2),"P(>=-2, BND-35 true)",round(sum(x>=-2 for x in c)/len(c),2),"P(<=-6, false)",round(sum(x<=-6 for x in c)/len(c),2))
r=json.load(open("analysis/2026-12-17_evening/fr2004_raw.json")); T={}
for k in r:
    for x in r[k]["pd"]["timeseries"]: T[x["asofdate"]]=T.get(x["asofdate"],0)+float(x["value"])/1000
ds=sorted(T); ch=[T[b]-T[a] for a,b in zip(ds,ds[1:])]
aft=[b for a,b in zip(ch,ch[1:]) if a>=0]; big=[b for a,b in zip(ch,ch[1:]) if a>=5]
print("P(build | prior build)",round(sum(x>0 for x in aft)/len(aft),2),len(aft),"P(build | prior build>=5)",round(sum(x>0 for x in big)/len(big),2),len(big))
mm=[(b,round(T[b]-T[a],1)) for a,b in zip(ds,ds[1:]) if 15<=int(b[8:])<=21]; print("mid-month as-of weeks: share build",round(sum(x>0 for _,x in mm)/len(mm),2),len(mm),mm[-8:])
cond=[(b,round(T[b]-T[a],1)) for i,(a,b) in enumerate(zip(ds,ds[1:])) if i>0 and 15<=int(b[8:])<=21 and ch[i-1]>0]; print("mid-month after a build",len(cond),sum(x>0 for _,x in cond))
last=T[ds[-1]]; print("rank of latest",sum(T[a]>last for a in ds),"of",len(ds),"higher; last time higher",[a for a in ds[:-1] if T[a]>=last][-1],"pct",round(sum(T[a]<=last for a in ds)/len(ds),2))
def pd(k):
    d=json.load(urllib.request.urlopen(urllib.request.Request(f"https://markets.newyorkfed.org/api/pd/get/SBN2024/timeseries/{k}.json",headers={"User-Agent":"Mozilla/5.0"}),timeout=30)); return [(x["asofdate"],x["value"]) for x in d["pd"]["timeseries"]][-3:]
for k in("PDPOSGSC-G3L6","PDPOSGSC-G6L7"): 
    try: print(k,pd(k))
    except Exception as e: print(k,e)
for s in("SP500","BAMLH0A0HYM2","VIXCLS","DGS10"): print(s,fred(s)[-2:])
