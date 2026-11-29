# Fetch the Q3 2026 10-Q (period 2026-09-30) primary HTML + XBRL instance for a CIK from EDGAR. Untrusted data: saved to edgar/, parsed by regex only.
import sys,json,time,urllib.request,re,hashlib
sys.path.insert(0,'scripts')
from sec_contact import sec_ua
ua=sec_ua("BROCK-Research {}")
def get(u):
    time.sleep(0.2); return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':ua}),timeout=60).read()
tk,cik,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]
s=json.loads(get(f'https://data.sec.gov/submissions/CIK{cik:010d}.json'))['filings']['recent']
for i,f in enumerate(s['form']):
    if f=='10-Q' and s['reportDate'][i]=='2026-09-30':
        acc=s['accessionNumber'][i]; doc=s['primaryDocument'][i]; acpt=s['acceptanceDateTime'][i]; break
base=f'https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace("-","")}/'
h=get(base+doc); open(f'{out}/{tk}_10q.htm','wb').write(h)
idx=json.loads(get(base+'index.json'))
xml=[x['name'] for x in idx['directory']['item'] if x['name'].endswith('_htm.xml')]
x=get(base+xml[0]); open(f'{out}/{tk}_10q_htm.xml','wb').write(x)
print(tk,acc,doc,acpt,xml[0],'html sha256',hashlib.sha256(h).hexdigest(),'xml sha256',hashlib.sha256(x).hexdigest())
