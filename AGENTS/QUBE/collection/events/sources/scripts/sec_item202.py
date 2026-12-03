import sys, json, time, urllib.request, pathlib, re, html, csv, datetime
sys.path.insert(0, '/home/willi/Research-workspace/scripts')
from sec_contact import sec_ua
H={'User-Agent': sec_ua('Research QUBE {}'), 'Accept-Encoding':'identity'}
RAW=pathlib.Path('/home/willi/Research-workspace/AGENTS/QUBE/collection/events/sources/raw/sec')
def get(url):
    time.sleep(0.2)
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=60) as r: return r.read()
        except Exception as e:
            err=e; time.sleep(2)
    raise err
CIK={'AAPL':320193,'NVDA':1045810,'MSFT':789019,'AMZN':1018724,'MU':723125}
M='January|February|March|April|May|June|July|August|September|October|November|December'
w=csv.writer(open(RAW/'item202_text.tsv','w',newline=''),delimiter='\t',lineterminator='\n')
w.writerow(['ticker','accession','filingDate','reportDate','acceptanceDateTime_utc','items','primary_url','item202_date','item202_text'])
for tk,cik in CIK.items():
    d=json.load(open(RAW/f'submissions_8K_{tk}.json'))
    for x in sorted([r for r in d['eight_k'] if '2.02' in r['items']], key=lambda r:r['filingDate']):
        url=f'https://www.sec.gov/Archives/edgar/data/{cik}/{x["accessionNumber"].replace("-","")}/{x["primaryDocument"]}'
        try:
            t=get(url).decode('utf-8','replace')
            txt=' '.join(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style).*?</\1>',' ',t))).split())
            m=re.search(r'Item\s*2\.02\.?\s*Results of Operations.{0,700}',txt,re.I)
            seg=m.group(0) if m else ''
            dm=re.search(rf'(?:On|on)\s+((?:{M})\s+\d{{1,2}},\s*\d{{4}})',seg)
            dd=datetime.datetime.strptime(re.sub(r'\s+',' ',dm.group(1)).replace(', ',','),'%B %d,%Y').date().isoformat() if dm else ''
        except Exception as e:
            seg='ERR '+repr(e); dd=''
        w.writerow([tk,x['accessionNumber'],x['filingDate'],x['reportDate'],x['acceptanceDateTime'],x['items'],url,dd,seg[:500]])
    print(tk,'done',flush=True)
