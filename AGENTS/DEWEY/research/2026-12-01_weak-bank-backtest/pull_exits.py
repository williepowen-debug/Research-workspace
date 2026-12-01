"""Exit labels: every inactive FDIC institution (api.fdic.gov/banks/institutions, ACTIVE:0) with its closing change code CHANGEC1 and end date,
plus the description of each code seen (one api.fdic.gov/banks/history institution-level event per code).
Run from repo root: python3 AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest/pull_exits.py AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest/fdic
"""
import json, sys, time, gzip, hashlib, urllib.request, urllib.parse, datetime, os
OUT = sys.argv[1]
def get(url):
    for a in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-client'}), timeout=180).read()
        except Exception as e: print('retry', e, flush=True); time.sleep(5)
    print('STOP', url); sys.exit(1)
rows, off, total, hashes = [], 0, None, []
while total is None or off < total:
    url = 'https://api.fdic.gov/banks/institutions?' + urllib.parse.urlencode({'filters': 'ACTIVE:0', 'fields': 'CERT,NAME,ACTIVE,CHANGEC1,CHANGEC2,ENDEFYMD,EFFDATE,BKCLASS,STALP', 'limit': '10000', 'offset': str(off), 'format': 'json', 'sort_by': 'CERT', 'sort_order': 'ASC'})
    raw = get(url); j = json.loads(raw); total = j['meta']['total']; hashes.append(hashlib.sha256(raw).hexdigest())
    rows += [r['data'] for r in j['data']]; off += 10000; print('institutions', len(rows), total, flush=True); time.sleep(1)
if len(rows) != total: print('STOP short', len(rows), total); sys.exit(1)
codes = sorted({r.get('CHANGEC1') for r in rows if r.get('CHANGEC1') is not None})
desc = {}
for c in codes:
    url = 'https://api.fdic.gov/banks/history?' + urllib.parse.urlencode({'filters': f'CHANGECODE:{c}', 'fields': 'CHANGECODE,CHANGECODE_DESC', 'limit': '1', 'format': 'json'})
    j = json.loads(get(url)); desc[c] = j['data'][0]['data'].get('CHANGECODE_DESC') if j['data'] else None; time.sleep(0.5)
json.dump({'retrieved_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'total': total, 'page_sha256': hashes, 'code_desc': desc, 'rows': rows}, gzip.open(f'{OUT}/institutions-inactive.json.gz', 'wt'))
print('codes', desc)
