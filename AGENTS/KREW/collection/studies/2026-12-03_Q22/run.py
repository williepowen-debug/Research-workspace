#!/usr/bin/env python3
"""Q22 by the rule in collection/QUESTIONS.md § Q22 (d520b9a5ad, 18:10:28 ET); flags fixed first (flags.csv, d0d3fe692a, 18:11:58 ET).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-03_Q22/run.py"""
import pathlib, datetime, numpy as np, pandas as pd, yfinance as yf
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists()); SRC = D / "source"
F = pd.read_csv(D / "flags.csv", dtype={"cik": str})
tick = F.ticker.tolist()
m = pd.read_csv(ROOT / "AGENTS/DEWEY/output/2026-10-22_bank-legacy-technology_kre-tech-map.tsv", sep="\t", dtype=str)
def sup(v):  # mechanical reading of DEWEY's core_vendor: the first vendor named
    v = (v or "").strip()
    if not v: return "UNCLASSIFIED"
    for k in ("FIS", "Fiserv", "Jack Henry"):
        if v.startswith(k): return k
    return "OTHER"
F["supplier"] = F.ticker.map(dict(zip(m.ticker, m.core_vendor.fillna("").map(sup)))).fillna("UNCLASSIFIED")
px_f = SRC / "yahoo_daily.csv"
if not px_f.exists():
    raw = yf.download(tick + ["KRE"], start="2022-01-01", end="2026-12-04", auto_adjust=False, actions=True, progress=False, group_by="column", threads=True)
    raw.to_csv(px_f)
raw = pd.read_csv(px_f, header=[0, 1], index_col=0, parse_dates=True)
C, DV = raw["Close"], raw["Dividends"].fillna(0) if "Dividends" in raw.columns.get_level_values(0) else 0 * raw["Close"]
R = ((C + DV) / C.shift(1) - 1) * 100  # dividend term on the ex-date
sh_f = SRC / "shares_outstanding.csv"
if not sh_f.exists():
    rows = []
    for t in tick:
        try: rows.append((t, yf.Ticker(t).fast_info.get("shares")))
        except Exception: rows.append((t, np.nan))
    pd.DataFrame(rows, columns=["ticker", "shares"]).to_csv(sh_f, index=False)
SH = pd.read_csv(sh_f).set_index("ticker").shares
def wt(a, b):
    a, b = a.dropna(), b.dropna(); va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    return a.mean() - b.mean(), (a.mean() - b.mean()) / np.sqrt(va + vb), len(a), len(b)
def ols(y, x):
    ok = y.notna() & x.notna(); y, x = y[ok], x[ok]; n = len(y)
    b, a = np.polyfit(x, y, 1); e = y - a - b * x; se = np.sqrt((e @ e) / (n - 2) / ((x - x.mean()) @ (x - x.mean())))
    return b, b / se, n
def day(d, size=False):
    d = pd.Timestamp(d); i = R.index.get_loc(d); W = R.iloc[i - 250:i]
    kre = R.KRE.iloc[i]
    beta = W[tick].apply(lambda s: np.nan if s.notna().sum() < 200 else np.cov(s[s.notna() & W.KRE.notna()], W.KRE[s.notna() & W.KRE.notna()])[0, 1] / W.KRE[s.notna() & W.KRE.notna()].var())
    X = F.set_index("ticker").copy(); X["ret"] = R.loc[d, tick]; X["beta"] = beta; X["resid"] = X.ret - X.beta * kre
    if size: X["logsize"] = np.log(C.loc[R.index[i - 1], tick] * SH.reindex(tick))
    X = X[X.ret.notna() & X.beta.notna()]
    out = {"date": str(d.date()), "KRE": round(kre, 2), "n": len(X), "median": round(X.ret.median(), 2)}
    dif, t, na, nb = wt(X.resid[X.flag == 1], X.resid[X.flag == 0]); out["flag"] = (round(dif, 2), round(t, 2), na, nb)
    out["sup"] = {}
    for k in ("FIS", "Fiserv", "Jack Henry", "OTHER"):
        a = X.resid[X.supplier == k]
        if len(a) >= 2: dif, t, na, nb = wt(a, X.resid[(X.supplier != k) & (X.supplier != "UNCLASSIFIED")]); out["sup"][k] = (round(dif, 2), round(t, 2), na, nb)
    b, t, n = ols(X.ret, X.beta); out["beta_slope"] = (round(b, 2), round(t, 2), n)
    if size: b, t, n = ols(X.resid, X.logsize); out["size_slope"] = (round(b, 3), round(t, 2), n)
    return out, X
o, X = day("2026-12-03", size=True); X.round(4).to_csv(D / "cross_section_2026-12-03.csv")
lines = [f"run {datetime.datetime.now().astimezone():%Y-%m-%d %H:%M %Z}; Yahoo daily, 12/03 settled bar; supplier classes {X.supplier.value_counts().to_dict()}"]
def verdict(o):
    exp = (o["flag"][0] <= -1.0 and o["flag"][1] <= -3 and o["flag"][2] >= 5) or any(v[0] <= -0.75 and v[1] <= -3 and v[2] >= 10 for k, v in o["sup"].items() if k != "OTHER")
    bet = o["beta_slope"][1] <= -3
    return ("sorts by exposure" + (" AND by beta" if bet else "")) if exp else ("sorts by beta only" if bet else "sorts by nothing")
for oo in [o] + [day(d)[0] for d in ("2023-05-01", "2024-01-31", "2025-10-16")]:
    lines.append(f"{oo['date']}: KRE {oo['KRE']:+.2f}%, n {oo['n']}, median {oo['median']:+.2f}% | flagged minus rest residual {oo['flag'][0]:+.2f} pts (t {oo['flag'][1]:+.2f}; {oo['flag'][2]} vs {oo['flag'][3]}) | "
                 + " ".join(f"{k} {v[0]:+.2f} (t {v[1]:+.2f}, n {v[2]})" for k, v in oo["sup"].items()) + f" | beta slope {oo['beta_slope'][0]:+.2f} (t {oo['beta_slope'][1]:+.2f})"
                 + (f" | size slope {oo['size_slope'][0]:+.3f} per log unit (t {oo['size_slope'][1]:+.2f}, n {oo['size_slope'][2]})" if "size_slope" in oo else "") + f" -> {verdict(oo)}")
fl = X[X.flag == 1].sort_values("resid")[["ret", "beta", "resid", "phrases"]]
lines.append("12/03 flagged names: " + "; ".join(f"{t} {r.ret:+.2f} (beta {r.beta:.2f}, resid {r.resid:+.2f})" for t, r in fl.iterrows()))
lines.append("12/03 flagged without CUBI: " + "{:+.2f} pts (t {:+.2f})".format(*wt(X.resid[(X.flag == 1) & (X.index != 'CUBI')], X.resid[X.flag == 0])[:2]))
lines.append("12/03 most negative residuals: " + "; ".join(f"{t} {r.resid:+.2f}" for t, r in X.sort_values("resid").head(10).iterrows()))
(D / "RESULT.txt").write_text("\n".join(lines) + "\n"); print("\n".join(lines))
