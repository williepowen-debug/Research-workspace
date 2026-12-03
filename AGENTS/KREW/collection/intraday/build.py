#!/usr/bin/env python3
"""5E build: KRE intraday shape against SPY. Saved files only; rules in RULES.md (committed 90f1f7ceee before any table)."""
import hashlib, pathlib
import numpy as np, pandas as pd
from scipy.stats import mannwhitneyu

HERE = pathlib.Path(__file__).resolve().parent
S = HERE / "source"
VOL = HERE.parent / "volatility" / "source"
EV = HERE.parent / "events" / "EVENT_DATES.tsv"
LAST = pd.Timestamp("2026-12-02")
pd.set_option("display.width", 200)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


# ---------- manifest ----------
rows = []
for p in sorted(S.glob("*")):
    rows.append(dict(path=str(p.relative_to(HERE)), sha256=sha(p), bytes=p.stat().st_size, role="source, saved here"))
for p in (VOL / "KRE_ohlc.csv", VOL / "SPY_ohlc.csv", EV):
    rows.append(dict(path=str(p.relative_to(HERE.parent)).join(["../", ""]), sha256=sha(p), bytes=p.stat().st_size,
                     role="input held elsewhere, read only"))
pd.DataFrame(rows).to_csv(HERE / "MANIFEST.tsv", sep="\t", index=False)
for r in rows:
    print("manifest", r["path"], r["sha256"][:16], r["bytes"])


# ---------- 1. daily split ----------
def daily(t):
    d = pd.read_csv(VOL / f"{t}_ohlc.csv", parse_dates=["Date"]).set_index("Date").sort_index()
    d = d[d.index <= LAST]
    pc = d.Close.shift(1)
    bad = d.Open.isna() | (d.Open <= 0) | (d.Open > d.High) | (d.Open < d.Low)
    out = pd.DataFrame({"overnight": (d.Open + d.Dividends) / pc - 1, "session": d.Close / d.Open - 1,
                        "daily": (d.Close + d.Dividends) / pc - 1, "open": d.Open, "volume": d.Volume})
    out = out.iloc[1:]
    nbad = int(bad.iloc[1:].sum())
    return out[~bad.iloc[1:]], nbad, bad.iloc[1:][bad.iloc[1:]].index


D = {}
for t in ("KRE", "SPY"):
    D[t], nbad, badd = daily(t)
    print(f"\n{t}: daily rows used {len(D[t])} ({D[t].index[0].date()} to {D[t].index[-1].date()}); dropped (open missing/zero/outside high-low) {nbad}: {[str(x.date()) for x in badd]}")
    print(f"{t}: max |overnight| {D[t].overnight.abs().max():.4f} on {D[t].overnight.abs().idxmax().date()}")


def cum(x):
    return float(np.prod(1 + x) - 1)


yr_rows = []
for t in ("KRE", "SPY"):
    d = D[t]
    for y, g in d.groupby(d.index.year):
        yr_rows.append(dict(ticker=t, year=y, days=len(g), cum_overnight=cum(g.overnight), cum_session=cum(g.session),
                            cum_daily=cum(g.daily), share_abs_overnight_gt_1pct=float((g.overnight.abs() > 0.01).mean())))
    yr_rows.append(dict(ticker=t, year="ALL", days=len(d), cum_overnight=cum(d.overnight), cum_session=cum(d.session),
                        cum_daily=cum(d.daily), share_abs_overnight_gt_1pct=float((d.overnight.abs() > 0.01).mean())))
Y = pd.DataFrame(yr_rows)
Y.to_csv(HERE / "split_by_year.csv", index=False, float_format="%.6f")
print("\nCUMULATIVE SPLIT (Yahoo daily, unadjusted + dividends; settled closes to 2026-12-02)")
full = Y[Y.year == "ALL"]
print(full.to_string(index=False, float_format=lambda v: f"{v:.4f}"))
w = Y[Y.year != "ALL"].pivot(index="year", columns="ticker", values=["cum_overnight", "cum_session", "share_abs_overnight_gt_1pct"])
print("\nBY YEAR (cumulative overnight / session, share of days |overnight| > 1%)")
print((w * 100).round(1).to_string())
yrs = Y[Y.year != "ALL"].pivot(index="year", columns="ticker", values="cum_overnight")
yrs_s = Y[Y.year != "ALL"].pivot(index="year", columns="ticker", values="cum_session")
print(f"years with overnight > session: KRE {int((yrs.KRE > yrs_s.KRE).sum())}/{len(yrs)}, SPY {int((yrs.SPY > yrs_s.SPY).sum())}/{len(yrs)}")

