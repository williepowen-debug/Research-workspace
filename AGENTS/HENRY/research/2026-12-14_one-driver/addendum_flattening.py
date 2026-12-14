# POST-HOC (asked by PROME 17:25 ET 12/14 after seeing the table; not in the frame). Reads the window/prior frame from analyze.py's pickle.
import pandas as pd, numpy as np, sys
df=pd.read_pickle(sys.argv[1])
df["d2s10s"]=df.d10Y-df.d2Y; df["d2s30s"]=df.d30Y-df.d2Y
pre=df.loc[:"2026-11-27"].dropna(subset=["KRE","d2s10s"]).iloc[-60:]
W=df.loc["2026-11-30":"2026-12-14"].copy()
b=np.polyfit(pre.SPY,pre.KRE,1)
pre=pre.assign(res=pre.KRE-(b[0]*pre.SPY+b[1])); W["res"]=W.KRE-(b[0]*W.SPY+b[1])
print("SPY beta fit (prior 60 sessions",pre.index[0].date(),"to",pre.index[-1].date(),"):",b.round(3))
print(W[["KRE","SPY","res","d2Y","d10Y","d30Y","d2s10s","d2s30s"]].round(2).to_string())
print("window sums: res %.2f, d2s10s %.0f, d2s30s %.0f"%(W.res.sum(),W.d2s10s.sum(),W.d2s30s.sum()))
worst=W.res.nsmallest(4); print("4 worst residual days:",[(d.strftime('%m-%d'),round(v,2),W.d2s10s[d],W.d2s30s[d]) for d,v in worst.items()])
for col in ["d2s10s","d2s30s"]:
    for name,X in [("prior60",pre),("window11",W)]:
        r=np.corrcoef(X.res,X[col])[0,1]; s=np.polyfit(X[col],X.res,1)
        print(f"{name} corr(res,{col})={r:+.2f}  slope={s[0]:+.3f} %/bp")
    s=np.polyfit(pre[col],pre.res,1)[0]
    print(f"  prior-60 slope implies for the window's {W[col].sum():.0f}bp: {s*W[col].sum():+.2f} pts of residual (observed {W.res.sum():.2f})")
    if s!=0: print(f"  bp of {col} change needed for -10.9 pts at that slope: {-10.9/s:+.0f}")
    print(f"  prior-60 sd of daily {col}: {pre[col].std():.1f}bp; 11-day sum sd if iid ~ {pre[col].std()*np.sqrt(11):.1f}bp; prior-60 range of rolling 11-day sums: {pre[col].rolling(11).sum().min():.0f} to {pre[col].rolling(11).sum().max():.0f}")
fl=W.d2s10s<0; print("flattening days (2s10s):",list(W.index[fl].strftime('%m-%d')),"res on them %.2f vs other days %.2f"%(W.res[fl].sum(),W.res[~fl].sum()))
