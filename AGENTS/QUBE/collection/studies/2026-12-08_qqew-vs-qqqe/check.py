# PROME C9 item 4 (packet 12/08 14:29 ET): is OBS-QUB-037 (QQEW and QQQE disagree in sign vs QQQ) a data artifact?
# Method written before the pull: daily returns of each fund on UNADJUSTED closes and on Yahoo ADJUSTED closes,
# 2024-12-01 to the last settled bar; difference QQEW minus QQQE; list every date with |difference| > 0.30%;
# mark which dates are an ex-dividend date of either fund (Yahoo dividend list). Then recompute the 63- and
# 252-session gaps vs QQQ on (a) adjusted closes as OBS-037 did and (b) total return built from unadjusted closes
# plus Yahoo's dividend cash. No verdict word is pre-assigned; the issuer-page check is separate (README).
import sys, pathlib, yfinance as yf, pandas as pd
OUT = pathlib.Path(__file__).resolve().parent / "sources"; OUT.mkdir(exist_ok=True)
px = {}
for t in ("QQEW", "QQQE", "QQQ"):
    h = yf.Ticker(t).history(start="2024-06-01", end="2026-12-09", auto_adjust=False, actions=True)
    h.index = h.index.tz_localize(None).normalize()
    h.to_csv(OUT / f"yahoo_{t}_daily_actions.csv"); px[t] = h
end = min(px[t].index[-1] for t in px); print("last common bar", end.date())
def ret(col):
    return pd.DataFrame({t: px[t][col] for t in px}).loc["2024-12-01":end].pct_change().dropna()
for col in ("Close", "Adj Close"):
    r = ret(col); d = (r.QQEW - r.QQQE) * 100
    divs = {t: set(px[t].index[px[t]["Dividends"] > 0]) for t in ("QQEW", "QQQE")}
    big = d[d.abs() > 0.30]
    print(f"\n== {col}: {len(r)} days; daily diff QQEW-QQQE sd {d.std():.3f} pp, corr {r.QQEW.corr(r.QQQE):.4f}; |diff|>0.30%: {len(big)} days")
    for dt_, v in big.items():
        tag = ",".join(t for t in divs if dt_ in divs[t]) or "-"
        print(f"  {dt_.date()}  {v:+.2f} pp  QQEW {r.QQEW[dt_]*100:+.2f}% QQQE {r.QQQE[dt_]*100:+.2f}%  ex-div: {tag}")
for t in ("QQEW", "QQQE"):
    dv = px[t]["Dividends"]; dv = dv[dv > 0]
    print(f"\n{t} dividends since 2024-06: " + "; ".join(f"{i.date()} {v:.4f}" for i, v in dv.items()))
# total return from unadjusted close + cash dividends reinvested at the ex-date close
def tr(t):
    h = px[t].loc[:end]; c = h.Close; dv = h.Dividends
    return ((c + dv) / c.shift(1)).fillna(1).cumprod()
print("\nGap vs QQQ (pp), fund minus QQQ:")
for n in (63, 252):
    for col in ("Adj Close", "TR from unadjusted+cash"):
        vals = {}
        for t in ("QQEW", "QQQE", "QQQ"):
            s = px[t]["Adj Close"].loc[:end] if col == "Adj Close" else tr(t)
            vals[t] = (s.iloc[-1] / s.iloc[-1 - n] - 1) * 100
        print(f"  {n:>3} sessions, {col:<24} QQEW {vals['QQEW']-vals['QQQ']:+.2f}  QQQE {vals['QQQE']-vals['QQQ']:+.2f}  (QQQ {vals['QQQ']:+.2f}%)")
