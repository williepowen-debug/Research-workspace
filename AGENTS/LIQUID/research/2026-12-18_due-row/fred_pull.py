"""LIQUID 2026-12-18: first-published credit cells and latest H.4.1 / funding series from FRED."""
import os,sys,json; os.environ['MKTDATA_REEXEC']='1'
sys.path.insert(0,'FORGE/tools/market-data')
import fetch
import urllib.request,urllib.parse
def q(sid,**k):
    p=dict(series_id=sid,api_key=fetch.FRED_API_KEY,file_type='json',**k)
    u='https://api.stlouisfed.org/fred/series/observations?'+urllib.parse.urlencode(p)
    return json.load(urllib.request.urlopen(u,timeout=40))['observations']
out={}
for n,s in dict(HY='BAMLH0A0HYM2',BB='BAMLH0A1HYBB',B='BAMLH0A2HYB',CCC='BAMLH0A3HYC',IG='BAMLC0A0CM',BBB='BAMLC0A4CBBB',EY='BAMLH0A0HYM2EY').items():
    o=q(s,output_type=4,realtime_start='2026-12-01',realtime_end='9999-12-31',observation_start='2026-12-08')
    out[n]=[(x['date'],round(float(x['value'])*100),x['realtime_start']) for x in o if x['value']!='.']
    print(n,[(a,b) for a,b,_ in out[n]], 'vint', out[n][-1][2])
for s in ('SP500','DGS10','VIXCLS','WRESBAL','WTREGEN','WLRRAL','WALCL','TREAST','RPONTTLD','WSHOBL','WLODLL','WLCFLPCL'):
    try:
        o=q(s,sort_order='desc',limit=6); out[s]=[(x['date'],x['value']) for x in o]; print(s,out[s])
    except Exception as e: print(s,type(e).__name__)
json.dump(out,open(sys.argv[1],'w'),indent=1)
