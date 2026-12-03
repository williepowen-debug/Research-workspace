import sys, json, time, urllib.request, pathlib, re, html, csv
sys.path.insert(0, '/home/willi/Research-workspace/scripts')
from sec_contact import sec_ua
H={'User-Agent': sec_ua('Research QUBE {}'), 'Accept-Encoding':'identity'}
RAW=pathlib.Path('/home/willi/Research-workspace/AGENTS/QUBE/collection/events/sources/raw/sec')
def get(url):
    time.sleep(0.2)
    with urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=60) as r: return r.read()
# timezone check on one filing
d=json.load(open(RAW/'submissions_8K_AAPL.json'))
x=[r for r in d['eight_k'] if r['filingDate']=='2024-08-01' and '2.02' in r['items']][0]
acc=x['accessionNumber']; cik=d['cik']
hdr=get(f'https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace("-","")}/{acc}-index-headers.html').decode('latin-1')
m=re.search(r'ACCEPTANCE-DATETIME:\s*(\d+)',hdr)
(RAW/'tzcheck_AAPL_2024-08-01_index-headers.txt').write_text(f'submissions acceptanceDateTime={x["acceptanceDateTime"]}\nindex-headers ACCEPTANCE-DATETIME={m.group(1) if m else None}\n')
print('tz check', x['acceptanceDateTime'], m.group(1) if m else None)
out=open(RAW/'exhibit_heads.tsv','w',newline='')
w=csv.writer(out,delimiter='\t',lineterminator='\n')
w.writerow(['ticker','accession','filingDate','acceptanceDateTime','items','exhibit_file','exhibit_url','dateline','title_line','kw_hits','head'])
for tk in ['AAPL','NVDA','MSFT','AMZN','MU']:
    d=json.load(open(RAW/f'submissions_8K_{tk}.json')); cik=d['cik']
    for r in sorted([r for r in d['eight_k'] if '2.02' in r['items']], key=lambda r:r['filingDate']):
        acc=r['accessionNumber']; base=f'https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace("-","")}/'
        try:
            idx=json.loads(get(base+'index.json'))
            files=[i['name'] for i in idx['directory']['item']]
            ex=[f for f in files if re.search(r'(ex|exhibit)[-_]?99[-_.]?0?1|ex991|dex991|exhibit991|ex-99', f, re.I) and f.lower().endswith(('.htm','.html','.txt'))]
            if not ex: ex=[f for f in files if '99' in f and f.lower().endswith(('.htm','.html'))]
            exf=sorted(ex)[0] if ex else r['primaryDocument']
            t=get(base+exf).decode('utf-8','replace')
            txt=' '.join(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style).*?</\1>',' ',t))).split())
            months='January|February|March|April|May|June|July|August|September|October|November|December'
            dl=re.search(rf'((?:{months})\.? \d{{1,2}},? \d{{4}})',txt)
            kws=sorted(set(k for k in ['preliminary','update','recast','restat','revis','letter','guidance','outlook','conference call','webcast'] if k in txt[:6000].lower()))
            title=re.search(r'(?i)(reports?|announces?|posts?)[^.]{0,140}(results|quarter|revenue)[^.]{0,60}',txt[:3000])
            w.writerow([tk,acc,r['filingDate'],r['acceptanceDateTime'],r['items'],exf,base+exf,dl.group(1) if dl else '',title.group(0) if title else '',','.join(kws),txt[:600]])
        except Exception as e:
            w.writerow([tk,acc,r['filingDate'],r['acceptanceDateTime'],r['items'],'','ERR '+repr(e),'','','',''])
            print('ERR',tk,acc,e)
        out.flush()
    print(tk,'done')
