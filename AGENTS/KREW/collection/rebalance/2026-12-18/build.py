#!/usr/bin/env python3
"""5A build: Model L on the 8 past rebalances (expected vs actual trades; BUY10/SELL10 spreads) and the 12/18/2026 preview.
Rules: collection/QUESTIONS.md § SET 5 — 5A (committed 226920634a, 2026-12-03 09:17 ET, before this script existed).
Inputs (all in this folder): nport_long.csv (parse.py), source/px/<T>.csv (pull_prices.py), source/holdings-daily-us-en-kre.xlsx;
plus ../../refresh_2026-12-02/source/kre_navhist.xlsx (fund shares, net assets) and ../../prices/KRE.csv (the session calendar).
Writes: past_rebalances.csv, past_names.csv, PREVIEW_FROZEN.csv (refuses to overwrite), OUTPUT.txt."""
import sys, pathlib, numpy as np, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; C = HERE.parents[1]
out_lines = []
SENS = "--sens" in sys.argv  # sensitivity (NOT graded): no >50% shares-per-fund-share filter; splits still dropped; no preview written
def say(s=""): out_lines.append(s); print(s)

nport = pd.read_csv(HERE / "nport_long.csv", dtype={"cusip": str}); nport = nport[nport.assetCat == "EC"].copy()
nport["qe"] = pd.to_datetime(nport.qe)
nav = pd.read_excel(C / "refresh_2026-12-02/source/kre_navhist.xlsx", header=3).iloc[:, :4]
nav.columns = ["Date", "NAV", "Shares", "TNA"]; nav = nav[pd.to_datetime(nav.Date, errors="coerce", format="%d-%b-%Y").notna()].copy()
nav["Date"] = pd.to_datetime(nav.Date, format="%d-%b-%Y"); nav = nav.set_index("Date").sort_index().astype(float)
cal = pd.read_csv(C / "prices/KRE.csv", index_col=0, parse_dates=True).index
PX = {}
def px(t):
    if t not in PX:
        f = HERE / f"source/px/{t}.csv"
        PX[t] = pd.read_csv(f, index_col=0, parse_dates=True) if f.exists() else None
    return PX[t]
def on_or_before(idx, d): return idx[idx <= d][-1]
def med_dv(t, d, n=63):
    p = px(t); p = p[p.index <= d].tail(n); return (p.Close * p.Volume).median() if len(p) >= n * 0.8 else np.nan
def adv20(t, d):
    p = px(t); p = p[p.index <= d].tail(20); return (p.Close * p.Volume).mean() if len(p) >= 16 else np.nan
def close(t, d):
    p = px(t); s = p.Close[p.index <= d]; return s.iloc[-1] if len(s) and (d - s.index[-1]).days <= 5 else np.nan
def split_between(t, a, b):
    p = px(t); s = p.Splits[(p.index > a) & (p.index <= b)]; return bool((s.fillna(0) != 0).any())

def fit(wP, LP):
    """k = median w/L over names under 90% of the max weight; E solved so sum(min(E, kL)) = 1 over the given L."""
    capped = wP < 0.9 * wP.max(); k = float(np.median(wP[capped] / LP[capped])); return k
def targets(k, L):
    kl = k * L
    if kl.sum() <= 1: return kl / kl.sum(), np.inf, "all names liquidity-bound; targets scaled to 100%"
    lo, hi = 0.0, 1.0
    for _ in range(100):
        E = (lo + hi) / 2; lo, hi = (E, hi) if np.minimum(E, kl).sum() < 1 else (lo, E)
    return np.minimum(E, kl), E, ""

def third_friday(y, m):
    d = pd.Timestamp(y, m, 15); return d + pd.Timedelta(days=(4 - d.weekday()) % 7)
REBAL = [third_friday(y, m) for y, m in [(2024, 12), (2025, 3), (2025, 6), (2025, 9), (2025, 12), (2026, 3), (2026, 6), (2026, 9)]]
qes = sorted(nport.qe.unique())

