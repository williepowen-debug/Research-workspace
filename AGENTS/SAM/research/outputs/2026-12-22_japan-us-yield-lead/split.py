"""Split the US day at the Tokyo yield fixing (15:00 JST) with hourly Treasury futures. Futures moves scaled to bp by regression on par-yield changes."""
import pandas as pd,numpy as np,re,io,contextlib,sys
D='AGENTS/SAM/research/outputs/2026-12-22_japan-us-yield-lead/'
src=open(D+'lead.py').read().split("for ten in ('10Y','30Y'):")[0]
exec(src)
ev=pd.read_csv('AGENTS/KREW/collection/events/EVENT_DATES.tsv',sep='\t'); print('event classes',ev.groupby('class').session_date.agg(['count','max']).to_dict('index'))
evd=set(pd.to_datetime(ev.session_date,errors='coerce').dropna())
for ten,fu in (('10Y','ZN'),('30Y','ZB')):
    h=pd.read_csv(D+f'evidence/{fu}_1h.csv',index_col=0); h.index=pd.to_datetime(h.index,utc=True)
    # last close of a bar ENDING at or before the time
    c=h['Close'].copy(); c.index=c.index+pd.Timedelta(hours=1)
    def at(ts):
        i=c.index.searchsorted(ts,side='right')-1
        return c.iloc[i] if i>=0 and ts-c.index[i]<=pd.Timedelta(hours=4) else np.nan
    f=pd.concat([jp[ten].rename('J'),us[ten].rename('U')],axis=1).dropna().loc['2024-08-05':]*100
    ny=lambda d,H:pd.Timestamp(d.date()).tz_localize('America/New_York')+pd.Timedelta(hours=H)
    f['fix']=[at(pd.Timestamp(d.date()).tz_localize('Asia/Tokyo')+pd.Timedelta(hours=15)) for d in f.index]
    f['ny']=[at(ny(d,15)) for d in f.index]
    f['asia_p']=f.fix-f.ny.shift(1); f['post_p']=f.ny-f.fix; f['dU']=f.U.diff(); f['dJ']=f.J.diff()
    f['tot']=f.ny.diff(); g=f.dropna(); g=g[g.tot.abs()<3]; k=np.polyfit(g.tot,g.dU,1)[0]
    g=g.assign(asia=g.asia_p*k,post=g.post_p*k); g['post1']=g.post.shift(1); g['asia1']=g.asia.shift(1); g=g.dropna()
    print(f'\n=== {ten} {fu} scale {k:.1f}bp/pt, corr futures/par {g.tot.corr(g.dU):.2f}')
    for lab,q in (('Aug2024+',g),('2026',g.loc['2026-01-01':]),('2026 ex event days',g.loc['2026-01-01':][~g.loc['2026-01-01':].index.isin(evd)]),('Aug2024+ ex event days',g[~g.index.isin(evd)])):
        b,t,r,n=ols(q.asia,[q.dJ,q.post1]); print(f' {lab} n={n}: JP[t]~US futures in Tokyo hours beta {b[1]:+.2f} t {t[1]:+.1f}',end=' | ')
        b,t,r,n=ols(q.post,[q.dJ,q.asia,q.post1]); print(f'JP[t]->US after fixing beta {b[1]:+.2f} t {t[1]:+.1f} R2 {r:.3f}',end=' | ')
        b,t,r,n=ols(q.dJ,[q.post1,q.asia1]); print(f'US prior NY hours->JP[t] beta {b[1]:+.2f} t {t[1]:+.1f} R2 {r:.3f}',end=' | ')
        print(f'sd Asia {q.asia.std():.1f} post {q.post.std():.1f}')
    b,_,_,_=ols(g.dJ,[g.post1,g.asia1]); res=g.dJ-b[0]-b[1]*g.post1-b[2]*g.asia1; c15=1.5*res.std()
    for nm,m in (('up',res>c15),('down',res<-c15)):
        print(f'  Japan-origin {nm} (>{c15:.1f}bp) n={m.sum()} (2026: {m.loc["2026-01-01":].sum()}): Tokyo hours {g.asia[m].mean():+.1f}bp, after fixing {g.post[m].mean():+.1f}bp, higher {100*(g.post[m]>0).mean():.0f}% (base {g.post.mean():+.1f}, {100*(g.post>0).mean():.0f}%)')
    print(g[['dJ','asia','post','dU']].tail(6).round(1).to_string())
    s=g.loc['2026-12-16':'2026-12-21']; print(' sum 12/16-12/21: Tokyo hours %.1f, after fixing %.1f, par %.1f'%(s.asia.sum(),s.post.sum(),s.dU.sum()))
