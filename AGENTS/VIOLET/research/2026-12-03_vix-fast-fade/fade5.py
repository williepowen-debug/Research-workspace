import pandas as pd, numpy as np, yfinance as yf, sys
P="/tmp/claude-1000/s/943860519957/scratchpad/vix/"
def cboe(s,col=None):
    d=pd.read_csv(P+f"{s}_History.csv"); d.columns=[c.strip().upper() for c in d.columns]
    d['DATE']=pd.to_datetime(d['DATE']); return d.set_index('DATE')[col or ('CLOSE' if 'CLOSE' in d.columns else s)].rename(s)
df=pd.concat([cboe(s) for s in ["VIX","VIX9D","VIX3M","VIX6M","VVIX","SKEW"]],axis=1)
yfd=pd.read_csv(P+"yf.csv",index_col=0,parse_dates=True)
hyg=yf.download("HYG",start="2017-06-01",end="2026-12-04",progress=False,auto_adjust=True)["Close"].squeeze().rename("HYG")
d10=pd.read_csv(P+"DGS10.csv",index_col=0,parse_dates=True).squeeze().rename("T10"); d10=pd.to_numeric(d10,errors='coerce')
df=df.join(yfd.rename(columns={"^GSPC":"SPX","^MOVE":"MOVE","JPY=X":"USDJPY"}),how="left").join(hyg).join(d10)
df=df[df.index>="2017-06-01"]
# drop Cboe holiday rows (no SPX)
df.loc[pd.Timestamp("2026-12-03"),["VIX","VIX9D","VIX3M","VVIX"]]=[18.40,17.95,20.32,88.4]
df=df[df.SPX.notna()|(df.index==pd.Timestamp("2026-12-03"))]
df.loc[pd.Timestamp("2026-12-03"),"SKEW"]=np.nan
df.to_csv(P+"panel.csv")
EP={"Feb 2018":"2018-02-05","Dec 2018":"2018-12-24","Jan 2021":"2021-01-27","Aug 2024":"2024-08-05","Apr 2025":"2025-04-08","Nov 2026":"2026-11-20"}
rows=[]
for name,pk in EP.items():
    pk=pd.Timestamp(pk); i=df.index.get_loc(pk)
    w=df.iloc[i:i+9]; lo=w.VIX.idxmin(); j=df.index.get_loc(lo)
    pre=df.iloc[i-21:i-1]
    # SPX: high in 60 sessions before peak, trough near peak
    spx_hi=df.SPX.iloc[i-60:i+1].max(); spx_lo=df.SPX.iloc[i-5:i+6].min()
    r=dict(ep=name,peak_date=pk.date(),vix_pre20avg=round(pre.VIX.mean(),2),vix_peak=df.VIX.iloc[i],
      low_date=lo.date(),vix_low=df.VIX.iloc[j],sess=j-i,drop=round(df.VIX.iloc[j]/df.VIX.iloc[i]-1,3),
      low_vs_pre=round(df.VIX.iloc[j]/pre.VIX.mean()-1,3),
      ts_peak=round(df.VIX3M.iloc[i]/df.VIX.iloc[i],3),ts_low=round(df.VIX3M.iloc[j]/df.VIX.iloc[j],3),
      v9_low=round(df.VIX9D.iloc[j]/df.VIX.iloc[j],3),
      vvix_peak=df.VVIX.iloc[i],vvix_low=df.VVIX.iloc[j],
      skew_pre=round(pre.SKEW.mean(),1),skew_peak=df.SKEW.iloc[i],skew_low=df.SKEW.iloc[j] if not np.isnan(df.SKEW.iloc[j]) else df.SKEW.iloc[j-1],
      spx_dd=round(spx_lo/spx_hi-1,3),spx_low_to_fadelow=round(df.SPX.iloc[j]/spx_lo-1,3),
      spx_at_fadelow_vs_hi=round(df.SPX.iloc[j]/spx_hi-1,3),
      hyg_dd=round(df.HYG.iloc[i-5:i+6].min()/df.HYG.iloc[i-60:i+1].max()-1,3),
      move_peak=round(df.MOVE.iloc[i-3:i+4].max(),1), t10=df.T10.iloc[i])
    if j+63<len(df):
        f=df.iloc[j+1:j+64]
        r.update(vix_max63=f.VIX.max(),vix_max63_date=f.VIX.idxmax().date(),vix21=df.VIX.iloc[j+21],
          spx_min63_vs_fadelow=round(f.SPX.min()/df.SPX.iloc[j]-1,3),spx_63=round(df.SPX.iloc[j+63]/df.SPX.iloc[j]-1,3),
          vix_max126=df.VIX.iloc[j+1:j+127].max(), vix_max126_date=df.VIX.iloc[j+1:j+127].idxmax().date(),
          skew_max63=f.SKEW.max())
    rows.append(r)
R=pd.DataFrame(rows).set_index('ep').T
pd.set_option('display.width',250); print(R.to_string())
