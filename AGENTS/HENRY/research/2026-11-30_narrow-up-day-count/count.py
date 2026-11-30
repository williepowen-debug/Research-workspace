"""Narrow-up-day count, computed exactly as METHOD.md (committed e750342c3a before any pull).
Usage (repo root): .venv/bin/python3 AGENTS/HENRY/research/2026-11-30_narrow-up-day-count/count.py <cache_dir> <out_dir>
"""
import sys, os, json, math
import numpy as np
import pandas as pd

cache, outdir = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(20261130)
NDRAW = 10000
H = [1, 5, 10, 20]
START, END = pd.Timestamp("2004-01-02"), pd.Timestamp("2026-11-27")


def rd(name, col="Close"):
    df = pd.read_csv(os.path.join(cache, name), index_col=0, parse_dates=True)
    return df[col].astype(float)


gspc, spy, rsp = rd("GSPC.csv"), rd("SPY.csv"), rd("RSP.csv")
vix = rd("VIXCLS.csv", "value")
hy = rd("BAMLH0A0HYM2.csv", "value") * 100.0  # percent -> bp

# Session calendar = ^GSPC bars. Align the others; a missing value is a missing value (no fill).
df = pd.DataFrame({"gspc": gspc, "spy": spy, "rsp": rsp}).join(vix.rename("vix"), how="left")
df = df.sort_index()
df["sma200"] = df["gspc"].rolling(200, min_periods=200).mean()
df["r_gspc"] = df["gspc"].pct_change(fill_method=None) * 100
df["r_rsp"] = df["rsp"].pct_change(fill_method=None) * 100
df["r_vix"] = df["vix"].pct_change(fill_method=None) * 100
df["d_vix"] = df["vix"].diff()
# month-end: last session of the calendar month in the bar calendar
ym = df.index.to_period("M")
df["month_end"] = pd.Series(ym, index=df.index) != pd.Series(ym, index=df.index).shift(-1)
df.loc[df.index[-1], "month_end"] = True  # 11/30 is month-end (not in sample anyway)
# S&P quarterly rebalance: third Friday of Mar/Jun/Sep/Dec (record only)
def third_friday(d):
    return d.weekday() == 4 and 15 <= d.day <= 21 and d.month in (3, 6, 9, 12)
df["sp_rebal"] = [third_friday(d) for d in df.index]
# HY on the date or last value up to 3 calendar days before
hy_s = hy.sort_index()
def hy_on(d):
    w = hy_s[(hy_s.index <= d) & (hy_s.index >= d - pd.Timedelta(days=3))]
    return float(w.iloc[-1]) if len(w) else np.nan
df["hy"] = [hy_on(d) for d in df.index]

# Forward outcomes (close t -> close t+h, by session position)
pos = np.arange(len(df))
for h in H:
    df[f"spy_{h}"] = (df["spy"].shift(-h) / df["spy"] - 1) * 100
    df[f"rsp_{h}"] = (df["rsp"].shift(-h) / df["rsp"] - 1) * 100
    df[f"vix_{h}"] = df["vix"].shift(-h) - df["vix"]
    df[f"rel_{h}"] = ((1 + df[f"rsp_{h}"] / 100) / (1 + df[f"spy_{h}"] / 100) - 1) * 100

samp = df[(df.index >= START) & (df.index <= END)].copy()
valid = samp[["r_gspc", "r_rsp", "r_vix"]].notna().all(axis=1)
dropped = samp.index[~valid]
samp = samp[valid]

DEFS = {
    "PRIMARY": dict(idx=lambda s: s["r_gspc"] >= 0.50, full=lambda s: (s["r_gspc"] >= 0.50) & (s["r_rsp"] < 0) & (s["d_vix"] < 0)),
    "LOOSER": dict(idx=lambda s: s["r_gspc"] > 0, full=lambda s: (s["r_gspc"] > 0) & (s["r_rsp"] < 0) & (s["d_vix"] < 0)),
    "STRICTER": dict(idx=lambda s: s["r_gspc"] >= 0.50, full=lambda s: (s["r_gspc"] >= 0.50) & (s["r_rsp"] <= -0.25) & (s["r_vix"] <= -5.0)),
}


