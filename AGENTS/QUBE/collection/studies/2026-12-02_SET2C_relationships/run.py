#!/usr/bin/env python3
"""SET 2C run on saved sources (definitions: collection/QUESTIONS.md Q4-Q6, commit 2a9c51e745, written before this run).
Run from repo root: .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-02_SET2C_relationships/run.py"""
import pathlib
import numpy as np, pandas as pd

HERE = pathlib.Path(__file__).resolve().parent; SRC = HERE / "sources"; ROOT = HERE.parents[4]
out = []
def say(s=""):
    print(s); out.append(str(s))

px = pd.read_csv(SRC / "yahoo_adjusted_closes.csv", index_col=0, parse_dates=True)
q = px["QQQ"].dropna(); px = px.loc[q.index]          # align on QQQ trading days (drops BTC weekend/UTC-ahead rows)
END = q.index.max(); say(f"SET 2C run; QQQ last date {END.date()}; sources pulled {(SRC/'universe.txt').read_text().splitlines()[0]}")
U = (SRC / "universe.txt").read_text().splitlines()
top10 = U[1].split()[1:]; semis = U[2].split()[1:]; names = list(dict.fromkeys(top10 + semis))
r = px.pct_change()

# ---------------- Q4 ----------------
say("\n=== Q4 single names vs QQQ (as of %s) ===" % END.date())
h = pd.read_csv(ROOT / "AGENTS/QUBE/collection/2026-12-02_A2_holdings/holdings_nport.csv"); h = h[h.symbol.notna()]
sh = h.groupby("symbol").balance.sum()                    # N-PORT 9/30 shares
HP = pd.read_csv(SRC / "yahoo_holdings_adjusted_1y.csv", index_col=0, parse_dates=True)   # every A2 holding (fetch_holdings.py)
HP.columns = [c.replace("-", ".") if c.replace("-", ".") in sh.index else c for c in HP.columns]
eq = [s for s in sh.index if s in HP.columns]
def contrib(n):
    t0 = q.index[-1 - n]
    p0 = HP.loc[t0, eq].dropna(); w = sh[p0.index] * p0; w = w / w.sum()
    ret = HP.loc[END, p0.index] / p0 - 1
    c = (w * ret * 100)
    return c, (q.loc[END] / q.loc[t0] - 1) * 100, len(p0)
def bc(a, b):
    d = pd.concat([a, b], axis=1).dropna()
    if len(d) < 20: return np.nan, np.nan
    return np.polyfit(d.iloc[:, 1], d.iloc[:, 0], 1)[0], d.corr().iloc[0, 1]
c21, q21, m21 = contrib(21); c63, q63, m63 = contrib(63)
say(f"Contribution basis: VULCAN's current-share reconstruction; N-PORT 9/30 shares; equity-only weights over {m63} names with a Yahoo price at t0. Sum of contributions vs QQQ actual: 21s {c21.sum():+.2f} vs {q21:+.2f} pp; 63s {c63.sum():+.2f} vs {q63:+.2f} pp")
semi_set = set(semis)
say(f"Semiconductor group contribution: 21s {c21[[s for s in semis if s in c21]].sum():+.2f} pp, 63s {c63[[s for s in semis if s in c63]].sum():+.2f} pp; top-10 group: 21s {c21[[s for s in top10 if s in c21]].sum():+.2f}, 63s {c63[[s for s in top10 if s in c63]].sum():+.2f}")
rows = []
for s in names:
    b63, k63 = bc(r[s].iloc[-63:], r["QQQ"].iloc[-63:])
    yr = {y: bc(r[s][r.index.year == y], r["QQQ"][r.index.year == y]) for y in (2024, 2025, 2026)}
    rows.append(dict(name=s, group=("top10" if s in top10 else "") + ("+semi" if s in semi_set else ""),
                     beta63=b63, corr63=k63, **{f"beta{y}": yr[y][0] for y in yr}, **{f"corr{y}": yr[y][1] for y in yr},
                     contrib21_pp=c21.get(s, np.nan), contrib63_pp=c63.get(s, np.nan)))
t4 = pd.DataFrame(rows).set_index("name"); t4.round(3).to_csv(HERE / "Q4_names.csv")
say(t4.round(2).to_string())

