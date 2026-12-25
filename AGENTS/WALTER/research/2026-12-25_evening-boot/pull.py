import sys,datetime,concurrent.futures as cf
import yfinance as yf
print("read",datetime.datetime.now(datetime.timezone.utc).isoformat())
T="KRE WAL QQQ SPY HYG ^GSPC ^VIX ^SKEW ^TNX EURUSD=X USDJPY=X BZG27.NYM CLG27.NYM TTFF27.NYM BTC-USD ES=F".split()
def f(t):
    h=yf.Ticker(t).history(period="8d",auto_adjust=False)
    return t,[(str(i.date()),round(r.Close,3),round(r.Low,3),round(r.High,3)) for i,r in h.tail(4).iterrows()]
with cf.ThreadPoolExecutor(8) as x:
    for q in [x.submit(f,t) for t in T]:
        try: print(*q.result())
        except Exception as e: print("ERR",e)
