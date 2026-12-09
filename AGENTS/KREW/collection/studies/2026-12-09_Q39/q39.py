"""Q39 (QUESTIONS.md, 09733a6cd0): is December different for KRE's share count, 2012-2025?"""
import pathlib, numpy as np, pandas as pd
from scipy import stats
H = pathlib.Path(__file__).resolve().parent; C = H.parents[1]; out = []
def say(s=""): print(s); out.append(s)
nh = pd.read_excel(C / "studies" / "2026-12-09_Q35" / "source" / "navhist_kre.xlsx", header=3).iloc[:, :4]; nh.columns = ["Date","NAV","Shares","TNA"]
nh["Date"] = pd.to_datetime(nh.Date, format="%d-%b-%Y", errors="coerce")
for c in ("NAV","Shares","TNA"): nh[c] = pd.to_numeric(nh[c].astype(str).str.replace(",", ""), errors="coerce")
nh = nh.dropna().set_index("Date").sort_index()
if nh.loc["2014-10-07","Shares"] == 39302585: nh.loc["2014-10-07","Shares"] = round(nh.loc["2014-10-07","TNA"] / nh.loc["2014-10-07","NAV"])
s = nh.Shares.loc["2011-12-01":"2026-01-10"]
# order date = the session before the count's date (Q34)
order = pd.Series(s.index[:-1], index=s.index[1:])
chg = pd.Series(np.log(s.values[1:] / s.values[:-1]), index=order.values)   # daily change keyed by order date
lvl = pd.Series(s.values[1:], index=order.values)                          # count after that order date's flows
chg, lvl = chg.loc["2012-01-03":"2025-12-31"], lvl.loc["2011-12-01":"2025-12-31"]
mon = lvl.groupby(lvl.index.to_period("M")).last()
mchg = np.log(mon / mon.shift(1)).loc["2012-01":"2025-12"].dropna()
dec = mchg[mchg.index.month == 12]; oth = mchg[mchg.index.month != 12]
t1 = stats.ttest_ind(dec, oth, equal_var=False)
say(f"(1) monthly log change: December n {len(dec)} mean {dec.mean()*100:+.2f}% (median {dec.median()*100:+.2f}%), other months n {len(oth)} mean {oth.mean()*100:+.2f}%; "
    f"difference {(dec.mean()-oth.mean())*100:+.2f} pts, Welch t {t1.statistic:+.2f}")
bym = mchg.groupby(mchg.index.month).mean() * 100
say("    mean by month: " + "  ".join(f"{m}:{v:+.1f}" for m, v in bym.items()) + f"   (December rank {int(bym.rank().loc[12])} of 12, 1 = lowest)")
halves = {}
for a, b in (("2012","2018"), ("2019","2025")):
    d = dec[(dec.index.year >= int(a)) & (dec.index.year <= int(b))]; o = oth[(oth.index.year >= int(a)) & (oth.index.year <= int(b))]
    halves[a] = d.mean() - o.mean(); say(f"    half {a}-{b}: December {d.mean()*100:+.2f}% vs others {o.mean()*100:+.2f}% (diff {halves[a]*100:+.2f})")
say("    each December: " + "  ".join(f"{p.year}:{v*100:+.1f}" for p, v in dec.items()))
big = chg <= np.log(0.97); isdec = chg.index.month == 12
tab = [[int((big & isdec).sum()), int((~big & isdec).sum())], [int((big & ~isdec).sum()), int((~big & ~isdec).sum())]]
p2 = stats.fisher_exact(tab).pvalue
say(f"(2) one-day falls of 3% or more: December {tab[0][0]} of {sum(tab[0])} sessions ({tab[0][0]/sum(tab[0])*100:.1f}%), other {tab[1][0]} of {sum(tab[1])} ({tab[1][0]/sum(tab[1])*100:.1f}%); Fisher p {p2:.3f}")
fw = chg.groupby([chg.index.year, chg.index.month]).cumcount() < 5
first = chg[fw & isdec]; rest = chg[~(fw & isdec)]
t3 = stats.ttest_ind(first, rest, equal_var=False)
say(f"(3) first 5 sessions of December: n {len(first)} mean {first.mean()*100:+.3f}%/day vs other sessions {rest.mean()*100:+.3f}%/day; Welch t {t3.statistic:+.2f}")
jan = mchg[mchg.index.month == 1]; pairs = [(dec.loc[p], jan.loc[p + 1]) for p in dec.index if (p + 1) in jan.index]
if pairs:
    d_, j_ = map(np.array, zip(*pairs)); rho = stats.spearmanr(d_, j_)
    say(f"(4) December vs following January: {len(pairs)} pairs, Spearman {rho.statistic:+.2f} (p {rho.pvalue:.2f}); January mean after a falling December {j_[d_<0].mean()*100:+.2f}% (n {int((d_<0).sum())}), after a rising one {j_[d_>=0].mean()*100:+.2f}% (n {int((d_>=0).sum())})")
same = all(np.sign(v) == np.sign(dec.mean()-oth.mean()) and abs(v) >= abs(dec.mean()-oth.mean())/2 for v in halves.values())
if abs(t1.statistic) >= 3 and same: lab = "DECEMBER IS DIFFERENT"
elif abs(t1.statistic) < 2 and p2 > 0.05: lab = "NOT DIFFERENT"
else: lab = "TOO FEW TO SAY"
say("LABEL: " + lab)
(H / "RESULT.txt").write_text("\n".join(out) + "\n"); mchg.to_frame("log_change").to_csv(H / "monthly.csv")
