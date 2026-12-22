import yfinance as yf
p=yf.Ticker('TLT').history(period='1y',auto_adjust=True)['Close'];r=p.pct_change()*100
print('TLT abs daily move: 20d mean %.2f, 60d %.2f; sd60 %.2f'%(r.abs().tail(20).mean(),r.abs().tail(60).mean(),r.tail(60).std()))
print(p.tail(7).round(2).to_string())
