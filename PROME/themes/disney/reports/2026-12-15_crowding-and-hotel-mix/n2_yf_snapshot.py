"""N2: yfinance snapshot for DIS: holders, analyst data, option open interest. Snapshot only (no history of IV from this source)."""
import yfinance as yf, pandas as pd, datetime as dt, json
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
t = yf.Ticker("DIS")
print("pulled", dt.datetime.now().isoformat())
for name in ["major_holders", "institutional_holders", "mutualfund_holders", "recommendations", "upgrades_downgrades",
             "analyst_price_targets", "eps_trend", "eps_revisions", "earnings_estimate", "insider_transactions", "insider_purchases"]:
    try:
        v = getattr(t, name)
        print("\n=====", name)
        if isinstance(v, pd.DataFrame):
            if name == "upgrades_downgrades":
                v = v[v.index >= "2026-06-01"]
            if name == "insider_transactions":
                v = v.head(25)
            print(v.to_string())
            v.to_csv(f"raw_n2_yf_{name}.csv")
        else:
            print(v)
            with open(f"raw_n2_yf_{name}.json", "w") as f: json.dump(v, f, default=str)
    except Exception as e:
        print(name, "ERROR", e)
info = t.info
for k in ["currentPrice", "regularMarketPrice", "sharesOutstanding", "floatShares", "heldPercentInstitutions", "heldPercentInsiders",
          "sharesShort", "dateShortInterest", "shortPercentOfFloat", "sharesShortPriorMonth", "recommendationMean", "numberOfAnalystOpinions",
          "targetMeanPrice", "targetMedianPrice", "targetHighPrice", "targetLowPrice", "averageVolume", "averageVolume10days", "beta"]:
    print(k, info.get(k))
