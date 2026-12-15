import urllib.request,json,collections,time
def J(u):
    for i in range(2):
        try:return json.load(urllib.request.urlopen(u,timeout=60))
        except Exception as e:time.sleep(2)
    return {}
for s,n in [("8724580","Key West"),("8723214","Virginia Key"),("8722670","Lake Worth"),("8721604","Trident")]:
    f=J(f"https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/{s}/floodlevels.json?units=english")
    z=J(f"https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/{s}/datums.json?units=english")
    ml=[x['value'] for x in z['datums'] if x['name']=='MLLW'][0]
    mi,mo,ma=[round(f[k]-ml,2) if f.get(k) else None for k in('nws_minor','nws_moderate','nws_major')]
    out=[]
    for y in range(1996,2027):
        e=f"{y}1231" if y<2026 else "20261214"
        j=J(f"https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station={s}&datum=MLLW&time_zone=lst&units=english&format=json&application=web&begin_date={y}0101&end_date={e}&product=hourly_height")
        d=collections.defaultdict(lambda:-9); N=0
        for x in j.get('data',[]):
            if x['v']: N+=1; d[x['t'][:10]]=max(d[x['t'][:10]],float(x['v']))
        out.append((y,len(d),sum(v>=mi for v in d.values()) if mi else None,sum(v>=mo for v in d.values()) if mo else None,round(max(d.values()),2) if d else None)); time.sleep(.3)
    print(n,'MLLW minor/mod/major',mi,mo,ma); print('  (year,days,minor+,moderate+,max hourly)',out,flush=True)