def decluster(mask):
    idxpos = np.flatnonzero(mask.values)
    keep, last = [], -10**9
    for p in idxpos:
        if p - last > 5:  # within 5 sessions after a counted event -> same cluster
            keep.append(p)
            last = p
    m = np.zeros(len(mask), bool)
    m[keep] = True
    return pd.Series(m, index=mask.index)


def stats(x, vix=False):
    x = x.dropna()
    n = len(x)
    if n == 0:
        return dict(n=0, mean=None, median=None, hit=None, sd=None, p10=None, p90=None, k=0)
    k = int((x > 0).sum())
    return dict(n=n, mean=round(x.mean(), 3), median=round(x.median(), 3), hit=round(k / n * 100, 1),
                sd=round(x.std(ddof=1), 3) if n > 1 else None,
                p10=round(x.quantile(0.10), 3), p90=round(x.quantile(0.90), 3), k=k)


def wilson(k, n, z=1.96):
    if n == 0:
        return (None, None)
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    hw = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (round((c - hw) * 100, 1), round((c + hw) * 100, 1))


def perm_p(ev, base):
    ev, base = ev.dropna().values, base.dropna().values
    n = len(ev)
    if n == 0 or len(base) <= n:
        return None
    draws = np.array([rng.choice(base, n, replace=False).mean() for _ in range(NDRAW)])
    mu = base.mean()
    return round(float((np.abs(draws - mu) >= abs(ev.mean() - mu)).mean()), 4)


OUT = ["spy", "rsp", "vix", "rel"]
results = {"dropped_sessions_missing_value": [str(d.date()) for d in dropped], "defs": {}}
lines = []
P = lines.append
P(f"Sample {START.date()} to {END.date()}: {len(samp)} sessions usable; {len(dropped)} dropped for a missing value.")
for name, d in DEFS.items():
    raw = d["full"](samp)
    ev = decluster(raw)
    base_up = d["idx"](samp)
    evdf = samp[ev]
    R = {"raw_count": int(raw.sum()), "events": int(ev.sum()), "month_end_events": int(evdf["month_end"].sum()),
         "sp_rebal_events": int(evdf["sp_rebal"].sum()), "base_all_n": len(samp), "base_up_n": int(base_up.sum()),
         "event_dates": [str(x.date()) for x in evdf.index], "table": {}}
    P("")
    P(f"=== {name}: raw qualifying days {R['raw_count']}, declustered events {R['events']} "
      f"(month-end {R['month_end_events']}, S&P quarterly-rebalance Fridays {R['sp_rebal_events']}); "
      f"BASE-UP {R['base_up_n']} sessions, BASE-ALL {R['base_all_n']}")
    P(f"{'outcome':8} {'h':>3} | {'EV n':>4} {'mean':>7} {'med':>7} {'hit%':>5} {'hit 95% CI':>13} {'sd':>6} {'p10':>7} {'p90':>7} | "
      f"{'UP mean':>7} {'UP hit':>6} | {'ALL mean':>8} {'ALL hit':>7} | {'p vs UP':>7}")
    for o in OUT:
        for h in H:
            c = f"{o}_{h}"
            se, su, sa = stats(evdf[c]), stats(samp.loc[base_up, c]), stats(samp[c])
            ci = wilson(se.get("k", 0), se["n"])
            p = perm_p(evdf[c], samp.loc[base_up, c])
            R["table"][c] = dict(ev=se, ev_hit_ci=ci, up=su, all=sa, p_vs_up=p)
            P(f"{o:8} {h:>3} | {se['n']:>4} {str(se['mean']):>7} {str(se['median']):>7} {str(se['hit']):>5} {str(ci):>13} {str(se.get('sd')):>6} "
              f"{str(se['p10']):>7} {str(se['p90']):>7} | {su['mean']:>7} {su['hit']:>6} | {sa['mean']:>8} {sa['hit']:>7} | {str(p):>7}")
    # month-end drop (key tests)
    ev_nm = evdf[~evdf["month_end"]]
    R["ex_month_end"] = {}
    P(f"-- {name} without month-end events (n={len(ev_nm)}):")
    for o in ["spy", "rel", "vix"]:
        for h in [5, 10, 20]:
            c = f"{o}_{h}"
            se = stats(ev_nm[c])
            p = perm_p(ev_nm[c], samp.loc[base_up, c])
            R["ex_month_end"][c] = dict(ev=se, p_vs_up=p)
            P(f"   {c:7} n={se['n']:>3} mean={str(se['mean']):>7} hit={str(se['hit']):>5} p_vs_UP={p}")
    results["defs"][name] = R

