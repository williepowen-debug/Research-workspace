"""Q36 inputs: daily OHLCV for KRE's 12/01 holdings, Yahoo via yfinance, sequential, once each (2025-11-01 to latest; control B needs the year before 11/13)."""
import pathlib, time, datetime as dt, pandas as pd, yfinance as yf
H = pathlib.Path(__file__).resolve().parent; C = H.parents[1]
h = pd.read_csv(C / "2026-12-02_holdings" / "holdings_2026-12-01.csv")
h = h[h.Ticker.str.match(r"^[A-Z.]+$", na=False)]
log = []
for t in h.Ticker:
    f = H / "source_full" / f"{t}.csv"
    if f.exists(): continue
    try:
        d = yf.Ticker(t.replace(".", "-")).history(start="2025-11-01", end="2026-12-09", auto_adjust=False)
        n = len(d); d[["Close","Volume"]].to_csv(f) if n else None
    except Exception as e:
        n = f"ERR {type(e).__name__}"
    log.append(f"{dt.datetime.now():%Y-%m-%d %H:%M:%S}\t{t}\t{n}")
    time.sleep(0.4)
(H / "source_full" / "fetch_log.tsv").open("a").write("\n".join(log) + "\n")
print(len(h), "tickers;", sum(1 for l in log if l.split("\t")[2].isdigit() and int(l.split("\t")[2]) > 0), "with data this run")
