# PROME independent check of QUBE Q11 (read-only on QUBE's data). Not QUBE's study; a reader's counter-tests.
import pathlib, numpy as np, pandas as pd, math
ROOT = pathlib.Path("/home/willi/Research-workspace")
q = pd.read_csv(ROOT/"AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources/yahoo_QQQ.csv", index_col=0, parse_dates=True)["Close"].dropna()
h = pd.read_csv(ROOT/"AGENTS/QUBE/collection/studies/2026-12-03_Q11_credit-at-the-rebound/sources/yahoo_HYG.csv", index_col=0, parse_dates=True)["Adj Close"].dropna()
df = pd.concat([q.rename("q"), h.rename("h")], axis=1, sort=True).dropna(); q, h = df.q, df.h
hi252 = q.shift(1).rolling(252).max(); lo20p = q.shift(1).rolling(20).min(); lo20i = q.rolling(20).min()
h20 = (h/h.shift(20)-1)*100; q20 = (q/q.shift(20)-1)*100
sit = (q <= 0.90*hi252) & (q >= 1.05*lo20p) & h20.notna()
n=len(q); v=q.values; idx=q.index
elig = (np.arange(n)+63 < n) & hi252.notna().values
def decl(i,k=63, ref=None):
    r = lo20i.iloc[i] if ref is None else ref
    return bool((v[i+1:i+k+1] < r).any())
def eps(mask):
    o,last=[],-10**9
    for i in np.where(mask.values & elig)[0]:
        if i-last>20: o.append(i); last=i
    return o
def fisher(a,b,c,d):
    # two-sided Fisher exact for [[a,b],[c,d]]
    from math import comb
    n1=a+b; n2=c+d; k=a+c; N=n1+n2
    p0=comb(n1,a)*comb(n2,c)/comb(N,k); tot=0
    for x in range(max(0,k-n2), min(n1,k)+1):
        p=comb(n1,x)*comb(n2,k-x)/comb(N,k)
        if p<=p0+1e-12: tot+=p
    return tot
def arm(name, mask):
    e=eps(mask); d=[decl(i) for i in e]
    print(f"{name:34s} episodes {len(e):3d}  low broken {100*np.mean(d):5.1f}%  ({sum(d)}/{len(d)})")
    return sum(d), len(d)
print("A. Replication of QUBE's arms (its own de-clustering, per arm):")
L=arm("HYG20<=0 (LAGS)", sit&(h20<=0)); C=arm("HYG20>0 (CONFIRMS)", sit&(h20>0)); A=arm("ALL", sit)
print("   Fisher two-sided p =", round(fisher(L[0],L[1]-L[0],C[0],C[1]-C[0]),3))
print("\nB. Placebo: same situation days split by QQQ's OWN 20-session return (no credit input):")
L2=arm("QQQ20<=0", sit&(q20<=0)); C2=arm("QQQ20>0", sit&(q20>0))
print("   gap", round(100*L2[0]/L2[1]-100*C2[0]/C2[1],1), "pts; Fisher p =", round(fisher(L2[0],L2[1]-L2[0],C2[0],C2[1]-C2[0]),3))
print("\nC. One classification per rebound: the 35 ALL-REBOUND episodes, each labelled by HYG20 on its FIRST day:")
e=eps(sit); lab=[h20.iloc[i]<=0 for i in e]; d=[decl(i) for i in e]
a=sum(1 for l,x in zip(lab,d) if l and x); b=sum(1 for l,x in zip(lab,d) if l and not x)
c=sum(1 for l,x in zip(lab,d) if (not l) and x); dd=sum(1 for l,x in zip(lab,d) if (not l) and not x)
print(f"   LAGS first-day: {a}/{a+b} broken = {100*a/max(1,a+b):.0f}% | CONFIRMS first-day: {c}/{c+dd} = {100*c/max(1,c+dd):.0f}% | Fisher p = {fisher(a,b,c,dd):.3f}")
print("   same 35 labelled by QQQ's own 20s return on first day:")
lab=[q20.iloc[i]<=0 for i in e]
a=sum(1 for l,x in zip(lab,d) if l and x); b=sum(1 for l,x in zip(lab,d) if l and not x)
c=sum(1 for l,x in zip(lab,d) if (not l) and x); dd=sum(1 for l,x in zip(lab,d) if (not l) and not x)
print(f"   QQQ20<=0: {a}/{a+b} = {100*a/max(1,a+b):.0f}% | QQQ20>0: {c}/{c+dd} = {100*c/max(1,c+dd):.0f}% | Fisher p = {fisher(a,b,c,dd):.3f}")
print("\nD. Overlap: arm-episodes within 10 sessions of an episode in the other arm:")
el=eps(sit&(h20<=0)); ec=eps(sit&(h20>0))
ov=sum(1 for i in el if any(abs(i-j)<=10 for j in ec)); print(f"   {ov} of {len(el)} LAGS episodes have a CONFIRMS episode within 10 sessions")
print("\nE. Does HYG add anything once QQQ's own state is fixed? situation days with QQQ20>0 only:")
arm("QQQ20>0 & HYG20<=0", sit&(q20>0)&(h20<=0)); arm("QQQ20>0 & HYG20>0", sit&(q20>0)&(h20>0))
print("   and credit relative to stocks (HYG20 minus 0.3*QQQ20 <= 0, a crude beta strip):")
rel=h20-0.3*q20; arm("relative credit weak", sit&(rel<=0)); arm("relative credit firm", sit&(rel>0))
print("\nF. Days since the 20-session low, by arm (median): LAGS", int(np.median([i-int(np.argmin(v[max(0,i-19):i+1]))-max(0,i-19) for i in el])), "| CONFIRMS", int(np.median([i-int(np.argmin(v[max(0,i-19):i+1]))-max(0,i-19) for i in ec])))
t=n-1; print(f"\nToday row {idx[t].date()}: QQQ20 {q20.iloc[t]:+.2f}%  HYG20 {h20.iloc[t]:+.2f}%  rel {rel.iloc[t]:+.2f}  sit {bool(sit.iloc[t])}")
