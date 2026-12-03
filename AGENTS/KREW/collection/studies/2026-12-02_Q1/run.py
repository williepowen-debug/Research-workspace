#!/usr/bin/env python3
"""KREW Q1, run exactly as defined in collection/QUESTIONS.md at commit 5ac027a5a5 (definitions committed 2026-12-02 21:39 ET, before this run).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-02_Q1/run.py"""
import pathlib, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists()); C = ROOT / "AGENTS/KREW/collection"
raw = pd.read_csv(C / "2026-12-02_price-history/source/yahoo_daily_full.csv", header=[0, 1], index_col=0, parse_dates=True)
c = raw["Close"]["KRE"].dropna(); a = raw["Adj Close"][["KRE", "KBWB"]]
r = a.pct_change(); corr21 = r.KRE.rolling(21).corr(r.KBWB).reindex(c.index)
hi252 = c.shift(1).rolling(252).max(); lo20 = c.rolling(20).min()
depth = c <= hi252 * 0.88; press = c <= lo20 * 1.03; coup = corr21 >= 0.85
si = pd.read_csv(C / "2026-12-02_short-interest/short_interest_vs_shares.csv", index_col=0, parse_dates=True)["si_pct_of_shares"]
# lagged short interest: latest settlement date at least 10 sessions before the day
pos = np.arange(len(c)); lagdate = pd.Series(c.index[np.maximum(pos - 10, 0)], index=c.index)
si_lag = pd.Series(si.reindex(si.index.union(c.index)).ffill().reindex(lagdate.values).values, index=c.index)
si_lag[lagdate < si.index[0]] = np.nan
H = (21, 63); last_ok = len(c) - 1 - 63
def fwd(i, h):
    w = c.iloc[i + 1:i + h + 1]; base = c.iloc[i]
    return (c.iloc[i + h] / base - 1) * 100, bool((w <= base * 0.95).any()), bool((w >= base * 1.05).any())
def episodes(mask):
    idx = [i for i in np.flatnonzero(mask.values) if i <= last_ok]; ep = []; nxt = -1
    for i in idx:
        if i >= nxt: ep.append(i); nxt = i + 21  # first qualifying day, then nothing for 20 sessions
    return idx, ep
def summarize(name, mask, start):
    m = mask & (c.index >= pd.Timestamp(start)); days, ep = episodes(m); row = {"arm": name, "from": start, "days": len(days), "episodes": len(ep)}
    for h in H:
        res = [fwd(i, h) for i in ep]
        if res:
            ret = np.array([x[0] for x in res]); row[f"ret{h}_median"] = round(float(np.median(ret)), 2); row[f"ret{h}_mean"] = round(float(ret.mean()), 2)
            row[f"fall5_{h}_pct"] = round(100 * np.mean([x[1] for x in res]), 1); row[f"rise5_{h}_pct"] = round(100 * np.mean([x[2] for x in res]), 1)
    return row, [c.index[i].date().isoformat() for i in ep]
def drift(start):
    ids = [i for i in range(len(c)) if c.index[i] >= pd.Timestamp(start) and i <= last_ok]; row = {"arm": "DRIFT (every day, not de-clustered)", "from": start, "days": len(ids), "episodes": len(ids)}
    for h in H:
        res = [fwd(i, h) for i in ids]; ret = np.array([x[0] for x in res])
        row[f"ret{h}_median"] = round(float(np.median(ret)), 2); row[f"ret{h}_mean"] = round(float(ret.mean()), 2)
        row[f"fall5_{h}_pct"] = round(100 * np.mean([x[1] for x in res]), 1); row[f"rise5_{h}_pct"] = round(100 * np.mean([x[2] for x in res]), 1)
    return row
S = "2018-01-02"; L = "2011-10-24"
arms = [("SITUATION (a)(b)(c)(d)", depth & press & (si_lag >= 100) & coup, S), ("SI-LOW (a)(b)(d), SI<100", depth & press & (si_lag < 100) & coup, S),
        ("DEPTH-COUPLED (a)(b)(d)", depth & press & coup, S), ("DEPTH (a)(b)", depth & press, S), ("DEPTH-COUPLED-LONG (a)(b)(d)", depth & press & coup, L)]
rows, eps = [], {}
for n, m, s in arms:
    row, e = summarize(n, m.fillna(False), s); rows.append(row); eps[n] = e
rows.append(drift(S)); rows.append(drift(L))
T = pd.DataFrame(rows); T.to_csv(D / "results.csv", index=False)
out = [f"KRE bars through {c.index[-1].date()}; last eligible situation day {c.index[last_ok].date()}", T.to_string(index=False), ""]
for n, e in eps.items(): out.append(f"{n} episode dates: {', '.join(e)}")
today = c.index[-1]; out.append(f"today's state ({today.date()}): depth {bool(depth[today])}, pressing {bool(press[today])}, lagged SI {si_lag[today]}%, corr21 {corr21[today]:.3f}")
s1, s2 = rows[0], rows[1]
if s1["episodes"] >= 8 and s2["episodes"] >= 8 and "fall5_63_pct" in s1 and "fall5_63_pct" in s2:
    diff = s1["fall5_63_pct"] - s2["fall5_63_pct"]; verdict = "TESTED, INFORMATIVE" if abs(diff) >= 15 else "TESTED, NO EDGE"; out.append(f"pre-stated reading: 63-session further-fall difference {diff:+.1f} points -> {verdict}")
else: out.append(f"pre-stated reading: TOO FEW TO SAY (situation episodes {s1['episodes']}, SI-LOW episodes {s2['episodes']}; need 8 each)")
(D / "RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