past, names_all, dropped = [], [], []
for R in REBAL:
    if R not in cal: say(f"note: third Friday {R.date()} was not a session (market holiday); rebalance day taken as the last session before it, {on_or_before(cal, R).date()} (implementation choice, stated in README)"); R = on_or_before(cal, R)
    P = max(q for q in qes if q < R); Q = min(q for q in qes if q > R)
    ref = on_or_before(cal, R.replace(day=1) - pd.Timedelta(days=1))
    i0 = cal.get_loc(R); dm5, dp5 = cal[i0 - 5], cal[i0 + 5]
    a = nport[nport.qe == P].set_index("ticker"); b = nport[nport.qe == Q].set_index("ticker")
    sP_f, sQ_f = nav.Shares[on_or_before(nav.index, P)], nav.Shares[on_or_before(nav.index, Q)]
    wP_all = a.valUSD / a.valUSD.sum()
    # fit k on the whole previous file (names with liquidity data)
    LP = pd.Series({t: med_dv(t, P) if px(t) is not None else np.nan for t in a.index}); ok = LP.notna() & (LP > 0)
    k = fit(wP_all[ok].values, LP[ok].values)
    cont = [t for t in a.index if t in b.index]; rows = []
    for t in cont:
        why = None
        if px(t) is None: why = "no vendor prices"
        elif split_between(t, P, Q): why = "split between quarter-ends"
        else:
            r = (b.balance[t] / sQ_f) / (a.balance[t] / sP_f) - 1
            if abs(r) > 0.5 and not SENS: why = f"shares per fund share changed {r:+.0%} (corporate action)"
        cs = [close(t, d) for d in (P, ref, R, dm5, dp5)] if why is None else []
        if why is None and any(np.isnan(cs)): why = "price gap in a needed date"
        if why: dropped.append((R.date(), t, why)); continue
        cP, cref, cR, cm5, cp5 = cs
        rows.append(dict(rebal=R.date(), ticker=t, wP=wP_all[t], drift=wP_all[t] * cref / cP, Lref=med_dv(t, ref), adv=adv20(t, ref),
                         act=(b.balance[t] / sQ_f - a.balance[t] / sP_f) * cR / nav.NAV[on_or_before(nav.index, R)],
                         pre=cR / cm5 - 1, post=cp5 / cR - 1))
    df = pd.DataFrame(rows).dropna(subset=["Lref", "adv"]); df["drift"] /= df.drift.sum()
    tg, E, note = targets(k, df.Lref.values); df["target"] = tg; df["exp"] = df.target - df.drift
    tna = nav.TNA[on_or_before(nav.index, ref)]
    df["exp_days"] = df.exp * tna / df.adv; df["act_days"] = df.act * tna / df.adv
    buy, sell = df.nlargest(10, "exp_days"), df.nsmallest(10, "exp_days"); abuy, asell = df.nlargest(10, "act_days"), df.nsmallest(10, "act_days")
    past.append(dict(rebal=R.date(), prev_qe=P.date(), next_qe=Q.date(), ref=ref.date(), names=len(df), k_per_bn=k * 1e9 * 100, E_pct=E * 100,
                     corr_exp_act=np.corrcoef(df.exp, df.act)[0, 1], same_sign=(np.sign(df.exp) == np.sign(df.act)).mean(),
                     pre_exp=buy.pre.mean() - sell.pre.mean(), post_exp=buy.post.mean() - sell.post.mean(),
                     pre_act=abuy.pre.mean() - asell.pre.mean(), post_act=abuy.post.mean() - asell.post.mean(),
                     adds=len(set(b.index) - set(a.index)), deletes=len(set(a.index) - set(b.index)), note=note))
    names_all.append(df)

pr = pd.DataFrame(past); PFX = "sens_" if SENS else ""; pr.to_csv(HERE / f"{PFX}past_rebalances.csv", index=False, float_format="%.6g")
pd.concat(names_all).to_csv(HERE / f"{PFX}past_names.csv", index=False, float_format="%.6g")
pd.DataFrame(dropped, columns=["rebal", "ticker", "why"]).to_csv(HERE / f"{PFX}past_dropped.csv", index=False)
if SENS: say("SENSITIVITY RUN (not graded): corporate-action filter off")
say("PAST REBALANCES (Model L, continuing names; spreads in percentage points, BUY10 minus SELL10 mean price return)")
show = pr[["rebal", "names", "E_pct", "corr_exp_act", "same_sign", "pre_exp", "post_exp", "pre_act", "post_act", "adds", "deletes"]].copy()
for c in ["pre_exp", "post_exp", "pre_act", "post_act"]: show[c] = show[c] * 100
say(show.round(3).to_string(index=False)); say(f"dropped name-rebalances: {len(dropped)} (past_dropped.csv)")
def grade(s, sign):
    n_ok = int((np.sign(s) == sign).sum()); med = float(np.median(s)) * 100
    if n_ok >= 7 and sign * med >= 1.0: lab = "TESTED, INFORMATIVE"
    elif max(n_ok, 8 - n_ok) <= 5 and abs(med) < 1.0: lab = "TESTED, NO EDGE"
    else: lab = "TOO FEW TO SAY"
    return n_ok, med, lab
for col, sign, nm in [("pre_exp", 1, "PRE expected"), ("post_exp", -1, "POST expected")]:
    n_ok, med, lab = grade(pr[col].values, sign); say(f"{nm}: {n_ok} of 8 in the stated direction; median {med:+.2f} pp; share positive {(pr[col] > 0).mean():.0%} -> {lab}")
