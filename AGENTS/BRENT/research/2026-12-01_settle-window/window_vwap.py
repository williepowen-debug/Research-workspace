import sys, json, datetime as dt
import yfinance as yf
syms = sys.argv[1].split(",")
start_hm, end_hm = sys.argv[2], sys.argv[3]   # inclusive bar starts, ET, e.g. 14:28 14:29
out = {"pulled_at": dt.datetime.now().astimezone().isoformat(), "window_bars_ET": [start_hm, end_hm], "rows": {}}
for s in syms:
    try:
        df = yf.Ticker(s).history(period="1d", interval="1m", prepost=True)
        if df.empty:
            out["rows"][s] = {"error": "empty"}; continue
        df.index = df.index.tz_convert("America/New_York")
        today = df.index[-1].date()
        w = df[(df.index.date == today) & (df.index.strftime("%H:%M") >= start_hm) & (df.index.strftime("%H:%M") <= end_hm)]
        last = df.iloc[-1]
        r = {"last_bar": df.index[-1].strftime("%Y-%m-%d %H:%M"), "last_close": round(float(last.Close), 4),
             "bars": [[i.strftime("%H:%M"), round(float(x.Close), 4), int(x.Volume)] for i, x in w.iterrows()]}
        v = w.Volume.sum()
        tp = (w.High + w.Low + w.Close) / 3
        r["vwap"] = round(float((tp * w.Volume).sum() / v), 4) if v > 0 else None
        r["mean_close"] = round(float(w.Close.mean()), 4) if len(w) else None
        r["volume"] = int(v)
        out["rows"][s] = r
    except Exception as e:
        out["rows"][s] = {"error": repr(e)}
print(json.dumps(out, indent=1))
