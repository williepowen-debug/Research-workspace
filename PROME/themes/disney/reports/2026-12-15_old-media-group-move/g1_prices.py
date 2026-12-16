"""Pull daily adjusted closes from yfinance for the old-media group question.
Usage: /home/willi/Research-workspace/.venv/bin/python g1_prices.py <outdir>
Writes raw_g1_closes.csv and raw_g1_vendor_coverage.csv."""
import sys, datetime
import pandas as pd, yfinance as yf
out = sys.argv[1] if len(sys.argv) > 1 else "."
T = ["DIS","CMCSA","CHTR","FOXA","FOX","NWSA","WBD","PSKY","SKYD","VSNT","PARA","NFLX","TKO","LYV","AMCX","NXST","SIRI",
     "GOOGL","META","SPY","RSP","XLC","XLK","XLP","OMC","ROKU","VZ","T","TGNA","SBGI","GTN","WMG","SPOT","LGF-A","IPG"]
rows = []; closes = {}
for t in T:
    try:
        h = yf.Ticker(t).history(start="2024-01-02", end="2026-12-17", auto_adjust=True)
    except Exception as e:
        rows.append((t, 0, "", "", f"error {e}")); continue
    n = len(h)
    if n:
        s = h["Close"]; s.index = s.index.tz_localize(None).normalize(); closes[t] = s
        rows.append((t, n, s.index.min().date(), s.index.max().date(), ""))
    else:
        rows.append((t, 0, "", "", "no rows"))
pd.DataFrame(rows, columns=["ticker","rows","first","last","note"]).to_csv(f"{out}/raw_g1_vendor_coverage.csv", index=False)
df = pd.DataFrame(closes).sort_index(); df.index.name = "Date"
df.to_csv(f"{out}/raw_g1_closes.csv")
print("pulled", datetime.datetime.now().isoformat(timespec="seconds"), "yfinance", yf.__version__)
print(pd.DataFrame(rows, columns=["ticker","rows","first","last","note"]).to_string())
