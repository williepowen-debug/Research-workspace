# Q41 as defined in AGENTS/KREW/collection/QUESTIONS.md (commit b1bab6047e, before any outcome).
# KRE's tape after Fed decisions by type; mirrors QUBE Q23. Reads saved files only.
import os
import numpy as np, pandas as pd

H = os.path.dirname(os.path.abspath(__file__))
C = os.path.join(H, '..', '..')
END = '2026-12-08'

def px(t):
    f = pd.read_csv(os.path.join(C, 'prices', f'{t}.csv'), parse_dates=['Date']).set_index('Date').loc[:END]
    r = (f.Close + f.Dividends.fillna(0)) / f.Close.shift(1) - 1
    return f.Close, r
kc, kr = px('KRE'); sc, sr = px('SPY')
kr = kr.loc['2006-06-23':]; sr = sr.reindex(kr.index)
idx = kr.index
kgrow = (1 + kr).cumprod(); sgrow = (1 + sr).cumprod()
kc = kc.reindex(idx)

def rd(name):
    f = pd.read_csv(os.path.join(H, 'inputs', name)); f.columns = ['d', 'v']
    f['d'] = pd.to_datetime(f['d']); f['v'] = pd.to_numeric(f['v'], errors='coerce')
    return f.dropna().set_index('d')['v']
tgt = pd.concat([rd('FRED_DFEDTAR.csv').loc[:'2008-12-15'], rd('FRED_DFEDTARU.csv')]).sort_index()
dgs = rd('FRED_DGS10.csv')
def at(s, d): return s.loc[:d].iloc[-1]

lines = [l.strip() for l in open(os.path.join(H, 'inputs', 'FOMC_DATES_from-QUBE-Q20.txt'))]
sched = [pd.Timestamp(l) for l in lines if l[:2] == '20' and '2006-06-23' <= l <= '2026-10-28']
unsched = [pd.Timestamp(x) for x in ['2008-01-22', '2008-10-08', '2020-03-03', '2020-03-15']]

# cross-check 2015+ against KREW's own federalreserve.gov list
ev = pd.read_csv(os.path.join(C, 'events', 'EVENT_DATES.tsv'), sep='\t')
own = set(pd.to_datetime(ev[ev['class'] == 'FOMC'].session_date))
own = {d for d in own if pd.Timestamp('2015-01-01') <= d <= pd.Timestamp('2026-10-28')}
q = {d for d in sched if d >= pd.Timestamp('2015-01-01')}
print(f"cross-check 2015-01-01..2026-10-28: QUBE list {len(q)}, KREW events list {len(own)}; "
      f"only in QUBE's: {sorted(x.date() for x in q - own)}; only in KREW's: {sorted(x.date() for x in own - q)}")

hi252 = kc.rolling(252, min_periods=200).max()
HZ = [('D0', -1, 0), ('D1', 0, 1), ('W', 0, 5), ('M', 0, 21)]

def ret(g, i, a, b):
    return g.iloc[i + b] / g.iloc[i + a] - 1 if 0 <= i + a and i + b < len(g) else np.nan

def row(d):
    if d not in idx: d = idx[idx > d][0]
    i = idx.get_loc(d)
    ch = at(tgt, d + pd.Timedelta(days=3)) - at(tgt, d - pd.Timedelta(days=1))
    r = dict(d=d, chg=ch, typ='HIKE' if ch > 1e-9 else 'CUT' if ch < -1e-9 else 'HOLD',
             depth=kc.iloc[i - 1] / hi252.iloc[i - 1] - 1 if i > 0 else np.nan)
    try: r['dy'] = (dgs.loc[d] - at(dgs, d - pd.Timedelta(days=1))) * 100 if d in dgs.index else np.nan
    except Exception: r['dy'] = np.nan
    for k, a, b in HZ:
        k_ = ret(kgrow, i, a, b); s_ = ret(sgrow, i, a, b)
        r[k] = k_; r[k + 'x'] = k_ - s_
    return r

t = pd.DataFrame([row(d) for d in sched]).set_index('d')
base = {}
for k, a, b in HZ:
    n = b - a
    kk = (kgrow.shift(-n) / kgrow - 1); ss = (sgrow.shift(-n) / sgrow - 1)
    x = kk.dropna(); xx = (kk - ss).dropna()
    base[k] = ((x > 0).mean(), x.median()); base[k + 'x'] = ((xx > 0).mean(), xx.median())

