"""Pre-declared field-availability check (PREREG § C), run BEFORE any set is computed.
Run from repo root: python3 AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest/avail.py
Writes out/field-availability.tsv: per quarter, in-population banks (BKCLASS not OI/NC), and for each field the count null
(and for ratio fields null-or-zero), overall and for savings institutions (BKCLASS SA/SB) separately. Also verifies every
saved payload hash against its meta file.
"""
import json, gzip, os, hashlib
B = 'AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest/'
OLD = 'AGENTS/DEWEY/research/2026-11-28_weak-bank-pool/fdic/'
NEW = B + 'fdic/'
def path(d, tag=''):
    return (NEW if d < '20190101' else OLD) + f'fdic-{tag}{d}.json.gz'
D = sorted({f[5:13] for f in os.listdir(NEW) if f.startswith('fdic-2') and f.endswith('.json.gz')} | {f[5:13] for f in os.listdir(OLD) if f.startswith('fdic-2') and f.endswith('.json.gz')})
FIELDS = 'ASSET,EQ,INTAN,LNATRES,NCLNLS,ORE,NETINCQ,BRO,DEP,RBC,RBCRWAJ,RBC1RWAJ,IDT1CER,RBC1AAJ,LNLSGR,RBCT1'.split(',')
RATIOS = {'RBCRWAJ', 'RBC1RWAJ', 'IDT1CER', 'RBC1AAJ'}
bad = []
os.makedirs(B + 'out', exist_ok=True)
with open(B + 'out/field-availability.tsv', 'w') as fh:
    fh.write('\t'.join(['REPDTE', 'banks', 'thrifts_SA_SB'] + [f'{f}_null' for f in FIELDS] + [f'{f}_null_thrift' for f in FIELDS]) + '\n')
    for d in D:
        raws = {}
        for tag in ('', 't1-'):
            raw = gzip.open(path(d, tag)).read(); raws[tag] = raw
            m = path(d, tag).replace('.json.gz', '-meta.json')
            if os.path.exists(m):
                meta = json.load(open(m))
                if meta['sha256_payload'] != hashlib.sha256(raw).hexdigest() or meta['rows'] != meta['total']: bad.append((d, tag))
            else: bad.append((d, tag, 'no meta'))
        t1 = {r['data']['CERT']: r['data'].get('RBCT1') for r in json.loads(raws['t1-'])['data']}
        pop = [r['data'] for r in json.loads(raws[''])['data'] if r['data'].get('BKCLASS') not in ('OI', 'NC')]
        for r in pop: r['RBCT1'] = t1.get(r['CERT'])
        th = [r for r in pop if r.get('BKCLASS') in ('SA', 'SB')]
        def cnt(rows, f):
            if f in RATIOS: return sum(1 for r in rows if not isinstance(r.get(f), (int, float)) or r.get(f) == 0)
            return sum(1 for r in rows if not isinstance(r.get(f), (int, float)))
        fh.write('\t'.join(map(str, [d, len(pop), len(th)] + [cnt(pop, f) for f in FIELDS] + [cnt(th, f) for f in FIELDS])) + '\n')
print('quarters', len(D), D[0], D[-1], 'hash/meta problems:', bad)
