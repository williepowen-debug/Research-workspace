import yfinance as yf, datetime as dt
names=["ZIONP","WAL-PA","OZKAP","VLYPO","VLYPP","CFG-PE","HBANL","HBANM","KEY-PI","TFC-PR"]
ymap={n:n.replace("-P","-P") for n in names}
rets=[]
for n in names:
    t=yf.Ticker(n)
    h=t.history(start="2026-11-30",end="2026-12-08",auto_adjust=False)
    if h.empty: print(n,"NO BARS"); continue
    h.index=h.index.tz_localize(None) if h.index.tz is not None else h.index
    c=h["Close"]
    try: base=c.loc["2026-12-02"].item()
    except Exception: print(n,"no 12/02"); continue
    last_date=c.index[-1].date(); last=c.iloc[-1]
    d=h["Dividends"]; div=d[(d.index>"2026-12-02")].sum()
    r=(last+div)/base-1; rets.append(r)
    print(f"{n:8s} 12/02 {base:.3f}  last {last:.3f} [{last_date}]  div {div:.4f}  {r*100:+.2f}%")
print("n",len(rets),"mean %+.2f%%"%(sum(rets)/len(rets)*100))
for e in ["PFF","KRE"]:
    h=yf.Ticker(e).history(start="2026-11-30",end="2026-12-08",auto_adjust=False)["Close"]; h.index=h.index.tz_localize(None)
    print(e, "12/02 %.2f last %.2f [%s] %+.2f%%"%(h.loc["2026-12-02"].item(),h.iloc[-1],h.index[-1].date(),(h.iloc[-1]/h.loc["2026-12-02"].item()-1)*100))
