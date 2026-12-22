"""1-session change odds (all days, and PCE release days) and touch odds, 20Y/30Y. bp."""
import sys, os, json, urllib.request, datetime as dt, statistics as st
from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path.insert(0,str(R/"FORGE/tools/market-data"))
import fetch
key=os.environ.get("FRED_API_KEY") or getattr(fetch,"FRED_API_KEY",None)
if not key:
    try:
        import config; key=getattr(config,"FRED_API_KEY",None)
    except Exception: pass
pce=set()
try:
    u=f"https://api.stlouisfed.org/fred/release/dates?release_id=54&realtime_start=2022-01-01&limit=1000&file_type=json&api_key={key}"
    pce={x["date"] for x in json.load(urllib.request.urlopen(u,timeout=20))["release_dates"]}
except Exception as e: print("PCE dates GAP",type(e).__name__)
print("PCE dates",len(pce),sorted(pce)[-6:])
for sid,last in (("DGS20",5.44),("DGS30",5.41)):
    s=sorted((r["date"],float(r["value"])) for r in fetch.fred_fetch(sid,limit=20000) if r["value"] not in (".",None,""))
    if s[-1][0]<"2026-12-21": s.append(("2026-12-21",last))
    v=[x for _,x in s]; print("\n"+sid)
    for start in ("2022","2024","2026"):
        ix=[i for i in range(1,len(s)) if s[i][0]>=start]
        for lab,I in (("all",ix),("PCE",[i for i in ix if s[i][0] in pce]),("DecH2",[i for i in ix if "12-20"<=s[i][0][5:]<="12-31"])):
            c=[round((v[i]-v[i-1])*100) for i in I]
            if c: print(f" 1d {start} {lab:5} N={len(c):4} sd {st.pstdev(c):.1f} up5+ {100*sum(x>=5 for x in c)/len(c):.0f} dn5+ {100*sum(x<=-5 for x in c)/len(c):.0f}")
        for n in (5,26,40):
            J=[i for i in range(len(v)-n) if s[i][0]>=start]; o=[]
            for k in (10,20):
                o.append((k,round(100*sum(max(v[i+1:i+n+1])-v[i]>=k/100-1e-9 for i in J)/len(J)),round(100*sum(min(v[i+1:i+n+1])-v[i]<=-k/100+1e-9 for i in J)/len(J))))
            print(f" touch {start} n={n} (bp,up,down)",o)
import random; random.seed(1)
# driftless simulation at current vol, t5 daily shocks, daily-close touches
for sd in (4.6,5.0):
    for n in (5,26,40):
        T=20000; h={(k,s):0 for k in(10,20) for s in(1,-1)}
        for _ in range(T):
            x=hi=lo=0
            for _ in range(n):
                g=random.gauss(0,1)/((random.gammavariate(2.5,2)/5)**.5)*(3/5)**.5
                x+=sd*g; hi=max(hi,x); lo=min(lo,x)
            for k in(10,20): h[k,1]+=hi>=k-.5; h[k,-1]+=lo<=-k+.5
        print("sim sd",sd,"n",n,{f"{k*s:+}":round(100*c/T) for (k,s),c in h.items()})
