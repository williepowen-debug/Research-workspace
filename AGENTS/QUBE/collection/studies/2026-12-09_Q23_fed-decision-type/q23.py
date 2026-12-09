# Q23 as defined in AGENTS/QUBE/collection/QUESTIONS.md (commit 328998c406, before any outcome).
# Descriptive tape study on QQQ; the Fed read is HENRY's. Reads only saved frames (no live fetch).
import os, glob
import numpy as np, pandas as pd

H = os.path.dirname(os.path.abspath(__file__))
Q20 = os.path.join(H, '..', '2026-12-08_Q20_fed-days')
frame = glob.glob(os.path.join(Q20, 'inputs', '2026-12-08_refetch-2224ET', 'frame1_*.csv'))[0]
q = pd.read_csv(frame, index_col=0)
q.index = pd.to_datetime(q.index, utc=True).tz_convert('America/New_York').tz_localize(None).normalize()
q = q.loc[:'2026-12-07']
c = q['Close']
idx = c.index

def rd(name):
    f = pd.read_csv(os.path.join(H, 'inputs', name))
    f.columns = ['d', 'v']
    f['d'] = pd.to_datetime(f['d']); f['v'] = pd.to_numeric(f['v'], errors='coerce')
    return f.dropna().set_index('d')['v']
tgt = pd.concat([rd('FRED_DFEDTAR.csv').loc[:'2008-12-15'], rd('FRED_DFEDTARU.csv')]).sort_index()
def at(d): return tgt.loc[:d].iloc[-1]

lines = [l.strip() for l in open(os.path.join(Q20, 'FOMC_DATES.txt'))]
sched = [pd.Timestamp(l) for l in lines if l[:2] == '20' and l <= '2026-12-07']
unsched = [pd.Timestamp(x) for x in ['2008-01-22', '2008-10-08', '2020-03-03', '2020-03-15']]

hi252 = c.rolling(252, min_periods=200).max()
HZ = [('D0', -1, 0), ('D1', 0, 1), ('W', 0, 5), ('M', 0, 21)]

def row(d):
    if d not in idx:  # a Sunday decision (2020-03-15): use the next session as t
        d = idx[idx > d][0]
    i = idx.get_loc(d)
    ch = at(d + pd.Timedelta(days=3)) - at(d - pd.Timedelta(days=1))
    r = dict(d=d, chg=ch, typ='HIKE' if ch > 1e-9 else 'CUT' if ch < -1e-9 else 'HOLD',
             depth=c.iloc[i - 1] / hi252.iloc[i - 1] - 1)
    for k, a, b in HZ:
        r[k] = c.iloc[i + b] / c.iloc[i + a] - 1 if i + b < len(c) else np.nan
    return r

t = pd.DataFrame([row(d) for d in sched]).set_index('d')
base = {}
for k, a, b in HZ:
    n = b - a
    x = (c.shift(-n) / c - 1).dropna()
    base[k] = ((x > 0).mean(), x.median())

print(f"meetings {len(t)} ({t.index[0].date()}..{t.index[-1].date()}); types: " +
      ", ".join(f"{k} {v}" for k, v in t.typ.value_counts().items()))
print("drift baseline, every session 2004-01-02..2026-12-07: " +
      "; ".join(f"{k} up {base[k][0]*100:.0f}% median {base[k][1]*100:+.2f}%" for k in base))
print("horizons: D0 decision day (close t-1 to t), D1 next day, W t to t+5, M t to t+21 sessions\n")

def stat(x, k):
    v = x[k].dropna(); p0 = base[k][0]; n = len(v)
    if n == 0: return n, np.nan, np.nan, np.nan
    p = (v > 0).mean(); z = (p - p0) / np.sqrt(p0 * (1 - p0) / n)
    return n, p, v.median(), z

for typ in ['HIKE', 'CUT', 'HOLD']:
    x = t[t.typ == typ]
    print(f"[{typ}] n={len(x)}")
    labs = []
    for k, _, _ in HZ:
        n, p, med, z = stat(x, k)
        g = p - base[k][0]
        halves = []
        for a_, b_ in [('2004', '2015'), ('2016', '2026')]:
            nh, ph, mh, _ = stat(x.loc[a_:b_], k)
            halves.append((nh, ph - base[k][0] if nh else np.nan, mh))
        ok = (abs(z) >= 3 and all(nh > 0 and np.sign(gh) == np.sign(g) and abs(gh) >= abs(g) / 2 for nh, gh, _ in halves))
        labs.append(ok)
        print(f"   {k}: up {p*100:.0f}% (drift {base[k][0]*100:.0f}%, gap {g*100:+.1f}, z {z:+.2f}), median {med*100:+.2f}% (drift {base[k][1]*100:+.2f}%)"
              f" | 2004-15 n={halves[0][0]} gap {halves[0][1]*100:+.1f} med {halves[0][2]*100:+.2f}% | 2016-26 n={halves[1][0]} gap {halves[1][1]*100:+.1f} med {halves[1][2]*100:+.2f}%")
    lab = 'TOO FEW TO SAY' if len(x) < 20 else 'TESTED, INFORMATIVE' if any(labs) else 'TESTED, NO EDGE'
    print(f"   -> {lab}  (12 looks across 3 types x 4 horizons)\n")

print("DESCRIPTIVE ONLY: every HIKE meeting (target change, depth under 252-session high close on t-1)")
hk = t[t.typ == 'HIKE']
prev = None
for d, r in hk.iterrows():
    first = prev is None or (d - prev).days > 365
    prev = d
    print(f"   {d.date()} {r.chg:+.2f} depth {r.depth*100:+.1f}%{' FIRST' if first else ''}: D0 {r.D0*100:+.2f}% D1 {r.D1*100:+.2f}% W {r.W*100:+.2f}% M {r.M*100:+.2f}%")
def sub(x, name):
    s = "; ".join(f"{k} up {(x[k].dropna()>0).mean()*100:.0f}% med {x[k].median()*100:+.2f}% (n {x[k].notna().sum()})" for k, _, _ in HZ)
    print(f"   {name} n={len(x)}: {s}")
gaps = hk.index.to_series().diff().dt.days
sub(hk[(gaps.isna()) | (gaps > 365)], 'first hike in 12 months')
sub(hk[hk.depth <= -0.10], 'hikes with QQQ 10%+ under its high')
print("\nDESCRIPTIVE ONLY: unscheduled decisions")
for d in unsched:
    r = row(d)
    print(f"   {d.date()} {r['typ']} {r['chg']:+.2f}: D0 {r['D0']*100:+.2f}% D1 {r['D1']*100:+.2f}% W {r['W']*100:+.2f}% M {r['M']*100:+.2f}% depth {r['depth']*100:+.1f}%")
