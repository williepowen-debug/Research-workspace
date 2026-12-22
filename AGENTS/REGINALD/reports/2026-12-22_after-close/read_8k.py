# 12/22 copy: starts at the first of Items 5.02, 7.01, 8.01; 1,500 characters.
# Read the primary document text of named 8-K index pages (EDGAR; contact header from scripts/sec_contact.py, never printed).
import sys,re,time,urllib.request,html
sys.path.insert(0,'/home/willi/Research-workspace/scripts')
from sec_contact import sec_ua
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':sec_ua()}),timeout=30).read().decode('latin-1')
for idx in sys.argv[1:]:
    t=get(idx); docs=re.findall(r'href="(/Archives/edgar/data/[^"]+\.htm)"',t)
    docs=[d for d in docs if not d.endswith('-index.htm')][:2]
    for d in docs:
        time.sleep(.4); x=get('https://www.sec.gov'+d); x=re.sub(r'<[^>]+>',' ',x); x=html.unescape(re.sub(r'\s+',' ',x))
        k=[x.find(t) for t in ('Item 5.02','Item 7.01','Item 8.01','ITEM 5.02','ITEM 7.01') if x.find(t)>0]; i=min(k) if k else 0
        print('==',d); print(x[i:i+1500]); print()
    time.sleep(.4)
