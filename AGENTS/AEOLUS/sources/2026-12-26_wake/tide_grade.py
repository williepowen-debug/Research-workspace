# AEOLUS 2026-12-26: highest water level per whole local day (LST), per gauge, per NOAA series, vs standing high.
import urllib.request,json,datetime,statistics as st
def J(u):
    try: return json.load(urllib.request.urlopen(u,timeout=60))
    except Exception as e: return {'error':str(e)}
print("read",datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'))
G=[("9410170","San Diego",8.654),("9410230","La Jolla",8.114),("9410660","Los Angeles",8.194),("9411340","Santa Barbara",8.209),("9414290","San Francisco",8.663),("9416841","Arena Cove",9.216)]
B="https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station=%s&datum=MLLW&time_zone=lst&units=english&format=json&application=web&begin_date=20261221&end_date=20261226&product=%s"
for s,n,H in G:
    w=J(B%(s,'water_level')); raw=w.get('data',[])
    q={}
    for x in raw: q[x.get('q')]=q.get(x.get('q'),0)+1
    o={x['t']:float(x['v']) for x in raw if x['v']}
    p={x['t']:float(x['v']) for x in J(B%(s,'predictions')+"&interval=6").get('predictions',[])}
    hl=J(B%(s,'predictions')+"&interval=hilo").get('predictions',[])
    hilo=J(B%(s,'high_low')); hh=J(B%(s,'hourly_height'))
    print(f"\n{n} {s} standing {H} | q flags {q} | last obs {max(o) if o else None} | high_low: {hilo.get('error') or len(hilo.get('data',[]))} | hourly_height: {hh.get('error') or len(hh.get('data',[]))}")
    print("  predicted highs 12/25:",[(x['t'][11:],x['v']) for x in hl if x['t'][:10]=='2026-12-25' and x['type']=='H'])
    for d in range(21,27):
        D=f"2026-12-{d}"; k=[t for t in o if t[:10]==D]
        if not k: continue
        m=max(k,key=lambda t:o[t]); f=[x for x in raw if x['t']==m][0]
        # 30-min mean about the peak (5 samples), as spike check
        T=datetime.datetime.strptime(m,"%Y-%m-%d %H:%M"); nb=[o.get((T+datetime.timedelta(minutes=6*i)).strftime("%Y-%m-%d %H:%M")) for i in range(-2,3)]
        nb=[v for v in nb if v is not None]
        r=[o[t]-p[t] for t in k if t in p]
        print(f"  {D} n={len(k)}/240 max {o[m]:.3f} at {m[11:]} LST (pred then {p.get(m)}, excess {o[m]-p[m]:+.2f}; day mean excess {st.mean(r):+.2f}; 30-min mean {st.mean(nb):.3f}; f={f['f']} s={f['s']}) vs standing {o[m]-H:+.3f}")
