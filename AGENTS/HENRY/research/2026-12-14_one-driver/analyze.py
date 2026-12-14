import pandas as pd, numpy as np
D="/home/willi/Research-workspace/AGENTS/HENRY/research/2026-12-14_one-driver/data"
c=pd.read_csv(f"{D}/vendor_close.csv",index_col=0,parse_dates=True)
def fred(s):
    f=pd.read_csv(f"{D}/fred_{s}.csv",index_col=0,parse_dates=True); f.columns=[s]
    return pd.to_numeric(f[s],errors="coerce")
t=pd.read_csv(f"{D}/treasury_par_2026.csv"); t["Date"]=pd.to_datetime(t["Date"]); t=t.set_index("Date").sort_index()
eq=c[["KRE","KBWB","QQQ","SMH","ORCL","SPY","HYG"]].dropna()
idx=eq.index
r=eq.pct_change()*100
y=t[["2 Yr","10 Yr","30 Yr"]].reindex(idx)
dy=y.diff()*100
hy=fred("BAMLH0A0HYM2").reindex(idx)*100; dhy=hy.diff()
vixf=fred("VIXCLS").reindex(idx); vixv=c["^VIX"].reindex(idx)
vix=vixf.fillna(vixv); vixsrc=np.where(vixf.notna(),"FRED","vendor")
dvix=vix.diff()
dxy=c["DX-Y.NYB"].reindex(idx).pct_change()*100
jpy=c["JPY=X"].reindex(idx)  # vendor bar
djpy=jpy.pct_change()*100
df=pd.DataFrame({"KRE":r.KRE,"KBWB":r.KBWB,"ORCL":r.ORCL,"SMH":r.SMH,"QQQ":r.QQQ,"SPY":r.SPY,
 "HYOAS_bp":hy,"dHY":dhy,"HYG":r.HYG,"d2Y":dy["2 Yr"],"d10Y":dy["10 Yr"],"d30Y":dy["30 Yr"],
 "VIX":vix,"dVIX":dvix,"DXY%":dxy,"USDJPY%":djpy})
df["VIXsrc"]=vixsrc
def flags(row):
    bank= row.KRE<=-0.10
    if pd.notna(row.dHY): cred= row.dHY>=2; csrc="OAS"
    elif pd.notna(row.HYG): cred= row.HYG<=-0.10; csrc="HYG-proxy"
    else: cred=np.nan; csrc="NA"
    ai3=[row.ORCL,row.SMH,row.QQQ]
    ai= sum(x<=-0.10 for x in ai3)>=2 and np.mean(ai3)<=-0.10
    fits=[]
    if row.d2Y>=3 and row.d2Y>=row.d10Y: fits.append("F")
    if row.d30Y>=3 and row.d30Y>=row.d2Y+1: fits.append("L")
    R= row.SPY<=-0.5 and row.dVIX>=0.75 and row.d10Y<=0
    if R: fits.append("R")
    if (row.KRE-row.SPY)<=-1.0 and row.d2Y<3 and not R: fits.append("B")
    if not fits: fits=["N"]
    return pd.Series({"bankF":bank,"credF":cred,"credsrc":csrc,"aiF":ai,"together":bool(bank and cred and ai),"fits":"+".join(fits)})
df=df.join(df.apply(flags,axis=1))
df["AIavg"]=df[["ORCL","SMH","QQQ"]].mean(axis=1)
W=df.loc["2026-11-30":"2026-12-14"]
pd.set_option("display.width",250)
cols=["KRE","KBWB","ORCL","SMH","QQQ","SPY","HYOAS_bp","dHY","HYG","d2Y","d10Y","d30Y","VIX","dVIX","VIXsrc","DXY%","USDJPY%","bankF","credF","credsrc","aiF","together","fits"]
print(W[cols].round(2).to_string())
W.round(3).to_csv(f"{D}/../window_table.csv")
# cumulative and share on together days
base=eq.loc["2026-11-27"]; last=eq.loc["2026-12-14"]
print("\nCumulative 11/27->12/14 %:",((last/base-1)*100).round(2).to_dict())
print("HY OAS 11/27:",hy.loc["2026-11-27"],"12/11:",hy.loc["2026-12-11"])
print("Yields 11/27:",y.loc["2026-11-27"].to_dict(),"12/14:",y.loc["2026-12-14"].to_dict())
print("VIX 11/27",vix.loc["2026-11-27"],"DXY",c["DX-Y.NYB"].loc["2026-11-27"],c["DX-Y.NYB"].loc["2026-12-14"],"JPY",jpy.loc["2026-11-27"],jpy.loc["2026-12-14"])
tog=W.together
print("\nTOGETHER days:",int(tog.sum()),"of",len(W), list(W.index[tog].strftime("%m-%d")))
print("Fits on together days:",W.loc[tog,"fits"].value_counts().to_dict())
print("Fits all days:",W["fits"].value_counts().to_dict())
for g,col in [("KRE","KRE"),("AIavg","AIavg"),("ORCL","ORCL"),("SMH","SMH"),("QQQ","QQQ")]:
    lr=np.log1p(W[col]/100); tot=lr.sum(); on=lr[tog].sum()
    worst=W[col].nsmallest(3)
    print(f"{g}: total log {tot*100:.2f}%, on together days {on*100:.2f}% share {on/tot:.2f}; 3 worst days:",[(d.strftime('%m-%d'),round(v,2),'T' if tog[d] else 'A',W.fits[d]) for d,v in worst.items()])
hyw=W.dHY.dropna(); print("HY dOAS total(thru 12/11)",hyw.sum(),"on together",hyw[tog.reindex(hyw.index)].sum(),"3 worst:",[(d.strftime('%m-%d'),v,'T' if tog[d] else 'A',W.fits[d]) for d,v in hyw.nlargest(3).items()])
df.to_pickle("/tmp/claude-1000/s/026028882385/scratchpad/df.pkl")
