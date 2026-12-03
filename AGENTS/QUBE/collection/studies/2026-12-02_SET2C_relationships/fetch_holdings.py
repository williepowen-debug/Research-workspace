#!/usr/bin/env python3
"""SET 2C Q4 contribution: adjusted closes for EVERY A2 holding (fix 2026-12-02 22:5x ET: the first run normalized weights
over only the 23 study names, so contributions did not reconcile with QQQ). Run from repo root with .venv/bin/python -I."""
import pathlib, pandas as pd, yfinance as yf
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[4]
h = pd.read_csv(ROOT / "AGENTS/QUBE/collection/2026-12-02_A2_holdings/holdings_nport.csv"); syms = sorted(set(h.symbol.dropna()))
px = yf.download([s.replace(".", "-") for s in syms] + ["QQQ"], period="1y", auto_adjust=True, progress=False, threads=True)["Close"]
px.to_csv(HERE / "sources" / "yahoo_holdings_adjusted_1y.csv"); print(px.shape, px.index.max().date(), "empty:", [c for c in px.columns if px[c].dropna().empty])
