import json,urllib.request,urllib.parse,time
import sys; S=sys.argv[1].rstrip('/')+'/'
R=[];off=0
while True:
    u='https://api.fdic.gov/banks/sod?'+urllib.parse.urlencode(dict(filters='YEAR:2026',fields='CERT,NAMEFULL,DEPSUMBR,STALPBR,MSABR,STCNTYBR,CNTYNAMB',limit=10000,offset=off,sort_by='CERT'))
    d=json.load(urllib.request.urlopen(u,timeout=90));R+=[z['data'] for z in d['data']];off+=10000
    print(off,len(R),d['meta']['total'],flush=True)
    if off>=d['meta']['total']:break
    time.sleep(5)
json.dump(R,open(S+'sod_all.json','w'))
