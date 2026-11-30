"""Pull the history for the narrow-up-day count (METHOD.md §1). Writes CSVs to <cache_dir>.
Usage (repo root): .venv/bin/python3 AGENTS/HENRY/research/2026-11-30_narrow-up-day-count/pull.py <cache_dir>
"""
import sys, os, json
sys.path.insert(0, os.path.join(os.getcwd(), "FORGE/tools/market-data"))
import fetch  # noqa: E402  (FRED key + request helper)
import yfinance as yf  # noqa: E402
import pandas as pd  # noqa: E402

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
receipt = {}

for t in ["^GSPC", "SPY", "RSP"]:
    adj = t != "^GSPC"
    df = yf.Ticker(t).history(start="2003-01-01", end="2026-12-01", auto_adjust=adj)
    df.index = pd.to_datetime(df.index).tz_localize(None).normalize()
    df[["Close"]].to_csv(os.path.join(out, t.replace("^", "") + ".csv"))
    receipt[t] = {"rows": len(df), "first": str(df.index[0].date()), "last": str(df.index[-1].date()),
                  "last_close": float(df["Close"].iloc[-1]), "auto_adjust": adj}

for sid in ["VIXCLS", "BAMLH0A0HYM2"]:
    d = fetch._fred_get(fetch.FRED_BASE, {"series_id": sid, "observation_start": "2003-01-01", "limit": 100000})
    if "error" in d:
        receipt[sid] = {"error": d["error"]}
        continue
    obs = [(o["date"], o["value"]) for o in d["observations"] if o["value"] != "."]
    pd.DataFrame(obs, columns=["Date", "value"]).to_csv(os.path.join(out, sid + ".csv"), index=False)
    receipt[sid] = {"rows": len(obs), "first": obs[0][0], "last": obs[-1][0], "last_value": obs[-1][1]}

print(json.dumps(receipt, indent=1))
json.dump(receipt, open(os.path.join(out, "pull_receipt.json"), "w"), indent=1)
