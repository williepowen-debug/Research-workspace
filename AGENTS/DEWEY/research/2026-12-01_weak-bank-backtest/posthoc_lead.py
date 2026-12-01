"""POST-HOC (not pre-registered; added 2026-11-30 after seeing results): early-warning recall.
For each failure, was the bank in the set in ANY of quarter-ends 4 to 8 before closing (qs[-8:-3]), i.e. a flag at least 4 quarter-ends
ahead? Uses backtest.py's membership; run from repo root after backtest.py. Writes out/posthoc-early-recall.tsv."""
import runpy, collections
G = runpy.run_path('AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest/backtest.py')
D, mem, FAIL, qd, era = G['D'], G['mem'], G['FAIL'], G['qd'], G['era_of_fail']
KS = G['SETS'] + ['conc50_G1G2', 'conc25_G1G2']
cnt = collections.defaultdict(collections.Counter)
for c, l in FAIL.items():
    for cd, name, st in l:
        if cd <= qd(D[0]): continue
        qs = [d for d in D if qd(d) < cd]
        if len(qs) < 8: continue
        e = era(cd, c); win = qs[-8:-3]
        for E in (e, 'ALL'):
            cnt[E]['_n'] += 1
            for k in KS:
                if any(c in mem[d][k] for d in win): cnt[E][k] += 1
with open('AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest/out/posthoc-early-recall.tsv', 'w') as fh:
    fh.write('era_by_closing\tfailures_with_8q_lookback\t' + '\t'.join(KS) + '\n')
    for E in ['ALL', '2008-2012', '2013-2022', '2023 deposit runs', '2023-2026 other']:
        fh.write('\t'.join(map(str, [E, cnt[E]['_n']] + [cnt[E][k] for k in KS])) + '\n')
