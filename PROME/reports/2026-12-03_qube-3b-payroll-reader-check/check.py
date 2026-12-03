"""PROME reader check of QUBE SET 3B (payroll days move QQQ more). Own code; QUBE's price file and date file.
Run from the repository root: .venv/bin/python PROME/reports/2026-12-03_qube-3b-payroll-reader-check/check.py"""
import numpy as np, pandas as pd
R = "AGENTS/QUBE/collection/"
px = pd.read_csv(R + "studies/2026-12-02_SET2C_relationships/sources/yahoo_adjusted_closes.csv", index_col=0, parse_dates=True)
ev = pd.read_csv(R + "events/sources/event_dates.tsv", sep="\t", dtype=str)
ev["reaction_session"] = pd.to_datetime(ev["reaction_session"])
W0, W1 = "2015-01-02", "2026-12-02"
rng = np.random.default_rng(7)  # PROME's own seed, not QUBE's

def rets(t):
    s = px[t].dropna()
    return (s / s.shift(1) - 1).mul(100)[W0:W1].dropna()

def perm_p(cls_abs, base_abs, n=20000):
    m = np.median(cls_abs); k = len(cls_abs)
    draws = np.array([np.median(rng.choice(base_abs, k, replace=False)) for _ in range(n)])
    return float((draws >= m).mean())

def line(label, c, b):
    print(f"{label}: class n {len(c)}, median abs {np.median(np.abs(c)):.2f}% | comparison n {len(b)}, median abs {np.median(np.abs(b)):.2f}% | ratio {np.median(np.abs(c))/np.median(np.abs(b)):.2f} | perm p {perm_p(np.abs(c), np.abs(b)):.4f}")

q = rets("QQQ")
all_event_days = set(ev["reaction_session"])
pay = sorted(set(ev.loc[ev["class"] == "payrolls", "reaction_session"]))
pay_in = [d for d in pay if d in q.index]
print(f"payroll rows in the date file {len(pay)}; inside the window with a QQQ return {len(pay_in)}; weekday counts {pd.Series([d.day_name() for d in pay_in]).value_counts().to_dict()}")
base = q[~q.index.isin(all_event_days)]
P = q[q.index.isin(pay_in)]
print("\n1. Reproduction (QUBE's definitions)")
line("QQQ payroll days vs no-event days", P.values, base.values)
print(f"   share up: payroll {100*(P>0).mean():.0f}%, baseline {100*(base>0).mean():.0f}%; mean abs: payroll {P.abs().mean():.2f}%, baseline {base.abs().mean():.2f}%")

print("\n2. Reader's counterexamples")
fri = base[base.index.dayofweek == 4]
line("a. Friday placebo: payroll FRIDAYS vs no-event Fridays", P[P.index.dayofweek == 4].values, fri.values)
first_wk = base[(base.index.day <= 10)]
line("b. early-month placebo: payroll days vs no-event days dated 1st to 10th", P.values, first_wk.values)
# c. volatility-scaled: each day's abs move over the prior 21-session median abs move (no look-ahead)
scale = q.abs().shift(1).rolling(21).median()
z = (q.abs() / scale).dropna()
zb = z[~z.index.isin(all_event_days)]; zp = z[z.index.isin(pay_in)]
print(f"c. volatility-scaled (abs move over the prior 21-session median abs move): payroll median {zp.median():.2f}, baseline median {zb.median():.2f}, perm p {perm_p(zp.values, zb.values):.4f}")
for a, b in (("2015", "2019"), ("2020", "2022"), ("2023", "2026")):
    line(f"d. sub-period {a} to {b}", P[a:b].values, base[a:b].values)
top3 = P.abs().sort_values().index[-3:]
line("e. payroll days without their three largest moves", P.drop(top3).values, base.values)
s = rets("SPY"); sb = s[~s.index.isin(all_event_days)]; sp = s[s.index.isin(pay_in)]
line("f. SPY, same days", sp.values, sb.values)
# g. the day AFTER payrolls (is it the release day, or the week?)
nxt = [q.index[q.index.get_loc(d) + 1] for d in pay_in if q.index.get_loc(d) + 1 < len(q)]
after = q[q.index.isin(nxt) & ~q.index.isin(all_event_days)]
line("g. the session after payrolls (no-event ones only)", after.values, base.values)
# h. size of a typical move, for scale: quartiles of the payroll-day abs move
print(f"h. payroll-day abs move quartiles: 25% {P.abs().quantile(.25):.2f}, 50% {P.abs().median():.2f}, 75% {P.abs().quantile(.75):.2f}; share of payroll days over 1%: {100*(P.abs()>1).mean():.0f}% vs baseline {100*(base.abs()>1).mean():.0f}%; over 2%: {100*(P.abs()>2).mean():.0f}% vs {100*(base.abs()>2).mean():.0f}%")
last12 = P[-12:]
print(f"i. the last 12 payroll days: median abs {last12.abs().median():.2f}%, up {int((last12>0).sum())} of 12; dates and moves: " + ", ".join(f"{d.date()} {v:+.2f}" for d, v in last12.items()))
