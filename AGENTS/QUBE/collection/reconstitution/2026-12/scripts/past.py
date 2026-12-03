"""4A past reconstitutions 2018-2025: returns of announced additions and removals around the December change, against QQQ.
Run from the repository root: .venv/bin/python -I AGENTS/QUBE/collection/reconstitution/2026-12/scripts/past.py
Windows (README § method 8): A = announcement-day close -> close before the effective open; B = that close -> close of the 10th session
from the effective date (effective day = session 1). Prices: Yahoo daily Close, dividend-adjusted (auto_adjust=True), one vendor.
Pre-stated reading (README § method 9): INFORMATIVE only if n >= 20 and share beating QQQ >= 65% or <= 35%.
"""
import pathlib
import pandas as pd, yfinance as yf
from math import comb

D = pathlib.Path(__file__).resolve().parents[1]
h = pd.read_csv(D / "sources/ndx_recon_history_2018-2025.tsv", sep="\t")
h["yticker"] = h.ticker.str.replace(".", "-", regex=False).str.strip()
ticks = sorted(set(h.yticker) | {"QQQ"})
px = yf.download(ticks, start="2018-11-01", end="2026-12-03", auto_adjust=True, progress=False)["Close"]
px.index = pd.to_datetime(px.index)
q = px["QQQ"].dropna()
days = q.index

def ret(s, a, b):
    s = s.dropna()
    if a not in s.index or b not in s.index: return float("nan")
    return (s[b] / s[a] - 1) * 100

rows = []
for _, r in h.iterrows():
    ann = pd.Timestamp(r.announce_date); eff = pd.Timestamp(r.effective_date)
    ia = days[days <= ann][-1]; ie_prev = days[days < eff][-1]
    i_eff = days.get_loc(days[days >= eff][0]); ib = days[i_eff + 9]
    s = px[r.yticker] if r.yticker in px else pd.Series(dtype=float)
    a = ret(s, ia, ie_prev); b = ret(s, ie_prev, ib)
    rows.append(dict(year=r.year, action=r.action, ticker=r.ticker, ann=ia.date(), eve=ie_prev.date(), d10=ib.date(),
                     A=a, A_qqq=ret(q, ia, ie_prev), B=b, B_qqq=ret(q, ie_prev, ib)))
t = pd.DataFrame(rows)
t["A_ex"] = t.A - t.A_qqq; t["B_ex"] = t.B - t.B_qqq
t.round(3).to_csv(D / "out/past_reconstitutions.csv", index=False)

def sign_p(k, n):  # two-sided exact sign test
    lo = min(k, n - k)
    return min(1.0, 2 * sum(comb(n, i) for i in range(lo + 1)) / 2 ** n)
print(f"names {len(t)}; missing from Yahoo (no window A price): {t.A.isna().sum()} -> {', '.join(t[t.A.isna()].ticker)}")
out = []
for act in ["ADD", "REMOVE"]:
    for w in ["A", "B"]:
        x = t[t.action == act][[w, w + "_ex"]].dropna()
        n = len(x); k = int((x[w + "_ex"] > 0).sum())
        share = k / n * 100 if n else float("nan")
        lab = ("TOO FEW TO SAY" if n < 20 else ("TESTED, INFORMATIVE" if share >= 65 or share <= 35 else "TESTED, NO EDGE"))
        out.append(dict(group=act, window=w, n=n, median_ret=x[w].median(), share_up=(x[w] > 0).mean() * 100,
                        median_vs_qqq=x[w + "_ex"].median(), share_beat_qqq=share, sign_p=sign_p(k, n), label=lab))
print(pd.DataFrame(out).round(2).to_string(index=False))
print("\nPer year, median name-minus-QQQ (pp), window A / window B:")
print(t.groupby(["year", "action"])[["A_ex", "B_ex"]].median().round(2).unstack().to_string())

# QQQ itself: announcement-to-eve windows against every window of the same length since 2018
qa = t.drop_duplicates("year")[["year", "A_qqq", "B_qqq"]]
L = [len(days[(days > pd.Timestamp(a)) & (days <= pd.Timestamp(e))]) for a, e in t.drop_duplicates("year")[["ann", "eve"]].values]
Lm = int(pd.Series(L).median())
allw = (q / q.shift(Lm) - 1).loc["2018-01-01":] * 100
print(f"\nQQQ over announcement -> eve ({Lm} sessions): per year {dict(zip(qa.year, qa.A_qqq.round(2)))}")
print(f"  median {qa.A_qqq.median():.2f}%, up {(qa.A_qqq > 0).sum()} of {len(qa)}; all {Lm}-session windows since 2018: median {allw.median():.2f}%, up {(allw > 0).mean()*100:.0f}% (n={allw.notna().sum()} overlapping)")
print(f"QQQ eve -> 10th session: median {qa.B_qqq.median():.2f}%, up {(qa.B_qqq > 0).sum()} of {len(qa)}")
