"""Group-move analysis per g_DEFINITIONS.md.
Usage: /home/willi/Research-workspace/.venv/bin/python g2_analysis.py <dir>
Reads raw_g1_closes.csv; writes raw_g2_returns_concentration.csv, raw_g2_top_days.csv,
raw_g2_regressions.csv, raw_g2_rolling_corr.csv, raw_g2_daily_returns_episode.csv; prints a summary."""
import sys
import numpy as np, pandas as pd
d = sys.argv[1] if len(sys.argv) > 1 else "."
px = pd.read_csv(f"{d}/raw_g1_closes.csv", index_col=0, parse_dates=True).dropna(how="all")
px = px.loc[:, px.count() > 100]          # drops WBD, PSKY, ROKU (one row each)
px = px.drop(columns=[c for c in ["PARA"] if c in px])  # PARA is now an unrelated company at this vendor
r = px.pct_change()
lr = np.log1p(r)
B0, E0, E1 = "2026-10-06", "2026-10-07", "2026-12-14"
P0, P1 = "2026-07-02", "2026-10-06"
ep = r.loc[E0:E1]; lep = lr.loc[E0:E1]
ex = ep.sub(ep["SPY"], axis=0)
show = ["DIS","CMCSA","CHTR","FOXA","FOX","NWSA","NFLX","TKO","LYV","AMCX","NXST","SIRI","OMC","SBGI","GTN","VZ","T","WMG","SPOT","GOOGL","META","SPY","RSP","XLC","XLK","XLP"]
show = [s for s in show if s in px]
rows, top = [], []
for t in show:
    s = lep[t].dropna(); L = s.sum()
    idx = s.abs().sort_values(ascending=False).index[:5]
    top5 = s.loc[idx].sum()
    xs = np.log1p(ep[t]) - np.log1p(ep["SPY"]) if t != "SPY" else None
    row = dict(ticker=t, sessions=len(s),
               ret_1006_1214_pct=100*(px.loc[E1, t]/px.loc[B0, t]-1),
               ret_0701_1006_pct=100*(px.loc[P1, t]/px.loc["2026-07-01", t]-1),
               log_pts=100*L, top5_log_pts=100*top5,
               top5_share_of_move_pct=100*top5/L if abs(L) > 1e-9 else np.nan,
               top5_share_of_abs_movement_pct=100*s.loc[idx].abs().sum()/s.abs().sum(),
               up_days=int((s > 0).sum()))
    if xs is not None:
        xs = xs.dropna(); XL = xs.sum(); xi = xs.abs().sort_values(ascending=False).index[:5]
        row.update(excess_log_pts_vs_SPY=100*XL, excess_top5_pts=100*xs.loc[xi].sum(),
                   excess_top5_share_pct=100*xs.loc[xi].sum()/XL if abs(XL) > 1e-9 else np.nan,
                   excess_top5_dates=";".join(i.strftime("%m-%d") for i in xi))
    rows.append(row)
    for i in idx:
        top.append(dict(ticker=t, date=i.date(), ret_pct=100*ep.loc[i, t], spy_pct=100*ep.loc[i, "SPY"],
                        excess_vs_spy_pct=100*(ep.loc[i, t]-ep.loc[i, "SPY"])))
conc = pd.DataFrame(rows); conc.to_csv(f"{d}/raw_g2_returns_concentration.csv", index=False, float_format="%.2f")
topd = pd.DataFrame(top); topd.to_csv(f"{d}/raw_g2_top_days.csv", index=False, float_format="%.2f")
pd.set_option("display.width", 250)
print(conc.round(1).to_string(index=False))
# dates that recur among top days
cnt = topd.groupby("date")["ticker"].apply(lambda x: ",".join(x)).to_frame("tickers")
cnt["n"] = topd.groupby("date").size(); print(cnt.sort_values("n", ascending=False).head(15).to_string())

# ---------- regressions ----------
B1 = ["CMCSA","CHTR","FOXA","NWSA","NXST","SIRI","AMCX","TKO"]
B2 = ["CMCSA","CHTR","FOXA","NWSA","TKO"]
def ols(y, X):
    X = np.column_stack([np.ones(len(y))] + [np.asarray(c) for c in X]); y = np.asarray(y)
    beta, *_ = np.linalg.lstsq(X, y, rcond=None); res = y - X @ beta
    n, k = X.shape; s2 = res @ res / (n - k); se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    r2 = 1 - res @ res / ((y - y.mean()) @ (y - y.mean())); return beta, se, r2, n
wins = {"long_2024-01-03_to_2026-10-06": ("2024-01-03", P1), "pre_2026-07-02_to_2026-10-06": (P0, P1),
        "episode_2026-10-07_to_2026-12-14": (E0, E1)}
