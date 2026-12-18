import sys,json,yfinance as yf,datetime as dt
out={}
for t in sys.argv[1:] or ["BZG27.NYM","BZH27.NYM","BZJ27.NYM"]:
    try:
        d=yf.Ticker(t).history(period="2d",interval="1m",prepost=True)
        d=d.tz_convert("America/New_York")
        w=d[(d.index>="2026-12-17 14:28")&(d.index<"2026-12-17 14:30")]
        v=float(w.Volume.sum()); vw=float((w.Close*w.Volume).sum()/v) if v else None
        out[t]={"bars":[[str(i),float(r.Close),float(r.Volume)] for i,r in w.iterrows()],"vol":v,"vwap":vw,"last":[str(d.index[-1]),float(d.Close.iloc[-1])] if len(d) else None}
    except Exception as e: out[t]={"err":str(e)[:200]}
out["pulled"]=dt.datetime.now().isoformat()
print(json.dumps(out,indent=1))
