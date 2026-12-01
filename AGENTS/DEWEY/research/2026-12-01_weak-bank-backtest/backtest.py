"""Backtest of the 11/28 weak-bank sets and the 11/11 concentration screen, 2006-03-31 to 2026-09-30 (PREREG_2026-11-30.md).
Run from repo root: python3 AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest/backtest.py
Inputs: fdic/ (2006-2018 pulls, failed-banks.csv, institutions-inactive.json.gz) and the 11/28 pulls (2019-2026).
The set logic is NOT retyped: functions n, nr, cblr_line and sets are taken from the 11/28 pool.py source by ast and exec'd,
after checking that file's sha256 equals the pre-registered value.
Outputs (out/): quarter-outcomes.tsv, era-summary.tsv, failures-recall.tsv, recall-summary.tsv, distinct-banks.tsv,
  conc-screen-flags.tsv, summary.json.
"""
import json, gzip, os, csv, io, ast, hashlib, datetime, collections
B = 'AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest/'
OLDB = 'AGENTS/DEWEY/research/2026-11-28_weak-bank-pool/'
POOL = OLDB + 'pool.py'
PREREG_SHA = '875cafe2ef73dc54422b77bd598a4107730e3d31e4bcc118af8709c999e2883e'
src = open(POOL, 'rb').read()
assert hashlib.sha256(src).hexdigest() == PREREG_SHA, 'pool.py changed since pre-registration'
src = src.decode()
NS = {}
for node in ast.parse(src).body:
    if isinstance(node, ast.FunctionDef) and node.name in ('n', 'nr', 'cblr_line', 'sets'):
        exec(compile(ast.get_source_segment(src, node), POOL, 'exec'), NS)
    if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', None) == 'K':
        exec(compile(ast.get_source_segment(src, node), POOL, 'exec'), NS)
n, sets, K = NS['n'], NS['sets'], NS['K']
SETS = ['1a_rbc_reporters', '1b_below_adequate', '1c_below_undercap', '1d_critical_proxy', '2_texas', '3_qloss', '4_brokered_thin', 'any']
ERA_SETS = ['era_1a_rbc', 'era_1b', 'era_1c', 'era_any']
CONC = ['conc50_G1G2', 'conc25_G1G2', 'conc50_G3', 'conc25_G3', 'conc50_G0', 'conc25_G0']
ALL = SETS + ERA_SETS + CONC

def path(d, tag=''): return (B + 'fdic/' if d < '20190101' else OLDB + 'fdic/') + f'fdic-{tag}{d}.json.gz'
D = sorted({f[5:13] for f in os.listdir(B + 'fdic') if f.startswith('fdic-2') and f.endswith('.json.gz')} |
           {f[5:13] for f in os.listdir(OLDB + 'fdic') if f.startswith('fdic-2') and f.endswith('.json.gz')})
def qd(d): return datetime.date(int(d[:4]), int(d[4:6]), int(d[6:]))
def load(d):
    t1 = {r['data']['CERT']: r['data'].get('RBCT1') for r in json.load(gzip.open(path(d, 't1-')))['data']}
    out = {r['data']['CERT']: r['data'] for r in json.load(gzip.open(path(d)))['data'] if r['data'].get('BKCLASS') not in ('OI', 'NC')}
    for c, r in out.items(): r['RBCT1'] = t1.get(c)
    return out

def era_sets(r, d):
    """Pre-declared sensitivity ERA: pre-2015 PCA lines (tier 1 well 6 / adequate 4 / sig. under 3; no CET1). From 2015-03-31 = primary lines."""
    tr, t1, c1, lev = NS['nr'](r.get('RBCRWAJ')), NS['nr'](r.get('RBC1RWAJ')), NS['nr'](r.get('IDT1CER')), NS['nr'](r.get('RBC1AAJ'))
    rbc = bool(tr and tr > 0)
    if d >= '20150331' or not rbc: return None
    def below(lines): return any(v is not None and v < L for v, L in zip((tr, t1, lev), lines))
    return {'era_1a_rbc': below((10, 6, 5)), 'era_1b': below((8, 4, 4)), 'era_1c': below((6, 3, 3))}

