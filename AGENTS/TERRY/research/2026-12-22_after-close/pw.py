import yfinance as yf,pandas as pd,concurrent.futures as cf
T=['VST','CEG','TLN','NRG','AEP','GEV','XLU','SPY']
def f(t):
    k=yf.Ticker(t);h=k.history(period='1y')['Close'];m=k.history(period='1d',interval='5m',prepost=True)['Close']
    try:e=k.calendar.get('Earnings Date')
    except Exception as x:e=x
    r=h.pct_change()
    return f"{t} close {h.iloc[-1]:.2f} 5d {h.iloc[-1]/h.iloc[-6]-1:+.1%} 21d {h.iloc[-1]/h.iloc[-22]-1:+.1%} 63d {h.iloc[-1]/h.iloc[-64]-1:+.1%} hi52 {h.max():.2f} rv21 {r.tail(21).std()*252**.5:.0%} last {m.iloc[-1]:.2f} @{m.index[-1]:%H:%M} earn {e} | July22-24: "+' '.join(f'{d:%m-%d}:{x:+.1%}' for d,x in r['2026-07-14':'2026-07-27'].items())
with cf.ThreadPoolExecutor(4) as x:print('\n'.join(x.map(f,T)))
