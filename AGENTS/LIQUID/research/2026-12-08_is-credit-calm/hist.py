import yfinance as yf, pandas as pd, sys
sys.path.insert(0,"/home/willi/Research-workspace/FORGE/tools/market-data")
def closes(t,start="1990-01-01"):
    d=yf.download(t,start=start,auto_adjust=True,progress=False)
    c=d["Close"]; c=c.iloc[:,0] if hasattr(c,"columns") else c
    c.index=pd.to_datetime(c.index).tz_localize(None); return c.dropna()
sox=closes("^SOX"); spx=closes("^GSPC"); ixic=closes("^IXIC"); soxx=closes("SOXX"); nvda=closes("NVDA"); qqq=closes("QQQ")
# HY: VIOLET frozen file (1996-12-31..2026-04-09) + live FRED latest-revised
v=pd.read_csv("/home/willi/Research-workspace/AGENTS/VIOLET/workbook/hy_oas_fred.csv",comment="#",parse_dates=[0],index_col=0).iloc[:,0]
v=pd.to_numeric(v,errors="coerce").dropna()*100
from fetch import fred_fetch_vintage
import json
try:
    from fetch import fred_series
except Exception: fred_series=None
r=fred_fetch_vintage("BAMLH0A0HYM2",limit=2000,observation_start="2026-04-01")
live=pd.Series({pd.Timestamp(x["date"]):float(x["value"])*100 for x in r["rows"] if x["value"] not in (".","")}).sort_index()
hy=pd.concat([v[v.index<"2026-04-01"],live]).sort_index()
hy=hy[~hy.index.duplicated(keep="last")]
baa=pd.read_csv("/home/willi/Research-workspace/AGENTS/VIOLET/research/2026-11-25_sticky-credit/data/BAA10Y.csv",parse_dates=[0],index_col=0).iloc[:,0]
baa=pd.to_numeric(baa,errors="coerce").dropna()*100
print("HY span",hy.index[0].date(),hy.index[-1].date(),len(hy),"BAA span",baa.index[0].date(),baa.index[-1].date())
def dd(s): return s/s.cummax()-1
def asof(s,d):
    s2=s[s.index<=d]; return (s2.index[-1].date(), s2.iloc[-1]) if len(s2) else (None,None)
def episodes(px,name,th=-0.40,gap=250):
    D=dd(px); out=[]; last=None
    for d,x in D.items():
        if x<=th and (last is None or (d-last).days>gap*1.4 and D[last:d].max()>-0.15):
            out.append(d)
        if x<=th: last=d
    print(f"\n=== {name}: first close at or below {th:.0%} under its running record ===")
    for d in out:
        pk=px[:d].idxmax()
        hyd=asof(hy,d); hyp=asof(hy,pk)
        hymin=hy[(hy.index>=pk-pd.Timedelta(days=365))&(hy.index<=d)].min() if hyd[0] else None
        fwd=hy[(hy.index>d)&(hy.index<=d+pd.Timedelta(days=90))]
        baad=asof(baa,d); baap=asof(baa,pk)
        print(f"{d.date()} peak {pk.date()} | SPX dd {dd(spx)[spx.index<=d].iloc[-1]:+.1%} IXIC dd {dd(ixic)[ixic.index<=d].iloc[-1]:+.1%} | "
              f"HY {hyd[1]} [{hyd[0]}] (at peak {hyp[1]}, 12m-pre min {hymin}) max next 90d {fwd.max() if len(fwd) else None} | BAA10Y {baad[1]:.0f} (at peak {baap[1]:.0f})" if hyd[0] else
              f"{d.date()} peak {pk.date()} | SPX dd {dd(spx)[spx.index<=d].iloc[-1]:+.1%} | HY n/a | BAA10Y {baad[1]:.0f} (at peak {baap[1]:.0f})")
episodes(sox,"^SOX")
episodes(nvda,"NVDA",th=-0.45)
episodes(ixic,"IXIC",th=-0.20)
print("\nNOW drawdowns:")
for n,s in [("SOX",sox),("SOXX",soxx),("NVDA",nvda),("QQQ",qqq),("IXIC",ixic),("SPX",spx)]:
    print(n, s.index[-1].date(), f"{s.iloc[-1]:.2f}", f"dd {dd(s).iloc[-1]:+.1%}", "record", s.idxmax().date(), f"{s.max():.2f}")
print("HY last", hy.index[-1].date(), hy.iloc[-1], "2026 min", hy["2026"].min(), hy["2026"].idxmin().date(), "2026 max", hy["2026"].max(), hy["2026"].idxmax().date())
hy.to_csv("hy_combined.csv"); sox.to_csv("sox.csv"); spx.to_csv("spx.csv")