# lead/lag at QQQ breaks
def breaks(s):
    low = s.rolling(63).min().shift(1)
    return s < low
qb = breaks(q); q04 = qb[qb.index >= "2004-01-02"]
ev, last = [], None
for d, v in q04.items():
    i = q.index.get_loc(d)
    if v and (last is None or i - last > 21): ev.append(d)
    if v: last = i
say(f"\nQQQ break events (close < prior-63-session low, >=21 sessions since the last one), 2004-01-02 to {END.date()}: n={len(ev)}")
say("  " + ", ".join(str(d.date()) for d in ev))
ll = []
for s in names:
    sb = breaks(px[s].dropna())
    for d in ev:
        i = q.index.get_loc(d)
        if i - 21 < 0 or i + 21 >= len(q.index): continue
        win = q.index[i - 21:i + 22]
        if px[s].loc[win[0]:win[-1]].isna().any() or px[s].loc[:win[0]].dropna().shape[0] < 64: continue
        hits = [j - 21 for j, dd in enumerate(win) if sb.get(dd, False)]
        ll.append(dict(name=s, event=d.date(), k=(hits[0] if hits else np.nan)))
LL = pd.DataFrame(ll); LL.to_csv(HERE / "Q4_leadlag_events.csv", index=False)
agg = LL.groupby("name").k.agg(events="size", led=lambda x: (x < 0).sum(), same=lambda x: (x == 0).sum(),
                                lagged=lambda x: (x > 0).sum(), none=lambda x: x.isna().sum(), median_k="median")
agg["led_share"] = agg.led / agg.events
agg = agg.sort_values("led_share", ascending=False); agg.to_csv(HERE / "Q4_leadlag_summary.csv")
say("Lead/lag per name (k = sessions from QQQ's break to the name's own 63-session-low break; window +/-21; complete windows only):")
say(agg.round(2).to_string())

# ---------------- Q5 ----------------
say("\n=== Q5 QQQ vs rates, dollar, credit, bitcoin, small caps ===")
def fred(i):
    f = pd.read_csv(SRC / f"fred_{i}.csv", index_col=0, parse_dates=True).iloc[:, 0]
    return pd.to_numeric(f, errors="coerce")
X = pd.DataFrame(index=q.index)
X["QQQ"] = r["QQQ"]
X["d10y_bp"] = fred("DGS10").reindex(q.index).diff() * 100
X["d2y_bp"] = fred("DGS2").reindex(q.index).diff() * 100
X["dollar_pct"] = fred("DTWEXBGS").reindex(q.index).pct_change(fill_method=None)
X["hy_oas_bp"] = fred("BAMLH0A0HYM2").reindex(q.index).diff() * 100
X["btc_pct"] = px["BTC-USD"].pct_change(fill_method=None)
X["iwm_pct"] = r["IWM"]
X = X[X.index >= "2010-01-01"]
res = []
for col in X.columns[1:]:
    d = X[["QQQ", col]].dropna()
    full = d.corr().iloc[0, 1]
    yrs = d.groupby(d.index.year).apply(lambda g: g.corr().iloc[0, 1] if len(g) > 20 else np.nan).dropna()
    same = (np.sign(yrs) == np.sign(full)).mean()
    cur = d.iloc[-63:].corr().iloc[0, 1]
    label = "STABLE" if same >= 0.8 and abs(full) >= 0.10 else "REGIME-BOUND"
    res.append(dict(series=col, span=f"{d.index.min().date()}..{d.index.max().date()}", n=len(d), full_corr=full,
                    years=len(yrs), share_same_sign=same, corr_63s_now=cur, label=label,
                    yearly=" ".join(f"{y}:{v:+.2f}" for y, v in yrs.items())))
