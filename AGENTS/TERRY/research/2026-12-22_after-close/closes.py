import yfinance as yf
for t in ['QQQ','SPY','KRE','SMH','HYG','TLT','^GSPC']:
    h=yf.Ticker(t).history(period='8d',auto_adjust=False)['Close'];print(t,h.index[-1].date(),'%.2f 1d %+.2f%% 5d %+.2f%%'%(h.iloc[-1],100*(h.iloc[-1]/h.iloc[-2]-1),100*(h.iloc[-1]/h.iloc[-6]-1)))
