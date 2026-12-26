# Standing highs re-read on NOAA VERIFIED data. (a) Oct-Nov 2026 verified 6-min max and verified high_low max; (b) NOAA top-ten list; (c) pre-Oct-2026 check of list top.
import urllib.request,json,datetime
def J(u):
    try: return json.load(urllib.request.urlopen(u,timeout=90))
    except Exception as e: return {'error':str(e)}
print("read",datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'))
B="https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station=%s&datum=MLLW&time_zone=lst&units=english&format=json&application=web&begin_date=%s&end_date=%s&product=%s"
G=[("9410170","San Diego",8.654),("9410230","La Jolla",8.114),("9410660","Los Angeles",8.194),("9411340","Santa Barbara",8.209),("9413450","Monterey",None),("9414290","San Francisco",8.663),("9416841","Arena Cove",9.216),("9418767","North Spit",10.359),("9419750","Crescent City",10.663)]
for s,n,c in G:
    print("\n",n,s,"carried",c)
    for b,e in (("20261020","20261031"),("20261115","20261130")):
        d=[x for x in J(B%(s,b,e,"water_level")).get('data',[]) if x['v']]
        h=J(B%(s,b,e,"high_low")).get('data',[])
        t=sorted(d,key=lambda x:-float(x['v']))[:3]; hh=sorted(h,key=lambda x:-float(x['v']))[:3]
        print("  ",b,"6-min top:",[(x['t'],x['v'],x['q'],x['f']) for x in t],"| high_low top:",[(x['t'],x['v']) for x in hh])
    z=J(f"https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/{s}/datums.json?units=english")
    ml=[x['value'] for x in z['datums'] if x['name']=='MLLW'][0]
    print("   datums HAT/max:",{k:z.get(k) for k in ('HAT','HATdate','HATtime','max','maxdate','maxtime','epoch')},"max on MLLW",round(z['max']-ml,3) if z.get('max') else None)
    u=f"https://api.tidesandcurrents.noaa.gov/dpapi/prod/webapi/product/peakwaterlevels.json?station={s}&units=english&datum=MLLW" 
    t=J(u); print("   toplist:",json.dumps(t)[:300])