R5 = pd.DataFrame(res).set_index("series"); R5.to_csv(HERE / "Q5_macro.csv")
say(R5.drop(columns="yearly").round(2).to_string())
for s, row in R5.iterrows(): say(f"  {s} yearly: {row.yearly}")
d = X[["QQQ", "d10y_bp"]].dropna()
rc = d.QQQ.rolling(63).corr(d.d10y_bp).dropna(); sg = np.sign(rc)
flips, cur_sign, start = [], sg.iloc[0], sg.index[0]
for i in range(1, len(sg)):
    if sg.iloc[i] != cur_sign and (sg.iloc[i:i + 10] == sg.iloc[i]).all():
        flips.append((sg.index[i].date(), "to +" if sg.iloc[i] > 0 else "to -", (sg.index[i] - start).days))
        cur_sign, start = sg.iloc[i], sg.index[i]
say(f"\n10-year: 63-session rolling correlation sign flips since {rc.index[0].date()} (held >=10 sessions): {len(flips)}")
say("  last 8: " + "; ".join(f"{a} {b} (prior regime {c} days)" for a, b, c in flips[-8:]))
say(f"  current sign {'+' if cur_sign > 0 else '-'} since {start.date()}; 63s corr now {rc.iloc[-1]:+.2f}")
pd.DataFrame(flips, columns=["date", "to", "prior_regime_days"]).to_csv(HERE / "Q5_10y_flips.csv", index=False)

# ---------------- Q6 ----------------
say("\n=== Q6 breadth at rebound points: repairs vs failures (2006-06 onward) ===")
hi = q.rolling(252).max().shift(1)
sect = r[["XLF", "XLI", "XLV", "XLP", "XLE", "XLU", "XLB", "XLY"]].mean(axis=1)
def chg(s, i, n=63): return (s.iloc[i] / s.iloc[i - n] - 1) * 100
qqew_q = px["QQEW"] / px["QQQ"]; rsp_s = px["RSP"] / px["SPY"]
sect_idx = (1 + sect.fillna(0)).cumprod()
eps, idx = [], q.index
i = idx.get_loc(idx[idx >= "2006-08-01"][0])
while i < len(idx):
    if not (q.iloc[i] <= 0.90 * hi.iloc[i]):
        i += 1; continue
    st = i; e = st + 1
    while e < len(idx) and not (q.iloc[e] > hi.iloc[e]): e += 1      # correction ends at the next new 252-session high close
    low, rb = q.iloc[st], None
    for j in range(st, e):
        low = min(low, q.iloc[j])
        if q.iloc[j] >= 1.08 * low and q.iloc[j] <= 0.95 * hi.iloc[j]:
            rb, low_at_rb = j, low; break
    if rb is not None:
        outcome, k = "OPEN", None
        for k in range(rb + 1, len(idx)):
            if q.iloc[k] < low_at_rb: outcome = "FAILURE"; break
            if q.iloc[k] > hi.iloc[k]: outcome = "REPAIR"; break
        eps.append(dict(correction_start=idx[st].date(), rebound_point=idx[rb].date(), low_at_rb=round(low_at_rb, 2),
                        outcome=outcome, outcome_date=(idx[k].date() if outcome != "OPEN" else None),
                        qqew_qqq_63=chg(qqew_q, rb), rsp_spy_63=chg(rsp_s, rb),
                        extech_minus_spy_63=chg(sect_idx, rb) - chg(px["SPY"], rb)))
    i = e + 1
E = pd.DataFrame(eps); E.round(2).to_csv(HERE / "Q6_episodes.csv", index=False)
say(E.round(2).to_string(index=False))
for col in ["qqew_qqq_63", "rsp_spy_63", "extech_minus_spy_63"]:
    a = E[E.outcome == "REPAIR"][col]; b = E[E.outcome == "FAILURE"][col]
    lab = ("TOO FEW TO SAY" if min(len(a), len(b)) < 5 else
           ("TESTED, INFORMATIVE" if abs(a.median() - b.median()) >= 2 else "TESTED, NO EDGE"))
    say(f"  {col}: REPAIR median {a.median():+.2f} (n={len(a)}) vs FAILURE median {b.median():+.2f} (n={len(b)}) -> {lab}")
n = len(q) - 1
say(f"  today ({END.date()}): qqew_qqq_63 {chg(qqew_q, n):+.2f}, rsp_spy_63 {chg(rsp_s, n):+.2f}, extech_minus_spy_63 {chg(sect_idx, n) - chg(px['SPY'], n):+.2f}")
(HERE / "result.txt").write_text("\n".join(out) + "\n")
