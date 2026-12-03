#!/usr/bin/env python3
"""SET 2C data pull (Q4-Q6). Run from repo root: .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-02_SET2C_relationships/fetch.py
Saves every series to sources/ so run.py re-runs offline on the same data. Yahoo (yfinance, auto_adjust=True) and FRED CSV."""
import pathlib, subprocess, io, datetime as dt
import pandas as pd, yfinance as yf

HERE = pathlib.Path(__file__).resolve().parent; SRC = HERE / "sources"; SRC.mkdir(exist_ok=True)
ROOT = HERE.parents[4]
h = pd.read_csv(ROOT / "AGENTS/QUBE/collection/2026-12-02_A2_holdings/holdings_nport.csv")
h = h[h.symbol.notna()]
top10 = h.sort_values("w_est_now_pct", ascending=False).symbol.head(10).tolist()
SEMI = "NVDA AVGO AMD QCOM TXN MU AMAT LRCX KLAC ADI INTC MRVL NXPI MCHP ON ASML ARM GFS".split()
semis = [s for s in SEMI if s in set(h.symbol)]
names = list(dict.fromkeys(top10 + semis))
etfs = ["QQQ", "QQEW", "RSP", "SPY", "IWM", "XLF", "XLI", "XLV", "XLP", "XLE", "XLU", "XLB", "XLY", "BTC-USD"]
tick = names + etfs
px = yf.download(tick, start="1999-01-01", auto_adjust=True, progress=False, threads=True)["Close"]
px.to_csv(SRC / "yahoo_adjusted_closes.csv")
(SRC / "universe.txt").write_text(f"pulled {dt.datetime.now().isoformat(timespec='seconds')}\ntop10 {' '.join(top10)}\nsemis {' '.join(semis)}\n")
for sid in ["DGS10", "DGS2", "DTWEXBGS", "BAMLH0A0HYM2"]:
    r = subprocess.run(["curl", "-s", "-f", "-m", "60", f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}"], capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout.startswith("observation_date"), (sid, r.returncode, r.stdout[:80])
    (SRC / f"fred_{sid}.csv").write_text(r.stdout)
print("top10", top10); print("semis", semis)
print("yahoo last date", px.index.max().date(), "cols", px.shape[1], "missing:", [c for c in tick if c not in px.columns or px[c].dropna().empty])