# ---------- 2. event days ----------
ev = pd.read_csv(EV, sep="\t")
ev = ev[ev.confirmed == "CONFIRMED"].copy()
ev["session_date"] = pd.to_datetime(ev.session_date)
J = D["KRE"][["overnight", "session"]].join(D["SPY"][["overnight", "session"]], lsuffix="_kre", rsuffix="_spy", how="inner")
J = J[(J.index >= "2015-01-02") & (J.index <= LAST)]
J["overnight_rel"] = J.overnight_kre - J.overnight_spy
J["session_rel"] = J.session_kre - J.session_spy
classes = ["PAYROLLS", "CPI", "FOMC", "JPM_EARN", "REGIONAL_PEAK"]
inany = pd.Series(False, index=J.index)
er = []
for c in classes:
    days = set(ev[ev["class"] == c].session_date)
    m = J.index.isin(days)
    inany |= m
    g = J[m]
    er.append(dict(cls=c, days=len(g), not_in_window_or_not_trading=len(days) - len(g),
                   med_overnight_kre=g.overnight_kre.median(), med_session_kre=g.session_kre.median(),
                   med_overnight_kre_minus_spy=g.overnight_rel.median(), med_session_kre_minus_spy=g.session_rel.median(),
                   med_abs_overnight_kre=g.overnight_kre.abs().median(), med_abs_session_kre=g.session_kre.abs().median()))
b = J[~inany]
er.append(dict(cls="BASELINE", days=len(b), not_in_window_or_not_trading=0,
               med_overnight_kre=b.overnight_kre.median(), med_session_kre=b.session_kre.median(),
               med_overnight_kre_minus_spy=b.overnight_rel.median(), med_session_kre_minus_spy=b.session_rel.median(),
               med_abs_overnight_kre=b.overnight_kre.abs().median(), med_abs_session_kre=b.session_kre.abs().median()))
E = pd.DataFrame(er)
E.to_csv(HERE / "event_days.csv", index=False, float_format="%.6f")
print(f"\nEVENT DAYS, 2015-01-02 to 2026-12-02 (sessions with both legs: {len(J)}); medians in percent")
Ep = E.copy()
for c in Ep.columns[3:]:
    Ep[c] = Ep[c] * 100
print(Ep.to_string(index=False, float_format=lambda v: f"{v:+.3f}"))

# ---------- 3. intraday ----------
def load_bars(t, iv):
    x = pd.read_csv(S / f"{t}_{iv}.csv")
    x["ts"] = pd.to_datetime(x.Datetime_ET, utc=True).dt.tz_convert("America/New_York")
    x["date"] = x.ts.dt.tz_localize(None).dt.normalize()
    x["hm"] = x.ts.dt.strftime("%H:%M")
    x = x[(x.hm >= "09:30") & (x.hm < "16:00") & (x.date <= LAST)]
    return x


def shape(t, iv):
    x = load_bars(t, iv)
    first_w = ["09:30", "09:35", "09:40", "09:45", "09:50", "09:55"] if iv == "5m" else ["09:30"]
    last_w = ["15:30", "15:35", "15:40", "15:45", "15:50", "15:55"] if iv == "5m" else ["15:30"]
    lastbar, need = ("15:55", 72) if iv == "5m" else ("15:30", 7)
    out, dropped = [], []
    for d, g in x.groupby("date"):
        hms = set(g.hm)
        if "09:30" not in hms or lastbar not in hms or len(g) < need:
            dropped.append((str(d.date()), len(g), g.hm.max())); continue
        rng = g.High.max() - g.Low.min()
        vol = g.Volume.sum()
        f, l = g[g.hm.isin(first_w)], g[g.hm.isin(last_w)]
        r = dict(date=d.date(), bars=len(g), day_range=rng, day_bar_volume=vol,
                 first_range_share=(f.High.max() - f.Low.min()) / rng if rng > 0 else np.nan,
                 last_range_share=(l.High.max() - l.Low.min()) / rng if rng > 0 else np.nan,
                 first_volume_share=f.Volume.sum() / vol if vol > 0 else np.nan,
                 last_volume_share=l.Volume.sum() / vol if vol > 0 else np.nan,
                 first_bar_open=g.loc[g.hm == "09:30", "Open"].iloc[0])
        if iv == "5m":
            r["first30_return"] = f[f.hm == "09:55"].Close.iloc[0] / r["first_bar_open"] - 1 if "09:55" in set(f.hm) else np.nan
        out.append(r)
    return pd.DataFrame(out), dropped, x


