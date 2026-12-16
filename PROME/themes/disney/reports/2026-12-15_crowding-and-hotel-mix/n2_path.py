"""N2: Disney's daily path since 2026-10-06 against the equal-weight S&P 500 fund (RSP), technology (XLK) and the sector fund (XLC).
Regression of daily returns on RSP and XLK over the window, and where the gain came from."""
import pandas as pd, numpy as np
c = pd.read_csv("raw_n2_closes_2026.csv", index_col=0, parse_dates=True)[["DIS","SPY","RSP","XLK","XLC","XLP","META","GOOGL","NFLX","CMCSA","CHTR"]].loc[:"2026-12-14"]
r = c.pct_change().loc["2026-10-07":]
X = np.column_stack([np.ones(len(r)), r["RSP"], r["XLK"]]); b = np.linalg.lstsq(X, r["DIS"], rcond=None)[0]
fit = X @ b; resid = r["DIS"] - fit
print("days", len(r), "alpha/day %.4f beta_RSP %.2f beta_XLK %.2f R2 %.2f" % (b[0], b[1], b[2], 1 - resid.var() / r["DIS"].var()))
print("sum of log DIS returns %.3f ; explained by RSP+XLK betas %.3f ; residual %.3f" % (np.log1p(r["DIS"]).sum(), np.log1p(fit - b[0]).sum(), np.log1p(r["DIS"]).sum() - np.log1p(fit - b[0]).sum()))
out = pd.DataFrame({"DIS_pct": r["DIS"]*100, "RSP_pct": r["RSP"]*100, "XLK_pct": r["XLK"]*100, "DIS_minus_RSP": (r["DIS"]-r["RSP"])*100})
out["DIS_cum_pct"] = (c["DIS"].loc["2026-10-06":] / c["DIS"].loc["2026-10-06"] - 1).loc["2026-10-07":]*100
out.to_csv("raw_n2_dis_daily_path.csv", float_format="%.2f")
print("\nTop 8 DIS days:"); print(out.sort_values("DIS_pct", ascending=False).head(8).round(2).to_string())
print("\nWorst 5 DIS days:"); print(out.sort_values("DIS_pct").head(5).round(2).to_string())
for a, z in [("2026-10-06","2026-11-13"),("2026-11-13","2026-11-20"),("2026-11-20","2026-12-14")]:
    print(a, "->", z, {k: round((c[k].loc[z] / c[k].loc[a] - 1) * 100, 2) for k in c.columns})
# XLC members return
x = pd.read_excel("dl/xlc.xlsx", header=4); x = x[x["Ticker"].notna() & (x["Ticker"] != "-")]
cc = pd.read_csv("raw_n2_closes_2026.csv", index_col=0, parse_dates=True)
x["ret_1006_1214"] = [round((cc[t].loc["2026-12-14"] / cc[t].loc["2026-10-06"] - 1) * 100, 2) if t in cc and pd.notna(cc[t].loc["2026-10-06"]) else np.nan for t in x["Ticker"]]
x[["Name","Ticker","Weight","Shares Held","ret_1006_1214"]].to_csv("raw_n2_xlc_members.csv", index=False)
print(x[["Ticker","Weight","ret_1006_1214"]].to_string())
