import yfinance as yf, pandas as pd
pd.set_option('display.width',250)
tick=['^FVX','^TNX','^TYX','^IRX','CL=F','BZ=F','JPY=X','ES=F','ZT=F','ZB=F','TLT']
out={}
for t in tick:
    h=yf.Ticker(t).history(period='2d',interval='15m',prepost=True)
    if h.empty: print(t,'EMPTY'); continue
    h.index=h.index.tz_convert('America/New_York')
    out[t]=h['Close']
df=pd.DataFrame(out)
df=df[df.index>='2026-11-30 15:00']
print(df.round(3).to_string())
