import io,urllib.request,numpy as np,pandas as pd,yfinance as yf
P=yf.Ticker('TLT').history(start='2026-05-25',end='2026-12-22',auto_adjust=True)['Close'];P.index=P.index.tz_localize(None).normalize()
g=lambda s:pd.read_csv(io.StringIO(urllib.request.urlopen(f'https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}&cosd=2026-05-25',timeout=25).read().decode()),index_col=0,parse_dates=True,na_values='.').iloc[:,0]
y=(g('DGS20')+g('DGS30'))/2
d=pd.concat([P,y],axis=1,keys=['p','y']).dropna();r=pd.DataFrame({'r':d.p.pct_change()*100,'y':d.y.diff()}).dropna()
for n in(len(r),60):
    q=r.tail(n);b=np.polyfit(q.y,q.r,1);print(n,q.index[-1].date(),'slope %.2f%% per 1pt corr %.3f'%(b[0],q.corr().iloc[0,1]))
print(yf.Ticker('TLT').dividends.tail(4))