# ---------- membership ----------
data, mem, fallback = {}, {}, {}
prev = None
for i, d in enumerate(D):
    cur = load(d); data[d] = cur; m = {k: set() for k in ALL}; fb = 0
    for c, r in cur.items():
        s, rbc = sets(r, prev.get(c) if prev else None, d)
        if i == 0: s['3_qloss'] = None
        if n(r.get('RBCT1')) is None: fb += 1
        for k in SETS:
            if s.get(k): m[k].add(c)
        e = era_sets(r, d)
        if e is None:   # post-2015 or leverage-only bank: ERA = primary
            e = {'era_1a_rbc': s['1a_rbc_reporters'], 'era_1b': s['1b_below_adequate'], 'era_1c': s['1c_below_undercap']}
        for k, v in e.items():
            if v: m[k].add(c)
        if any(e.values()) or any(s.get(k) for k in ('1d_critical_proxy', '2_texas', '3_qloss', '4_brokered_thin')): m['era_any'].add(c)
    # 11/11 concentration screen
    if prev is not None:
        def band(a, nm):
            if a is None: return None
            if nm == 'G1G2': return 'G1' if 10_000_000 <= a <= 100_000_000 else ('G2' if 1_000_000 <= a < 10_000_000 else None)
            if nm == 'G3': return 'G3' if a < 1_000_000 else None
            if nm == 'G0': return 'G0' if a > 100_000_000 else None
        for nm in ('G1G2', 'G3', 'G0'):
            for b in ({'G1', 'G2'} if nm == 'G1G2' else {nm}):
                now = {c: r for c, r in cur.items() if band(n(r.get('ASSET')), nm) == b}
                was = {c: r for c, r in prev.items() if band(n(r.get('ASSET')), nm) == b}
                s_now = sum(n(r.get('NCLNLS')) for r in now.values() if n(r.get('NCLNLS')) is not None)
                s_was = sum(n(r.get('NCLNLS')) for r in was.values() if n(r.get('NCLNLS')) is not None)
                chg = s_now - s_was
                if chg <= 0: continue
                for c, r in now.items():
                    a, p = n(r.get('NCLNLS')), (n(prev[c].get('NCLNLS')) if c in prev else None)
                    if a is None or p is None: continue
                    sh = (a - p) / chg
                    if sh >= 0.5: m['conc50_' + nm].add(c)
                    if sh >= 0.25: m['conc25_' + nm].add(c)
    mem[d] = m; fallback[d] = fb; prev = cur

# ---------- outcomes ----------
fb_raw = open(B + 'fdic/failed-banks.csv', 'rb').read()
rows = list(csv.reader(io.StringIO(fb_raw.decode('utf-8-sig', 'replace'))))
FAIL = {}
for f in rows[1:]:
    cd = datetime.datetime.strptime(f[5].strip(), '%d-%b-%y').date()
    c = int(f[3]); FAIL.setdefault(c, []).append((cd, f[0].strip(), f[2].strip()))
INST = json.load(gzip.open(B + 'fdic/institutions-inactive.json.gz', 'rt'))
EXIT = {r['CERT']: (r.get('CHANGEC1'), r.get('ENDEFYMD')) for r in INST['rows']}
FAILCODES, ASSIST, UNASSIST, VOL = {211, 215, 216, 217, 230, 235}, {213}, {221, 222, 223, 224, 225}, {240}
def fail_in(c, lo, hi):
    return any(lo < x[0] <= hi for x in FAIL.get(c, []))
def outcome(c, i, H):
    lo, hi = qd(D[i]), qd(D[i + H])
    if fail_in(c, lo, hi): return 'FAILED'
    if c in data[D[i + H]]: return 'SURVIVED'
    code = EXIT.get(c, (None, None))[0]
    if code in ASSIST: return 'ASSISTED_MERGER'
    if code in UNASSIST: return 'MERGER'
    if code in VOL: return 'VOLUNTARY_CLOSE'
    if code in FAILCODES: return 'FAILURE_CODE_NOT_ON_LIST'
    return 'OTHER_EXIT'
