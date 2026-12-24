# Two-session state of the next REG-39 window (base 12/22, ends Mon 12/28); median short-interest change. Context, no grade.
import yfinance as yf,numpy as np,datetime as dt
print(dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),'ET'); R=[]
for t in ["ZIONP","WAL-PA","OZKAP","VLYPO","VLYPP","CFG-PE","HBANL","HBANM","TFC-PR"]:
    h=yf.Ticker(t).history(start="2026-12-22",end="2026-12-25",auto_adjust=False); h.index=[x.strftime('%m-%d') for x in h.index]
    d=float(h.Dividends['12-23':].sum()); R.append(((h.Close['12-24']+d)/h.Close['12-22']-1)*100); print(t,round(R[-1],3))
print('base 12/22, two sessions, mean %.4f%% n=%d'%(np.mean(R),len(R)))
s=[15.8,7.2,6.8,3.9,1.9,3.0,13.1,7.2,10.1,17.8,0.9,3.2,-1.2,27.0]; print('short interest 11/30 to 12/15, 14 banks: median %.1f%%, up %d of %d'%(np.median(s),sum(x>0 for x in s),len(s)))
