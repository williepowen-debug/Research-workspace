import pathlib, numpy as np, pandas as pd, glob
from math import comb
src = [f for f in glob.glob("/home/willi/Research-workspace/AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources/*NDX*.csv")][0]
q = pd.read_csv(src, index_col=0, parse_dates=True)["Close"].dropna()
q = q[:"2007-07-31"]
hi = q.shift(1).rolling(252).max(); lo_p = q.shift(1).rolling(20).min(); lo_i = q.rolling(20).min(); r20 = (q/q.shift(20)-1)*100
sit = (q <= 0.90*hi) & (q >= 1.05*lo_p)
v = q.values; n = len(v); idx = q.index
def run(mask_years, label):
    last=-10**9; rows=[]
    for i in np.where(sit.values)[0]:
        if i+63 >= n or idx[i] > pd.Timestamp("2007-04-10"): continue
        if not mask_years(idx[i].year): continue
        if i-last > 20:
            last=i; rows.append((r20.iloc[i] <= 0, bool((v[i+1:i+64] < lo_i.iloc[i]).any())))
    a=sum(1 for y,b in rows if y and b); A=sum(1 for y,b in rows if y); c=sum(1 for y,b in rows if (not y) and b); C=sum(1 for y,b in rows if not y)
    k=a+c; N=A+C; p0=comb(A,a)*comb(C,c)/comb(N,k); p=sum(comb(A,x)*comb(C,k-x)/comb(N,k) for x in range(max(0,k-C),min(A,k)+1) if comb(A,x)*comb(C,k-x)/comb(N,k) <= p0+1e-12)
    print(f"{label}: YOUNG {a}/{A} = {100*a/A:.0f}% | OLDER {c}/{C} = {100*c/C:.0f}% | Fisher p {p:.3f}")
run(lambda y: not (1999 <= y <= 2003), "ex 1999-2003")
run(lambda y: True, "all years")
# reader's own counterexample: de-cluster with the excluded years' days still consuming the 20-session gap, and a 21-session lookahead-free low (prior low only)
