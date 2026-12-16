"""How often does HY (start 391 [12/15]) print >= 400 on one of the next 3 cells (12/16, 12/17, 12/18)?
Counts actual past 3-day paths (overlapping) and resampled single days. FRED BAMLH0A0HYM2 via fetch.py. Unscored context."""
import sys, random
sys.path.insert(0, 'FORGE/tools/market-data')
import fetch
r = fetch.fred_fetch('BAMLH0A0HYM2', 780)
obs = r if isinstance(r, list) else r.get('observations') or r.get('data')
v = {}
for o in obs:
    d = o.get('date') if isinstance(o, dict) else o[0]
    x = o.get('value') if isinstance(o, dict) else o[1]
    try: v[d] = round(float(x) * 100)
    except (TypeError, ValueError): pass
ds = sorted(v); L = [v[d] for d in ds]
ch = [b - a for a, b in zip(L, L[1:])]
print('cells', len(L), ds[0], 'to', ds[-1], 'last', L[-1])
NEED = 400 - L[-1]
random.seed(1216)
for n in (60, 250, len(ch)):
    s = ch[-n:]
    paths = [s[i:i+3] for i in range(len(s)-2)]
    hit = lambda p: max(p[0], p[0]+p[1], sum(p)) >= NEED
    emp = sum(map(hit, paths))
    sim = sum(hit([random.choice(s) for _ in range(3)]) for _ in range(40000)) / 400
    # after a first day at or under -3 (the 12/16 rally case)
    two = [s[i:i+2] for i in range(len(s)-1)]
    cond = sum(max(p[0], sum(p)) >= NEED + 3 for p in two)
    print(f'last {n}: need +{NEED}; past 3-day paths {emp}/{len(paths)} = {100*emp/len(paths):.0f}%; resampled {sim:.0f}%; if 12/16 prints 388, 2-day paths {cond}/{len(two)} = {100*cond/len(two):.0f}%')
