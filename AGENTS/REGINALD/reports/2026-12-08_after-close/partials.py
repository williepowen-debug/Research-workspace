# Day return 12/07->12/08 and the two-session partial 12/04->12/08 (window 4 base 12/04, ends 12/09), same measure as REG-38.
import yfinance as yf, datetime as dt
B=["ZIONP","WAL-PA","OZKAP","VLYPO","VLYPP","CFG-PE","HBANL","HBANM","KEY-PI","TFC-PR"]
print("pulled", dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
def c(t):
    h=yf.Ticker(t).history(start="2026-12-01",end="2026-12-10",auto_adjust=False)
    if h.index.tz is not None: h.index=h.index.tz_localize(None)
    h.index=[x.strftime("%Y-%m-%d") for x in h.index]; return h
for base,end in [("2026-12-07","2026-12-08"),("2026-12-04","2026-12-08"),("2026-12-05","2026-12-08")]:
    rs=[]
    for t in B:
        h=c(t)
        if base in h.index and end in h.index:
            div=sum(v for k,v in h["Dividends"].items() if base<k<=end and v)
            rs.append(((h.loc[end,"Close"]+div)/h.loc[base,"Close"]-1)*100)
    if rs:
        p=c("PFF"); print(f"{base}->{end} basket n={len(rs)} {sum(rs)/len(rs):+.3f}%  PFF {(p.loc[end,'Close']/p.loc[base,'Close']-1)*100:+.3f}%")
