"""Can the re-price condition VIOLET gave TERRY on 12/18 fail? 'S&P realized volatility holding above about 18 into the first week of
January', on a 20-session window. 12/22 return is on vendor closes. Prints the window's reading if every session from 12/23 moved q%."""
import pandas as pd, numpy as np; from pathlib import Path
g = pd.read_csv(Path(__file__).parents[1] / "2026-12-22_gauges/GSPC.csv", index_col=0, parse_dates=True).iloc[:, 0]
r = (np.log(g).diff() * 100).dropna(); r.loc[pd.Timestamp("2026-12-22")] = np.log(7318.07 / 7349.16) * 100
fut = [d for d in pd.bdate_range("2026-12-23", "2027-01-15") if d.strftime("%m-%d") not in ("12-25", "01-01")]
f = lambda x: float(np.sqrt((x ** 2).mean() * 252)); print("12/22:", round(f(r.iloc[-20:]), 1))
for q in (0, .3, .5, .7):
    s = pd.concat([r, pd.Series(float(q), index=fut)]); print(f"every session {q}% ({q * 252 ** .5:.0f}% pace):", {d.strftime("%m/%d"): round(f(s[:d].iloc[-20:]), 1) for d in fut if d.strftime("%m/%d") in ("01/04", "01/06", "01/08", "01/11", "01/15")})
