#!/usr/bin/env python3
"""Q16, as defined in collection/QUESTIONS.md § Q16 (definition commit a5588b260e, before this run).
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-03_Q16_credit-only-older-rebounds/run.py
Spread: VIOLET's frozen copy (AGENTS/VIOLET/workbook/hy_oas_fred.csv, read-only) spliced with QUBE's saved live FRED copy."""
import pathlib, numpy as np, pandas as pd
from scipy.stats import fisher_exact
HERE = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in HERE.parents if (p / ".git").exists())
c = pd.read_csv(ROOT / "AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources/yahoo_NDX.csv", index_col=0, parse_dates=True)["Close"].dropna()
old = pd.read_csv(ROOT / "AGENTS/VIOLET/workbook/hy_oas_fred.csv", comment="#", index_col=0, parse_dates=True).iloc[:, 0].dropna()
new = pd.read_csv(ROOT / "AGENTS/QUBE/collection/studies/2026-12-02_SET2C_relationships/sources/fred_BAMLH0A0HYM2.csv", index_col=0, parse_dates=True).iloc[:, 0].dropna()
lines = []
def say(s=""): print(s); lines.append(s)
ov = pd.concat([old, new], axis=1, keys=["violet", "live"]).dropna()
say(f"Q16 run. Splice check: overlap {ov.index[0].date()}..{ov.index[-1].date()}, {len(ov)} days, max abs diff {(ov.violet-ov.live).abs().max():.3f} pct pts, days differing {(ov.violet!=ov.live).sum()}")
oas = pd.concat([old[old.index < new.index[0]], new]).sort_index()
oas = oas[~oas.index.duplicated()]
say(f"Spread spliced {oas.index[0].date()}..{oas.index[-1].date()} ({len(oas)} rows; VIOLET's frozen copy before {new.index[0].date()}, live FRED after)")
o = oas.reindex(c.index).ffill(limit=3)
d20 = (o - o.shift(20)) * 100
idx = c.index; v = c.values; n = len(c)
hi = c.shift(1).rolling(252).max(); lo20p = c.shift(1).rolling(20).min(); lo20i = c.rolling(20).min(); r20 = (c / c.shift(20) - 1) * 100
bub = (idx >= "1999-01-01") & (idx <= "2003-12-31")
sit = ((c <= 0.90 * hi) & (c >= 1.05 * lo20p) & d20.notna()).values & (idx >= "1997-12-01") & (idx <= "2026-09-01") & ~bub & (np.arange(n) + 63 < n)
E, last = [], -10**9
for i in np.where(sit)[0]:
    if i - last > 20: E.append(i); last = i
def decl(i): return bool((v[i + 1:i + 64] < lo20i.iloc[i]).any())
def rate(X): return (100 * np.mean([decl(i) for i in X]) if X else float("nan")), len(X), sum(decl(i) for i in X)
def show(nm, X):
    r, k, b = rate(X); say(f"  {nm:22s}: {b}/{k} broken = {r:.1f}%")
    return r, k, b
O = [i for i in E if r20.iloc[i] > 0]; Y = [i for i in E if r20.iloc[i] <= 0]
say(f"\nEpisodes {len(E)} ({idx[E[0]].date()}..{idx[E[-1]].date()}); OLDER {len(O)}, YOUNG {len(Y)}")
say("TEST (OLDER only):")
w = show("WIDENING (d20 > 0)", [i for i in O if d20.iloc[i] > 0]); nw = show("NARROWING (d20 <= 0)", [i for i in O if d20.iloc[i] <= 0]); a = show("ALL OLDER", O)
enough = w[1] >= 8 and nw[1] >= 8; gap = w[0] - nw[0]
verdict = "TOO FEW TO SAY" if not enough else ("TESTED, INFORMATIVE" if gap >= 15 and w[0] - a[0] >= 7.5 else "TESTED, NO EDGE")
p = fisher_exact([[w[2], w[1] - w[2]], [nw[2], nw[1] - nw[2]]]).pvalue if w[1] and nw[1] else float("nan")
say(f"Reading: WIDENING minus NARROWING {gap:+.1f} pts (need >= +15); n {w[1]} vs {nw[1]} (need >= 8); WIDENING minus ALL OLDER {w[0]-a[0]:+.1f} (need >= 7.5) => {verdict}; Fisher p {p:.3f}")
say("\nDescription: YOUNG episodes")
show("WIDENING", [i for i in Y if d20.iloc[i] > 0]); show("NARROWING", [i for i in Y if d20.iloc[i] <= 0])
say("Description: all episodes")
show("WIDENING", [i for i in E if d20.iloc[i] > 0]); show("NARROWING", [i for i in E if d20.iloc[i] <= 0])
say("\nEpisodes (date, age, r20, spread d20 bp, broken):")
for i in E:
    say(f"  {idx[i].date()} {'OLDER' if r20.iloc[i] > 0 else 'YOUNG'} r20 {r20.iloc[i]:+6.2f}% dOAS {d20.iloc[i]:+5.0f} bp {decl(i)}")
t = n - 1
tt = d20.last_valid_index()
say(f"\nToday: ^NDX {idx[t].date()} r20 {r20.iloc[t]:+.2f}%; spread 20-session change {d20.loc[tt]:+.0f} bp as of {tt.date()} (spread last {o.loc[tt]:.2f}%)")
(HERE / "result.txt").write_text("\n".join(lines) + "\n")
