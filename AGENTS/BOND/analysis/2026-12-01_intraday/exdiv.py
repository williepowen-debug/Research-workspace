import yfinance as yf
for t in ['TLT','HYG','IEF','TIP','LQD','SHY']:
    d=yf.Ticker(t).dividends
    print(t, [(x.strftime('%Y-%m-%d'),round(v,4)) for x,v in d.tail(3).items()])