OUTC = ['FAILED', 'SURVIVED', 'MERGER', 'ASSISTED_MERGER', 'VOLUNTARY_CLOSE', 'FAILURE_CODE_NOT_ON_LIST', 'OTHER_EXIT']
def era_of_q(d): y = int(d[:4]); return '2006-2007' if y <= 2007 else ('2008-2012' if y <= 2012 else '2013-2026')
qrows = []
agg = collections.defaultdict(lambda: collections.Counter())   # (era, set, H) -> Counter of outcomes ; set 'ALLBANKS' = base
for i, d in enumerate(D):
    for H in (4, 8):
        if i + H >= len(D): continue
        allo = {c: outcome(c, i, H) for c in data[d]}
        for k in ALL + ['ALLBANKS']:
            members = data[d].keys() if k == 'ALLBANKS' else mem[d][k]
            cnt = collections.Counter(allo[c] for c in members)
            for e in (era_of_q(d), 'ALL'):
                agg[(e, k, H)].update(cnt); agg[(e, k, H)]['_n'] += len(members); agg[(e, k, H)]['_q'] += 1
            qrows.append([d, H, k, len(members)] + [cnt[o] for o in OUTC])
os.makedirs(B + 'out', exist_ok=True)
with open(B + 'out/quarter-outcomes.tsv', 'w') as fh:
    fh.write('\t'.join(['REPDTE', 'horizon_q', 'set', 'flagged'] + OUTC) + '\n')
    for r in qrows: fh.write('\t'.join(map(str, r)) + '\n')
summ = []
for (e, k, H), c in sorted(agg.items()):
    nflag = c['_n']; nf = c['FAILED']
    base = agg[(e, 'ALLBANKS', H)]
    br = base['FAILED'] / base['_n'] if base['_n'] else None
    prec = nf / nflag if nflag else None
    summ.append([e, k, H, c['_q'], nflag, nf, nflag - nf, round(100 * (nflag - nf) / nflag, 2) if nflag else '',
                 c['SURVIVED'], c['MERGER'], c['ASSISTED_MERGER'], c['VOLUNTARY_CLOSE'], c['FAILURE_CODE_NOT_ON_LIST'], c['OTHER_EXIT'],
                 round(100 * prec, 3) if prec is not None else '', round(100 * br, 4) if br else '', round(prec / br, 1) if (prec is not None and br) else ''])
with open(B + 'out/era-summary.tsv', 'w') as fh:
    fh.write('\t'.join(['era_by_flag_quarter', 'set', 'horizon_q', 'quarters', 'flagged_bank_quarters', 'failed_within_H', 'did_not_fail', 'false_alarm_pct',
                        'survived', 'unassisted_merger', 'assisted_merger', 'voluntary_close', 'failure_code_not_on_list', 'other_exit',
                        'precision_pct', 'base_rate_pct_all_banks', 'lift']) + '\n')
    for r in summ: fh.write('\t'.join(map(str, r)) + '\n')

# ---------- recall ----------
RUNS = {24735, 57053, 59017}
def era_of_fail(cd, c):
    if c in RUNS: return '2023 deposit runs'
    y = cd.year
    return '2006-2007' if y <= 2007 else '2008-2012' if y <= 2012 else '2013-2022' if y <= 2022 else '2023-2026 other'
frows = []
for c, lst in FAIL.items():
    for cd, name, st in lst:
        if cd <= qd(D[0]): continue
        qs = [d for d in D if qd(d) < cd]
        rep = [d for d in qs if c in data[d]]
        last4, last8 = qs[-4:], qs[-8:]
        r = [name, c, st, cd.isoformat(), era_of_fail(cd, c), rep[-1] if rep else '', round((n(data[rep[-1]][c].get('ASSET')) or 0) / 1e6, 3) if rep else '', len(qs)]
        for k in SETS + ['era_any', 'conc50_G1G2', 'conc25_G1G2', 'conc50_G3', 'conc25_G3']:
            fl = [d for d in qs if c in mem[d][k]]
            first = fl[0] if fl else ''
            lead = sum(1 for x in qs if x >= first) if first else ''
            late_only = bool(fl) and all((cd - qd(x)).days <= 60 for x in fl)
            r += [first, lead, int(bool(rep) and rep[-1] in fl), int(any(x in fl for x in last4)), int(any(x in fl for x in last8)), int(late_only)]
        frows.append(r)
hdr = ['bank', 'cert', 'state', 'closed', 'era', 'last_report', 'last_assets_$B', 'quarters_of_lookback']
for k in SETS + ['era_any', 'conc50_G1G2', 'conc25_G1G2', 'conc50_G3', 'conc25_G3']:
    hdr += [f'{k}_first', f'{k}_lead_q', f'{k}_in_last_report', f'{k}_in_last4', f'{k}_in_last8', f'{k}_only_within_60d']
frows.sort(key=lambda r: r[3])
with open(B + 'out/failures-recall.tsv', 'w') as fh:
    fh.write('\t'.join(hdr) + '\n')
    for r in frows: fh.write('\t'.join(map(str, r)) + '\n')
