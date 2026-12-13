"""SHADE 2026-12-12 (PROME ask 23:42 ET, Will's word): life/annuity names 11/27 -> 12/11, daily log moves,
residual vs SPY (fit 2026-08-04..2026-11-26, before the window, same fit window as REGINALD days.py).
Yahoo closes via yfinance, auto_adjust=False ('Close' = raw close, 'Adj Close' = dividend-adjusted)."""
import json, sys
from datetime import datetime
from zoneinfo import ZoneInfo
import numpy as np, yfinance as yf
LIFE=['MET','PRU','LNC','CRBG','EQH','BHF','PFG','JXN','FG','VOYA','CNO','GL','AFL','UNM','RGA','AMP','AIG','MFC','SLF','AEG','BNT','FNF']
SPONSOR=['APO','KKR','BN','BAM','BX','ARES']
PREF=['ATH-PA','ATH-PB','ATH-PC','ATH-PD','ATH-PE','AAM-PA','AAM-PB']
REF=['SPY','KIE','IAK','KRE','KBE']
allt=LIFE+SPONSOR+PREF+REF
d=yf.download(allt,start='2026-07-25',end='2026-12-12',auto_adjust=False,progress=False)
c=d['Close']; a=d['Adj Close']
out={'retrieved':datetime.now(ZoneInfo('America/New_York')).isoformat(timespec='seconds'),'source':'Yahoo via yfinance, raw Close and Adj Close','names':{}}
r=np.log(c).diff()*100
fit=r.loc['2026-08-04':'2026-11-26']; win=r.loc['2026-11-30':'2026-12-11']
days=[x.strftime('%Y-%m-%d') for x in win.index]
out['window_days']=days
for t in allt:
    if t not in c or c[t].loc['2026-11-27':'2026-12-11'].isna().any():
        out['names'][t]={'missing':True}; continue
    p0=float(c[t].loc['2026-11-27']); p1=float(c[t].loc['2026-12-11'])
    a0=float(a[t].loc['2026-11-27']); a1=float(a[t].loc['2026-12-11'])
    f=fit[[t,'SPY']].dropna() if t!='SPY' else None
    b=1.0 if t=='SPY' else (np.polyfit(f.iloc[:,1],f.iloc[:,0],1)[0] if len(f)>40 else float('nan'))
    res=win[t]-b*win['SPY']
    out['names'][t]={'close_1127':round(p0,2),'close_1211':round(p1,2),'pct_raw':round((p1/p0-1)*100,2),
      'pct_adj':round((a1/a0-1)*100,2),'log_window':round(float(win[t].sum()),2),'beta_spy':round(float(b),2),
      'resid_window':round(float(res.sum()),2),'daily_log':{k:round(float(v),2) for k,v in zip(days,win[t])},
      'daily_resid':{k:round(float(v),2) for k,v in zip(days,res)}}
json.dump(out,open(sys.argv[1],'w'),indent=1)
