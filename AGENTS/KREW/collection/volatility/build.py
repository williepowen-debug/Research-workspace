#!/usr/bin/env python3
"""5C build per RULES.md (committed 6fefc3f1c6 before this script). Inputs: source/KRE_ohlc.csv, source/SPY_ohlc.csv, ../episodes/EPISODES.tsv,
the newest source/kre_iv_read_*.csv that is not marked UNUSABLE. Writes OUTPUT.txt, rv_now.csv, overnight_by_year.csv, episodes_rv.csv."""
import pathlib, numpy as np, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; S = HERE / "source"; A = np.sqrt(252)
L = []
def say(s=""): L.append(str(s)); print(s)
def load(t):
    d = pd.read_csv(S / f"{t}_ohlc.csv", index_col=0, parse_dates=True); d["ret"] = (d.Close + d.Dividends) / d.Close.shift(1) - 1; return d
k, s = load("KRE"), load("SPY"); asof = k.index[-1].date()
r = pd.DataFrame({"KRE": k.ret, "SPY": s.ret}).dropna(); r["DIFF"] = r.KRE - r.SPY
say(f"5C volatility profile, KRE, data 2006-06-23 to {asof} (Yahoo, settled closes; read {pd.Timestamp.now(tz='America/New_York'):%Y-%m-%d %H:%M} ET)")

# 1-2 RV now with percentiles
rows = []
for n in (10, 21, 63):
    rv = r.rolling(n).std() * A; rv["RATIO"] = rv.KRE / rv.SPY
    for c in ["KRE", "SPY", "RATIO", "DIFF"]:
        h = rv[c].dropna(); v = h.iloc[-1]; rows.append(dict(window=n, series=c, value=v, pctile=(h < v).mean() * 100, median_all=h.median(), n_readings=len(h)))
rvn = pd.DataFrame(rows); rvn.to_csv(HERE / "rv_now.csv", index=False, float_format="%.5g")
say("\n1-2. REALIZED VOLATILITY, annualized (RATIO = KRE RV / SPY RV; DIFF = RV of KRE minus SPY daily return); percentile of all overlapping readings since 2006")
p = rvn.copy(); m = p.series != "RATIO"; p.loc[m, ["value", "median_all"]] *= 100
say(p.round(2).to_string(index=False))

# 3 overnight vs session
d = k.copy(); d["prev"] = d.Close.shift(1)
bad = d.Open.isna() | (d.Open <= 0) | (d.Open > d.High * 1.0001) | (d.Open < d.Low * 0.9999)
d = d[~bad & d.prev.notna()].copy(); d["on"] = (d.Open + d.Dividends) / d.prev - 1; d["se"] = d.Close / d.Open - 1
share = lambda x: x.on.var() / (x.on.var() + x.se.var())
say(f"\n3. OVERNIGHT vs SESSION (KRE): days dropped for a missing/zero/out-of-range open: {int(bad.sum())}")
say(f"full history: overnight share of variance {share(d) * 100:.1f}%; cumulative overnight {((1 + d.on).prod() - 1) * 100:+.1f}%, session {((1 + d.se).prod() - 1) * 100:+.1f}% (n {len(d)})")
say(f"last 63 sessions: overnight share {share(d.tail(63)) * 100:.1f}%; last 252: {share(d.tail(252)) * 100:.1f}%")
yr = d.groupby(d.index.year).apply(lambda x: pd.Series(dict(n=len(x), on_share_pct=share(x) * 100, on_cum_pct=((1 + x.on).prod() - 1) * 100, se_cum_pct=((1 + x.se).prod() - 1) * 100)))
yr.to_csv(HERE / "overnight_by_year.csv", float_format="%.4g"); say("by year:"); say(yr.round(1).to_string())

# 4 down vs up
say("\n4. DOWN-DAY vs UP-DAY volatility (root mean square x sqrt 252), KRE")
for lab, x in (("full", r.KRE), ("last 252", r.KRE.tail(252)), ("last 63", r.KRE.tail(63))):
    dn, up = x[x < 0], x[x > 0]
    say(f"{lab}: down {np.sqrt((dn ** 2).mean()) * A * 100:.1f}% (n {len(dn)}) | up {np.sqrt((up ** 2).mean()) * A * 100:.1f}% (n {len(up)}) | ratio {np.sqrt((dn ** 2).mean() / (up ** 2).mean()):.2f}")