# recall summary
idx = {h: j for j, h in enumerate(hdr)}
rs = []
for e in ['ALL', '2006-2007', '2008-2012', '2013-2022', '2023 deposit runs', '2023-2026 other']:
    sub = [r for r in frows if e == 'ALL' or r[4] == e]
    norep = sum(1 for r in sub if not r[5])
    for k in SETS + ['era_any', 'conc50_G1G2', 'conc25_G1G2', 'conc50_G3', 'conc25_G3']:
        ever = sum(1 for r in sub if r[idx[f'{k}_first']])
        leads = sorted(r[idx[f'{k}_lead_q']] for r in sub if r[idx[f'{k}_first']])
        rs.append([e, k, len(sub), norep, ever, sum(r[idx[f'{k}_in_last_report']] for r in sub), sum(r[idx[f'{k}_in_last4']] for r in sub),
                   sum(r[idx[f'{k}_in_last8']] for r in sub), sum(r[idx[f'{k}_only_within_60d']] for r in sub),
                   leads[len(leads) // 2] if leads else ''])
with open(B + 'out/recall-summary.tsv', 'w') as fh:
    fh.write('\t'.join(['era_by_closing', 'set', 'failures', 'failures_with_no_report_in_data', 'flagged_ever_before_close', 'flagged_in_last_report',
                        'flagged_in_last4_quarter_ends', 'flagged_in_last8_quarter_ends', 'flags_only_within_60d_of_close', 'median_first_entry_lead_q']) + '\n')
    for r in rs: fh.write('\t'.join(map(str, r)) + '\n')

# ---------- distinct banks per era (first flag in era; failed within 8 quarters of it) ----------
dist = []
for e in ['2006-2007', '2008-2012', '2013-2026']:
    qs = [i for i, d in enumerate(D) if era_of_q(d) == e]
    for k in SETS + ['era_any', 'conc50_G1G2', 'conc25_G1G2']:
        first = {}
        for i in qs:
            for c in mem[D[i]][k]: first.setdefault(c, i)
        cens = sum(1 for c, i in first.items() if i + 8 >= len(D))
        ok = {c: i for c, i in first.items() if i + 8 < len(D)}
        failed = sum(1 for c, i in ok.items() if fail_in(c, qd(D[i]), qd(D[i + 8])))
        dist.append([e, k, len(first), cens, len(ok), failed, len(ok) - failed, round(100 * (len(ok) - failed) / len(ok), 1) if ok else ''])
with open(B + 'out/distinct-banks.tsv', 'w') as fh:
    fh.write('\t'.join(['era_by_flag_quarter', 'set', 'distinct_banks_flagged', 'censored_first_flag_after_2024-09', 'evaluable', 'failed_within_8q_of_first_flag', 'did_not_fail', 'false_alarm_pct']) + '\n')
    for r in dist: fh.write('\t'.join(map(str, r)) + '\n')
# concentration-screen flags list (bank-quarters; names only in the saved file, the report names none still operating)
with open(B + 'out/conc-screen-flags.tsv', 'w') as fh:
    fh.write('REPDTE\tscreen\tcert\tname\n')
    for d in D:
        for k in CONC:
            for c in sorted(mem[d][k]): fh.write(f"{d}\t{k}\t{c}\t{data[d][c].get('NAME')}\n")
# yearly base rate: failures in calendar year / banks in population at prior year-end
yb = []
for y in range(2007, 2027):
    d0 = f'{y-1}1231'
    if d0 not in data: continue
    nf = sum(1 for c, l in FAIL.items() for x in l if x[0].year == y)
    yb.append([y, len(data[d0]), nf, round(100 * nf / len(data[d0]), 3)])
json.dump({'quarters': len(D), 'first': D[0], 'last': D[-1], 'failed_csv_sha256': hashlib.sha256(fb_raw).hexdigest(),
           'pool_py_sha256': PREREG_SHA, 'rbct1_null_by_quarter': fallback, 'yearly_base_rate': yb,
           'union_count_by_quarter': {d: len(mem[d]['any']) for d in D}, 'banks_by_quarter': {d: len(data[d]) for d in D}},
          open(B + 'out/summary.json', 'w'), indent=1)
print('quarters', len(D), D[0], D[-1], 'failures evaluated', len(frows))
