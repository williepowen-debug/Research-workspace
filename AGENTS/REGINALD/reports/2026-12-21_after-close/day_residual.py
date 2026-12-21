# 12/21 copy: window extended to 12/21 (end date only). KRE 12/21 is EX-DIVIDEND $0.471904 (unadjusted closes): about -0.77 log points of that day is the dividend, not a residual.
"""PROME 23:28 ET 12/12 (Will: 'there has to be some reason'). Daily KRE event table 11/30-12/11:
three-factor residual (SPY, IWM-SPY, d10Y ^TNX), fit 8/04-11/26 (pre-window), volume vs 8/04-11/26 average,
share of cumulative residual. Companions: same-day returns of other groups. Yahoo unadjusted closes."""
import numpy as np, pandas as pd, yfinance as yf
T=['KRE','SPY','IWM','^TNX','^IRX','2YY=F','KBE','XLF','KIE','IAI','BDCZ','XHB','VNQ','IYR','SYF','COF','ALLY','ARCC','BTC-USD','GS','JPM','BAC','HYG','TLT','PFF','XLU','XLRE','MBB','CIBR','HACK','HBAN']
d=yf.download(T,start='2026-07-25',end='2026-12-22',auto_adjust=False,progress=False)
c=d['Close']; v=d['Volume']
c=c[c['KRE'].notna()]
r=np.log(c).diff()*100; dy=c['^TNX'].diff()*100  # bp (^TNX in %)
X=pd.DataFrame({'spy':r['SPY'],'size':r['IWM']-r['SPY'],'d10':dy})
est=slice('2026-08-04','2026-11-26'); w=slice('2026-11-30','2026-12-21')
A=np.column_stack([np.ones(len(X.loc[est])),X.loc[est].values]); y=r['KRE'].loc[est]
ok=~np.isnan(A).any(1)&y.notna().values; b=np.linalg.lstsq(A[ok],y.values[ok],rcond=None)[0]
print('coef const,spy,size,d10:',np.round(b,3))
res=r['KRE'].loc[w]-(b[0]+X.loc[w].values@b[1:])
va=v['KRE'].loc[est].mean()
tab=pd.DataFrame({'KRE_ret':r['KRE'].loc[w],'SPY':r['SPY'].loc[w],'IWM-SPY':X['size'].loc[w],'d10Y_bp':dy.loc[w],'d3m_bp':c['^IRX'].diff().loc[w]*100,
 'resid':res,'vol_x_avg':v['KRE'].loc[w]/va})
tab['share_of_resid_%']=tab.resid/tab.resid.sum()*100
print(tab.round(2).to_string()); print('cum resid',round(res.sum(),2),'cum KRE',round(r['KRE'].loc[w].sum(),2))
comp=['KBE','JPM','BAC','GS','XLF','KIE','IAI','SYF','COF','ALLY','ARCC','BDCZ','XHB','VNQ','XLRE','IWM','SPY','HYG','PFF','TLT','MBB','XLU','BTC-USD','CIBR','HACK','HBAN']
print(r[comp+['KRE']].loc[w].round(2).to_string())
print('window sums:'); print(r[comp+['KRE']].loc[w].sum().round(2).to_string())