# 5 after episode lows (graded)
ep = pd.read_csv(HERE.parent / "episodes/EPISODES.tsv", sep="\t", comment="#")
ep = ep[ep.EP.astype(str).str.startswith("EP-") & ~ep.Notes.astype(str).str.contains("OPEN", case=False)]
idx = r.index; rvK = lambda a, b: r.KRE.iloc[a:b].std() * A
out = []
for _, e in ep.iterrows():
    for anchor in ("Low_Date", "Trigger_Date"):
        t = pd.Timestamp(e[anchor])
        if t not in idx: continue
        i = idx.get_loc(t)
        if i < 63 or i + 63 >= len(idx): continue
        out.append(dict(ep=e.EP, anchor=anchor.split("_")[0], date=t.date(), cls=e.Class, before63=rvK(i - 62, i + 1), after21=rvK(i + 1, i + 22), after63=rvK(i + 1, i + 64)))
eo = pd.DataFrame(out); eo.to_csv(HERE / "episodes_rv.csv", index=False, float_format="%.4g")
rv63 = r.KRE.rolling(63).std() * A; fwd63 = rv63.shift(-63)
base = (fwd63 < rv63).dropna(); base = base[rv63.notna() & fwd63.notna()]; bshare = base.mean() * 100
say(f"\n5. AFTER EPISODE LOWS (graded). Baseline: next-63 RV below prior-63 RV on {bshare:.1f}% of {len(base)} eligible days")
for a in ("Low", "Trigger"):
    x = eo[eo.anchor == a]; n = len(x); sh = (x.after63 < x.before63).mean() * 100; diff = sh - bshare
    lab = "TOO FEW TO SAY" if n < 20 else ("TESTED, INFORMATIVE" if diff >= 15 else "TESTED, NO EDGE")
    say(f"{a}-anchored: {n} episodes; after-63 below before-63 in {sh:.0f}% (baseline {bshare:.0f}%, difference {diff:+.0f} pts) -> {lab}" + ("  [low known only afterwards]" if a == "Low" else "  [usable in real time]"))
    say(f"   median RV: before63 {x.before63.median() * 100:.1f}% | after21 {x.after21.median() * 100:.1f}% | after63 {x.after63.median() * 100:.1f}% | all-day median RV63 {rv63.median() * 100:.1f}%")

# 6 implied vol
ivf = sorted(f for f in S.glob("kre_iv_read_*.csv") if "UNUSABLE" not in f.name)
say("\n6. IMPLIED VOLATILITY (Yahoo impliedVolatility field, strike nearest spot, average of call and put)")
if not ivf: say("no usable chain read held: Yahoo reads at 09:27 ET (pre-open) and 09:38 ET (after the open) both returned zero bids and asks and near-zero impliedVolatility fields; both kept, marked UNUSABLE")
else:
    iv = pd.read_csv(ivf[-1]); say(f"read {iv.read.iloc[0]}, spot {iv.spot.iloc[0]:.2f}, file {ivf[-1].name}")
    for exp, g in iv.groupby("expiry"):
        g = g.assign(dist=(g.strike - g.spot).abs()); kk = g.nsmallest(1, "dist").strike.iloc[0]; at = g[g.strike == kk]
        say(f"{exp}: strike {kk}: " + "; ".join(f"{r_.side} {r_.iv * 100:.1f}% (bid {r_.bid}, ask {r_.ask})" for _, r_ in at.iterrows()) + f"; average {at.iv.mean() * 100:.1f}%")
    say(f"beside: RV21 {rvn.query('window==21 and series==\"KRE\"').value.iloc[0] * 100:.1f}%, RV63 {rvn.query('window==63 and series==\"KRE\"').value.iloc[0] * 100:.1f}% (to {asof})")
(HERE / "OUTPUT.txt").write_text("\n".join(L) + "\n")
