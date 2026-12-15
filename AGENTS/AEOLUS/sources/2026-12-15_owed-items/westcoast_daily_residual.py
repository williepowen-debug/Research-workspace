import urllib.request,json,collections
def J(u): return json.load(urllib.request.urlopen(u,timeout=60))
B="https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station=%s&datum=MLLW&time_zone=lst&units=english&format=json&application=web&begin_date=20261129&end_date=20261215&product=%s"
for s,n in [("9410170","San Diego"),("9410230","La Jolla"),("9410660","Los Angeles"),("9411340","Santa Barbara"),("9414290","San Francisco"),("9416841","Arena Cove")]:
    o={x['t']:float(x['v']) for x in J(B%(s,'water_level'))['data'] if x['v']}; p={x['t']:float(x['v']) for x in J(B%(s,'predictions')+"&interval=6")['predictions']}
    c=collections.defaultdict(list)
    for k in o:
        if k in p:c[k[8:10]].append(o[k]-p[k])
    print(n,{d:round(sum(v)/len(v),2) for d,v in sorted(c.items())})
