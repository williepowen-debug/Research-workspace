import yfinance as yf, numpy as np, pandas as pd
names = {'sponsor_mgr':['APO','KKR','BX','BN','ARES','OWL'],
 'sponsor_ins':['BNT','FG','CRBG','JXN'],
 'trad_life':['MET','PRU','LNC','EQH','BHF']}
allt = sorted({t for v in names.values() for t in v})
d = yf.download(allt, start='2026-11-20', end='2026-12-12', auto_adjust=True, progress=False)['Close']
d = d.loc['2026-11-26':]
print('last bar', d.index[-1].date(), 'first', d.index[0].date())
lr = np.log(d).diff().dropna(how='all')*100
pd.set_option('display.width',250)
print(lr.round(2).to_string())
print('\nwindow log pts 11/27->12/11 (from 11/26 close):')
w = (np.log(d.iloc[-1])-np.log(d.iloc[0]))*100
for g,v in names.items():
    print(g, {t:round(w[t],1) for t in v}, 'mean', round(w[v].mean(),2))
    print('  daily mean', lr[v].mean(axis=1).round(2).to_dict())
print('\n12/11 closes:', d.iloc[-1].round(2).to_dict())
