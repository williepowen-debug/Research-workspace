#!/usr/bin/env python3
"""Second source for the 'longest since launch' check: State Street NAV history workbook saved by the 12/14 routine
(routine/2026-12-14/source/kre_navhist.xlsx). NAV is a price basis (no dividend add-back); runs touching an ex-date are flagged
from prices/KRE.csv Dividends. Also POST-HOC (added after reading the 8+ run outcomes, labelled so): lowest TR-index close
within 20 sessions after each 8+ run's last close."""
import pathlib, pandas as pd, numpy as np
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists())
nav = pd.read_excel(ROOT / "AGENTS/KREW/collection/routine/2026-12-14/source/kre_navhist.xlsx", header=3)
nav["Date"] = pd.to_datetime(nav["Date"], format="%d-%b-%Y", errors="coerce")
nav = nav.dropna(subset=["Date"]).set_index("Date").sort_index()["NAV"].astype(float); nav = nav[nav > 0]
nav = nav[~nav.index.duplicated(keep="last")]
k = pd.read_csv(ROOT / "AGENTS/KREW/collection/prices/KRE.csv", index_col=0, parse_dates=True)
exd = set(k.index[k.Dividends.fillna(0) > 0])
ch = nav.diff(); runs = []; cur = []
for d, v in ch.items():
    if v < 0: cur.append(d)
    else:
        if len(cur) >= 7: runs.append(cur)
        cur = []
if len(cur) >= 7: runs.append(cur)
out = [f"NAV {nav.index[0].date()}..{nav.index[-1].date()} n {len(nav)}; last NAV {nav.iloc[-1]} on {nav.index[-1].date()}"]
for r in sorted(runs, key=len, reverse=True):
    ex = [str(d.date()) for d in r if d in exd]
    out.append(f"NAV run {len(r)}: {r[0].date()}..{r[-1].date()}  ex-dates inside: {ex or 'none'}")
k["tr"] = (k.Close + k.Dividends.fillna(0)) / k.Close.shift() - 1; idx = (1 + k.tr.fillna(0)).cumprod()
for last in ("2007-10-19", "2016-01-11", "2018-10-02", "2022-04-08"):
    j = idx.index.get_loc(pd.Timestamp(last)); w = idx.iloc[j + 1:j + 21]
    out.append(f"POST-HOC {last}: lowest close within 20 sessions {(w.min()/idx.iloc[j]-1)*100:+.2f}% on {w.idxmin().date()}")
txt = "\n".join(out); print(txt); (D / "OUTPUT_nav_check.txt").write_text(txt + "\n")
