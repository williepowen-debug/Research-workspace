import numpy as np, pandas as pd
import pathlib; root=str(pathlib.Path(__file__).resolve().parents[4])+'/'
v=pd.to_numeric(pd.read_csv(root+'routine/2026-12-04/fred_VXNCLS.csv',index_col=0,parse_dates=True).iloc[:,0],errors='coerce').dropna()/100
q=pd.read_csv(root+'volatility/out/ohlc_adjusted.csv',header=[0,1],index_col=0); q.index=pd.to_datetime(q.index,errors='coerce'); q=q[q.index.notna()][('Close','QQQ')].astype(float)
r=np.log(q).diff()
fwd=np.sqrt((r**2).rolling(21).mean().shift(-21)*252)   # days t+1..t+21, zero-mean RV
rv20=r.rolling(20).std()*np.sqrt(252); ewma=np.sqrt((r**2).ewm(alpha=0.06,adjust=False).mean()*252); rv252=r.rolling(252).std()*np.sqrt(252)
D=pd.concat({'fwd':fwd,'vxn':v,'rv20':rv20,'ewma':ewma,'rv252':rv252},axis=1).dropna()
print('VXN span',v.index[0].date(),v.index[-1].date(),' sample',D.index[0].date(),D.index[-1].date(),'n',len(D))
for a,b in [('2001','2026'),('2004','2026'),('2004','2012'),('2013','2019'),('2020','2026')]:
    d=D.loc[a:b]; print(f'{a}-{b}: mean VXN {d.vxn.mean():.3f} mean fwd RV21 {d.fwd.mean():.3f} share VXN>fwd {(d.vxn>d.fwd).mean():.3f}')
d=D.loc['2004':].iloc[::21]  # non-overlapping monthly
import numpy.linalg as la
def ols(y,X):
    X=np.column_stack([np.ones(len(y))]+X); b=la.lstsq(X,y,rcond=None)[0]; e=y-X@b; r2=1-e.var()/y.var(); return b.round(3),round(r2,3)
for name,X in [('vxn',[d.vxn]),('rv20',[d.rv20]),('ewma',[d.ewma]),('rv252',[d.rv252]),('vxn+ewma',[d.vxn,d.ewma]),('vxn+rv20',[d.vxn,d.rv20])]:
    print('fwd RV21 on',name, 'b,R2 =',*ols(d.fwd.values,[x.values for x in X]),' n',len(d))
for name in ['vxn','rv20','ewma','rv252']:
    y=d.fwd**2; x=d[name]**2; ql=(y/x-np.log(y/x)-1).mean(); rm=np.sqrt(((d.fwd-d[name])**2).mean())
    print(f'{name}: QLIKE {ql:.3f} RMSE vol {rm:.4f}')
print('--- band coverage using prior-close VXN as sigma, QQQ 2004-01 to 2026-12-02')
r1=r.loc['2004':]; s=v.reindex(r.index).ffill().shift(1).loc['2004':]/np.sqrt(252)
z=(r1/s).dropna(); print('1d n',len(z),'cov1',round((z.abs()<=1).mean(),4),'cov2',round((z.abs()<=2).mean(),4),'>3sd',round((z.abs()>3).mean(),4))
lc=np.log(q); r5=(lc.shift(-5)-lc).loc['2004':]; s5=(v.reindex(lc.index).ffill()/np.sqrt(252)*np.sqrt(5)).loc['2004':]
z5=(r5/s5).dropna().iloc[::5]; print('5d n',len(z5),'cov1',round((z5.abs()<=1).mean(),4),'cov2',round((z5.abs()<=2).mean(),4),'>3sd',round((z5.abs()>3).mean(),4))
