import urllib.request,json
def J(u): return json.load(urllib.request.urlopen(u,timeout=60))
G=[("9410170","San Diego"),("9410230","La Jolla"),("9410660","Los Angeles"),("9411340","Santa Barbara"),("9414290","San Francisco"),("9416841","Arena Cove"),("9418767","North Spit"),("9419750","Crescent City")]
B="https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station=%s&datum=MLLW&time_zone=lst&units=english&format=json&application=web&begin_date=%s&end_date=%s&product=%s"
for s,n in G:
    try:
        r={}
        for b,e in (("20261201","20261207"),("20261208","20261214")):
            o={x['t']:float(x['v']) for x in J(B%(s,b,e,'water_level')).get('data',[]) if x['v']}
            p={x['t']:float(x['v']) for x in J(B%(s,b,e,'predictions')+"&interval=6")['predictions']}
            d=[o[k]-p[k] for k in o if k in p]
            days={}
            for k in o:
                if k in p and (k[:10] not in days or p[k]>p[days[k[:10]]]): days[k[:10]]=k
            hi=[o[k]-p[k] for k in days.values()]
            r[b]=(sum(d)/len(d),sum(hi)/len(hi),max(hi),len(d))
        pp=J(B%(s,"20261221","20261227",'predictions')+"&interval=hilo")['predictions']; m=max(pp,key=lambda x:float(x['v'])); m['v']=float(m['v'])
        f=J(f"https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/{s}/floodlevels.json?units=english")
        z=J(f"https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/{s}/datums.json?units=english")
        ml=[x['value'] for x in z['datums'] if x['name']=='MLLW'][0]
        fl={k:round(f[k]-ml,2) for k in ('nws_minor','nws_moderate','nws_major','nos_minor') if f.get(k)}
        a,b=r["20261201"],r["20261208"]
        print(f"{n}: wk1 mean {a[0]:+.2f} athigh {a[1]:+.2f} | wk2 mean {b[0]:+.2f} athigh {b[1]:+.2f} maxhigh {b[2]:+.2f} n{b[3]} | pred {m['t']} {m['v']:.2f} -> {m['v']+b[1]:.2f} | flood MLLW {fl}")
    except Exception as e: print(n,'ERR',repr(e))
