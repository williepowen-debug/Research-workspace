#!/usr/bin/env python3
"""5E source: KRE and SPY intraday bars from Yahoo via yfinance, regular session only.
5-minute (period 60d) and 1-hour (period 730d). Sequential, once: a file already in source/ is not pulled again.
Any error is recorded in source/BLOCKED.tsv and stops the run (no retry, no other identity)."""
import pathlib, subprocess, sys, time
import pandas as pd, yfinance as yf

HERE = pathlib.Path(__file__).resolve().parent
S = HERE / "source"
S.mkdir(exist_ok=True)
stamp = subprocess.run(["date", "+%Y-%m-%dT%H:%M:%S%z"], capture_output=True, text=True).stdout.strip()
for interval, period in (("5m", "60d"), ("1h", "730d")):
    for t in ("KRE", "SPY"):
        f = S / f"{t}_{interval}.csv"
        if f.exists():
            print("present, not pulled:", f.name); continue
        try:
            df = yf.download(t, period=period, interval=interval, prepost=False, auto_adjust=False,
                             actions=False, progress=False, threads=False)
        except Exception as e:  # recorded, never retried
            with open(S / "BLOCKED.tsv", "a") as b:
                b.write(f"{stamp}\tYahoo via yfinance\t{t} {interval} {period}\t{type(e).__name__}: {e}\n")
            print("STOP:", t, interval, e); sys.exit(1)
        if df is None or df.empty:
            with open(S / "BLOCKED.tsv", "a") as b:
                b.write(f"{stamp}\tYahoo via yfinance\t{t} {interval} {period}\tempty response\n")
            print("STOP: empty", t, interval); sys.exit(1)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df.index = df.index.tz_convert("America/New_York")
        df.index.name = "Datetime_ET"
        df[["Open", "High", "Low", "Close", "Volume"]].to_csv(f)
        print(t, interval, len(df), df.index[0], df.index[-1], "read", stamp)
        time.sleep(1)
