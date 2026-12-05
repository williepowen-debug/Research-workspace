"""Q18 (defined in collection/QUESTIONS.md, commit eb18951353, before this run): does SMH/QQQ chip state
predict which side QQQ leaves a 20-session close range, beyond zero-drift distance odds?"""
import numpy as np, pandas as pd
from pathlib import Path
from scipy.stats import fisher_exact
A1 = Path(__file__).resolve().parents[2] / "2026-12-02_A1_price-history" / "sources"
q = pd.read_csv(A1 / "yahoo_QQQ.csv", index_col=0, parse_dates=True)["Adj Close"]
s = pd.read_csv(A1 / "yahoo_SMH.csv", index_col=0, parse_dates=True)["Adj Close"]
df = pd.concat({"q": q, "s": s}, axis=1).dropna()
c = df.q.values; dates = df.index
r = (df.s / df.q); sma50 = r.rolling(50).mean().values; ch20 = (r / r.shift(20) - 1).values; r = r.values
lo_d, hi_d = pd.Timestamp("2004-01-01"), pd.Timestamp("2026-09-30")
H, W = 63, 20
rows, t, n = [], W - 1, len(c)
while t < n:
    d = dates[t]
    if d > hi_d: break
    if d < lo_d or np.isnan(sma50[t]) or np.isnan(ch20[t]): t += 1; continue
    win = c[t - W + 1:t + 1]; U, L, S = win.max(), win.min(), c[t]
    if not (0.04 <= U / L - 1 <= 0.15 and S >= L * 1.01 and S <= U / 1.01): t += 1; continue
    if t + H >= n: break
    out, end = "NONE", t + H
    for j in range(t + 1, t + H + 1):
        if c[j] > U: out, end = "UP", j; break
        if c[j] < L: out, end = "DOWN", j; break
    state = ("LAGGING" if r[t] < sma50[t] and ch20[t] < 0 else
             "LEADING" if r[t] > sma50[t] and ch20[t] > 0 else "MIXED")
    rows.append(dict(date=d.date(), S=S, U=U, L=L, width=U / L - 1, p_down=np.log(U / S) / np.log(U / L),
                     state=state, out=out, days=end - t))
    t = end + 1
ep = pd.DataFrame(rows)
def arm(e, name):
    x = e[e.out != "NONE"]; dn, up = (x.out == "DOWN").sum(), (x.out == "UP").sum()
    share = dn / (dn + up) if dn + up else np.nan; base = x.p_down.mean()
    return dict(arm=name, episodes=len(e), exits=dn + up, down=dn, up=up, none=(e.out == "NONE").sum(),
                down_share=round(share, 3), mean_p_down=round(base, 3), excess=round(share - base, 3),
                median_days=float(x.days.median()) if len(x) else np.nan)
def table(e, label):
    t_ = pd.DataFrame([arm(e, "ALL")] + [arm(e[e.state == k], k) for k in ("LAGGING", "LEADING", "MIXED")])
    print(f"\n== {label} ==\n" + t_.to_string(index=False)); return t_.set_index("arm")
T = table(ep, "PRIMARY 2004-01..2026-09 box days")
lag, lead, allx = T.loc["LAGGING"], T.loc["LEADING"], T.loc["ALL"]
gap = lag.excess - lead.excess
p = fisher_exact([[lag.down, lag.up], [lead.down, lead.up]])[1]
if lag.exits < 20 or lead.exits < 20: verdict = f"TOO FEW TO SAY (LAGGING {lag.exits}, LEADING {lead.exits} exits)"
elif gap >= 0.15 and lag.excess > allx.excess: verdict = "TESTED, INFORMATIVE"
elif gap <= -0.15: verdict = "INFORMATIVE-REVERSED"
else: verdict = "TESTED, NO EDGE"
print(f"\nLAGGING excess {lag.excess:+.3f} minus LEADING excess {lead.excess:+.3f} = gap {gap:+.3f} (rule: >= +0.15, each >= 20 exits, LAGGING excess > ALL {allx.excess:+.3f})")
print(f"Fisher exact p (DOWN/UP, LAGGING vs LEADING) = {p:.3f}  [not part of the rule]")
print("VERDICT:", verdict)
for a, b in (("2004-01-01", "2012-12-31"), ("2013-01-01", "2026-09-30")):
    m = (pd.to_datetime(ep.date) >= a) & (pd.to_datetime(ep.date) <= b); table(ep[m], f"SECONDARY {a[:4]}-{b[:4]} (descriptive)")
print("\nEpisodes:"); print(ep.round(3).to_string(index=False))
t = n - 1; win = c[t - W + 1:t + 1]
print(f"\nLast A1 day {dates[t].date()} (not scored): U {win.max():.2f} L {win.min():.2f} S {c[t]:.2f} width {win.max()/win.min()-1:.3f} "
      f"ratio vs 50d {'below' if r[t] < sma50[t] else 'above'}, 20d change {ch20[t]:+.3f}")
