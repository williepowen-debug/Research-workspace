"""12/21 count, membership after the 12/18 rebalance, and the next count implied by the 12/21 holdings file. Run from the repo root."""
import pathlib, pandas as pd, sys
H=pathlib.Path(__file__).resolve().parent; C=H.parents[1]
n=pd.read_excel(H/"source/kre_navhist.xlsx",header=3); n["Date"]=pd.to_datetime(n["Date"],format="%d-%b-%Y",errors="coerce"); n=n.dropna(subset=["Date"]).set_index("Date").sort_index()
s=n["Shares Outstanding"]; s=s[s>0]; ch=s.pct_change()*100
print(f"count {s.index[-1].date()}: {s.iloc[-1]:,.0f} ({s.iloc[-1]-s.iloc[-2]:+,.0f}, {ch.iloc[-1]:+.2f}%), NAV {n.NAV[s.index[-1]]:.6f}, about ${(s.iloc[-1]-s.iloc[-2])*n.NAV[s.index[-1]]/1e6:,.0f}M; rank of fall since 2012: {(ch['2012':]<=ch.iloc[-1]).sum()} of {len(ch['2012':])}")
def load(f):
    h=pd.read_excel(f,header=None,nrows=4); a=str(h.iloc[2,1]); x=pd.read_excel(f,header=4); x=x[x["Ticker"].astype(str).str.fullmatch(r"[A-Z.]+")]
    return a,x.assign(q=pd.to_numeric(x["Shares Held"],errors="coerce"),w=pd.to_numeric(x["Weight"],errors="coerce")).dropna(subset=["q"]).drop_duplicates("Ticker").set_index("Ticker")
a,A=load(C/"flows/2026-12-18_count-1217/source/holdings-daily-us-en-kre.xlsx") if (C/"flows/2026-12-18_count-1217/source/holdings-daily-us-en-kre.xlsx").exists() else load(sorted((C/"flows/2026-12-18_count-1217/source").glob("*hold*.xlsx"))[0])
b,B=load(H/"source/holdings-daily-us-en-kre.xlsx")
print("files:",a,len(A),"names;",b,len(B),"names")
print("ADDED",[(t,B.loc[t,"Name"],round(B.w[t],3)) for t in B.index.difference(A.index)]); print("REMOVED",[(t,A.loc[t,"Name"],round(A.w[t],3)) for t in A.index.difference(B.index)])
r=(B.q/A.q).dropna(); print("shares held ratio, continuing names: median %.4f, middle half %.4f to %.4f (rebalance inside the interval, so not a clean count reading)"%(r.median(),r.quantile(.25),r.quantile(.75)))
import yfinance as yf
top=list(B.sort_values("w",ascending=False).index[:12]); px={}
for t in top:
    d=yf.Ticker(t.replace(".","-")).history(start="2026-12-17",end="2026-12-23",auto_adjust=False)["Close"]; d.index=d.index.date; px[t]=d
day=pd.to_datetime(b.replace("As of ","")).date(); na=pd.Series({t:B.q[t]*px[t][day]/B.w[t]*100 for t in top if day in px[t].index})
nav=n.NAV[pd.Timestamp(day)]; print("net assets implied by each of",len(na),"names, $B:",(na/1e9).round(3).to_dict()); print(f"median {na.median()/1e9:.3f}B / NAV {nav:.4f} = {na.median()/nav/1e6:.2f}M shares: the implied next count (12/22), range {na.min()/nav/1e6:.2f} to {na.max()/nav/1e6:.2f}M")
