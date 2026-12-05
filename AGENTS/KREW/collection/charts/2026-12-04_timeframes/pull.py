"""Intraday source for the 12/04 timeframe read: Yahoo via yfinance, regular session only, sequential, once.
A file already present is not pulled again; any error is recorded in source/BLOCKED.tsv and stops the run (no retry, no other identity).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/charts/2026-12-04_timeframes/pull.py"""
import pathlib, subprocess, sys, time
import pandas as pd, yfinance as yf
S = pathlib.Path(__file__).resolve().parent / "source"; S.mkdir(exist_ok=True)
stamp = subprocess.run(["date", "+%Y-%m-%dT%H:%M:%S%z"], capture_output=True, text=True).stdout.strip()
for interval, period in (("30m", "1mo"), ("5m", "5d")):
    for t in ("KRE", "SPY", "KBWB"):
        f = S / f"{t}_{interval}.csv"
        if f.exists(): print("present:", f.name); continue
        try:
            df = yf.download(t, period=period, interval=interval, prepost=False, auto_adjust=False, actions=False, progress=False, threads=False)
        except Exception as e:
            open(S / "BLOCKED.tsv", "a").write(f"{stamp}\t{t} {interval}\t{type(e).__name__}: {e}\n"); print("STOP", t, interval, e); sys.exit(1)
        if df is None or df.empty:
            open(S / "BLOCKED.tsv", "a").write(f"{stamp}\t{t} {interval}\tempty\n"); print("STOP empty", t, interval); sys.exit(1)
        if isinstance(df.columns, pd.MultiIndex): df.columns = df.columns.get_level_values(0)
        df.index = df.index.tz_convert("America/New_York"); df.index.name = "Datetime_ET"
        df[["Open", "High", "Low", "Close", "Volume"]].to_csv(f)
        print(t, interval, len(df), df.index[0], df.index[-1], "read", stamp); time.sleep(1)
