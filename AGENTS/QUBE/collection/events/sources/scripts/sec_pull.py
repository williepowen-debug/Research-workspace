import sys, json, time, urllib.request, pathlib
sys.path.insert(0, '/home/willi/Research-workspace/scripts')
from sec_contact import sec_ua
H={'User-Agent': sec_ua('Research QUBE {}'), 'Accept-Encoding':'identity'}
RAW=pathlib.Path('/home/willi/Research-workspace/AGENTS/QUBE/collection/events/sources/raw/sec')
RAW.mkdir(parents=True, exist_ok=True)
CIKS={'AAPL':320193,'NVDA':1045810,'MSFT':789019,'AMZN':1018724,'MU':723125}
def get(url):
    time.sleep(0.2)
    req=urllib.request.Request(url, headers=H)
    with urllib.request.urlopen(req, timeout=60) as r: return r.read()
def cols(block):
    keys=list(block.keys()); n=len(block['accessionNumber'])
    return [{k:block[k][i] for k in keys} for i in range(n)]
out={}
for tk,cik in CIKS.items():
    j=json.loads(get(f'https://data.sec.gov/submissions/CIK{cik:010d}.json'))
    rows=cols(j['filings']['recent'])
    for f in j['filings'].get('files',[]):
        if f['filingTo']>='2014-12-01':
            rows+=cols(json.loads(get('https://data.sec.gov/submissions/'+f['name'])))
    eightk=[r for r in rows if r['form'] in ('8-K','8-K/A') and r['filingDate']>='2014-12-01']
    out[tk]=dict(cik=cik,name=j.get('name'),fiscalYearEnd=j.get('fiscalYearEnd'),n_rows_scanned=len(rows),eight_k=eightk)
    (RAW/f'submissions_8K_{tk}.json').write_text(json.dumps(out[tk],indent=1))
    print(tk, j.get('name'), j.get('fiscalYearEnd'), len(rows), len(eightk), sum('2.02' in r['items'] for r in eightk), min(r['filingDate'] for r in rows))
