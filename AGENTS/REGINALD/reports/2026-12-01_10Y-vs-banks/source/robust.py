import pandas as pd, numpy as np, re, sys
S=sys.argv[1]
c=pd.read_csv(f"{S}/closes.csv",index_col=0,parse_dates=True)
c=c[c.index<"2026-12-01"]
rows=re.findall(r"([\d.]+) \((\d{4}-\d\d-\d\d)\)",open(f"{S}/BAMLH0A0HYM2.txt").read())
hy=pd.Series({pd.Timestamp(d):float(v)*100 for v,d in rows}).sort_index()
r=c.pct_change()*100; d10=c["^TNX"].diff()*100; dhy=hy.reindex(c.index).diff()
m=(r.index>="2026-10-23")&(r.index<="2026-11-30")
y=(r.KRE-r.SPY)[m]; x=d10[m]; h=dhy[m]
df=pd.concat([y,x,h],axis=1,keys=["y","x","h"]).dropna()
def b1(d,cols):
    A=np.column_stack([np.ones(len(d))]+[d[k] for k in cols]); return np.linalg.lstsq(A,d.y,rcond=None)[0]
print("n",len(df),"corr d10,dHY %.2f"%df.x.corr(df.h))
print("KRE-SPY on 10Y and HY jointly, per +10bp:", np.round(b1(df,["x","h"])[1:]*10,2))
loo=[b1(df.drop(i),["x"])[1]*10 for i in df.index]
print("leave-one-out 10Y beta range %.2f to %.2f"%(min(loo),max(loo)), "drop which ->", df.index[int(np.argmax(loo))].date())
print("HY data last:",hy.index[-1].date())
print("10Y vendor high in window:", c["^TNX"].idxmax().date(), round(c["^TNX"].max(),3))
