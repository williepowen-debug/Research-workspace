#!/usr/bin/env python3
"""SET 3B event-day table. Definitions: README.md § Definitions (committed before this script's first run).
Run from repo root: .venv/bin/python -I AGENTS/QUBE/collection/events/build.py"""
import pathlib
import numpy as np, pandas as pd

H = pathlib.Path(__file__).resolve().parent; Q = H.parents[1]
px = pd.read_csv(Q / "collection/studies/2026-12-02_SET2C_relationships/sources/yahoo_adjusted_closes.csv",
                 index_col=0, parse_dates=True)["QQQ"].dropna()
r = (px.pct_change() * 100).dropna(); r = r[(r.index >= "2015-01-02") & (r.index <= "2026-12-02")]
ev = pd.read_csv(H / "sources/event_dates.tsv", sep="\t", dtype=str)
ev["rs"] = pd.to_datetime(ev.reaction_session, errors="coerce")
bad = ev[ev.rs.isna()]
ev = ev.dropna(subset=["rs"])
classes = ["payrolls", "cpi", "fomc", "earn_AAPL", "earn_NVDA", "earn_MSFT", "earn_AMZN", "earn_MU"]
evdays = set(ev.rs)
base = r[~r.index.isin(evdays)]
rng = np.random.default_rng(20261202)
out, rows, day_rows = [], [], []
def say(s=""):
    print(s); out.append(str(s))
say(f"QQQ reaction-session returns {r.index[0].date()}..{r.index[-1].date()}; baseline (no event) days {len(base)}: "
    f"median |move| {base.abs().median():.2f}%, up {100*(base>0).mean():.0f}%")
if len(bad): say(f"rows without a usable reaction_session (excluded): {len(bad)}")
for c in classes:
    e = ev[ev["class"] == c]
    days = r[r.index.isin(set(e.rs))]
    if len(days) == 0:
        say(f"{c}: no reaction sessions in window"); continue
    med = days.abs().median()
    draws = np.array([np.median(np.abs(rng.choice(base.values, size=len(days), replace=False))) for _ in range(10000)])
    p = (draws >= med).mean()
    top = days.reindex(days.abs().sort_values(ascending=False).index[:3])
    conf = e[e.rs.isin(days.index)].confirmed.value_counts().to_dict()
    rows.append(dict(event_class=c, n=len(days), median_abs_pct=round(med, 2), share_up_pct=round(100 * (days > 0).mean(), 0),
                     perm_p_larger=round(p, 4), moves_more=("YES" if p < 0.05 else "no"),
                     largest_3=", ".join(f"{d.date()} {v:+.2f}%" for d, v in top.items()), confirmation=str(conf)))
    for d, v in days.items():
        day_rows.append(dict(event_class=c, reaction_session=d.date(), qqq_ret_pct=round(v, 3)))
rows.append(dict(event_class="baseline (no event)", n=len(base), median_abs_pct=round(base.abs().median(), 2),
                 share_up_pct=round(100 * (base > 0).mean(), 0), perm_p_larger=np.nan, moves_more="",
                 largest_3=", ".join(f"{d.date()} {v:+.2f}%" for d, v in base.reindex(base.abs().sort_values(ascending=False).index[:3]).items()),
                 confirmation=""))
T = pd.DataFrame(rows); T.to_csv(H / "EVENT_DAYS_SUMMARY.tsv", sep="\t", index=False)
pd.DataFrame(day_rows).to_csv(H / "EVENT_DAYS.tsv", sep="\t", index=False)
say(T.drop(columns=["confirmation"]).to_string(index=False))
say(f"Classes tested: {len(classes)}; at p<0.05 about {0.05*len(classes):.1f} false positives are expected.")
up = ev[(ev.rs > pd.Timestamp("2026-12-02"))].sort_values("rs")
say("\nUpcoming (from the dates file):")
for _, x in up.groupby("class").head(1).iterrows():
    say(f"  {x['class']}: release {x['date']} {x['time_et']}, reaction session {x['reaction_session']} [{x['confirmed']}]")
(H / "result.txt").write_text("\n".join(out) + "\n")
