"""How unusual is the CCC gap, does it reverse, do more lags explain it, and what happened before 12/03. FRED ICE, latest-revised."""
import os,sys; os.environ['MKTDATA_REEXEC']='1'; sys.path.insert(0,'FORGE/tools/market-data')
import fetch,numpy as np
ser=dict(HY='BAMLH0A0HYM2',BB='BAMLH0A1HYBB',B='BAMLH0A2HYB',CCC='BAMLH0A3HYC',SPX='SP500',T10='DGS10'); d={}
for k,s in ser.items():
    r=fetch.fred_fetch(s,780); o=r if isinstance(r,list) else r.get('observations') or r.get('data')
    d[k]={x['date']:float(x['value']) for x in o if x.get('value') not in (None,'.')}
days=sorted(set.intersection(*[set(v) for v in d.values()])); A={k:np.array([d[k][x] for x in days]) for k in ser}
D={k:np.diff(A[k])*100 for k in ('HY','BB','B','CCC','T10')}; r=np.diff(np.log(A['SPX']))*100; dd=days[1:]; cut=dd.index('2026-11-30')
print(len(dd),dd[0],dd[-1])
def lag(x,k): return np.r_[np.zeros(k),x[:-k]] if k else x
def fit(y,X,s): b,*_=np.linalg.lstsq(X[s],y[s],rcond=None); return b,y-X@b
i0=dd.index('2026-12-04'); n=len(dd)-i0
for L in (1,3,5,10):
    X=np.column_stack([np.ones(len(r))]+[lag(r,k) for k in range(L+1)]+[D['T10']]); s=slice(L,cut); b,e=fit(D['CCC'],X,s)
    print(f'lags 0-{L}: sum beta {b[1:L+2].sum():.1f} | fitted since 12/03 {(X[i0:]@b).sum():+.0f} actual {D["CCC"][i0:].sum():+.0f} gap {e[i0:].sum():+.0f}')
X=np.column_stack([np.ones(len(r)),r,lag(r,1),D['T10']]); b,e=fit(D['CCC'],X,slice(1,cut)); pre=e[1:cut]
roll=np.array([pre[i:i+n].sum() for i in range(len(pre)-n+1)]); g=e[i0:].sum()
print(f'window {n} sessions; gap {g:+.0f}; history rolling windows <= gap: {(roll<=g).mean()*100:.1f}% of {len(roll)} (overlapping); |gap| as large: {(abs(roll)>=abs(g)).mean()*100:.1f}%; residual autocorr lag1 {np.corrcoef(pre[:-1],pre[1:])[0,1]:+.2f}')
# non-overlapping episodes, next-window residual
ep=[];i=0
while i<len(roll)-n:
    if roll[i]<=g*.75: ep.append((dd[1+i],roll[i],pre[i+n:i+2*n].sum())); i+=n
    else: i+=1
print('episodes gap <= 75% of this one (start, gap, next-window residual):',[(a,round(x),round(y)) for a,x,y in ep])
# beta in selloffs: days SPX<-1
for k in ('BB','B','CCC'):
    bb,ee=fit(D[k],X,slice(1,cut)); m=(r[1:cut]<-1); print(k,'down>1%% days: mean actual %+.1f fitted %+.1f n %d | since 12/03 %+.1f vs %+.1f n %d'%(D[k][1:cut][m].mean(),(X[1:cut]@bb)[m].mean(),m.sum(),D[k][i0:][r[i0:]<-1].mean(),(X[i0:]@bb)[r[i0:]<-1].mean(),(r[i0:]<-1).sum()))
# multi-day beta: does CCC widen over a full selloff? windows of same length with SPX down 2-5%
W=[(dd[i],r[i:i+n].sum(),D['CCC'][i:i+n].sum(),D['B'][i:i+n].sum(),D['BB'][i:i+n].sum()) for i in range(1,cut-n)]
q=[w for w in W if -4.5<=w[1]<=-1.5]; c=np.array([[w[2],w[3],w[4]] for w in q]); print('history windows S&P -1.5 to -4.5%%: n %d CCC median %+.0f p10 %+.0f p25 %+.0f p75 %+.0f | B median %+.0f | BB median %+.0f | share CCC<=+4: %.0f%%; CCC minus B <= -31: %.0f%%'%(len(q),*np.percentile(c[:,0],[50,10,25,75]),np.median(c[:,1]),np.median(c[:,2]),(c[:,0]<=4).mean()*100,((c[:,0]-c[:,1])<=-31).mean()*100))
for a in range(dd.index('2026-11-02'),len(dd)): print(dd[a],'CCC %5.0f d %+3.0f resid %+4.0f | cum resid from 11/02 %+4.0f | B d %+3.0f SPX %+.2f'%(A['CCC'][a+1]*100,D['CCC'][a],e[a],e[dd.index('2026-11-02'):a+1].sum(),D['B'][a],r[a]))
