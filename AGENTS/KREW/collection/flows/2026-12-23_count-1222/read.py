"""12/22 count and the next count implied by the holdings file in source/. Run from the repo root. Prices come from Yahoo; a name with no bar on the file's date is dropped and counted."""
import pathlib, pandas as pd, yfinance as yf
H=pathlib.Path(__file__).resolve().parent; C=H.parents[1]
n=pd.read_excel(H/"source/kre_navhist.xlsx",header=3); n["Date"]=pd.to_datetime(n["Date"],format="%d-%b-%Y",errors="coerce"); n=n.dropna(subset=["Date"]).set_index("Date").sort_index()
s=n["Shares Outstanding"]; s=s[s>0]; ch=s.pct_change()*100
print(s.tail(9).to_string()); print(n.NAV.tail(4).to_string())
print(f"count {s.index[-1].date()}: {s.iloc[-1]:,.0f} ({s.iloc[-1]-s.iloc[-2]:+,.0f}, {ch.iloc[-1]:+.2f}%), about ${(s.iloc[-1]-s.iloc[-2])*n.NAV[s.index[-1]]/1e6:,.0f}M; rank of fall since 2012: {(ch['2012':]<=ch.iloc[-1]).sum()} of {len(ch['2012':])}; 21-session shares {s.pct_change(21).iloc[-1]*100:+.1f}%")
def load(f):
    h=pd.read_excel(f,header=None,nrows=4); a=str(h.iloc[2,1]); x=pd.read_excel(f,header=4); x=x[x["Ticker"].astype(str).str.fullmatch(r"[A-Z.]+")]
    return a,x.assign(q=pd.to_numeric(x["Shares Held"],errors="coerce"),w=pd.to_numeric(x["Weight"],errors="coerce")).dropna(subset=["q"]).drop_duplicates("Ticker").set_index("Ticker")
a,A=load(C/"flows/2026-12-22_count-1221/source/holdings-daily-us-en-kre.xlsx"); b,B=load(H/"source/holdings-daily-us-en-kre.xlsx")
print("files:",a,len(A),"names;",b,len(B),"names; ADDED",list(B.index.difference(A.index)),"REMOVED",list(A.index.difference(B.index)))
r=(B.q/A.q).dropna(); print("shares-held ratio: median %.4f, middle half %.4f to %.4f; times the last posted count before it: see README"%(r.median(),r.quantile(.25),r.quantile(.75)))
day=pd.to_datetime(b.replace("As of ","")).date(); top=list(B.sort_values("w",ascending=False).index[:12]); na={}
for t in top:
    d=yf.Ticker(t.replace(".","-")).history(start="2026-12-17",end="2026-12-24",auto_adjust=False)["Close"].dropna(); d.index=d.index.date
    if day in d.index: na[t]=B.q[t]*d[day]/B.w[t]*100
na=pd.Series(na,dtype=float); print(f"price method: {len(na)} of {len(top)} top names have a Yahoo bar on {day}")
if len(na): nav=n.NAV[pd.Timestamp(day)]; print(f"median {na.median()/1e9:.3f}B / NAV {nav:.4f} = {na.median()/nav/1e6:.2f}M shares implied next count; range {na.min()/nav/1e6:.2f} to {na.max()/nav/1e6:.2f}M")
