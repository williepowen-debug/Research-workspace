"""Q38 control group: 11 banks KBE held 2026-12-02 that KRE does not hold. Yahoo daily, sequential, once each."""
import pathlib, time, datetime as dt, yfinance as yf
H = pathlib.Path(__file__).resolve().parent
log = []
for t in ["BAC","BNY","C","FCNCA","FITB","JPM","KEY","NTRS","PNC","USB","WFC"]:
    d = yf.Ticker(t).history(start="2025-11-01", end="2026-12-09", auto_adjust=False)
    if len(d): d[["Close","Volume"]].to_csv(H / "source_control" / f"{t}.csv")
    log.append(f"{dt.datetime.now():%Y-%m-%d %H:%M:%S}\t{t}\t{len(d)}"); time.sleep(0.4)
(H / "source_control" / "fetch_log.tsv").write_text("\n".join(log) + "\n"); print("\n".join(log))
