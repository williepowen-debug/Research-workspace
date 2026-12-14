import pandas as pd, numpy as np
D="/home/willi/Research-workspace/AGENTS/HENRY/research/2026-12-14_one-driver/data"
df=pd.read_pickle("/tmp/claude-1000/s/026028882385/scratchpad/df.pkl")
pre=df.loc[:"2026-11-27"].dropna(subset=["KRE"]).iloc[-60:]
W=df.loc["2026-11-30":"2026-12-14"]
print("pre window:",pre.index[0].date(),"->",pre.index[-1].date(),len(pre),"sessions; HY rows",pre.dHY.notna().sum())
pre=pre.copy(); 
print("base rate TOGETHER in prior 60:",int(pre.together.sum()),"/",len(pre), "; bank fell",int(pre.bankF.sum()),"credit fell",int(pre.credF.astype(float).sum()),"ai fell",int(pre.aiF.sum()))
print("fits prior 60:",pre.fits.value_counts().to_dict())
cols=["KRE","KBWB","ORCL","SMH","QQQ","SPY","dHY","d2Y","d10Y","d30Y","dVIX","DXY%","USDJPY%"]
cp=pre[cols].astype(float).corr().round(2); cw=W[cols].astype(float).corr().round(2)
pairs=[("KRE","SPY"),("KRE","QQQ"),("KRE","SMH"),("KRE","ORCL"),("KRE","dHY"),("KRE","d2Y"),("KRE","d10Y"),("KRE","KBWB"),("SMH","dHY"),("ORCL","dHY"),("QQQ","dHY"),("SPY","dHY"),("SMH","d10Y"),("QQQ","d30Y"),("SPY","dVIX"),("SPY","d10Y"),("KRE","DXY%"),("SPY","USDJPY%")]
print("pair, prior60, window11")
for a,b in pairs: print(f"{a}~{b}: {cp.loc[a,b]:+.2f}  {cw.loc[a,b]:+.2f}")
# KRE beta to SPY on prior 60, residual in window
b=np.polyfit(pre.SPY,pre.KRE,1); print("KRE beta to SPY prior60:",b.round(3))
exp=b[0]*W.SPY+b[1]; res=W.KRE-exp
print("window: KRE sum % ",W.KRE.sum().round(2)," SPY-beta part ",(b[0]*W.SPY).sum().round(2)," residual sum",res.sum().round(2))
print("daily residual:",res.round(2).to_dict())
bq=np.polyfit(pre.QQQ,pre.KRE,1); print("KRE beta to QQQ",bq.round(3))
# 11-session rolling: count of 'together' days in any 11-session window over the prior 60+11
allx=df.dropna(subset=["KRE"]).loc[:"2026-12-14"]
roll=allx.together.astype(float).rolling(11).sum().dropna()
print("rolling-11 TOGETHER count since",roll.index[0].date(),": min",roll.min(),"median",roll.median(),"max",roll.max())
# KRE down streak days relative: how often KRE fell while AI up
print("window days KRE down & AI not down:",int((W.bankF & ~W.aiF).sum()))
# SOFR-IORB
s=pd.read_csv(f"{D}/fred_SOFR.csv",index_col=0,parse_dates=True).iloc[:,0]; i=pd.read_csv(f"{D}/fred_IORB.csv",index_col=0,parse_dates=True).iloc[:,0]
s=pd.to_numeric(s,errors="coerce"); i=pd.to_numeric(i,errors="coerce")
sp=((s-i.reindex(s.index))*100).dropna()
print("SOFR-IORB bp, last 14:",sp.iloc[-14:].round(0).to_dict())
print("SOFR-IORB prior-60 range:",sp.loc[:"2026-11-27"].iloc[-60:].min(),sp.loc[:"2026-11-27"].iloc[-60:].max())
for s_ in ["BAMLH0A1HYBB","BAMLH0A3HYC"]:
    f=pd.to_numeric(pd.read_csv(f"{D}/fred_{s_}.csv",index_col=0,parse_dates=True).iloc[:,0],errors="coerce")
    print(s_, "11/27",f.loc["2026-11-27"]*100,"12/03",f.loc["2026-12-03"]*100,"12/11",f.loc["2026-12-11"]*100)
