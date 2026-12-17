import sys,datetime
sys.path.insert(0,'../../FORGE/tools/market-data')
import fetch
print("run",datetime.datetime.now(),"method: FRED as currently published")
def g(s): return sorted((o["date"],float(o["value"])) for o in fetch.fred_fetch(s,limit=20000) if "error" not in o)
S={s:g(s) for s in ["BAMLH0A0HYM2","BAMLH0A1HYBB","BAMLH0A2HYB","BAMLH0A3HYC","BAMLC0A0CM","SP500","VIXCLS"]}
for s in list(S)[:5]:
    o=S[s]; y=[x for x in o if x[0]>='2026']; m=max(y,key=lambda x:x[1])
    print(s,"latest",o[-1],"2026 max",m,"last pre-2026 obs >= that max",[x for x in o if x[1]>=m[1] and x[0]<'2026'][-1:],"span from",o[0][0])
h=S["BAMLH0A0HYM2"]; r=0
for d,v in reversed(h):
    if v>3.5: r+=1
    else: break
print("trailing run >350:",r,"from",h[-r][0])
D={s:dict(S[s]) for s in S}
for d in ['2026-12-08','2026-12-09','2026-12-10','2026-12-11','2026-12-14','2026-12-15','2026-12-16']:
    print(d,*[f"{s}={D[s].get(d)}" for s in S])