IS = []
print("\nINTRADAY (Yahoo bars, regular session 09:30-16:00 ET, sessions to 2026-12-02)")
for iv in ("5m", "1h"):
    for t in ("KRE", "SPY"):
        df, dropped, raw = shape(t, iv)
        df.to_csv(HERE / f"intraday_days_{t}_{iv}.csv", index=False, float_format="%.6f")
        n = len(df)
        dv = D[t].volume.reindex(pd.to_datetime(df.date))
        vratio = (df.day_bar_volume.values / dv.values)
        label = "TOO FEW TO SAY" if n < 40 else "SEEN"
        fl = "first 30 min" if iv == "5m" else "first hour"
        print(f"{t} {iv}: bars in file from {raw.ts.min()} to {raw.ts.max()}; full sessions {n} ({df.date.min()} to {df.date.max()}); dropped {len(dropped)}: {dropped}")
        IS.append(dict(ticker=t, bars=iv, first_session=df.date.min(), last_session=df.date.max(), full_sessions=n,
                       dropped_sessions=len(dropped), first_window=fl, last_window="last 30 min",
                       med_first_range_share=df.first_range_share.median(), med_last_range_share=df.last_range_share.median(),
                       med_first_volume_share=df.first_volume_share.median(), med_last_volume_share=df.last_volume_share.median(),
                       med_bar_volume_over_daily_volume=float(np.nanmedian(vratio)), label=label))
I = pd.DataFrame(IS)
I.to_csv(HERE / "intraday_shape.csv", index=False, float_format="%.4f")
print(I.to_string(index=False, float_format=lambda v: f"{v:.3f}"))

# open-lag check (5m)
print("\nOPEN-LAG CHECK (5-minute window)")
lag = []
for t in ("KRE", "SPY"):
    df = pd.read_csv(HERE / f"intraday_days_{t}_5m.csv", parse_dates=["date"]).set_index("date")
    j = df.join(D[t][["open", "overnight"]], how="inner")
    diff = (j.first_bar_open / j.open - 1).abs()
    nz = j[(j.overnight != 0) & (j.first30_return != 0)].dropna(subset=["first30_return"])
    same = float((np.sign(nz.overnight) == np.sign(nz.first30_return)).mean())
    lag.append(dict(ticker=t, days=len(j), med_abs_dailyopen_vs_0930bar_open_pct=float(diff.median() * 100),
                    max_abs_dailyopen_vs_0930bar_open_pct=float(diff.max() * 100), days_sign_test=len(nz),
                    share_first30_same_sign_as_overnight=same, corr_overnight_first30=float(nz.overnight.corr(nz.first30_return)),
                    label="TOO FEW TO SAY" if len(nz) < 40 else "SEEN"))
L = pd.DataFrame(lag)
L.to_csv(HERE / "open_lag_check.csv", index=False, float_format="%.5f")
print(L.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

# ---------- 4. graded reading ----------
def oshare(d):
    s = d.overnight.abs() + d.session.abs()
    return (d.overnight.abs() / s)[s > 0], int((s == 0).sum())


common = D["KRE"].index.intersection(D["SPY"].index)
k, kz = oshare(D["KRE"].loc[common])
s, sz = oshare(D["SPY"].loc[common])
u, p = mannwhitneyu(k, s, alternative="two-sided")
mk, ms = float(k.median()), float(s.median())
size_ok = abs(mk - ms) >= 0.05
if p < 0.01 and size_ok:
    reading = "DIFFERS"
elif p < 0.01:
    reading = "NO DIFFERENCE THE SAMPLE SUPPORTS (significant but under the size floor)"
else:
    reading = "NO DIFFERENCE THE SAMPLE SUPPORTS"
G = pd.DataFrame([dict(sample=f"{common[0].date()} to {common[-1].date()}", days_kre=len(k), days_spy=len(s),
                       dropped_both_zero_kre=kz, dropped_both_zero_spy=sz, median_share_kre=mk, median_share_spy=ms,
                       mean_share_kre=float(k.mean()), mean_share_spy=float(s.mean()), median_diff=mk - ms,
                       mannwhitney_u=float(u), z_normal_approx=float((u - len(k) * len(s) / 2) / np.sqrt(len(k) * len(s) * (len(k) + len(s) + 1) / 12)),
                       p_two_sided=float(p), readings_tested=1, reading=reading)])
G.to_csv(HERE / "graded_overnight_share.csv", index=False, float_format="%.6g")
print("\nGRADED READING: overnight share = |overnight| / (|overnight| + |session|), KRE vs SPY, Mann-Whitney two-sided")
print(G.T.to_string(header=False))
