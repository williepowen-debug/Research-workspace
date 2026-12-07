import yfinance as yf, pandas as pd
t=yf.Ticker("KRE")
want=[("2027-01-22","p",60),("2026-12-18","p",65),("2026-12-31","p",67),("2026-12-31","p",65),("2026-12-11","p",65),("2027-01-15","p",60),("2026-12-18","p",60),("2026-12-18","c",69),("2026-12-18","c",69.5),("2027-01-15","c",70)]
for e,s,k in want:
    ch=t.option_chain(e); df=ch.puts if s=="p" else ch.calls
    r=df[df.strike==k].iloc[0]
    print(e,s,k,"last",r.lastPrice,"bid",r.bid,"ask",r.ask,"vol",r.volume,"oi",r.openInterest,"lasttrade",r.lastTradeDate)
