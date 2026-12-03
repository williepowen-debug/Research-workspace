import sys, json, time, urllib.request, pathlib, re, html
sys.path.insert(0, '/home/willi/Research-workspace/scripts')
from sec_contact import sec_ua
H={'User-Agent': sec_ua('Research QUBE {}'), 'Accept-Encoding':'identity'}
RAW=pathlib.Path('/home/willi/Research-workspace/AGENTS/QUBE/collection/events/sources/raw/sec')
def get(url):
    time.sleep(0.3)
    with urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=60) as r: return r.read()
CIK={'AAPL':320193,'NVDA':1045810,'MSFT':789019,'AMZN':1018724,'MU':723125}
out=[]
for tk,fd in [('NVDA','2015-05-07'),('NVDA','2017-11-09'),('NVDA','2019-01-28'),('NVDA','2022-08-08'),('NVDA','2024-05-22'),('MSFT','2025-10-29'),('AAPL','2019-01-02')]:
    d=json.load(open(RAW/f'submissions_8K_{tk}.json'))
    x=[r for r in d['eight_k'] if r['filingDate']==fd and '2.02' in r['items']][0]
    url=f'https://www.sec.gov/Archives/edgar/data/{CIK[tk]}/{x["accessionNumber"].replace("-","")}/{x["primaryDocument"]}'
    t=get(url).decode('utf-8','replace')
    txt=' '.join(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style).*?</\1>',' ',t))).split())
    m=re.search(r'Item 2\.02.{0,900}',txt)
    s=f'## {tk} {fd} {url}\n{m.group(0) if m else txt[:900]}\n'
    out.append(s); print(s)
(RAW/'anomaly_item202_text.txt').write_text('\n'.join(out))
