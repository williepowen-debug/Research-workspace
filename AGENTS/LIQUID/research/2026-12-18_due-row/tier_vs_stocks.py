import os,sys; os.environ['MKTDATA_REEXEC']='1'
sys.path.insert(0,'FORGE/tools/market-data')
import fetch, numpy as np
ser=dict(HY='BAMLH0A0HYM2',BB='BAMLH0A1HYBB',B='BAMLH0A2HYB',CCC='BAMLH0A3HYC',IG='BAMLC0A0CM',SPX='SP500',T10='DGS10',EY='BAMLH0A0HYM2EY')
d={}
for k,s in ser.items():
    r=fetch.fred_fetch(s,780); obs=r if isinstance(r,list) else r.get('observations') or r.get('data')
    d[k]={o['date']:float(o['value']) for o in obs if o.get('value') not in (None,'.')}
d['T10'].setdefault('2026-12-17',4.99) # Treasury par curve via HENRY 12/18 memo
days=sorted(set.intersection(*[set(d[k]) for k in d]))
print(len(days),days[0],days[-1])
A=np.array([[d[k][x] for k in ser] for x in days]); K=list(ser); ix={k:i for i,k in enumerate(K)}
D=np.diff(A,axis=0)*100; r=np.diff(np.log(A[:,ix['SPX']]))*100; dd=days[1:]
t=D[:,ix['T10']]
cut=dd.index('2026-11-30')
for lab,start in (('base 2023-12..2026-11-27',1),('base last 250 sessions',cut-250)):
    print('==',lab)
    X=np.column_stack([np.ones(len(r)),r,np.r_[0,r[:-1]],t])
    for k in ('HY','BB','B','CCC','IG'):
        y=D[:,ix[k]]; s=slice(start,cut)
        b,*_=np.linalg.lstsq(X[s],y[s],rcond=None); e=y-X@b; sd=e[s].std(ddof=4); R2=1-e[s].var()/y[s].var()
        out=[]
        for a in ('2026-12-04','2026-12-16','2026-12-17'):
            i=dd.index(a); n=len(dd)-i
            out.append(f"{a}->{dd[-1]} act {y[i:].sum():+.0f} fit {(X[i:]@b).sum():+.0f} resid {e[i:].sum():+.0f} z {e[i:].sum()/(sd*n**.5):+.1f}")
        print(k,'b_spx %.2f lag %.2f b_t10 %.2f R2 %.2f sd %.1f |'%(b[1],b[2],b[3],R2,sd),' | '.join(out))
# decompositions
def comp(a,b):
    i,j=days.index(a),days.index(b); x=A[j]-A[i]
    print(a,b,'dHY %+.0f dEY %+.0f dTsy-comp %+.0f dBB %+.0f dB %+.0f dCCC %+.0f SPX %+.2f%% T10 %+.0f'%(x[ix['HY']]*100,x[ix['EY']]*100,(x[ix['EY']]-x[ix['HY']])*100,x[ix['BB']]*100,x[ix['B']]*100,x[ix['CCC']]*100,(A[j,ix['SPX']]/A[i,ix['SPX']]-1)*100,x[ix['T10']]*100))
for a in ('2026-11-27','2026-12-03','2026-12-09','2026-12-11','2026-12-15','2026-12-16'): comp(a,days[-1])
# bb share: HY widening on up days since 11/27
for i,x in enumerate(dd):
    if x>='2026-11-30': print(x,'SPX %+.2f dHY %+.0f dBB %+.0f dB %+.0f dCCC %+.0f dIG %+.0f T10 %+.0f EY %+.0f'%(r[i],*[D[i,ix[k]] for k in('HY','BB','B','CCC','IG','T10','EY')]))
