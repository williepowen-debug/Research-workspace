"""Do Japanese long yields lead US long yields? Both directions, base rates, episodes.
Clock: MOF JGB yields ~15:00 JST day t (= 01:00-02:00 ET day t). US par ~15:30 ET day t.
So US[t] is fixed AFTER JP[t]; JP[t] is fixed AFTER US[t-1]. Weekend/holiday rows: common dates only."""
import pandas as pd,numpy as np,sys,warnings; warnings.filterwarnings('ignore')
E='AGENTS/SAM/research/outputs/2026-12-22_japan-us-yield-lead/evidence/'
def mof(f):
    d=pd.read_csv(E+f,skiprows=1,encoding='latin1',na_values='-'); d['Date']=pd.to_datetime(d['Date'],format='%Y/%m/%d',errors='coerce')
    return d.dropna(subset=['Date']).set_index('Date')[['10Y','30Y']].astype(float)
jp=pd.concat([mof('mof_all.csv'),mof('mof_cur.csv')]); jp=jp[~jp.index.duplicated()].sort_index()
us=pd.concat([pd.read_csv(E+f'DGS{n}.csv',index_col=0,parse_dates=True,na_values='.').iloc[:,0].rename(f'{n}Y') for n in (10,30)],axis=1).dropna()
us.loc[pd.Timestamp('2026-12-21')]=[5.02,5.41]   # Treasury par, not yet on FRED
bz=None
try:
    import yfinance as yf; bz=yf.download('BZ=F',start='2021-12-01',progress=False,auto_adjust=False)['Close'].squeeze()
except Exception as e: print('no Brent',e)
def ols(y,X,L=5):
    X=np.column_stack([np.ones(len(y))]+X); y=np.asarray(y); b=np.linalg.lstsq(X,y,rcond=None)[0]; u=y-X@b; n=len(y)
    S=(X*u[:,None]).T@(X*u[:,None])
    for l in range(1,L+1):
        G=(X[l:]*u[l:,None]).T@(X[:-l]*u[:-l,None]); S+=(1-l/(L+1))*(G+G.T)
    V=np.linalg.inv(X.T@X); se=np.sqrt(np.diag(V@S@V)); return b,b/se,1-u.var()/y.var(),n
def episodes(ix,pos,gap):
    k=0;last=-10**9
    for i in ix:
        if i-last>gap: k+=1; last=i
    return k
for ten in ('10Y','30Y'):
    f=pd.concat([jp[ten].rename('J'),us[ten].rename('U')],axis=1).dropna().loc['2021-12-20':]*100
    f['dJ']=f.J.diff(); f['dU']=f.U.diff(); f['U1']=f.dU.shift(1); f['J1']=f.dJ.shift(1)
    f['oil']=np.log(bz.reindex(f.index)).diff()*100 if bz is not None else 0
    for lab,g in (('2022+',f.loc['2022-01-01':]),('2026',f.loc['2026-01-01':])):
        g=g.dropna(); print(f'\n=== {ten} {lab} n={len(g)} days  sd dJ {g.dJ.std():.2f}bp dU {g.dU.std():.2f}bp')
        b,t,r,n=ols(g.dU,[g.dJ,g.U1]); print(f' JP[t]->US[t]   (overlaps Asian hours) beta {b[1]:+.2f} t {t[1]:+.1f} R2 {r:.3f}')
        b,t,r,n=ols(g.dU,[g.dJ,g.U1,g.oil]); print(f'   + same-day Brent control            beta {b[1]:+.2f} t {t[1]:+.1f} R2 {r:.3f}')
        b,t,r,n=ols(g.dU.shift(-1).dropna(),[g.dJ[:-1],g.dU[:-1]]); print(f' JP[t]->US[t+1] (no overlap)           beta {b[1]:+.2f} t {t[1]:+.1f} R2 {r:.3f}')
        b,t,r,n=ols(g.dJ,[g.U1,g.J1]); print(f' US[t-1]->JP[t]                       beta {b[1]:+.2f} t {t[1]:+.1f} R2 {r:.3f}')
        b,t,r,n=ols(g.dJ.shift(-1).dropna(),[g.U1[:-1],g.dJ[:-1]]); print(f' US[t-1]->JP[t+1] (one more day)       beta {b[1]:+.2f} t {t[1]:+.1f} R2 {r:.3f}')
        # Japan-origin shock: dJ not explained by prior US
        bb,_,_,_=ols(g.dJ,[g.U1,g.J1]); res=g.dJ-(bb[0]+bb[1]*g.U1+bb[2]*g.J1); k=1.5*res.std()
        for nm,m in (('up',res>k),('down',res<-k)):
            nxt=g.dU.shift(-1); print(f'  Japan-origin {nm} day (>{k:.1f}bp) n={m.sum()}: US same date {g.dU[m].mean():+.1f}bp, higher {100*(g.dU[m]>0).mean():.0f}% (base {g.dU.mean():+.1f}, {100*(g.dU>0).mean():.0f}%); next day {nxt[m].mean():+.1f}bp')
    # conditional: 5-session JP rise, forward US
    full=f.copy(); full['J5']=full.J.diff(5); full['U5']=full.U.diff(5)
    for h in (5,17,26): full[f'F{h}']=full.U.shift(-h)-full.U
    for lab,g in (('2022+',full.loc['2022-01-01':]),('2026',full.loc['2026-01-01':])):
        for nm,m in (('JP 5-session rise >=15bp' if ten=='10Y' else 'JP 5-session rise >=9bp',g.J5>=(15 if ten=='10Y' else 9)),('US 5-session rise >=15bp',g.U5>=15),('US>=15 and JP>=10',(g.U5>=15)&(g.J5>=10)),('US>=15 and JP<10',(g.U5>=15)&(g.J5<10))):
            ix=np.where(m)[0]; out=[]
            for h in (5,17,26):
                s=g[f'F{h}'][m].dropna(); a=g[f'F{h}'].dropna(); out.append(f'+{h}: {s.mean():+.1f}bp sd {s.std():.0f} up {100*(s>0).mean():.0f}% (base {a.mean():+.1f} sd {a.std():.0f} up {100*(a>0).mean():.0f}%) n{len(s)}')
            print(f' {ten} {lab} {nm}: days {m.sum()} episodes(17-session gap) {episodes(ix,None,17)} | '+' | '.join(out))
    # non-overlapping weekly lead
    w=f[['J','U']].resample('W-FRI').last().diff().dropna().loc['2022-01-01':]
    for lab,g in (('2022+',w),('2026',w.loc['2026-01-01':])):
        b,t,r,n=ols(g.U.shift(-1).dropna(),[g.J[:-1],g.U[:-1]],2); b2,t2,r2,_=ols(g.J.shift(-1).dropna(),[g.U[:-1],g.J[:-1]],2)
        print(f' {ten} weekly {lab} n={n}: same-week corr {g.J.corr(g.U):.2f}; JP wk->US next wk beta {b[1]:+.2f} t {t[1]:+.1f}; US wk->JP next wk beta {b2[1]:+.2f} t {t2[1]:+.1f}')
    print(' last sessions\n',f[['J','U','dJ','dU']].tail(7).round(1).to_string())
