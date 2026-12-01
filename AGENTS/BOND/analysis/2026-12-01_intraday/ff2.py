import yfinance as yf, pandas as pd
pd.set_option('display.width',250)
for s in ['ZQZ26.CBT','ZQU27.CBT','ZQZ27.CBT','2YY=F','10Y=F']:
    d=yf.Ticker(s).history(period='5d',interval='1d')
    print(s,'DAILY',[(x.strftime('%m-%d'),round(v,4)) for x,v in zip(d.index,d['Close'])])
out={}
for s in ['ZQU27.CBT','ZQZ27.CBT','2YY=F','10Y=F']:
    h=yf.Ticker(s).history(period='2d',interval='30m',prepost=True)
    if h.empty: continue
    h.index=h.index.tz_convert('America/New_York'); out[s]=h['Close']
df=pd.DataFrame(out); print(df[df.index>='2026-11-30 14:00'].round(4).to_string())
