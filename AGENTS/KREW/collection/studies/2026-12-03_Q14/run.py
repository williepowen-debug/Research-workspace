#!/usr/bin/env python3
"""Q14 (QUESTIONS.md, commit 5334301bf9, before any outcome): KRE around JPMorgan earnings vs SPY."""
import pathlib, pandas as pd, numpy as np
HERE = pathlib.Path(__file__).resolve().parent; C = HERE.parents[1]
def ret(t):
    p = pd.read_csv(C / f"volatility/source/{t}_ohlc.csv", parse_dates=["Date"]).set_index("Date").sort_index()
    return (p.Close + p.Dividends) / p.Close.shift(1) - 1
d = pd.DataFrame({"k": ret("KRE"), "s": ret("SPY")}).dropna(); d = d[(d.index >= "2015-01-02") & (d.index <= "2026-12-02")]
d["rel"] = (d.k - d.s) * 100
ev = pd.read_csv(C / "events/EVENT_DATES.tsv", sep="\t"); ev = ev[(ev["class"] == "JPM_EARN") & (ev.confirmed == "CONFIRMED")]
days = pd.to_datetime(ev.session_date).tolist(); idx = d.index; pos = {x: i for i, x in enumerate(idx)}
def win(i, a, b):
    if i + a < 0 or i + b >= len(d): return np.nan, np.nan
    w = d.iloc[i + a:i + b + 1]; return w.rel.sum(), ((1 + w.k).prod() - 1) * 100
rows = []
for x in days:
    i = pos.get(x)
    if i is None: print("not a session in the data:", x.date()); continue
    o = dict(day=x.date(), period="TEST" if x.year <= 2020 else "HOLDOUT")
    for name, (a, b) in dict(PRE=(-5, -1), DAY=(0, 0), POST=(1, 5), POST10=(1, 10)).items():
        o[f"{name}_rel"], o[f"{name}_kre"] = win(i, a, b)
    rows.append(o)
E = pd.DataFrame(rows); E.to_csv(HERE / "events.csv", index=False)
evi = set(pos[x] for x in days if x in pos)
def drift(L):
    out = []
    for st in range(0, len(d) - L + 1, L):
        if any(j in evi for j in range(st, st + L)): continue
        w = d.iloc[st:st + L]; out.append(dict(start=idx[st].date(), period="TEST" if idx[st].year <= 2020 else "HOLDOUT", rel=w.rel.sum(), kre=((1 + w.k).prod() - 1) * 100))
    return pd.DataFrame(out)
D5, D10 = drift(5), drift(10); D5.to_csv(HERE / "drift5.csv", index=False); D10.to_csv(HERE / "drift10.csv", index=False)
print(f"{len(E)} JPMorgan earnings sessions {E.day.min()} to {E.day.max()}; drift windows: {len(D5)} five-session, {len(D10)} ten-session (none containing an earnings day)")
tab = []
for per in ("TEST", "HOLDOUT", "ALL"):
    e = E if per == "ALL" else E[E.period == per]; d5 = D5 if per == "ALL" else D5[D5.period == per]; d10 = D10 if per == "ALL" else D10[D10.period == per]
    tab.append(dict(period=per, n=len(e), PRE=e.PRE_rel.median(), DAY=e.DAY_rel.median(), POST=e.POST_rel.median(), POST10=e.POST10_rel.median(),
                    POST_pos=f"{int((e.POST_rel>0).sum())}/{e.POST_rel.notna().sum()}", drift5=d5.rel.median(), drift10=d10.rel.median(), n_d5=len(d5)))
T = pd.DataFrame(tab); print("KRE minus SPY, medians in points:"); print(T.round(2).to_string(index=False))
t, h = T.set_index("period").loc["TEST"], T.set_index("period").loc["HOLDOUT"]
dT, dH = t.POST - t.drift5, h.POST - h.drift5
lab = "TESTED, INFORMATIVE" if (abs(dT) >= 1 and np.sign(dH) == np.sign(dT) and abs(dH) >= abs(dT) / 2) else "TESTED, NO EDGE"
print(f"\nGRADED: POST (+1 to +5) KRE-minus-SPY median minus DRIFT: TEST {dT:+.2f} pts (n {int(t.n)}), HOLDOUT {dH:+.2f} (n {int(h.n)}) -> {lab}")
print(f"KRE's own return, medians: PRE {E.PRE_kre.median():+.2f}%, DAY {E.DAY_kre.median():+.2f}%, POST {E.POST_kre.median():+.2f}%, POST10 {E.POST10_kre.median():+.2f}%; drift 5-session {D5.kre.median():+.2f}%")
print("\nJanuary events:"); print(E[pd.to_datetime(E.day).dt.month == 1][["day", "PRE_rel", "DAY_rel", "POST_rel", "POST10_rel"]].round(2).to_string(index=False))
