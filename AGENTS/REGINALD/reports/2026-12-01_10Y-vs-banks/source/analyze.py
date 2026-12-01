import pandas as pd, numpy as np, re, sys
S=sys.argv[1]
c=pd.read_csv(f"{S}/closes.csv",index_col=0,parse_dates=True)
def fred(n):
    rows=re.findall(r"([\d.]+) \((\d{4}-\d\d-\d\d)\)",open(f"{S}/{n}.txt").read())
    return pd.Series({pd.Timestamp(d):float(v) for v,d in rows}).sort_index()
dgs10=fred("DGS10"); hy=fred("BAMLH0A0HYM2")
today=pd.Timestamp("2026-12-01")
settled=c[c.index<today].dropna(subset=["KRE","^TNX"])
print("last settled rows:"); print(settled[["KRE","SPY","IWM","^TNX","WAL"]].tail(3).round(3))
# vendor vs FRED 10Y agreement
j=pd.concat([settled["^TNX"],dgs10*1],axis=1,keys=["tnx","dgs10"]).dropna()
print("TNX vs DGS10 level diff (bp) mean %.1f max abs %.1f n=%d"%(((j.tnx-j.dgs10)*100).mean(),((j.tnx-j.dgs10)*100).abs().max(),len(j)))
print("corr of daily changes TNX vs DGS10: %.2f"%j.diff().dropna().corr().iloc[0,1])
r=settled.pct_change()*100
d10=settled["^TNX"].diff()*100   # bp
dhy=(hy*100).diff().reindex(settled.index)
def fit(y,X,lab):
    df=pd.concat([y]+X,axis=1).dropna()
    Y=df.iloc[:,0].values; A=np.column_stack([np.ones(len(df))]+[df.iloc[:,i].values for i in range(1,df.shape[1])])
    b,res,_,_=np.linalg.lstsq(A,Y,rcond=None); pred=A@b
    r2=1-((Y-pred)**2).sum()/((Y-Y.mean())**2).sum()
    resid=Y-pred; se=np.sqrt((resid**2).sum()/(len(Y)-A.shape[1])*np.diag(np.linalg.inv(A.T@A)))
    return b,se,r2,len(df)
W={"A in-sample 8/4-10/22":("2026-08-04","2026-10-22"),"B out-of-sample 10/23-11/30":("2026-10-23","2026-11-30"),"C full 8/4-11/30":("2026-08-04","2026-11-30")}
for k,(a,bnd) in W.items():
    m=(r.index>=a)&(r.index<=bnd)
    kre=r.KRE[m]; x=d10[m]; h=dhy[m]
    b,se,r2,n=fit(kre,[x*10/10,h],k)   # per bp
    print(f"\n{k}: n={n}  corr(KRE,d10)={kre.corr(x):.2f}  KRE per +10bp 10Y {b[1]*10:+.2f}% (se {se[1]*10:.2f})  per +10bp HY {b[2]*10:+.2f}%  R2 {r2:.2f}")
    for lab,y in [("KRE-SPY",r.KRE[m]-r.SPY[m]),("KRE-IWM",r.KRE[m]-r.IWM[m]),("SPY",r.SPY[m]),("IWM",r.IWM[m])]:
        b2,se2,r22,n2=fit(y,[x],lab)
        print(f"   {lab:8s} per +10bp 10Y {b2[1]*10:+.2f}% (se {se2[1]*10:.2f}) corr {y.corr(x):+.2f}")
    # cumulative
    s0=settled[(settled.index>=a)&(settled.index<=bnd)]
    print(f"   cumulative: 10Y {(s0['^TNX'].iloc[-1]-s0['^TNX'].iloc[0])*100:+.0f}bp  KRE {(s0.KRE.iloc[-1]/s0.KRE.iloc[0]-1)*100:+.1f}%  SPY {(s0.SPY.iloc[-1]/s0.SPY.iloc[0]-1)*100:+.1f}%  ({s0.index[0].date()} to {s0.index[-1].date()})")
# big-move days in out-of-sample + full
m=(r.index>="2026-08-04")
big=pd.DataFrame({"d10bp":d10,"KRE":r.KRE,"SPY":r.SPY,"KRE-SPY":r.KRE-r.SPY})[m].dropna()
print("\nDays with |10Y move| >= 8bp (vendor), 8/4-11/30:")
print(big[big.d10bp.abs()>=8].round(2).to_string())
bb=big[big.d10bp.abs()>=8]
print("sign agreement (10Y up -> KRE-SPY down): %d of %d"%(((np.sign(bb.d10bp)!=np.sign(bb['KRE-SPY']))).sum(),len(bb)))
# per-name: return on SPY + d10, full window
print("\nPer-name sensitivity, 8/4-11/30, controlling for SPY: % per +10bp 10Y (se)")
out=[]
for t in ["KRE","KBWB","WAL","OZK","FLG","EGBN","VLY","ZION","CFG","HBAN","MTB","SSB","BKU","SBCF","CUBI","AMTB"]:
    b,se,r2,n=fit(r[t][m],[r.SPY[m],d10[m]],t)
    out.append((t,b[2]*10,se[2]*10,b[1],n))
for t,bb_,s,bs,n in sorted(out,key=lambda z:z[1]):
    print(f"  {t:5s} {bb_:+.2f}% ({s:.2f})  mkt beta {bs:.2f}  n={n}")
# today intraday
last=settled.iloc[-1]; now=c.loc[c.index>=today].iloc[-1]
d10t=(now["^TNX"]-last["^TNX"])*100
print(f"\nTODAY (intraday at pull): 10Y {last['^TNX']:.3f} -> {now['^TNX']:.3f} = {d10t:+.1f}bp; KRE {(now.KRE/last.KRE-1)*100:+.2f}%  SPY {(now.SPY/last.SPY-1)*100:+.2f}%  IWM {(now.IWM/last.IWM-1)*100:+.2f}%  KBWB {(now.KBWB/last.KBWB-1)*100:+.2f}%")
for t in ["WAL","OZK","FLG","EGBN","VLY","ZION","CFG","SSB","BKU","SBCF","CUBI","AMTB","HBAN","MTB"]:
    print(f"   {t} {(now[t]/last[t]-1)*100:+.2f}%",end="")
print()
