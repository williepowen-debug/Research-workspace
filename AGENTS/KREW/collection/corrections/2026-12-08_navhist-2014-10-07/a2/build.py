#!/usr/bin/env python3
"""KREW A2: KRE shares outstanding, full history (State Street official), five-session moves and what NAV did next.
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/2026-12-02_flows-history/build.py  (offline; reads the saved workbook)"""
import pathlib, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent
NAV = D.parents[2] / "refresh_2026-12-02" / "source" / "kre_navhist.xlsx"
df = pd.read_excel(NAV, header=3); df["Date"] = pd.to_datetime(df["Date"], format="%d-%b-%Y", errors="coerce")
df = df.dropna(subset=["Date"]).set_index("Date").sort_index()[["NAV", "Shares Outstanding", "Total Net Assets"]]
df = df[df["Shares Outstanding"] > 0]
assert df.loc["2014-10-07","Shares Outstanding"] == 39302585; df.loc["2014-10-07","Shares Outstanding"] = round(df.loc["2014-10-07","Total Net Assets"] / df.loc["2014-10-07","NAV"])   # CORRECTION 2026-12-08 (see ../README.md)
s, n = df["Shares Outstanding"], df["NAV"]
out = [f"rows {len(df)} {df.index[0].date()}..{df.index[-1].date()}; shares min {s.min():,.0f} ({s.idxmin().date()}), max {s.max():,.0f} ({s.idxmax().date()})"]
# floor: early fund had tiny share counts, so percentage moves are not comparable; base sample = shares >= 5M
base = s >= 5_000_000
out.append(f"comparable sample (shares >= 5M): from {s[base].index[0].date()}, {base.sum()} rows")
r5 = s.pct_change(5) * 100
r5b = r5[base & base.shift(5, fill_value=False)].dropna()
pct = lambda x: round((r5b < x).mean() * 100, 2)
cur = r5.loc["2026-11-20"]
out.append(f"5-session share change to 2026-11-20 {cur:.2f}%: percentile {pct(cur)} of {len(r5b)} five-session windows; rank {int((r5b < cur).sum()) + 1} most negative")
q = r5b.quantile([.001, .01, .05, .5, .95, .99, .999]).round(2).to_dict(); out.append(f"five-session change quantiles {q}")
# episodes: five-session moves past +/-15%, de-duplicated (keep the most extreme in each 10-session cluster)
ev = r5b[r5b.abs() >= 15]
eps = []; last = None
for d, v in ev.items():
    if last is not None and (s.index.get_loc(d) - s.index.get_loc(last[0])) <= 10 and np.sign(v) == np.sign(last[1]):
        if abs(v) > abs(last[1]): eps[-1] = (d, v); last = (d, v)
        continue
    eps.append((d, v)); last = (d, v)
rows = []
for d, v in eps:
    i = s.index.get_loc(d)
    f = lambda h: round((n.iloc[i + h] / n.iloc[i] - 1) * 100, 2) if i + h < len(n) else None
    rows.append(dict(date=d.date().isoformat(), shares_5s_pct=round(v, 2), shares=int(s.iloc[i]), nav=round(n.iloc[i], 2),
        nav_prior_5s_pct=round((n.iloc[i] / n.iloc[i - 5] - 1) * 100, 2), nav_next_5s_pct=f(5), nav_next_21s_pct=f(21), nav_next_63s_pct=f(63),
        shares_next_5s_pct=(round((s.iloc[i + 5] / s.iloc[i] - 1) * 100, 2) if i + 5 < len(s) else None)))
E = pd.DataFrame(rows); E.to_csv(D / "five_session_moves_past_15pct.csv", index=False)
out.append(f"five-session moves past +/-15% (clustered within 10 sessions): {len(E)} episodes, {int((E.shares_5s_pct<0).sum())} down, {int((E.shares_5s_pct>0).sum())} up")
for side, m in (("down", E.shares_5s_pct < 0), ("up", E.shares_5s_pct > 0)):
    sub = E[m]
    out.append(f"  {side}: NAV next 21 sessions median {sub.nav_next_21s_pct.median()}%, share positive {round((sub.nav_next_21s_pct>0).mean()*100,1)}% (n={sub.nav_next_21s_pct.notna().sum()}); shares next 5 sessions median {sub.shares_next_5s_pct.median()}%")
# unconditional NAV 21-session forward for comparison
fw = (n.shift(-21) / n - 1).loc[base].dropna() * 100
out.append(f"  unconditional NAV next 21 sessions (same sample): median {fw.median():.2f}%, share positive {(fw>0).mean()*100:.1f}%")
# annual table
ye = df.resample("YE").last(); ye["shares_chg_pct"] = (ye["Shares Outstanding"].pct_change() * 100).round(2); ye["nav_chg_pct"] = (ye.NAV.pct_change() * 100).round(2)
ye.to_csv(D / "year_end_table.csv")
pd.DataFrame({"shares": s, "r5_pct": r5.round(3)}).to_csv(D / "shares_daily_with_5s_change.csv")
(D / "SUMMARY.txt").write_text("\n".join(out) + "\n"); print("\n".join(out)); print(E.to_string())