for col in ["pre_act", "post_act"]:
    say(f"{col} (hindsight ceiling, not graded): median {np.median(pr[col]) * 100:+.2f} pp; positive {int((pr[col] > 0).sum())} of 8")
say(f"model check: corr(expected, actual) median {pr.corr_exp_act.median():.2f} (range {pr.corr_exp_act.min():.2f} to {pr.corr_exp_act.max():.2f}); same sign median {pr.same_sign.median():.0%}")

if SENS:
    (HERE / "OUTPUT_sens.txt").write_text("\n".join(out_lines) + "\n"); sys.exit(0)
# ---------------- current preview
fz = HERE / "PREVIEW_FROZEN.csv"
h = pd.read_excel(HERE / "source/holdings-daily-us-en-kre.xlsx", header=4, dtype=str).dropna(subset=["Identifier"])
hasof = str(pd.read_excel(HERE / "source/holdings-daily-us-en-kre.xlsx", header=None).iloc[2, 1]).replace("As of ", "")
h = h[h.Ticker.str.strip().ne("-")].copy(); h["Ticker"] = h.Ticker.str.strip(); h["Weight"] = h.Weight.astype(float); h["Shares Held"] = h["Shares Held"].astype(float)
last = max(px(t).index[-1] for t in h.Ticker if px(t) is not None)
P = qes[-1]; a = nport[nport.qe == P].set_index("ticker"); wP = a.valUSD / a.valUSD.sum()
LP = pd.Series({t: med_dv(t, P) if px(t) is not None else np.nan for t in a.index}); ok = LP.notna() & (LP > 0); k = fit(wP[ok].values, LP[ok].values)
cur = h.set_index("Ticker"); cur = cur[[px(t) is not None for t in cur.index]].copy()
cur["L"] = [med_dv(t, last) for t in cur.index]; cur["adv"] = [adv20(t, last) for t in cur.index]; cur["close"] = [close(t, last) for t in cur.index]
miss = cur[cur.L.isna() | cur.adv.isna() | cur.close.isna()].index.tolist(); cur = cur.drop(miss)
cur["w_now"] = cur.Weight / cur.Weight.sum()
tg, E, note = targets(k, cur.L.values); cur["target"] = tg; cur["exp"] = cur.target - cur.w_now
tna = nav.TNA.iloc[-1]; tna_d = nav.index[-1].date()
cur["exp_usd"] = cur.exp * tna; cur["exp_shares"] = cur.exp_usd / cur.close; cur["exp_days"] = cur.exp_usd / cur.adv
prev = pd.DataFrame({"ticker": cur.index, "holdings_asof": hasof, "shares_held_asof": cur["Shares Held"].values, "w_now_pct": cur.w_now.values * 100,
                     "target_pct": cur.target.values * 100, "exp_pct": cur.exp.values * 100, "exp_usd": cur.exp_usd.values, "exp_shares": cur.exp_shares.values,
                     "adv20_usd": cur.adv.values, "exp_days": cur.exp_days.values, "close": cur.close.values, "liq_asof": last.date(), "tna_usd": tna, "tna_asof": tna_d})
prev = prev.sort_values("exp_days", ascending=False)
if fz.exists(): say(f"{fz.name} exists: NOT overwritten (frozen)")
else: prev.to_csv(fz, index=False, float_format="%.6g"); say(f"wrote {fz.name}")
say(f"\nPREVIEW 12/18/2026: holdings as of {hasof}; liquidity to {last.date()}; k, E fitted on N-PORT {P.date()}; E = {E * 100:.3f}% {note}; net assets ${tna / 1e9:.3f}B ({tna_d}); names {len(cur)}; dropped (no data): {', '.join(miss) or 'none'}")
say(f"names at the uncapped weight E: {(cur.target >= E - 1e-12).sum()}; liquidity-capped: {(cur.target < E - 1e-12).sum()}")
say(f"gross expected two-way trade: ${cur.exp_usd.abs().sum() / 2 / 1e6:,.0f}M one side")
cols = ["ticker", "w_now_pct", "target_pct", "exp_pct", "exp_usd", "exp_shares", "exp_days"]
f = lambda d: d[cols].assign(exp_usd=lambda x: (x.exp_usd / 1e6).round(2), exp_shares=lambda x: x.exp_shares.round(-2)).round(3).to_string(index=False)
say("TEN LARGEST EXPECTED BUYS (days of 20-session average dollar volume):"); say(f(prev.head(10)))
say("TEN LARGEST EXPECTED SELLS:"); say(f(prev.tail(10).iloc[::-1]))
(HERE / "OUTPUT.txt").write_text("\n".join(out_lines) + "\n")
