"""ATM straddles for 12/03 and 12/04 expiries, QQQ and NVDA; plus spot/vol quotes. Stamps wall clock; vendor quotes delayed."""
import sys, datetime, yfinance as yf
stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S ET(local)")
print("pulled", stamp)
for sym in ["QQQ", "NVDA"]:
    t = yf.Ticker(sym); s = t.fast_info["lastPrice"]
    print(f"\n{sym} last {s:.2f}")
    for exp in ["2026-12-03", "2026-12-04", "2026-12-11"]:
        if exp not in t.options: print(f"  {exp} not listed"); continue
        ch = t.option_chain(exp); c, p = ch.calls, ch.puts
        k = min(set(c.strike) & set(p.strike), key=lambda x: abs(x - s))
        cr = c[c.strike == k].iloc[0]; pr = p[p.strike == k].iloc[0]
        cm = (cr.bid + cr.ask) / 2 if cr.ask > 0 else cr.lastPrice; pm = (pr.bid + pr.ask) / 2 if pr.ask > 0 else pr.lastPrice
        st = cm + pm
        print(f"  {exp} K {k:g}: call bid/ask {cr.bid}/{cr.ask} last {cr.lastPrice} | put bid/ask {pr.bid}/{pr.ask} last {pr.lastPrice} | straddle mid {st:.2f} = {st/s*100:.2f}% of spot | IV c/p {cr.impliedVolatility*100:.1f}/{pr.impliedVolatility*100:.1f} | last trade c {cr.lastTradeDate} p {pr.lastTradeDate}")
for sym in ["^VXN", "^VIX", "^VIX9D", "^VIX1D"]:
    try:
        h = yf.Ticker(sym).history(period="2d", interval="5m")
        print(f"{sym}: last {h.Close.iloc[-1]:.2f} at {h.index[-1]}; day hi {h.High[h.index.date==h.index[-1].date()].max():.2f}")
    except Exception as e: print(sym, "ERR", e)
