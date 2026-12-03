#!/usr/bin/env python3
"""SET 4C liquidity, by the rule in collection/QUESTIONS.md § 4C (commit 00a192c0d6, before the table).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/liquidity/build.py"""
import pathlib, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists()); C = ROOT / "AGENTS/KREW/collection"
k = pd.read_csv(C / "prices/KRE.csv", index_col=0, parse_dates=True); k = k[~k.index.duplicated(keep="last")]
x = pd.read_excel(C / "refresh_2026-12-02/source/kre_navhist.xlsx", header=3).iloc[:, :4]; x.columns = ["Date", "NAV", "Shares", "TNA"]
x["Date"] = pd.to_datetime(x.Date, format="%d-%b-%Y", errors="coerce"); x = x.dropna(subset=["Date"]).set_index("Date").sort_index().astype(float)
d = k[["Close", "Volume"]].join(x, how="inner"); d = d[(d.Volume > 0) & (d.NAV > 0)]
d["DollarVol_M"] = d.Close * d.Volume / 1e6; d["Prem_pct"] = (d.Close / d.NAV - 1) * 100; d["Turnover_pct"] = d.Volume / d.Shares * 100
d.round(4).to_csv(D / "liquidity_daily.csv")
yr = d.groupby(d.index.year).agg(dollar_vol_median_M=("DollarVol_M", "median"), turnover_median_pct=("Turnover_pct", "median"), prem_median_pct=("Prem_pct", "median"),
     prem_abs_p95_pct=("Prem_pct", lambda s: s.abs().quantile(.95)), prem_min_pct=("Prem_pct", "min"), prem_max_pct=("Prem_pct", "max"), days=("Close", "size")).round(3)
yr.to_csv(D / "liquidity_by_year.csv")
E = pd.read_csv(C / "episodes/EPISODES.tsv", sep="\t", comment="#")
def at(dates):
    s = d.Prem_pct.reindex(pd.to_datetime(dates)).dropna(); return s
trig, low = at(E.Trigger_Date), at(E.Low_Date)
w23 = d.loc["2023-03-01":"2023-03-31"]; now = d.iloc[-21:]
def win(w, lab): return (f"{lab} ({w.index[0].date()} to {w.index[-1].date()}, {len(w)} sessions): dollar volume median ${w.DollarVol_M.median():,.0f}M (max ${w.DollarVol_M.max():,.0f}M); "
                         f"turnover median {w.Turnover_pct.median():.1f}% of shares a day; premium median {w.Prem_pct.median():+.3f}%, range {w.Prem_pct.min():+.3f}% to {w.Prem_pct.max():+.3f}%; shares {w.Shares.iloc[0]/1e6:.1f}M to {w.Shares.iloc[-1]/1e6:.1f}M")
out = [f"common sessions {d.index[0].date()} to {d.index[-1].date()} ({len(d)}); Yahoo unadjusted close and volume, State Street NAV and shares",
       "by year:\n" + yr.to_string(),
       f"\npremium/discount, all days: median {d.Prem_pct.median():+.3f}%, |prem| 95th pct {d.Prem_pct.abs().quantile(.95):.3f}%, 99th {d.Prem_pct.abs().quantile(.99):.3f}%",
       f"on episode TRIGGER days (n {len(trig)}): median {trig.median():+.3f}%, |prem| median {trig.abs().median():.3f}% (all days {d.Prem_pct.abs().median():.3f}%); worst {trig.min():+.3f}%",
       f"on episode LOW days (n {len(low)}): median {low.median():+.3f}%, |prem| median {low.abs().median():.3f}%; worst {low.min():+.3f}%",
       f"annualised turnover, 2026 to date: {d.loc['2026'].Turnover_pct.mean()*252/100:.0f}x shares outstanding (mean daily {d.loc['2026'].Turnover_pct.mean():.1f}%)",
       win(w23, "MARCH 2023"), win(now, "LAST 21 SESSIONS"),
       "dollar volume trend: 21-session median now ${:,.0f}M vs 252-session median ${:,.0f}M".format(d.DollarVol_M.iloc[-21:].median(), d.DollarVol_M.iloc[-252:].median())]
(D / "RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
