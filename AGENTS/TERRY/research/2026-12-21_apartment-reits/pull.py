"""Apartment REITs vs MSCI apartment prices: same-window price and asset-value comparison.
Run: .venv/bin/python AGENTS/TERRY/research/2026-12-21_apartment-reits/pull.py
"""
import datetime as dt, yfinance as yf
# EQR and AVB excluded: all-stock merger announced 2026-05-22 (WALTER SIG-W-20260522-008); vendor history
# ends 2026-08-17 (EQR) and 2026-10-05 with blank closes (AVB); the combined ticker is not confirmed here.
T = ["MAA", "CPT", "UDR", "ESS", "IRT"]
DATES = {"peak_2022-07": "2022-07-29", "2025-10": "2025-10-31", "2025-12": "2025-12-31", "2026-10": "2026-10-30"}
print("pulled", dt.datetime.now().isoformat(timespec="seconds"))
def close_on(h, d, col):
    s = h[col][h.index.tz_localize(None) <= d]
    return float(s.iloc[-1]), str(s.index[-1].date())
rows = []
for t in T:
    tk = yf.Ticker(t)
    h = tk.history(period="5y", auto_adjust=False)
    assert len(h) > 1000, (t, len(h))
    last_px, last_d = float(h["Close"].iloc[-1]), str(h.index[-1].date())
    out = {"t": t, "last": last_px, "last_d": last_d}
    for k, d in DATES.items():
        out[k] = close_on(h, d, "Close"); out[k + "_adj"] = close_on(h, d, "Adj Close")
    info = tk.info
    mc, debt = info.get("marketCap"), info.get("totalDebt")
    out["E_EV"] = mc / (mc + debt) if mc and debt else None
    out["mc"], out["debt"] = mc, debt
    rows.append(out)
def pct(a, b): return (a / b - 1) * 100
print(f"{'tkr':5} {'last':>8} {'lastdate':10} | {'px 12m to Oct26':>15} {'TR 12m':>7} | {'px Jul22->Oct26':>15} {'TR':>7} | {'px YTD':>7} | {'E/EV':>5} {'EV 12m':>7} {'EV Jul22':>8}")
agg = {"p12": [], "e12": [], "pk": [], "epk": []}
for r in rows:
    p12 = pct(r["2026-10"][0], r["2025-10"][0]); tr12 = pct(r["2026-10_adj"][0], r["2025-10_adj"][0])
    pk = pct(r["2026-10"][0], r["peak_2022-07"][0]); trpk = pct(r["2026-10_adj"][0], r["peak_2022-07_adj"][0])
    ytd = pct(r["last"], r["2025-12"][0]); w = r["E_EV"]
    e12 = p12 * w if w else float("nan"); epk = pk * w if w else float("nan")
    for k, v in zip(agg, (p12, e12, pk, epk)): agg[k].append(v)
    print(f"{r['t']:5} {r['last']:8.2f} {r['last_d']:10} | {p12:15.1f} {tr12:7.1f} | {pk:15.1f} {trpk:7.1f} | {ytd:7.1f} | {w:5.2f} {e12:7.1f} {epk:8.1f}")
import statistics as st
print("median", {k: round(st.median(v), 1) for k, v in agg.items()})
print("dates used:", {k: rows[0][k][1] for k in DATES})
print("E/EV basis: yfinance info marketCap / (marketCap + totalDebt), current, not as of each window; EV change = equity price change x E/EV, debt held constant (approximation)")
print("MSCI apartments (CREED, MSCI Oct report): -6.3% in the year to Oct 2026; -23.9% from the July 2022 peak")
