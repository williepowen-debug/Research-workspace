#!/usr/bin/env python3
"""KREW 12/14 C9 commission (krew-95f-b): pull daily bars (Close, Dividends, unadjusted) 2026-11-17..2026-12-14
for the 167 banks in State Street's 12/01 KRE holdings file, plus KRE, KBWB, SPY. Yahoo (yfinance), one ticker at a time.
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-14_breadth-streak/pull.py"""
import time, pathlib, datetime, pandas as pd, yfinance as yf
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists()); OUT = D / "source"
h = pd.read_csv(ROOT / "AGENTS/KREW/collection/2026-12-02_holdings/holdings_2026-12-01.csv", dtype=str)
tick = [t.strip() for t in h.Ticker.dropna() if t.strip() not in ("-", "") and t.strip().isascii() and len(t.strip()) <= 6]
tick += ["KRE", "KBWB", "SPY"]
log = []
for t in tick:
    try:
        tk = yf.Ticker(t.replace(".", "-"))
        df = tk.history(start="2026-11-17", end="2026-12-15", auto_adjust=False, actions=True)
        if df is None or df.empty: log.append((t, "EMPTY", 0, "", "")); continue
        df.index = df.index.tz_localize(None).date
        df[["Close", "Dividends"]].to_csv(OUT / f"{t}.csv", index_label="Date")
        log.append((t, "OK", len(df), df.index[0], df.index[-1]))
    except Exception as e:
        log.append((t, "ERROR " + str(e)[:80], 0, "", ""))
    time.sleep(0.25)
pd.DataFrame(log, columns=["ticker", "state", "rows", "first", "last"]).to_csv(D / "pull_log.tsv", sep="\t", index=False)
print(datetime.datetime.now().isoformat(timespec="seconds"), len(tick), "tickers;", sum(1 for r in log if r[1] == "OK"), "OK;", [r for r in log if r[1] != "OK"])
