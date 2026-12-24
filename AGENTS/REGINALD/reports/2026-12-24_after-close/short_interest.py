# FINRA consolidatedShortInterest, settlement 12/15/2026 against 11/30/2026; OZK desk's route. One request per ticker-date.
import json,urllib.request,time,datetime as dt
print('read',dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),'ET')
def g(t,d):
    b=json.dumps({"limit":5,"compareFilters":[{"compareType":"EQUAL","fieldName":"symbolCode","fieldValue":t},{"compareType":"EQUAL","fieldName":"settlementDate","fieldValue":d}]}).encode()
    r=urllib.request.urlopen(urllib.request.Request("https://api.finra.org/data/group/otcMarket/name/consolidatedShortInterest",data=b,headers={"Content-Type":"application/json","Accept":"application/json","User-Agent":"research-bot/1.0"}),timeout=25)
    x=r.read(); return r.status,(json.loads(x) if x else [])
st,x=g("KRE","2026-12-15"); print('KRE 12/15 HTTP',st,'rows',len(x))
if x:
    for t in ["KRE","FLG","EGBN","AMTB","VLY","OZK","WAL","SSB","BKU","SBCF","ZION","MTB","CUBI","CFG","HBAN"]:
        v=[]
        for d in ("2026-11-30","2026-12-15"):
            time.sleep(.3); s,r=g(t,d); v.append(r[0] if r else {})
        a,b=[z.get("currentShortPositionQuantity") for z in v]
        print(f"{t:5s} 11/30 {a}  12/15 {b}  chg {((b/a-1)*100 if a and b else float('nan')):+.1f}%  days to cover {v[1].get('daysToCoverQuantity')}")
