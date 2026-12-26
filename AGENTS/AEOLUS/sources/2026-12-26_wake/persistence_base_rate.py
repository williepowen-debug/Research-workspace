# San Diego hourly verified heights, Nov-Feb, winters 2010-11 to 2025-26: how well does a week's mean at-high-tide excess carry forward 4 days?
# Mirrors the 12/21 method: mean of days d-10..d-4 (12/14-20) carried to day d (12/24). error = excess(d) - that mean.
import urllib.request,json,datetime as dt,statistics as st
def J(u): return json.load(urllib.request.urlopen(u,timeout=120))
B="https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station=9410170&datum=MLLW&time_zone=lst&units=english&format=json&application=web&begin_date=%s&end_date=%s&product=%s"
E=[];
for y in range(2010,2026):
    try:
        o={x['t']:float(x['v']) for x in J(B%(f"{y}1101",f"{y+1}0228","hourly_height"))['data'] if x['v']}
        p={x['t']:float(x['v']) for x in J(B%(f"{y}1101",f"{y+1}0228","predictions")+"&interval=h")['predictions']}
    except Exception as e: print(y,'ERR',e); continue
    pk={}
    for t in p:
        if t[:10] not in pk or p[t]>p[pk[t[:10]]]: pk[t[:10]]=t
    ex={d:o[t]-p[t] for d,t in pk.items() if t in o}
    for d in ex:
        D=dt.date.fromisoformat(d); w=[ex.get(str(D-dt.timedelta(days=k))) for k in range(4,11)]
        if None in w: continue
        E.append((st.mean(w),ex[d]-st.mean(w)))
def show(l,n):
    e=[x[1] for x in l]; print(f"{n}: n={len(e)} mean {st.mean(e):+.3f} sd {st.pstdev(e):.3f} ft | share with error >= -0.08 ft: {sum(v>=-0.08 for v in e)/len(e):.0%} | error <= -0.35: {sum(v<=-0.35 for v in e)/len(e):.1%}")
print("read",dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'))
show(E,"all winter days"); q=sorted(x[0] for x in E); 
for c in (0.9,0.95): show([x for x in E if x[0]>=q[int(c*len(q))]],f"week mean in top {1-c:.0%} (>= {q[int(c*len(q))]:.2f} ft)")
