import sys, json, time, urllib.request, pathlib, re, html, csv
sys.path.insert(0, '/home/willi/Research-workspace/scripts')
from sec_contact import sec_ua
H={'User-Agent': sec_ua('Research QUBE {}'), 'Accept-Encoding':'identity'}
RAW=pathlib.Path('/home/willi/Research-workspace/AGENTS/QUBE/collection/events/sources/raw/sec')
def get(url):
    time.sleep(0.3)
    with urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=60) as r: return r.read()
lines=[]
for tk,cik,fd in [('AAPL',320193,'2024-08-01'),('MU',723125,'2015-01-06')]:
    d=json.load(open(RAW/f'submissions_8K_{tk}.json'))
    x=[r for r in d['eight_k'] if r['filingDate']==fd and '2.02' in r['items']][0]; acc=x['accessionNumber']
    hdr=get(f'https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace("-","")}/{acc}-index-headers.html').decode('latin-1')
    m=re.search(r'ACCEPTANCE-DATETIME[^0-9]*(\d{14})',hdr)
    lines.append(f'{tk} {acc} submissions_acceptanceDateTime={x["acceptanceDateTime"]} index-headers_ACCEPTANCE-DATETIME={m.group(1) if m else None}')
(RAW/'tzcheck_AAPL_2024-08-01_index-headers.txt').unlink(missing_ok=True)
(RAW/'tzcheck_acceptance_times.txt').write_text('\n'.join(lines)+'\n'); print('\n'.join(lines))
# retry errored rows
p=RAW/'exhibit_heads.tsv'; rows=list(csv.reader(open(p),delimiter='\t'))
for row in rows[1:]:
    if row[6].startswith('ERR'):
        tk,acc=row[0],row[1]; cik=json.load(open(RAW/f'submissions_8K_{tk}.json'))['cik']
        base=f'https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace("-","")}/'
        files=[i['name'] for i in json.loads(get(base+'index.json'))['directory']['item']]
        ex=[f for f in files if re.search(r'ex-?99|ex991|exhibit99', f, re.I)]
        exf=sorted(ex)[0]; t=get(base+exf).decode('utf-8','replace')
        txt=' '.join(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style).*?</\1>',' ',t))).split())
        dl=re.search(r'((?:January|February|March|April|May|June|July|August|September|October|November|December)\.? \d{1,2},? \d{4})',txt)
        row[5:11]=[exf,base+exf,dl.group(1) if dl else '','','retried',txt[:600]]; print('fixed',acc,exf,row[7])
csv.writer(open(p,'w',newline=''),delimiter='\t',lineterminator='\n').writerows(rows)
