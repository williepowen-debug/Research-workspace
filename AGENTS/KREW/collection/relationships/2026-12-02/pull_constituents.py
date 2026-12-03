#!/usr/bin/env python3
"""KREW SET 1: pull daily unadjusted closes for every name in KRE's three held membership lists (12/01, 10/09, 6/30), ONE ticker at a time, once.
Approved by PROME's SET 1 packet (2026-12-02 21:36 ET) for the participation measure only. Writes constituents/<TICKER>.csv (Date, Close) and pull_log.tsv.
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/relationships/2026-12-02/pull_constituents.py"""
import time, pathlib, pandas as pd, yfinance as yf
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists()); OUT = D / "constituents"
h12 = pd.read_csv(ROOT / "AGENTS/KREW/collection/2026-12-02_holdings/holdings_2026-12-01.csv", dtype=str)
h10 = pd.read_excel(ROOT / "AGENTS/REGINALD/domain/sources/2026-10-12_KRE_holdings/holdings-daily-us-en-kre.xlsx", header=4, dtype=str)
tick = set(h12.Ticker.dropna()) | set(h10.Ticker.dropna())
tick |= {"WBS", "NFBK", "STEL"}  # in the 6/30 N-PORT only (names out by 10/09); CLBK is a CUSIP change already in the list
tick = sorted(t.strip() for t in tick if t.strip() not in ("-", "") and t.strip().isascii() and len(t.strip()) <= 6)
log = []
for t in tick:
    f = OUT / f"{t}.csv"
    if f.exists(): continue
    try:
        df = yf.download(t.replace(".", "-"), start="2016-01-01", end="2026-12-03", auto_adjust=False, progress=False)
        if df is None or df.empty: log.append((t, "EMPTY", 0, "", "")); continue
        s = df["Close"].iloc[:, 0] if isinstance(df["Close"], pd.DataFrame) else df["Close"]
        s = s.dropna().round(4); s.to_frame("Close").to_csv(f)
        log.append((t, "OK", len(s), s.index[0].date(), s.index[-1].date()))
    except Exception as e:
        log.append((t, "ERROR " + str(e)[:80], 0, "", ""))
    del df
    time.sleep(0.4)
pd.DataFrame(log, columns=["ticker", "state", "rows", "first", "last"]).to_csv(D / "pull_log.tsv", sep="\t", index=False, mode="a", header=not (D / "pull_log.tsv").exists())
print(len(tick), "tickers;", sum(1 for r in log if r[1] == "OK"), "pulled now;", [r for r in log if r[1] != "OK"])
