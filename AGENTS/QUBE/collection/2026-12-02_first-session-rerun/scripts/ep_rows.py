import sys, importlib.util, numpy as np, pandas as pd
spec = importlib.util.spec_from_file_location("ve", sys.argv[1]); ve = importlib.util.module_from_spec(spec); spec.loader.exec_module(ve)
h = ve.load("^NDX"); c = h["Close"]
print("NDX series", c.index[0].date(), "..", c.index[-1].date(), "last", round(c.iloc[-1],2))
dd = (c/c.cummax()-1)*100
def fwd(i,n): return (c.iloc[i+n]/c.iloc[i]-1)*100 if i+n < len(c) else np.nan
bub = lambda d: pd.Timestamp("1999-01-01") <= d <= pd.Timestamp("2003-12-31")
for thr in (6.78,):
    eps = ve.find_episodes(c, thr)
    rows=[]
    for E in eps:
        i=c.index.get_loc(E)
        if bub(E) or dd.asof(E) <= -15: continue
        rows.append((E.date(), round(dd.asof(E),1), round(fwd(i,21),1), round(fwd(i,63),1)))
    print(f"thr {thr}: near-highs ex-bubble rows n={len(rows)}")
    for r in rows: print("  ", r)
# unconditional ex-bubble baseline
idx = [i for i,d in enumerate(c.index) if not bub(d) and i+63 < len(c) and d >= pd.Timestamp("1987-01-01")]
f1 = np.array([fwd(i,21) for i in idx]); f3 = np.array([fwd(i,63) for i in idx])
print(f"ALL DAYS ex-bubble 1987+: n={len(idx)} 1m med {np.median(f1):.1f}% win {100*(f1>0).mean():.0f}% | 3m med {np.median(f3):.1f}% win {100*(f3>0).mean():.0f}%")
nh = [i for i in idx if dd.iloc[i] > -15]
f1 = np.array([fwd(i,21) for i in nh]); f3 = np.array([fwd(i,63) for i in nh])
print(f"ALL DAYS ex-bubble, dd>-15: n={len(nh)} 1m med {np.median(f1):.1f}% win {100*(f1>0).mean():.0f}% | 3m med {np.median(f3):.1f}% win {100*(f3>0).mean():.0f}%")
# days with dd between -10 and -15 (today's depth)
mid = [i for i in idx if -15 < dd.iloc[i] <= -10]
f3 = np.array([fwd(i,63) for i in mid]); f1=np.array([fwd(i,21) for i in mid])
print(f"ALL DAYS ex-bubble, -15<dd<=-10: n={len(mid)} 1m med {np.median(f1):.1f}% win {100*(f1>0).mean():.0f}% | 3m med {np.median(f3):.1f}% win {100*(f3>0).mean():.0f}%")
