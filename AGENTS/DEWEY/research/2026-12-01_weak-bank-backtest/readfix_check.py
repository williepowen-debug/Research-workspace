"""POST-HOC check of independent read 1 (PROME, 2026-11-30): lead-time counts at 365 and 410 days, 511 of 540 at last report,
any-flag distinct-bank rate. Imports backtest.py by runpy, which re-writes out/ deterministically; run from the repo root or a mirror of it.
Output saved as out/readfix-check.txt."""
import runpy, collections
G = runpy.run_path('AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest/backtest.py')
D, mem, FAIL, qd, data = G['D'], G['mem'], G['FAIL'], G['qd'], G['data']
n8 = n365 = n410 = n_def = 0; mins = []
last_any = last_deep = 0
for c, l in FAIL.items():
    for cd, name, st in l:
        if cd <= qd(D[0]): continue
        qs = [d for d in D if qd(d) < cd]
        rep = [d for d in qs if c in data[d]]
        if rep and c in mem[rep[-1]]['any']:
            last_any += 1
            if any(c in mem[rep[-1]][k] for k in ('1b_below_adequate', '1c_below_undercap', '1d_critical_proxy')): last_deep += 1
        if len(qs) < 8: continue
        n8 += 1; win = qs[-8:]
        mins.append((cd - qd(qs[-4])).days)
        if any(c in mem[d]['any'] for d in qs[-8:-3]): n_def += 1
        if any(c in mem[d]['any'] and (cd - qd(d)).days >= 365 for d in win): n365 += 1
        if any(c in mem[d]['any'] and (cd - qd(d)).days >= 410 for d in win): n410 += 1
mins.sort()
print('failures with 8q lookback', n8, '| author def (4th-8th quarter-ends)', n_def, '| >=365d', n365, '| >=410d', n410)
print('days from 4th quarter-end to closing: min', mins[0], 'median', mins[len(mins)//2], 'max', mins[-1])
print('in union at last report', last_any, '| of which in 1b/1c/1d at that report', last_deep)
# M2: distinct banks first entering union in 2008-2012 era flags
ERA = [d for d in D if '2008' <= d[:4] <= '2012']
idx = {d: i for i, d in enumerate(D)}
banks = collections.defaultdict(list)
for d in ERA:
    for c in mem[d]['any']: banks[c].append(d)
def failed_within(c, d, H=8):
    i = idx[d]
    if i + H >= len(D): return None
    lo, hi = qd(d), qd(D[i + H])
    return any(lo < x[0] <= hi for x in FAIL.get(c, []))
first = sum(1 for c, ds in banks.items() if failed_within(c, ds[0]))
anyf = sum(1 for c, ds in banks.items() if any(failed_within(c, d) for d in ds))
print('2008-12 distinct banks', len(banks), '| failed within 8q of first flag', first, round(100 - 100 * first / len(banks), 1), '| within 8q of any flag', anyf, round(100 - 100 * anyf / len(banks), 1))
a410 = a365 = 0
for c, l in FAIL.items():
    for cd, name, st in l:
        if cd <= qd(D[0]): continue
        qs = [d for d in D if qd(d) < cd]
        if len(qs) < 8: continue
        if any(c in mem[d]['any'] and (cd - qd(d)).days >= 410 for d in qs): a410 += 1
        if any(c in mem[d]['any'] and (cd - qd(d)).days >= 365 for d in qs): a365 += 1
print('any time before closing (no 8-quarter cap): >=365d', a365, '| >=410d', a410)
