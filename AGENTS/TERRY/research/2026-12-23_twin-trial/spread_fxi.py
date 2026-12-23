"""FXI against the weak local-debt spread (LGFV 3Y AA(2) minus CGB 3Y, bp) on every date ZHAO has LOGGED.
Spread: AGENTS/ZHAO KB-ZHAO-330, 336, 346, 352, 362, 376, 386 (ChinaBond, primary). FXI/EEM: vendor daily bars, distribution-adjusted.
Not a full daily history: the logged dates were ZHAO's choice. The 12/22 vendor bar is missing, so that date is dropped, never filled."""
import yfinance as yf, numpy as np, pandas as pd
S="""2022-10-31 88.9;2022-11-30 142.2;2022-12-14 205.6;2022-12-30 222.8;2023-06-30 148.9;2023-12-29 89.6;2024-06-28 54.9;2024-12-31 100.6;2025-06-30 65.8;2025-12-31 77.9;2026-06-30 52.4;2026-09-01 53.0;2026-10-09 41.2;2026-10-23 37.8;2026-10-30 44.3;2026-11-06 48.7;2026-11-13 61.2;2026-11-20 70.8;2026-11-27 94.4;2026-12-01 95.7;2026-12-02 93.1;2026-12-03 91.2;2026-12-04 89.3;2026-12-07 87.9;2026-12-08 87.1;2026-12-09 87.9;2026-12-10 88.8;2026-12-11 88.5;2026-12-14 90.5;2026-12-15 95.9;2026-12-16 97.4;2026-12-17 103.4;2026-12-18 111.0;2026-12-21 112.8;2026-12-22 114.5;2026-12-23 115.1"""
s=pd.Series({pd.Timestamp(a):float(b) for a,b in (x.split() for x in S.split(';'))})
p=yf.download(['FXI','EEM'],start='2022-10-20',end='2026-12-24',auto_adjust=True,progress=False)['Close']
p.index=p.index.tz_localize(None).normalize()
d=pd.DataFrame({'sp':s}).join(p); print('dropped, no vendor bar:',[str(i.date()) for i in d.index[d.isna().any(axis=1)]]); d=d.dropna()
def rep(name,x):
    c=pd.DataFrame({'dsp':x.sp.diff(),'fxi':100*np.log(x.FXI).diff(),'eem':100*np.log(x.EEM).diff()}).dropna(); c['rel']=c.fxi-c.eem
    w=c[c.dsp>0]
    print(f"\n{name}: {len(c)} changes; correlation with spread change: FXI {c.dsp.corr(c.fxi):+.2f}, FXI minus EEM {c.dsp.corr(c.rel):+.2f}; spread wider in {len(w)}, FXI down in {int((w.fxi<0).sum())} of those (FXI down in {int((c.fxi<0).sum())} of all {len(c)})")
    print(c.round(2).to_string())
rep('A. Long steps, 2022-10-31 to 2026-10-09',d[d.index<='2026-10-09'])
rep('B. About weekly, 2026-10-09 to 2026-12-23',d.loc[[i for i in d.index if str(i.date()) in('2026-10-09','2026-10-23','2026-10-30','2026-11-06','2026-11-13','2026-11-20','2026-11-27','2026-12-04','2026-12-11','2026-12-18','2026-12-23')]])
rep('C. Daily, 2026-12-01 to 2026-12-23 (12/21 to 12/23 is one step)',d[d.index>='2026-12-01'])
