# Daily closes and volume for the weak large-regional preferreds, with their commons; Yahoo unadjusted bars. Context, not a grade.
import yfinance as yf,datetime as dt
print("pulled",dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),"ET")
for t in ["KEY-PJ","KEY-PK","KEY-PL","KEY","RF-PE","RF-PC","RF","HBANL","HBANM","HBANP","HBAN"]:
    h=yf.Ticker(t).history(start="2026-12-08",end="2026-12-18",auto_adjust=False)
    print(f"{t:7s}"," ".join(f"{x.strftime('%m/%d')} {c:.2f}({int(v/1000)}K{' div '+str(d) if d else ''})" for x,c,v,d in zip(h.index,h.Close,h.Volume,h.Dividends)))
