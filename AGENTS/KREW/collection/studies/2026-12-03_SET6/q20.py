#!/usr/bin/env python3
"""Q20 by the rule in collection/QUESTIONS.md § SET 6 (c3ff4048c1). Run from repo root with .venv/bin/python -I."""
import pathlib, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; S = D / "source"; ROOT = next(p for p in D.parents if (p / ".git").exists()); C = ROOT / "AGENTS/KREW/collection"
y10 = pd.read_csv(S / "fred_DGS10.csv", index_col=0, parse_dates=True, na_values=".").iloc[:, 0].astype(float).dropna()
s2 = C / "studies/2026-12-02_SET2C/source"
spy = pd.read_csv(s2 / "yahoo_SPY.csv", index_col=0, parse_dates=True)["Adj Close"]; kre = pd.read_csv(s2 / "yahoo_KRE.csv", index_col=0, parse_dates=True)["Adj Close"]
hold = pd.read_csv(C / "2026-12-02_holdings/holdings_2026-12-01.csv"); w = hold.set_index("Ticker").Weight
base = pd.DataFrame({"dy": y10.diff() * 100, "spy": spy.pct_change() * 100}).loc["2024-01-02":"2026-12-01"]
def fit(r):
    m = base.join(r.rename("r"), how="inner").dropna()
    if len(m) < 30: return len(m), np.nan, np.nan
    Z = np.column_stack([np.ones(len(m)), m.dy, m.spy]); b, *_ = np.linalg.lstsq(Z, m.r.values, rcond=None)
    e = m.r.values - Z @ b; se = np.sqrt(np.diag(e @ e / (len(m) - 3) * np.linalg.inv(Z.T @ Z))); return len(m), b[1], b[1] / se[1]
rows = []
for f in sorted((C / "relationships/2026-12-02/constituents").glob("*.csv")):
    tk = f.stem; px = pd.read_csv(f, index_col=0, parse_dates=True)["Close"]; n, b, t = fit(px.pct_change() * 100)
    rows.append(dict(ticker=tk, weight=w.get(tk, np.nan), n=n, rate_beta=b, t=t))
T = pd.DataFrame(rows); T = T[T.weight.notna()]; T.round(4).to_csv(D / "q20_holdings.csv", index=False)
R = T[T.n >= 500].sort_values("rate_beta")
nk, bk, tk_ = fit(kre.pct_change() * 100)
print(f"holdings with weight {len(T)}, ranked (n>=500) {len(R)}; median rate beta net of SPY {R.rate_beta.median():+.4f} %/bp; negative {(R.rate_beta<0).mean():.0%}; t<-2 {(R.t<-2).mean():.0%}; t>+2 {(R.t>2).mean():.0%}")
print(f"weight-weighted sum {(R.rate_beta*R.weight).sum()/R.weight.sum():+.4f} vs KRE own (same model, adj closes) {bk:+.4f} (t {tk_:.1f}, n {nk})")
print("15 most negative: " + "; ".join(f"{r.ticker} {r.rate_beta*10:+.2f}/10bp (t {r.t:.1f})" for r in R.head(15).itertuples()))
print("15 most positive: " + "; ".join(f"{r.ticker} {r.rate_beta*10:+.2f}/10bp (t {r.t:.1f})" for r in R.tail(15).iloc[::-1].itertuples()))
print("not ranked (n<500): " + ", ".join(T[T.n < 500].ticker))
for nm in ("EGBN", "FLG", "VLY", "BKU", "CUBI"):
    r = T[T.ticker == nm]; print(f"  {nm}: " + (f"{r.rate_beta.iloc[0]*10:+.2f}/10bp t {r.t.iloc[0]:.1f}, rank {int((R.rate_beta < r.rate_beta.iloc[0]).sum())+1} of {len(R)}" if len(r) else "not in holdings"))
