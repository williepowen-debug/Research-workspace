"""NVDA / QQQ / SPY ATM straddles with bid, ask, OI, IV and last-trade time; plus vol-complex intraday quotes.
Vendor (yfinance) delayed quotes; OI is the vendor's open-interest field (OCC prior-day vintage). Wall clock stamped."""
import datetime, subprocess, yfinance as yf
print("pulled", subprocess.run(["date"], capture_output=True, text=True).stdout.strip())
PLAN = {"NVDA": ["2026-12-07", "2026-12-09", "2026-12-11", "2026-12-18"],
        "QQQ": ["2026-12-09", "2026-12-11"], "SPY": ["2026-12-09", "2026-12-11"], "USO": ["2026-12-11", "2027-01-08", "2027-01-15"]}
for sym, exps in PLAN.items():
    t = yf.Ticker(sym)
    h = t.history(period="1d", interval="1m")
    s = float(h.Close.iloc[-1]); print(f"\n{sym} spot {s:.2f} (1m bar {h.index[-1].tz_convert('America/New_York'):%H:%M}ET)")
    for exp in exps:
        if exp not in t.options: print(f"  {exp} not listed"); continue
        ch = t.option_chain(exp); c, p = ch.calls, ch.puts
        ks = sorted(set(c.strike) & set(p.strike), key=lambda x: abs(x - s))[:2]
        for k in sorted(ks):
            cr = c[c.strike == k].iloc[0]; pr = p[p.strike == k].iloc[0]
            cm = (cr.bid + cr.ask) / 2; pm = (pr.bid + pr.ask) / 2; st = cm + pm
            print(f"  {exp} K {k:g}: C bid/ask {cr.bid}/{cr.ask} OI {cr.openInterest} vol {cr.volume} IV {cr.impliedVolatility*100:.1f} lt {cr.lastTradeDate.tz_convert('America/New_York'):%H:%M}ET | "
                  f"P bid/ask {pr.bid}/{pr.ask} OI {pr.openInterest} vol {pr.volume} IV {pr.impliedVolatility*100:.1f} lt {pr.lastTradeDate.tz_convert('America/New_York'):%H:%M}ET | "
                  f"straddle mid {st:.2f} = {st/s*100:.2f}% (bid {cr.bid+pr.bid:.2f} / ask {cr.ask+pr.ask:.2f})")
for sym in ["^VIX", "^VIX9D", "^VIX3M", "^VVIX", "^VXN", "^OVX", "^SKEW"]:
    try:
        h = yf.Ticker(sym).history(period="1d", interval="1m")
        print(f"{sym}: {h.Close.iloc[-1]:.2f} at {h.index[-1].tz_convert('America/New_York'):%Y-%m-%d %H:%M}ET; day hi {h.High.max():.2f} lo {h.Low.min():.2f}")
    except Exception as e: print(sym, "ERR", e)
