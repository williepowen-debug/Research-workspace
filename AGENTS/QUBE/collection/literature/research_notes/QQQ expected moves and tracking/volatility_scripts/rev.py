import numpy as np, pandas as pd
import pathlib; root=str(pathlib.Path(__file__).resolve().parents[4])+'/'
n=pd.read_csv(root+'prices/NDX.csv',index_col=0,parse_dates=True)['Close'].astype(float)
n=n[n.index<='2026-12-02']
q=pd.read_csv(root+'volatility/out/ohlc_adjusted.csv',header=[0,1],index_col=0); q.index=pd.to_datetime(q.index,errors='coerce'); q=q[q.index.notna()][('Close','QQQ')].astype(float)
def go(c,name,start,excl=None):
    r=np.log(c).diff().dropna()
    rv=r.rolling(21).std()*np.sqrt(252)
    m=(rv.index>=start)
    if excl: m&=~((rv.index>=excl[0])&(rv.index<=excl[1]))
    rvm=rv[m].dropna()
    thr=rvm.quantile(0.98); med=rvm.median()
    print(f'\n{name} {start} excl={excl}: RV21 median {med:.3f}, 98th pct {thr:.3f}, n={len(rvm)}')
    # first-crossing episodes: days in top 2% not preceded by top-2% day in prior 21 sessions
    top=(rv>=thr)&pd.Series(m,index=rv.index)
    ep=[d for i,d in enumerate(rv.index) if top.iloc[i] and not top.iloc[max(0,i-21):i].any()]
    rows=[]
    pos={d:i for i,d in enumerate(rv.index)}
    for d in ep:
        i=pos[d]; row=[d.date(),rv.iloc[i]]
        for k in [21,42,63,126,252]:
            row.append(rv.iloc[i+k] if i+k<len(rv) else np.nan)
        rows.append(row)
    E=pd.DataFrame(rows,columns=['date','rv0','+21','+42','+63','+126','+252'])
    print('episodes',len(E)); print(E.round(3).to_string())
    print('median ratio to start:', (E[['+21','+42','+63','+126','+252']].div(E['rv0'],axis=0)).median().round(3).to_dict())
    print('median level:', E[['rv0','+21','+42','+63','+126','+252']].median().round(3).to_dict())
    # AR(1) on log monthly-nonoverlapping RV21 -> half-life in days
    lr=np.log(rvm); x=lr.iloc[::21]; b=np.polyfit(x.shift(1).dropna(),x.iloc[1:],1)[0]
    print('AR1 coef (21d step) log RV21 =',round(b,3),' half-life days =',round(21*np.log(0.5)/np.log(b),1))
    # variance ratio and autocorr
    rr=r[(r.index>=start)]
    if excl: rr=rr[~((rr.index>=excl[0])&(rr.index<=excl[1]))]
    print('lag1 autocorr daily ret',round(rr.autocorr(1),4),' lag1 autocorr |ret|',round(rr.abs().autocorr(1),3),' |ret| lag 21',round(rr.abs().autocorr(21),3),' lag 63',round(rr.abs().autocorr(63),3))
    lc=np.log(c)
    for h in [5,21]:
        rh=(lc-lc.shift(h)).dropna(); rh=rh[rh.index>=start]
        if excl: rh=rh[~((rh.index>=excl[0])&(rh.index<=excl[1]))]
        rh=rh.iloc[::h]
        print(f' VR({h}) nonoverlap = var(h-day)/(h*var(1d)) =',round(rh.var()/(h*rr.var()),3),' n=',len(rh))
go(q,'QQQ','2004-01-01')
go(n,'NDX','1986-01-01',('1999-01-01','2003-12-31'))
