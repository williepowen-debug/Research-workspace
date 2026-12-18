"""10Y up 3bp or more (4.98 to 5.01, Treasury par 12/18) on at least one close within h sessions. Basis: vendor ^TNX closes (FRED DGS10 long history returned no CSV, two tries)."""
import pandas as pd, yfinance as yf
y = yf.Ticker("^TNX").history(period="max", auto_adjust=False)["Close"].dropna(); y.index = y.index.tz_localize(None)
for h in (1, 8):
    m = (pd.concat([y.shift(-i) for i in range(1, h+1)], axis=1).max(axis=1, skipna=False)-y).dropna(); a, r = m["2010-01-01":], m["2022-01-01":]
    print(f"up 3bp or more within {h}: since 2010 {100*(a >= .0299).mean():.0f}% (n={len(a)}), since 2022 {100*(r >= .0299).mean():.0f}% (n={len(r)})")
print("last", y.index[-1].date(), round(y.iloc[-1], 3))
