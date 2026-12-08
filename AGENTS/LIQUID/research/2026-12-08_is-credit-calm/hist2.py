import pandas as pd, numpy as np
hy=pd.read_csv("hy_combined.csv",index_col=0,parse_dates=True).iloc[:,0]
sox=pd.read_csv("sox.csv",index_col=0,parse_dates=True).iloc[:,0]
spx=pd.read_csv("spx.csv",index_col=0,parse_dates=True).iloc[:,0]
df=pd.DataFrame({"hy":hy,"sox":sox,"spx":spx}).dropna()
df["sox_dd"]=df.sox/df.sox.rolling(252,min_periods=200).max()-1
df["spx_dd"]=df.spx/df.spx.rolling(252,min_periods=200).max()-1
df["hy_w"]=df.hy-df.hy.rolling(252,min_periods=200).min()
df=df.dropna()
now=df.iloc[-1]; print("NOW",df.index[-1].date(),"sox_dd %.1f%% spx_dd %.1f%% hy %.0f hy_w %.0f"%(now.sox_dd*100,now.spx_dd*100,now.hy,now.hy_w))
def band(col,lo,hi,label):
    s=df[(df[col]>=lo)&(df[col]<=hi)]
    s=s[s.index<"2026-06-01"]
    yrs=sorted(set(s.index.year))
    print(f"{label}: n_days={len(s)} years={yrs}")
    print("   HY level pct: p10 %.0f p50 %.0f p90 %.0f | HY above 12m min: p10 %.0f p50 %.0f p90 %.0f"%tuple(np.percentile(s.hy,[10,50,90]).tolist()+np.percentile(s.hy_w,[10,50,90]).tolist()))
    print("   share of days with HY<=%.0f: %.0f%% ; with hy_w<=%.0f: %.0f%%"%(now.hy,(s.hy<=now.hy).mean()*100,now.hy_w,(s.hy_w<=now.hy_w).mean()*100))
band("sox_dd",-0.45,-0.35,"SOX 35-45% under 52w high")
band("spx_dd",-0.09,-0.05,"SPX 5-9% under 52w high")
s=df[(df.sox_dd<=-0.35)&(df.spx_dd>=-0.10)&(df.index<"2026-06-01")]
print("CONCENTRATED (SOX<=-35%, SPX within 10%): n_days",len(s),"dates by year:",s.groupby(s.index.year).size().to_dict())
if len(s): print("   HY p10/50/90 %.0f/%.0f/%.0f; hy_w p10/50/90 %.0f/%.0f/%.0f"%tuple(np.percentile(s.hy,[10,50,90]).tolist()+np.percentile(s.hy_w,[10,50,90]).tolist()))
# what happened next in concentrated episodes: HY max within 60 sessions after first such day per year-cluster
for y,g in s.groupby(s.index.year):
    d=g.index[0]; fwd=df.hy[(df.index>d)&(df.index<=d+pd.Timedelta(days=90))]
    print("   first day",d.date(),"HY",g.hy.iloc[0],"hy_w",g.hy_w.iloc[0],"SPX dd %.1f%%"%(g.spx_dd.iloc[0]*100),"-> HY max next 90d",fwd.max(), "SPX dd min next 90d %.1f%%"%(df.spx_dd[(df.index>d)&(df.index<=d+pd.Timedelta(days=90))].min()*100))
# live episode path
print("\nLIVE path (weekly):"); print(df.loc["2026-06-15":,["sox_dd","spx_dd","hy","hy_w"]].iloc[::5].round(3).to_string())
