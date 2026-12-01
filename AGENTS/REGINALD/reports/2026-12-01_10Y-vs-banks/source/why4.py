import pandas as pd, numpy as np, sys
src=sys.argv[1]
c=pd.read_csv(src+"/closes.csv",index_col=0,parse_dates=True)
c=c[c.index<="2026-11-30"]
r=c.pct_change()*100; d10=c["^TNX"].diff()*100
m=(r.index>="2026-08-04")
def fit(y,X):
    D=pd.concat([y]+X,axis=1).dropna(); Y=D.iloc[:,0].values; A=np.column_stack([np.ones(len(D))]+[D.iloc[:,i].values for i in range(1,D.shape[1])])
    b,_,_,_=np.linalg.lstsq(A,Y,rcond=None); e=Y-A@b; s2=e@e/(len(Y)-A.shape[1]); se=np.sqrt(np.diag(s2*np.linalg.inv(A.T@A)))
    return b[-1]*10,se[-1]*10,len(Y)
names=["EGBN","FLG","VLY","WAL","BKU","SBCF","OZK","SSB","MTB","AMTB","CUBI","ZION","CFG","HBAN"]
rows=[]
for t in names:
    a=fit(r[t][m],[r.SPY[m],d10[m]]); b=fit(r[t][m],[r.SPY[m],r.IWM[m],d10[m]]); k=fit(r[t][m],[r.KRE[m],d10[m]])
    rows.append((t,a[0],b[0],b[1],k[0],k[1],a[2]))
df=pd.DataFrame(rows,columns=["tk","spy","spy_iwm","se_iwm","vsKRE","se_kre","n"]).set_index("tk")
# cross-section vars
mx={"FLG":327.5,"EGBN":258.2,"AMTB":218.4,"VLY":319.5,"OZK":259.5,"WAL":161.1,"SSB":281.0,"BKU":193.9,"SBCF":229.6,"ZION":151.7,"MTB":103.9,"CUBI":179.2,"CFG":95.3,"HBAN":83.4}
ao=pd.read_csv("workbook/AOCI_COHORT_2026Q2.tsv",sep="\t",comment="#").set_index("tk")
df["cre"]=pd.Series(mx); df["aoci_hit_pp"]=ao.cet1r-ao.pfh; df["log_ta"]=np.log10(ao.ta*1e3)
df["px_chg_jul27_nov30"]=[(c[t].iloc[-1]/c[t].iloc[0]-1)*100 for t in df.index]
print(df.round(2).to_string())
from scipy.stats import spearmanr
for v in ["cre","aoci_hit_pp","log_ta","px_chg_jul27_nov30"]:
    rho,p=spearmanr(df.spy,df[v]); print(f"spearman(rate beta vs SPY, {v}) = {rho:+.2f} p={p:.2f} n=14")
