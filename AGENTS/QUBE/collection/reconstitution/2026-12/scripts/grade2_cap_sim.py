"""Grade 2, step 3 (written AFTER the result, explanatory only): which cap rule reproduces the 12/21 weights. Modified values for WMT and SPCX are guesses; SPCX is run at three."""
import pandas as pd, numpy as np
g=pd.read_csv('AGENTS/QUBE/collection/reconstitution/2026-12/out/grade2_reference_weights.csv').set_index('ticker')
base=g.w30/4.5418
big={'AAPL':5.144,'NVDA':3.676,'MSFT':3.618,'AMZN':2.798,'TSLA':1.635,'AVGO':1.548,'WMT':1.030,'MU':.782,'META':2.19*.63347,'GOOGL':2.730834/1.571339,'GOOG':2.557889/1.571339}
def adj(w,mask,target):
    w=w.copy(); s=w[mask].sum(); w[~mask]*=(100-target)/(100-s); w[mask]*=target/s; return w
def run(spcx,gate):
    m=base.copy()
    for k,v in big.items(): m[k]=v
    m['SPCX']=spcx; w=100*m/m.sum(); log=[]
    co=pd.Series({t:('GOOG' if t in('GOOG','GOOGL') else t) for t in w.index})
    c0=w.groupby(co).sum(); log.append(('raw',c0.nlargest(8).round(2).to_dict()))
    for i in range(60):
        c=w.groupby(co).sum(); s=c[c>4.5]
        if (c.max()>24 or not gate) and s.sum()>=48: w=adj(w,co.map(c)>4.5,40.); log.append(('co',i,len(s)))
        else: break
    for i in range(60):
        t=w.nlargest(5)
        if t.sum()>=40: 
            w=adj(w,w.index.isin(t.index),38.5); log.append(('sec5',i,round(t.sum(),2),list(t.index)))
            t5=w[list(t.index)].min(); cap=min(4.4,t5)
            for _ in range(50):
                o=~w.index.isin(t.index); over=o&(w>cap+1e-9)
                if not over.any(): break
                ex=(w[over]-cap).sum(); w[over]=cap; r=o&(w<cap-1e-9); w[r]*=1+ex/w[r].sum()
        else: break
    return w,log
for sp in (.8,1.3,1.87):
    for gate in (True,False):
        w,l=run(sp,gate); print('SPCX',sp,'24% gate' if gate else 'no gate',l); print('   sim',w.nlargest(13).round(2).to_dict())
print('   obs',g.w30.nlargest(13).round(2).to_dict())
