"""Yearly roll-up of out/quarter-outcomes.tsv for the union and all banks (report table). Run from repo root after backtest.py.
Writes out/yearly-union.tsv: flag-quarter year, quarters, union bank-quarters, failed within 4 / 8, did not fail (survived / merged / other), rates, base rates."""
import csv, collections
B = 'AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest/'
R = list(csv.DictReader(open(B + 'out/quarter-outcomes.tsv'), delimiter='\t'))
agg = collections.defaultdict(collections.Counter)
for r in R:
    if r['set'] not in ('any', 'ALLBANKS'): continue
    k = (r['REPDTE'][:4], r['set'], r['horizon_q'])
    agg[k]['q'] += 1; agg[k]['n'] += int(r['flagged'])
    for o in ('FAILED', 'SURVIVED', 'MERGER', 'ASSISTED_MERGER', 'VOLUNTARY_CLOSE', 'FAILURE_CODE_NOT_ON_LIST', 'OTHER_EXIT'): agg[k][o] += int(r[o])
with open(B + 'out/yearly-union.tsv', 'w') as fh:
    fh.write('year\tH\tquarters\tunion_bank_quarters\tavg_union_per_quarter\tfailed\tdid_not_fail\tfalse_alarm_pct\tsurvived\tmerged_or_closed\tother_exit\tprecision_pct\tbase_rate_pct\tlift\n')
    for y in sorted({k[0] for k in agg}):
        for H in ('4', '8'):
            u, a = agg.get((y, 'any', H)), agg.get((y, 'ALLBANKS', H))
            if not u: continue
            dnf = u['n'] - u['FAILED']; prec = u['FAILED'] / u['n'] if u['n'] else 0; base = a['FAILED'] / a['n']
            fh.write('\t'.join(map(str, [y, H, u['q'], u['n'], round(u['n'] / u['q'], 1), u['FAILED'], dnf, round(100 * dnf / u['n'], 1) if u['n'] else '',
                u['SURVIVED'], u['MERGER'] + u['ASSISTED_MERGER'] + u['VOLUNTARY_CLOSE'], u['FAILURE_CODE_NOT_ON_LIST'] + u['OTHER_EXIT'],
                round(100 * prec, 2), round(100 * base, 3), round(prec / base, 1) if base else 'n/a (no failures)'])) + '\n')
