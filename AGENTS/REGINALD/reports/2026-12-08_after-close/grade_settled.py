# REG-38 settled grade, windows ending 12/04, 12/07 and 12/08 (copied from ../2026-12-07_REG-38/grade_settled.py, window 12/08 added), on the PREDICTIONS.tsv letter:
# equal-weight mean of 3-session returns, Yahoo daily bars (yfinance, auto_adjust off),
# cash dividends with an ex-date inside (base, end] added back; a window counts if >=8 of 10 names
# have both bars; two decimals, rounded half away from zero.
import yfinance as yf, datetime as dt
from decimal import Decimal, ROUND_HALF_UP
B=["ZIONP","WAL-PA","OZKAP","VLYPO","VLYPP","CFG-PE","HBANL","HBANM","KEY-PI","TFC-PR"]
W={"2026-12-04":"2026-12-01","2026-12-07":"2026-12-02","2026-12-08":"2026-12-03"}
print("pulled", dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "local clock")
def bars(t):
    h=yf.Ticker(t).history(start="2026-11-25",end="2026-12-10",auto_adjust=False)
    if h.index.tz is not None: h.index=h.index.tz_localize(None)
    h.index=[x.strftime("%Y-%m-%d") for x in h.index]; return h
H={t:bars(t) for t in B+["PFF","KRE","WAL","SPY","HYG","^VIX","^TNX"]}
for end,base in W.items():
    rs=[]
    print(f"\n=== window {base} -> {end}")
    for t in B:
        h=H[t]
        if base not in h.index or end not in h.index: print(f"{t:7s} MISSING bar"); continue
        c0=h.loc[base,"Close"]; c1=h.loc[end,"Close"]
        d=h["Dividends"]; div=sum(v for k,v in d.items() if base<k<=end and v)
        r=((c1+div)/c0-1)*100; rs.append(r)
        print(f"{t:7s} {c0:.3f} -> {c1:.3f} div {div:.4f} {r:+.3f}% vol_end {int(h.loc[end,'Volume'])}")
    m=sum(rs)/len(rs)
    print(f"n={len(rs)} counted={len(rs)>=8} mean {m:+.4f}% rounded {Decimal(str(m)).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP):+}% TRUE={float(Decimal(str(m)).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP))<=-2.00}")
    for e in ["PFF","HYG","KRE","SPY"]:
        h=H[e]; print(f"{e:4s} {h.loc[base,'Close']:.2f} -> {h.loc[end,'Close']:.2f} {(h.loc[end,'Close']/h.loc[base,'Close']-1)*100:+.2f}%")
print()
for t in ["KRE","WAL","SPY","PFF","HYG","^VIX","^TNX"]:
    h=H[t]; print(f"{t:5s} last {h.index[-1]} close {h['Close'].iloc[-1]:.2f} prev {h['Close'].iloc[-2]:.2f} day {(h['Close'].iloc[-1]/h['Close'].iloc[-2]-1)*100:+.2f}% vol {int(h['Volume'].iloc[-1])}")
