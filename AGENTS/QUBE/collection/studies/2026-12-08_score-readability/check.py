# Will 20:04 ET 'yes' to writing the Score reading rule. Historical check, run BEFORE the rule is written:
# how often a paired test on daily interval-score gaps separates two band sources in n days, and whether it points the same way as the full sample.
# QQQ.csv (Yahoo, unadjusted closes) 2004-01-02 on; VXN.csv saved file 2021-12-03 on. One vendor. Bands as in expected_move.py (1 sd; VXN/sqrt(252)). Run from repo root.
import pandas as pd, numpy as np
from scipy.stats import ttest_1samp, wilcoxon
q=pd.read_csv('AGENTS/QUBE/collection/prices/QQQ.csv',index_col=0,parse_dates=True)['Close'].dropna()
r=np.log(q).diff()
sd20=r.rolling(20).std()*100; sd252=r.rolling(252).std()*100
mv=(q.shift(-1)/q-1)*100
df=pd.DataFrame({'b20':sd20,'b252':sd252,'m':mv.abs()}).dropna()
df=df[df.index>='2004-01-01']
IS=lambda b: 2*b+(2/0.317)*np.maximum(df.m-b,0)
d=(IS(df.b20)-IS(df.b252)).values
print('n days',len(d),'full-sample mean diff RV20-RV252',round(d.mean(),3),'share of days RV20 worse',round((d>0).mean(),3))
full_sign=np.sign(d.mean())
for n in (10,15,20,40,60):
    blocks=[d[i:i+n] for i in range(0,len(d)-n,n)]
    sig=same=0
    for b in blocks:
        p1=ttest_1samp(b,0).pvalue; p2=wilcoxon(b).pvalue
        if p1<0.05 and p2<0.05:
            sig+=1; same+= np.sign(b.mean())==full_sign
    print(f"n={n}: blocks {len(blocks)}, both tests <0.05 in {sig/len(blocks)*100:.0f}%, of those same sign as full sample {same/max(sig,1)*100:.0f}%")
# also by year: which wins
y=pd.Series(d,index=df.index).groupby(df.index.year).mean().round(2)
print('mean diff by year (+ = RV20 worse):',dict(y))
print('--- VXN vs RV252 and VXN vs RV20, 2021-12 on (saved VXN file)')
vx=pd.read_csv('AGENTS/QUBE/collection/prices/VXN.csv',index_col=0,parse_dates=True)['Close'].dropna()/np.sqrt(252)
df2=pd.DataFrame({'v':vx,'b20':sd20,'b252':sd252,'m':mv.abs()}).dropna()
I2=lambda b: 2*b+(2/0.317)*np.maximum(df2.m-b,0)
for name,o in (('RV252',df2.b252),('RV20',df2.b20)):
    d=(I2(df2.v)-I2(o)).values; fs=np.sign(d.mean())
    print(f'VXN-{name}: n {len(d)}, mean diff {d.mean():+.3f}, VXN worse on {(d>0).mean()*100:.0f}% of days, inside VXN {(df2.m<=df2.v).mean()*100:.0f}%')
    for n in (10,20,40,60):
        bl=[d[i:i+n] for i in range(0,len(d)-n,n)]; sig=same=0
        for b in bl:
            if ttest_1samp(b,0).pvalue<0.05 and wilcoxon(b).pvalue<0.05: sig+=1; same+=np.sign(b.mean())==fs
        print(f"  n={n}: blocks {len(bl)}, both <0.05 in {sig/len(bl)*100:.0f}%, same sign {same/max(sig,1)*100:.0f}%")
