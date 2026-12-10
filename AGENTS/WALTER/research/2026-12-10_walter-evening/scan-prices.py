import yfinance as yf, datetime as dt
from zoneinfo import ZoneInfo
et=ZoneInfo('America/New_York')
print('pull', dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))
for s in ["^VIX","^GSPC","ES=F","KRE","WAL","ZION","OZK","EURUSD=X","JPY=X","BZG27.NYM","CLF27.NYM","NVDA","HYG","^TNX","VNQ","SPY","TTFF27.NYM","NQ=F","^BKX","SMH","QQQ","^TYX","DX-Y.NYB","GC=F","BTC-USD"]:
    try:
        t=yf.Ticker(s)
        d=t.history(period='5d',interval='1d')
        m=t.history(period='2d',interval='5m',prepost=True)
        last=m.iloc[-1]; ts=m.index[-1].tz_convert(et).strftime('%m-%d %H:%M ET')
        day=m[m.index.tz_convert(et).date==m.index[-1].tz_convert(et).date()]
        rows=[f"{i.strftime('%Y-%m-%d')}:{v:.4g}" for i,v in d['Close'].tail(3).items()]
        print(f"{s:11s} last {last['Close']:.4g} @ {ts} hi {day['High'].max():.4g} lo {day['Low'].min():.4g} | daily {rows}")
    except Exception as e: print(s,'ERR',e)
