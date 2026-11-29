# BROCK 11/29 fix-now refresh of the 39-name NAV discount (same method as research/2026-11-06_close-refresh/nav39.py).
# Prices: FORGE/tools/market-data/fetch.py vendor closes, session 2026-11-27 (half day), saved in prices_1127.tsv (not official closes).
# NAV: latest us-gaap NetAssetValuePerShare from a 10-Q/10-K in SEC XBRL companyconcept, floor = the 10/31 base file.
import sys,csv,json,time,statistics as st,urllib.request
sys.path.insert(0,'scripts')
from sec_contact import sec_ua
ua=sec_ua("BROCK-Research {}") if callable(sec_ua) else sec_ua
D='AGENTS/BROCK/research/2026-11-29_fix-now/'
rows=[r for r in csv.reader(open('AGENTS/BROCK/research/2026-10-31_R2-review/NAV_DISCOUNT_39.tsv'),delimiter='\t') if r and not r[0].startswith('#') and r[0]!='ticker']
px={r[0]:(float(r[1]),r[2]) for r in csv.reader(open(D+'prices_1127.tsv'),delimiter='\t')}
navs={};fail=[]
for r in rows:
    t,cik=r[0],int(r[1]); best=(r[2],float(r[3]))
    try:
        j=json.load(urllib.request.urlopen(urllib.request.Request(f'https://data.sec.gov/api/xbrl/companyconcept/CIK{cik:010d}/us-gaap/NetAssetValuePerShare.json',headers={'User-Agent':ua}),timeout=20))
        for v in j.get('units',{}).values():
            for f in v:
                if f.get('form') in('10-Q','10-K') and f['end']>best[0]: best=(f['end'],float(f['val']))
    except Exception as e: fail.append((t,str(e)[:40]))
    navs[t]=best; time.sleep(0.12)
out=[]
for r in rows:
    t=r[0]
    if t not in px: continue
    p,asof=px[t]; n=navs[t]
    out.append((t,n[0],n[1],p,asof,round((1-p/n[1])*100,2)))
with open(D+'NAV_DISCOUNT_39_1127.tsv','w') as f:
    f.write('# 39-name discount, vendor closes session 2026-11-27 half day (fetch.py, not official closes), latest XBRL NAV per share; mixed NAV vintages; read '+time.strftime('%Y-%m-%d %H:%M %Z')+'\nticker\tnav_date\tnav\tclose\tclose_session\tdiscount_pct\n')
    for x in out: f.write('\t'.join(map(str,x))+'\n')
d=[x[5] for x in out]
print('n',len(d),'missing_px',[r[0] for r in rows if r[0] not in px],'navfail',fail)
print('median',round(st.median(d),2),'mean',round(st.mean(d),2),'>35',sum(x>35 for x in d),'<10',sum(x<10 for x in d),'prem',sum(x<0 for x in d))
from collections import Counter
print(Counter(x[1] for x in out))
s=sorted(out,key=lambda x:x[5]); m=len(s)//2; print('median name',s[m-1:m+2])
six=[x[5] for x in out if x[0] in('ARCC','FSK','OBDC','BXSL','MAIN','GSBD')]
print('six median',round(st.median(six),2))
old={r[0]:r for r in csv.reader(open('AGENTS/BROCK/research/2026-11-06_close-refresh/NAV_DISCOUNT_39_close.tsv'),delimiter='\t') if r and not r[0].startswith('#') and r[0]!='ticker'}
print('NAV vintage changed since 11/6:',[(x[0],old[x[0]][1],x[1]) for x in out if x[0] in old and old[x[0]][1]!=x[1]])