# Conditioning (PRIMARY only)
evp = samp[decluster(DEFS["PRIMARY"]["full"](samp))].copy()
evp["dist200"] = (evp["gspc"] / evp["sma200"] - 1) * 100
evp["near200"] = evp["dist200"].abs() <= 2.0
evp["hy_over320"] = evp["hy"] > 320
cond = {}
P("")
P("=== Conditioning, PRIMARY events")
for label, mask in [("near200 (within 2%)", evp["near200"]), ("not near200", ~evp["near200"] & evp["sma200"].notna())]:
    sub = evp[mask]
    cond[label] = {"n": len(sub)}
    P(f"{label}: n={len(sub)}")
    for c in ["spy_5", "spy_20", "rel_5", "rel_20", "vix_5", "vix_20"]:
        s = stats(sub[c])
        cond[label][c] = s
        if s["n"] >= 10:
            P(f"   {c:7} n={s['n']} mean={s['mean']} median={s['median']} hit={s['hit']}%")
    if len(sub) < 10:
        for d, r in sub.iterrows():
            P(f"   {d.date()} dist200 {r['dist200']:+.2f}% spy5 {r['spy_5']:+.2f} spy20 {r['spy_20']:+.2f} rel5 {r['rel_5']:+.2f} rel20 {r['rel_20']:+.2f} vix5 {r['vix_5']:+.2f} vix20 {r['vix_20']:+.2f}")
hy_cov = evp[evp["hy"].notna()]
P(f"HY split: FRED returned HY from {hy.index.min().date()} only; PRIMARY events with an HY value: {len(hy_cov)} of {len(evp)}")
for label, sub in [("HY > 320", hy_cov[hy_cov["hy_over320"]]), ("HY <= 320", hy_cov[~hy_cov["hy_over320"]])]:
    cond[label] = {"n": len(sub), "events": []}
    P(f"{label}: n={len(sub)}")
    for d, r in sub.iterrows():
        row = {k: (None if pd.isna(r[k]) else round(float(r[k]), 2)) for k in ["hy", "dist200", "spy_5", "spy_20", "rel_5", "rel_20", "vix_5", "vix_20"]}
        cond[label]["events"].append({"date": str(d.date()), **row})
        P(f"   {d.date()} HY {r['hy']:.0f} dist200 {r['dist200']:+.2f}% spy5 {r['spy_5']:+.2f} spy20 {r['spy_20']:+.2f} rel5 {r['rel_5']:+.2f} rel20 {r['rel_20']:+.2f} vix5 {r['vix_5']:+.2f} vix20 {r['vix_20']:+.2f}")
results["conditioning"] = cond

# Monday on the same basis (reference only; not in sample)
mon = df.loc[pd.Timestamp("2026-11-30")]
P("")
P(f"Monday 11/30 on this basis: ^GSPC {mon['r_gspc']:+.2f}%, RSP {mon['r_rsp']:+.2f}% (vendor bar at pull time), "
  f"VIXCLS 11/30 not yet posted (vendor provisional 22.08 vs 23.81 = -7.3%); 200-day distance {(mon['gspc']/mon['sma200']-1)*100:+.2f}%")
results["monday"] = dict(r_gspc=round(float(mon["r_gspc"]), 3), r_rsp=round(float(mon["r_rsp"]), 3),
                         dist200=round(float((mon["gspc"] / mon["sma200"] - 1) * 100), 3))

open(os.path.join(outdir, "results.txt"), "w").write("\n".join(lines) + "\n")
json.dump(results, open(os.path.join(outdir, "results.json"), "w"), indent=1, default=str)
print("\n".join(lines))
