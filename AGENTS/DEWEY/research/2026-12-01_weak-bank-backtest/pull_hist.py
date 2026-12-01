"""Backtest pull: FDIC BankFind financials 2006-03-31..2018-12-31 with the 11/28 pull.py field lists, plus a fresh failed-bank CSV.
Run from repo root: python3 AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest/pull_hist.py AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest/fdic
Same request shape, User-Agent and retry rule as 2026-11-28 pull.py. A short count (rows != total) stops the run (exit 1) and keeps nothing for that quarter.
"""
import json, sys, time, gzip, hashlib, urllib.request, urllib.parse, datetime, os
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
F = 'CERT,NAME,REPDTE,STALP,BKCLASS,ASSET,EQ,INTAN,LNATRES,NCLNLS,ORE,NETINCQ,BRO,DEP,RBC,RBCRWAJ,RBC1RWAJ,IDT1CER,RBC1AAJ,LNLSGR'
F2 = 'CERT,REPDTE,RBCT1'
D = [f'{y}{md}' for y in range(2006, 2019) for md in ('0331', '0630', '0930', '1231')]
if len(sys.argv) > 2: D = [d for d in D if d >= sys.argv[2]]
def get(url):
    for a in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-client'}), timeout=180).read()
        except Exception as e: print('retry', e, flush=True); time.sleep(5)
    print('STOP: 4 failures', url, flush=True); sys.exit(1)
def q(fields, d):
    return 'https://api.fdic.gov/banks/financials?' + urllib.parse.urlencode({'filters': f'REPDTE:{d}', 'fields': fields, 'limit': '10000', 'format': 'json', 'sort_by': 'CERT', 'sort_order': 'ASC'})
for d in sorted(D, reverse=True):   # newest first: a stop leaves the most recent contiguous run
    for tag, fields in (('', F), ('t1-', F2)):
        p = f'{OUT}/fdic-{tag}{d}.json.gz'
        if os.path.exists(p): continue
        url = q(fields, d); raw = get(url); j = json.loads(raw); n, t = len(j['data']), j['meta']['total']
        if n != t: print('STOP: short count', d, tag, n, t, flush=True); sys.exit(1)
        open(p, 'wb').write(gzip.compress(raw))
        json.dump({'url': url, 'retrieved_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'rows': n, 'total': t, 'sha256_payload': hashlib.sha256(raw).hexdigest()}, open(f'{OUT}/fdic-{tag}{d}-meta.json', 'w'), indent=1)
        print(d, tag or 'main', n, t, flush=True)
        time.sleep(1)
raw = get('https://www.fdic.gov/bank-failures/download-data.csv'); open(f'{OUT}/failed-banks.csv', 'wb').write(raw)
json.dump({'url': 'https://www.fdic.gov/bank-failures/download-data.csv', 'retrieved_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}, open(f'{OUT}/failed-banks-meta.json', 'w'), indent=1)
print('failed-banks.csv', len(raw), hashlib.sha256(raw).hexdigest(), flush=True)
