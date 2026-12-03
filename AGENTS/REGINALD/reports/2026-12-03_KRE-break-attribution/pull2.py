import yfinance as yf, warnings, datetime, json, sys
warnings.filterwarnings("ignore")
ts=sys.argv[2:]; out={}
print("pulled",datetime.datetime.now().strftime("%H:%M:%S"))
for t in ts:
    try:
        tk=yf.Ticker(t); h=tk.history(period="5d",interval="1d",auto_adjust=False); d=tk.history(period="1d",interval="1m",auto_adjust=False).dropna()
        dates=[i.strftime("%Y-%m-%d") for i in h.index]
        prev=float(h["Close"].iloc[-2]) if dates and dates[-1]=="2026-12-03" else float(h["Close"].iloc[-1])
        last=float(d["Close"].iloc[-1]); lt=d.index[-1].strftime("%H:%M")
        out[t]=dict(prev=prev,last=last,t=lt,chg=(last/prev-1)*100,low=float(d["Low"].min()),vol=int(d["Volume"].sum()))
        print(f"{t:8} prev {prev:9.3f} last {last:9.3f} @{lt} {out[t]['chg']:+6.2f}%  low {(out[t]['low']/prev-1)*100:+6.2f}%")
    except Exception as e: print(t,"ERR",str(e)[:60])
json.dump(out,open(f"/tmp/claude-1000/s/611076339096/scratchpad/live/{sys.argv[1]}.json","w"),indent=1)