out = []; fitted = {}
for bname, B in [("B1", B1), ("B2", B2)]:
    for bench in ["SPY", "RSP"]:
        xr = r.sub(r[bench], axis=0); y_all = xr["DIS"]; b_all = xr[B].mean(axis=1)
        for wn, (a0, a1) in wins.items():
            y = y_all.loc[a0:a1]; b = b_all.loc[a0:a1]; m = y.notna() & b.notna(); y, b = y[m], b[m]
            beta, se, r2, n = ols(y, [b])
            out.append(dict(basket=bname, bench=bench, model="DIS_ex ~ basket_ex", window=wn, n=n,
                            alpha_bp_per_day=1e4*beta[0], b=beta[1], b_se=se[1], r2=r2, corr=np.corrcoef(y, b)[0, 1]))
            fitted[(bname, bench, wn)] = beta[1]
        # model 3, SPY only
        if bench == "SPY":
            xk = xr["XLK"]
            for wn, (a0, a1) in wins.items():
                y = y_all.loc[a0:a1]; b = b_all.loc[a0:a1]; k = xk.loc[a0:a1]; m = y.notna() & b.notna() & k.notna()
                beta, se, r2, n = ols(y[m], [b[m], k[m]])
                out.append(dict(basket=bname, bench="SPY", model="DIS_ex ~ basket_ex + XLK_ex", window=wn, n=n,
                                alpha_bp_per_day=1e4*beta[0], b=beta[1], b_se=se[1], b_xlk=beta[2], b_xlk_se=se[2], r2=r2))
reg = pd.DataFrame(out); reg.to_csv(f"{d}/raw_g2_regressions.csv", index=False, float_format="%.4f")
print(reg.round(3).to_string(index=False))

# ---------- share accounted for ----------
share = []
for bname, B in [("B1", B1), ("B2", B2)]:
    for bench in ["SPY", "RSP"]:
        xr = r.sub(r[bench], axis=0)
        for drop_results in [False, True]:
            y = xr["DIS"].loc[E0:E1]; b = xr[B].mean(axis=1).loc[E0:E1]
            if drop_results:
                y = y.drop(pd.to_datetime(["2026-11-17", "2026-11-18"])); b = b.drop(pd.to_datetime(["2026-11-17", "2026-11-18"]))
            Y, Bs = y.sum(), b.sum()
            for src, key in [("pre-episode fit (out of sample)", "pre_2026-07-02_to_2026-10-06"),
                             ("long-history fit (out of sample)", "long_2024-01-03_to_2026-10-06"),
                             ("episode's own fit (IN SAMPLE, over-reads)", "episode_2026-10-07_to_2026-12-14"),
                             ("b = 1", None)]:
                bb = 1.0 if key is None else fitted[(bname, bench, key)]
                if key and key.startswith("episode") and drop_results:
                    bb, *_ = ols(y, [b]); bb = bb[1]
                share.append(dict(basket=bname, bench=bench, results_days_removed=drop_results, slope_source=src,
                                  b=bb, DIS_excess_sum_pts=100*Y, basket_excess_sum_pts=100*Bs,
                                  explained_pts=100*bb*Bs, share_pct=100*bb*Bs/Y))
sh = pd.DataFrame(share); sh.to_csv(f"{d}/raw_g2_share_accounted.csv", index=False, float_format="%.3f")
print(sh.round(2).to_string(index=False))

# ---------- rolling 60-session correlation and slope, B1 vs SPY and RSP ----------
roll = {}
for bench in ["SPY", "RSP"]:
    xr = r.sub(r[bench], axis=0); y = xr["DIS"]; b = xr[B1].mean(axis=1)
    roll[f"corr60_{bench}"] = y.rolling(60).corr(b)
    roll[f"slope60_{bench}"] = y.rolling(60).cov(b) / b.rolling(60).var()
rl = pd.DataFrame(roll).dropna(); rl.to_csv(f"{d}/raw_g2_rolling_corr.csv", float_format="%.4f")
for c in ["corr60_SPY", "corr60_RSP", "slope60_SPY"]:
    last = rl[c].iloc[-1]; pre = rl[c].loc[:P1]
    print(c, "latest", round(last, 3), rl.index[-1].date(), "| pre-episode median", round(pre.median(), 3),
          "p10", round(pre.quantile(.1), 3), "p90", round(pre.quantile(.9), 3), "| at 2026-10-06", round(rl[c].loc[P1], 3),
          "| pctile of latest vs all", round(100*(rl[c] < last).mean(), 1))
# monthly snapshot
print(rl.resample("ME").last().round(2).tail(14).to_string())

# daily table for the episode
dt = ep[["DIS","SPY","RSP","XLK"]].copy(); dt["B1"] = ep[B1].mean(axis=1); dt["B2"] = ep[B2].mean(axis=1)
dt = dt.join(ep[[c for c in B1 if c in ep]], rsuffix="_")
(100*dt).to_csv(f"{d}/raw_g2_daily_returns_episode.csv", float_format="%.3f")
# basket path
for nm, B in [("B1", B1), ("B2", B2)]:
    for a0, a1, lab in [("2026-10-07","2026-11-13","10-06 to 11-13"),("2026-11-14","2026-11-20","11-13 to 11-20"),("2026-11-21","2026-12-14","11-20 to 12-14"),(E0,E1,"whole")]:
        g = (1+ep[B].mean(axis=1).loc[a0:a1]).prod()-1; dis=(1+ep["DIS"].loc[a0:a1]).prod()-1
        spy=(1+ep["SPY"].loc[a0:a1]).prod()-1; rsp=(1+ep["RSP"].loc[a0:a1]).prod()-1
        print(nm, lab, "basket %.1f%%  DIS %.1f%%  SPY %.1f%%  RSP %.1f%%" % (100*g, 100*dis, 100*spy, 100*rsp))
