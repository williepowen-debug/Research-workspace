# Where are La Jolla's missing 6-min samples; and which days carry VERIFIED data (q=v) for the six gauges in Nov/Dec 2026?
import urllib.request,json,datetime
def J(u):
    try: return json.load(urllib.request.urlopen(u,timeout=60))
    except Exception as e: return {'error':str(e)}
print("read",datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'))
B="https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station=%s&datum=MLLW&time_zone=lst&units=english&format=json&application=web&begin_date=%s&end_date=%s&product=%s"
w=J(B%("9410230","20261223","20261225","water_level"))['data']
have={x['t']:x['v'] for x in w}
p={x['t']:float(x['v']) for x in J(B%("9410230","20261223","20261225","predictions")+"&interval=6")['predictions']}
miss=[t for t in p if not have.get(t)]
print("La Jolla missing",len(miss)); run=[]
def out(r): print("  gap",r[0],"to",r[-1],"n",len(r),"max predicted in gap",max(p[t] for t in r),"| day max predicted",max(v for t,v in p.items() if t[:10]==r[0][:10]))
prev=None
for t in miss:
    T=datetime.datetime.strptime(t,"%Y-%m-%d %H:%M")
    if prev and T-prev>datetime.timedelta(minutes=6): out(run); run=[]
    run.append(t); prev=T
if run: out(run)
print("La Jolla around highs:")
for D,a,b in (("2026-12-24","07:42","09:12"),("2026-12-25","08:24","10:00")):
    print("  ",D,[(t[11:],have.get(t)) for t in p if t[:10]==D and a<=t[11:]<=b])
for s,n in (("9410170","San Diego"),("9410230","La Jolla"),("9410660","Los Angeles"),("9411340","Santa Barbara"),("9414290","San Francisco"),("9416841","Arena Cove")):
    d=J(B%(s,"20261120","20261130","water_level")).get('data',[])
    e=J(B%(s,"20261025","20261031","water_level")).get('data',[])
    q=lambda z:{k:sum(1 for x in z if x['q']==k) for k in {x['q'] for x in z}}
    v=[x for x in d if x['v']]; m=max(v,key=lambda x:float(x['v'])) if v else None
    h=J(B%(s,"20261120","20261130","high_low")); hm=max((float(x['v']),x['t']) for x in h['data']) if 'data' in h else h
    print(n,"Oct 25-31",q(e),"| Nov 20-30",q(d),"max",m and (m['t'],m['v'],m['q']),"| high_low",hm)
