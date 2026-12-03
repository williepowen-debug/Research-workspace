#!/usr/bin/env python3
"""SET 2C source pull (one time, sequential). Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-02_SET2C/pull.py
Yahoo (yfinance) daily bars for the Q5 banks, IWN, KRE, SPY; FRED fredgraph CSV for DGS2, DGS10, DTWEXBGS, BAMLH0A0HYM2. Skips files present."""
import pathlib, time, hashlib, datetime as dt, urllib.request, yfinance as yf
D = pathlib.Path(__file__).resolve().parent / "source"; D.mkdir(exist_ok=True); log = []
for t in ["JPM", "BAC", "WFC", "C", "USB", "PNC", "COF", "FITB", "KEY", "IWN", "KRE", "SPY"]:
    f = D / f"yahoo_{t}.csv"
    if not f.exists():
        df = yf.download(t, start="2014-01-01", end="2026-12-03", auto_adjust=False, progress=False, multi_level_index=False)
        df.to_csv(f); time.sleep(1)
    log.append(f)
for s in ["DGS2", "DGS10", "DTWEXBGS", "BAMLH0A0HYM2"]:
    f = D / f"fred_{s}.csv"
    if not f.exists():
        f.write_bytes(urllib.request.urlopen(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}", timeout=60).read()); time.sleep(1)
    log.append(f)
now = dt.datetime.now().astimezone().isoformat(timespec="minutes")
with open(D / "MANIFEST.tsv", "w") as m:
    m.write("file\tread_at\tlines\tsha256\n")
    for f in log: m.write(f"{f.name}\t{now}\t{sum(1 for _ in open(f))}\t{hashlib.sha256(f.read_bytes()).hexdigest()}\n")
print(open(D / "MANIFEST.tsv").read())
