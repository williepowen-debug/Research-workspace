#!/usr/bin/env python3
"""US product cracks vs Brent, Aug 2026 to now (BRENT 2026-12-03; one-off for OSPREY/TERRY's margins question).
Continuous vendor tickers (HO=F, RB=F, BZ=F; vendor daily bars, not settles); roll steps are a caveat.
NWE/Med cracks (ICE gasoil, Eurobob) are not in this free kit: not read."""
import yfinance as yf, pandas as pd
t = ["HO=F", "RB=F", "BZ=F", "CL=F"]
d = yf.download(t, start="2026-08-01", progress=False, auto_adjust=False)["Close"].dropna()
c = pd.DataFrame({"HO_crack_vs_Brent": d["HO=F"]*42 - d["BZ=F"], "RB_crack_vs_Brent": d["RB=F"]*42 - d["BZ=F"],
                  "HO_crack_vs_WTI": d["HO=F"]*42 - d["CL=F"], "RB_crack_vs_WTI": d["RB=F"]*42 - d["CL=F"], "Brent": d["BZ=F"]}).round(2)
w = c.resample("W-FRI").last()
print(w.to_string())
print("\nmonthly mean:\n", c.resample("ME").mean().round(2).to_string())
print("\nlast 8 sessions:\n", c.tail(8).to_string())
