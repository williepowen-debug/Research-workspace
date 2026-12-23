"""Quote screen, 12/23 after close. Vendor (Yahoo). Prior close = previous-close field, never the daily history (12/22 bars missing)."""
import yfinance as yf, datetime
print(datetime.datetime.now().strftime('%Y-%m-%d %H:%M ET'))
def n(x):
    try: x=float(x); return 0 if x!=x else x
    except: return 0
for t in "CLPR LILA MPT MPW LDI JELD XRX HTZ TROX".split():
    try:
        k=yf.Ticker(t); i=k.info; p=i.get('regularMarketPrice'); pc=i.get('regularMarketPreviousClose')
        print(f"\n{t} {p} prev {pc} chg {100*(p/pc-1):.2f}% mcap {i.get('marketCap')} sh {i.get('sharesOutstanding')} implSh {i.get('impliedSharesOutstanding')} avgvol {i.get('averageVolume')}")
        ex=[e for e in k.options if '2027-01-29'<e<'2027-06-20'][:2]
        for e in ex:
            q=k.option_chain(e).puts; q=q[(q.strike<=p*1.06)&(q.strike>=p*0.7)].tail(4)
            for _,r in q.iterrows():
                b,a=n(r.bid),n(r.ask); m=(a+b)/2
                print(f"  {e} {r.strike}P {b:.2f}/{a:.2f} width {'n/a' if not m else round(100*(a-b)/m)}% OI {n(r.openInterest):.0f} BE {100*((r.strike-a)/p-1):.1f}% IV {r.impliedVolatility:.2f}")
    except Exception as x: print(t,'ERR',repr(x)[:120])
