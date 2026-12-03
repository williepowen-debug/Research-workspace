import sys, json, datetime, yfinance as yf, warnings
warnings.filterwarnings("ignore")
tag=sys.argv[1]
groups={
 "bench":["KRE","KBE","KBWB","IWM","SPY","QQQ","XLF","^TNX","^VIX","HYG","BTC-USD","PFF"],
 "big":["JPM","BAC","WFC","C","GS","MS","USB","PNC","TFC"],
 "covered":["FLG","EGBN","AMTB","VLY","OZK","WAL","SSB","BKU","SBCF","ZION","MTB","CUBI","CFG","HBAN","FCNCA"],
 "pref":["ZIONP","WAL-PA","OZKAP","VLYPO","VLYPP","CFG-PE","HBANL","HBANM","KEY-PI","TFC-PR"],
 "note":["ONB","KEY","RF","FITB","COLB","CMA","FHN","SNV","PNFP","WBS","EWBC","CFR","WTFC","BOKF","NYCB"],
 "fintech_crypto":["AX","TBBK","CCB","CASH","GDOT","CUBI","SOFI","LC","COIN","MSTR","HOOD","FBNC","BANC","PACW","SI"],
}
out={"pulled":datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),"rows":{}}
seen=set()
for g,ts in groups.items():
    for t in ts:
        if t in seen: continue
        seen.add(t)
        try:
            tk=yf.Ticker(t)
            h=tk.history(period="5d",interval="1d",auto_adjust=False)
            d=tk.history(period="1d",interval="1m",auto_adjust=False,prepost=False)
            prev=None
            dates=[i.strftime("%Y-%m-%d") for i in h.index]
            if "2026-12-03" in dates and len(h)>=2: prev=float(h["Close"].iloc[-2])
            elif len(h)>=1: prev=float(h["Close"].iloc[-1])
            last=float(d["Close"].dropna().iloc[-1]) if len(d.dropna()) else None
            lt=d["Close"].dropna().index[-1].strftime("%H:%M") if len(d.dropna()) else None
            lo=float(d["Low"].min()) if len(d) else None
            op=float(d["Open"].dropna().iloc[0]) if len(d.dropna()) else None
            out["rows"][t]={"g":g,"prev":prev,"open":op,"last":last,"t":lt,"low":lo,"chg":(last/prev-1)*100 if last and prev else None,"lowchg":(lo/prev-1)*100 if lo and prev else None,"prevdate":dates[-2] if "2026-12-03" in dates and len(dates)>=2 else (dates[-1] if dates else None)}
        except Exception as e:
            out["rows"][t]={"g":g,"err":str(e)[:80]}
json.dump(out,open(f"/tmp/claude-1000/s/611076339096/scratchpad/live/{tag}.json","w"),indent=1)
kre=out["rows"]["KRE"]["chg"]
print("pulled",out["pulled"],"KRE",round(kre,2))
for t,r in out["rows"].items():
    if r.get("chg") is None: print(f"{t:8} {r.get('g'):14} ERR {r.get('err','nodata')}");continue
    print(f"{t:8} {r['g']:14} prev[{r['prevdate']}] {r['prev']:.3f} last {r['last']:.3f} @{r['t']} chg {r['chg']:+.2f}% vsKRE {r['chg']-kre:+.2f} low {r['lowchg']:+.2f}%")
