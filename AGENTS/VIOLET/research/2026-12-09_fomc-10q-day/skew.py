"""25-delta risk reversal (put IV minus call IV) and equidistant-strike prices, from vendor (yfinance) mid quotes.
IVs solved here by Black-76 on the forward implied by put-call parity at the strike nearest spot (no dividend or borrow model needed).
Time to expiry: calendar days to 16:00 ET expiry / 365. Rate 3.9% (EFFR 3.89 12/08, ORACLE). Vendor delayed quotes, one vendor, wall clock stamped."""
import math, subprocess, datetime, sys
import yfinance as yf
from zoneinfo import ZoneInfo
ET = ZoneInfo("America/New_York"); R = 0.039
def N(x): return 0.5 * (1 + math.erf(x / math.sqrt(2)))
def b76(F, K, T, v, cp):
    d1 = (math.log(F / K) + 0.5 * v * v * T) / (v * math.sqrt(T)); d2 = d1 - v * math.sqrt(T)
    df = math.exp(-R * T)
    return df * (F * N(d1) - K * N(d2)) if cp == "c" else df * (K * N(-d2) - F * N(-d1))
def iv(price, F, K, T, cp):
    lo, hi = 0.01, 5.0
    if price <= b76(F, K, T, lo, cp): return None
    for _ in range(100):
        m = (lo + hi) / 2
        if b76(F, K, T, m, cp) > price: hi = m
        else: lo = m
    return (lo + hi) / 2
def delta(F, K, T, v, cp):
    d1 = (math.log(F / K) + 0.5 * v * v * T) / (v * math.sqrt(T)); df = math.exp(-R * T)
    return df * N(d1) if cp == "c" else -df * N(-d1)
now = datetime.datetime.now(ET)
print("pulled", subprocess.run(["date"], capture_output=True, text=True).stdout.strip())
PLAN = {"NVDA": ["2026-12-11", "2026-12-18", "2027-01-15"], "QQQ": ["2026-12-11", "2026-12-18", "2027-01-15"], "SPY": ["2026-12-11", "2026-12-18", "2027-01-15"]}
for sym, exps in PLAN.items():
    t = yf.Ticker(sym); h = t.history(period="1d", interval="1m"); S = float(h.Close.iloc[-1])
    print(f"\n{sym} spot {S:.2f} (1m bar {h.index[-1].tz_convert(ET):%H:%M} ET)")
    for exp in exps:
        if exp not in t.options: print(f"  {exp} not listed"); continue
        ch = t.option_chain(exp); c = ch.calls.set_index("strike"); p = ch.puts.set_index("strike")
        exp_dt = datetime.datetime.fromisoformat(exp).replace(hour=16, tzinfo=ET); T = (exp_dt - now).total_seconds() / (365 * 86400)
        ks = sorted(set(c.index) & set(p.index)); k0 = min(ks, key=lambda k: abs(k - S))
        cm = (c.loc[k0, "bid"] + c.loc[k0, "ask"]) / 2; pm = (p.loc[k0, "bid"] + p.loc[k0, "ask"]) / 2
        F = k0 + (cm - pm) * math.exp(R * T)
        rows = []
        for k in ks:
            for cp, tab in (("c", c), ("p", p)):
                if (cp == "c" and k < F) or (cp == "p" and k > F): continue
                b, a = tab.loc[k, "bid"], tab.loc[k, "ask"]
                if not (b > 0 and a > 0) or (a - b) / ((a + b) / 2) > 0.35: continue
                v = iv((a + b) / 2, F, k, T, cp)
                if v: rows.append((cp, k, v, delta(F, k, T, v, cp), (a + b) / 2))
        def near(cp, target):
            cand = [r for r in rows if r[0] == cp]
            return min(cand, key=lambda r: abs(r[3] - target)) if cand else None
        atm = [r for r in rows if abs(r[1] - k0) < 1e-9]
        p25, c25 = near("p", -0.25), near("c", 0.25)
        atm_iv = sum(r[2] for r in atm) / len(atm) if atm else float("nan")
        if p25 and c25:
            rr = (p25[2] - c25[2]) * 100
            print(f"  {exp} T={T*365:.2f}d F {F:.2f} ATM IV {atm_iv*100:.1f} | 25d put K {p25[1]:g} IV {p25[2]*100:.1f} (d {p25[3]:.2f}) ${p25[4]:.2f} | 25d call K {c25[1]:g} IV {c25[2]*100:.1f} (d {c25[3]:.2f}) ${c25[4]:.2f} | RR put-call {rr:+.1f} vol pts = {rr/(atm_iv*100):+.2f} of ATM")
        for x in (0.05, 0.10):
            kp = min([r for r in rows if r[0] == "p"], key=lambda r: abs(r[1] - F * (1 - x)), default=None)
            kc = min([r for r in rows if r[0] == "c"], key=lambda r: abs(r[1] - F * (1 + x)), default=None)
            if kp and kc: print(f"     {int(x*100)}% OTM: put K {kp[1]:g} ${kp[4]:.2f} IV {kp[2]*100:.1f} vs call K {kc[1]:g} ${kc[4]:.2f} IV {kc[2]*100:.1f}; put/call price {kp[4]/kc[4]:.2f}x")
