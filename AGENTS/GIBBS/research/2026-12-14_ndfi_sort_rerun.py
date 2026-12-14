# GIBBS 12/14 re-run of research/2026-12-12_ndfi_sort_test.py with the window extended to the 12/14 close (only the end date changed). Vendor closes, not settles.
import pandas as pd, numpy as np, yfinance as yf, datetime as dt
from scipy.stats import spearmanr
n=pd.read_csv("AGENTS/REGINALD/workbook/NDFI_COHORT.tsv",sep="\t",comment="#")
n=n[n.Quarter=="9/30/2026"][["Ticker","Sample","NDFI_pct_loans","PC_NDFI_pct_loans","TotalLoans_K"]].copy()
tk=list(n.Ticker)+["KRE","^BKX","SPY"]
d=yf.download(tk,start="2026-06-01",end="2026-12-15",auto_adjust=False,progress=False)["Close"]
print("pulled",dt.datetime.now().isoformat(timespec="seconds"),"last bar",d.index[-1].date())
r=d.pct_change()
est=r.loc["2026-06-02":"2026-11-26"]
ch=(d.loc["2026-12-14"]/d.loc["2026-11-27"]-1)*100
for bm in ["KRE","^BKX"]:
    b={t:np.polyfit(est[bm].dropna().loc[est[t].dropna().index.intersection(est[bm].dropna().index)],est[t].dropna().loc[est[t].dropna().index.intersection(est[bm].dropna().index)],1)[0] for t in n.Ticker}
    n["beta_"+bm]=n.Ticker.map(b)
    n["resid_"+bm]=n.Ticker.map(lambda t: ch[t]-b[t]*ch[bm])
n["chg"]=n.Ticker.map(ch)
n=n.sort_values("NDFI_pct_loans",ascending=False)
pd.set_option("display.width",200)
print(n.round(2).to_string(index=False))
print("KRE",round(ch["KRE"],2),"BKX",round(ch["^BKX"],2),"SPY",round(ch["SPY"],2))
def test(df,lab):
    for x in ["NDFI_pct_loans","PC_NDFI_pct_loans"]:
        for y in ["chg","resid_KRE","resid_^BKX"]:
            rho,p=spearmanr(df[x],df[y]); print(f"{lab:14s} n={len(df):2d} {x:18s} vs {y:11s} rho={rho:+.2f} p={p:.2f}")
test(n,"all26")
test(n[n.Sample=="large"],"large12")
test(n[n.Sample!="large"],"regional14")
test(n[n.Ticker!="CUBI"],"ex-CUBI25")
