"""5D: Yahoo daily bars (one vendor) for KRE and sisters, pulled once, sequentially, 0.4 s apart (RULES.md measure 3).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/sisters/pull.py   (skips a ticker whose file exists)"""
import os, time, subprocess
import yfinance as yf
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "source")
TICKERS = ["KRE", "KBE", "IAT", "KBWB", "KBWR", "QABA", "DPST"]
for t in TICKERS:
    out = os.path.join(SRC, "yahoo_%s_daily.csv" % t)
    if os.path.exists(out):
        print(t, "present, skipped"); continue
    stamp = subprocess.run(["date", "+%Y-%m-%d %H:%M:%S %Z"], capture_output=True, text=True).stdout.strip()
    df = yf.Ticker(t).history(period="max", interval="1d", auto_adjust=False, actions=True)
    if df.empty:  # recorded once, not re-pulled (the marker file makes the skip apply)
        with open(out, "w") as f:
            f.write("# Yahoo via yfinance read %s: NO DATA returned (vendor message: possibly delisted)\n" % stamp)
        print(t, stamp, "NO DATA", flush=True); time.sleep(0.4); continue
    df.index = df.index.tz_localize(None).date
    df.index.name = "Date"
    df = df[["Open", "High", "Low", "Close", "Volume", "Dividends", "Stock Splits"]]
    with open(out, "w") as f:
        f.write("# Yahoo via yfinance, auto_adjust=False, actions=True, read %s\n" % stamp)
        df.to_csv(f)
    print(t, stamp, len(df), df.index[0], df.index[-1], flush=True)
    time.sleep(0.4)
