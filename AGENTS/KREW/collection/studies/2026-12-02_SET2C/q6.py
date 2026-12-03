#!/usr/bin/env python3
"""Q6 as defined in collection/QUESTIONS.md (commit a12af1b1f7). Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-02_SET2C/q6.py"""
import pathlib, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists()); SRC = D / "source"
def fred(s):
    f = pd.read_csv(SRC / f"fred_{s}.csv", index_col=0, parse_dates=True, na_values="."); return f.iloc[:, 0].astype(float)
old = pd.read_csv(ROOT / "AGENTS/VIOLET/workbook/hy_oas_fred.csv", comment="#", parse_dates=[0], na_values=".", index_col=0).iloc[:, 0].astype(float)
new = fred("BAMLH0A0HYM2"); ov = old.index.intersection(new.index); ov = ov[old.loc[ov].notna() & new.loc[ov].notna()]
diff = (old.loc[ov] - new.loc[ov]).abs().max()
if diff > 1e-9: raise SystemExit(f"STOP: HY OAS overlap disagrees ({len(ov)} days, max abs diff {diff})")
hy = pd.concat([old[old.index < new.index[0]], new]).dropna()
kre = pd.read_csv(SRC / "yahoo_KRE.csv", index_col=0, parse_dates=True)["Adj Close"]; iwn = pd.read_csv(SRC / "yahoo_IWN.csv", index_col=0, parse_dates=True)["Adj Close"]
d2 = fred("DGS2").dropna(); d10 = fred("DGS10").dropna(); usd = fred("DTWEXBGS").dropna()
X = pd.DataFrame({"KRE": kre.pct_change() * 100, "dDGS2_bp": d2.diff() * 100, "d2s10s_bp": (d10 - d2).dropna().diff() * 100, "dHYOAS_bp": hy.diff() * 100,
                  "USD_pct": usd.pct_change() * 100, "IWN_pct": iwn.pct_change() * 100})
# changes are taken on each series' own observation dates first; then an inner join on dates (a FRED holiday gap makes a 2-day change: kept, noted)
X = X.dropna().loc["2015-01-01":]
rows = []
for col in X.columns[1:]:
    for y, g in X.groupby(X.index.year):
        c = g.KRE.corr(g[col]); b = np.polyfit(g[col], g.KRE, 1)[0]; rows.append({"series": col, "year": y, "n": len(g), "corr": round(c, 3), "beta_KRE_per_unit": round(b, 4)})
    c = X.KRE.corr(X[col]); rows.append({"series": col, "year": "2015-2026", "n": len(X), "corr": round(c, 3), "beta_KRE_per_unit": round(np.polyfit(X[col], X.KRE, 1)[0], 4)})
T = pd.DataFrame(rows); T.to_csv(D / "q6_macro.csv", index=False)
out = [f"Q6: common dates {X.index[0].date()} to {X.index[-1].date()} ({len(X)} days); HY OAS overlap check {len(ov)} days, max diff {diff}; KRE and IWN Yahoo, rest FRED"]
for col in X.columns[1:]:
    s = T[(T.series == col) & (T.year != "2015-2026")]; full = T[(T.series == col) & (T.year == "2015-2026")].iloc[0]
    pos = (s["corr"] > 0).sum(); neg = (s["corr"] < 0).sum(); same = max(pos, neg); big = (s["corr"].abs() >= 0.15).sum()
    lab = "STABLE -> TESTED, INFORMATIVE (as a co-movement, not a forecast)" if same >= 10 and big >= 9 else "REGIME-BOUND -> TESTED, NO EDGE (as a standing relationship)"
    out.append(f"\n{col}: full {full['corr']:+.3f} (beta {full.beta_KRE_per_unit:+.4f}); same sign {same}/12 ({'+' if pos>=neg else '-'}), |corr|>=0.15 in {big}/12 -> {lab}")
    out.append("  by year: " + " ".join(f"{int(r.year)}:{r.corr:+.2f}(n{r.n})" for r in s.itertuples()))
(D / "q6_RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
