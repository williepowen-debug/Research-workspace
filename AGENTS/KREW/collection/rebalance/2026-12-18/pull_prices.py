#!/usr/bin/env python3
"""5A step 2: Yahoo daily unadjusted Close, Volume, splits for every name in the 9 N-PORTs and the current State Street file, 2024-06-01 to the last settled close; sequential, 0.4 s apart, once. Skips files present."""
import time, pathlib, pandas as pd, yfinance as yf
HERE = pathlib.Path(__file__).resolve().parent; out = HERE / "source/px"; out.mkdir(parents=True, exist_ok=True)
n = pd.read_csv(HERE / "nport_long.csv", dtype=str); h = pd.read_excel(HERE / "source/holdings-daily-us-en-kre.xlsx", header=4, dtype=str).dropna(subset=["Identifier"])
tick = sorted(set(n[n.assetCat == "EC"].ticker.dropna()) | {t.strip() for t in h.Ticker.dropna() if t.strip() not in ("-", "")}) 
end = pd.Timestamp.now(tz="America/New_York").normalize().tz_localize(None).strftime("%Y-%m-%d")  # before 16:30 ET: excludes today's unsettled bar
missing = []
for t in tick:
    f = out / f"{t}.csv"
    if f.exists(): continue
    df = yf.download(t.replace(".", "-"), start="2024-06-01", end=end, auto_adjust=False, actions=True, progress=False)
    if df is None or df.empty: missing.append(t); time.sleep(0.4); continue
    if isinstance(df.columns, pd.MultiIndex): df.columns = df.columns.get_level_values(0)
    pd.DataFrame({"Close": df.Close, "Volume": df.Volume, "Splits": df.get("Stock Splits", 0.0)}).dropna(subset=["Close"]).to_csv(f)
    time.sleep(0.4)
(HERE / "source/px/MISSING.txt").write_text("\n".join(missing) + "\n")
print(f"{len(tick)} tickers; missing {len(missing)}: {' '.join(missing)}; end (exclusive) {end}")