print(f"meetings {len(t)} ({t.index[0].date()}..{t.index[-1].date()}); types: " +
      ", ".join(f"{k} {v}" for k, v in t.typ.value_counts().items()))
print("baseline, every KRE session 2006-06-23..2026-12-08: " +
      "; ".join(f"{k} up {base[k][0]*100:.0f}% med {base[k][1]*100:+.2f}% | beat SPY {base[k+'x'][0]*100:.0f}% med {base[k+'x'][1]*100:+.2f}" for k, _, _ in HZ))
print("horizons: D0 decision day, D1 next day, W t..t+5, M t..t+21 sessions; measure a = KRE up, b = KRE beat SPY\n")

def stat(x, k):
    v = x[k].dropna(); p0 = base[k][0]; n = len(v)
    if n == 0: return 0, np.nan, np.nan, np.nan
    p = (v > 0).mean(); return n, p, v.median(), (p - p0) / np.sqrt(p0 * (1 - p0) / n)

for typ in ['HIKE', 'CUT', 'HOLD']:
    x = t[t.typ == typ]; print(f"[{typ}] n={len(x)}"); labs = []
    for k, _, _ in HZ:
        for m, nm in [(k, 'a KRE up    '), (k + 'x', 'b beat SPY  ')]:
            n, p, med, z = stat(x, m); g = p - base[m][0]; hv = []
            for a_, b_ in [('2006', '2015'), ('2016', '2026')]:
                nh, ph, mh, _ = stat(x.loc[a_:b_], m)
                hv.append((nh, ph - base[m][0] if nh else np.nan, mh))
            ok = abs(z) >= 3 and all(nh > 0 and np.sign(gh) == np.sign(g) and abs(gh) >= abs(g) / 2 for nh, gh, _ in hv)
            labs.append(ok)
            print(f"   {k} {nm}: {p*100:3.0f}% (base {base[m][0]*100:.0f}%, gap {g*100:+5.1f}, z {z:+.2f}) med {med*100:+.2f} (base {base[m][1]*100:+.2f})"
                  f" | 06-15 n={hv[0][0]} gap {hv[0][1]*100:+.1f} | 16-26 n={hv[1][0]} gap {hv[1][1]*100:+.1f}")
    lab = 'TOO FEW TO SAY' if len(x) < 20 else 'TESTED, INFORMATIVE' if any(labs) else 'TESTED, NO EDGE'
    print(f"   -> {lab}  (24 looks: 3 types x 4 horizons x 2 measures)\n")

print("DESCRIPTIVE ONLY: every HIKE meeting (target change; KRE depth under 252-session high on t-1; DGS10 change t-1..t in bp)")
hk = t[t.typ == 'HIKE']; prev = None
for d, r in hk.iterrows():
    first = prev is None or (d - prev).days > 365; prev = d
    print(f"   {d.date()} {r.chg:+.2f} depth {r.depth*100:+.1f}% 10Y {r.dy:+.0f}bp{' FIRST' if first else ''}: "
          f"D0 {r.D0*100:+.2f}% (vs SPY {r.D0x*100:+.2f}) D1 {r.D1*100:+.2f}% (vs SPY {r.D1x*100:+.2f}) W {r.W*100:+.2f}% M {r.M*100:+.2f}% (vs SPY {r.Mx*100:+.2f})")
def sub(x, name):
    s = "; ".join(f"{k} up {(x[k].dropna()>0).mean()*100:.0f}% med {x[k].median()*100:+.2f}%, beat SPY {(x[k+'x'].dropna()>0).mean()*100:.0f}% med {x[k+'x'].median()*100:+.2f}" for k, _, _ in HZ)
    print(f"   {name} n={len(x)}: {s}")
gaps = hk.index.to_series().diff().dt.days
sub(hk[(gaps.isna()) | (gaps > 365)], 'first hike in 12 months')
sub(hk[hk.depth <= -0.10], 'hikes with KRE 10%+ under its high')
sub(hk, 'all hikes')
print("\nDESCRIPTIVE ONLY: unscheduled decisions")
for d in unsched:
    r = row(d)
    print(f"   {d.date()} {r['typ']} {r['chg']:+.2f}: D0 {r['D0']*100:+.2f}% (vs SPY {r['D0x']*100:+.2f}) D1 {r['D1']*100:+.2f}% W {r['W']*100:+.2f}% M {r['M']*100:+.2f}%")
