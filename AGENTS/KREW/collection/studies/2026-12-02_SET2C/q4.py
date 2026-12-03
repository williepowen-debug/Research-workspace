#!/usr/bin/env python3
"""Q4 as defined in collection/QUESTIONS.md (commit a12af1b1f7). Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-02_SET2C/q4.py"""
import pathlib, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists()); C = ROOT / "AGENTS/KREW/collection"
k = pd.read_csv(C / "prices/KRE.csv", index_col=0, parse_dates=True).Close.astype(float); k = k[~k.index.duplicated(keep="last")]
h = pd.read_csv(C / "2026-12-02_holdings/holdings_2026-12-01.csv", dtype={"Ticker": str}); h = h[h.Ticker.notna() & (h.Ticker != "-")]
P = C / "relationships/2026-12-02/constituents"; cl = {}
for t in h.Ticker:
    f = P / f"{t}.csv"
    if f.exists():
        s = pd.read_csv(f, index_col=0, parse_dates=True).Close.astype(float).dropna()
        if len(s): cl[t] = s[~s.index.duplicated(keep="last")]
M = pd.DataFrame(cl).reindex(k.index); W = h.set_index("Ticker").Weight.astype(float)
last = M.dropna(how="all").index[-1]; k = k.loc[:last]; M = M.loc[:last]
rk = k.pct_change(); rm = M.pct_change(fill_method=None)
rows = []
for t in M.columns:
    w = rm[t].iloc[-63:]; x = rk.iloc[-63:]; ok = w.notna() & x.notna()
    beta = np.polyfit(x[ok], w[ok], 1)[0] if ok.sum() >= 40 else np.nan; corr = w[ok].corr(x[ok]) if ok.sum() >= 40 else np.nan
    r21 = M[t].iloc[-1] / M[t].iloc[-22] - 1 if pd.notna(M[t].iloc[-22]) else np.nan; r63 = M[t].iloc[-1] / M[t].iloc[-64] - 1 if pd.notna(M[t].iloc[-64]) else np.nan
    rows.append({"ticker": t, "weight_1201": W[t], "beta63": round(beta, 3), "corr63": round(corr, 3), "ret21_pct": round(r21 * 100, 2), "ret63_pct": round(r63 * 100, 2),
                 "contrib21_pp": round(W[t] * r21, 3), "contrib63_pp": round(W[t] * r63, 3), "n63": int(ok.sum())})
R = pd.DataFrame(rows)
kr21 = (k.iloc[-1] / k.iloc[-22] - 1) * 100; kr63 = (k.iloc[-1] / k.iloc[-64] - 1) * 100
# lead / lag at KRE breaks of a prior 63-session low
kb = k < k.shift(1).rolling(63).min(); mb = M < M.shift(1).rolling(63, min_periods=63).min()
start = M.notna().sum(axis=1).ge(100).idxmax(); start = k.index[k.index.get_loc(start) + 63]
ev = []; nxt = -1
for i in np.flatnonzero(kb.values):
    if k.index[i] >= start and i >= nxt: ev.append(i); nxt = i + 21
L = []
for t in M.columns:
    hist = M[t].notna().cumsum(); offs = []
    for i in ev:
        if hist.iloc[i] < 64: continue
        lo, hi = max(0, i - 10), min(len(k) - 1, i + 10); w = mb[t].iloc[lo:hi + 1].values
        j = np.flatnonzero(w); offs.append(int(lo + j[0] - i) if len(j) else None)
    o = [x for x in offs if x is not None]
    L.append({"ticker": t, "events": len(offs), "LEAD": sum(x <= -1 for x in o), "SAME": sum(x == 0 for x in o), "LAG": sum(x >= 1 for x in o),
              "NONE": sum(x is None for x in offs), "median_offset": float(np.median(o)) if o else np.nan})
LL = pd.DataFrame(L); LL["lead_share"] = (LL.LEAD / LL.events).round(3); LL["lag_share"] = (LL.LAG / LL.events).round(3)
R = R.merge(LL, on="ticker"); R.to_csv(D / "q4_holdings.csv", index=False)
lead10 = LL[LL.events >= 10].sort_values(["LEAD", "median_offset", "NONE"], ascending=[False, True, True]).head(10)
lag10 = LL[LL.events >= 10].sort_values(["LAG", "median_offset", "NONE"], ascending=[False, False, True]).head(10)
def chance(T):
    from scipy.stats import binom
    p = T.lead_share.median(); n = int(T.events.median()); res = []
    for kk in (13, 15):
        res.append(f"names with LEAD >= {kk}: observed {(T.LEAD >= kk).sum()}, expected by chance {len(T) * binom.sf(kk - 1, n, p):.1f} (binomial, p = {p:.3f}, n = {n}, names treated as independent)")
    return "; ".join(res)
out = [f"Q4 as of {last.date()}; members with files {M.shape[1]}; KRE events (breaks of prior 63-session low, de-clustered 20 sessions) from {start.date()}: {len(ev)}",
       "event dates: " + ", ".join(k.index[i].date().isoformat() for i in ev),
       f"63-session beta to KRE: median {R.beta63.median():.2f} (IQR {R.beta63.quantile(.25):.2f}-{R.beta63.quantile(.75):.2f}); correlation median {R.corr63.median():.2f} (IQR {R.corr63.quantile(.25):.2f}-{R.corr63.quantile(.75):.2f})",
       f"contribution check: sum of weight x return 21 sessions {R.contrib21_pp.sum():+.2f} pp vs KRE {kr21:+.2f}%; 63 sessions {R.contrib63_pp.sum():+.2f} pp vs KRE {kr63:+.2f}% (unadjusted closes both sides)",
       "largest negative contributions, 21 sessions:\n" + R.nsmallest(10, "contrib21_pp")[["ticker", "weight_1201", "ret21_pct", "contrib21_pp"]].to_string(index=False),
       "largest negative contributions, 63 sessions:\n" + R.nsmallest(10, "contrib63_pp")[["ticker", "weight_1201", "ret63_pct", "contrib63_pp"]].to_string(index=False),
       "largest positive contributions, 63 sessions:\n" + R.nlargest(5, "contrib63_pp")[["ticker", "weight_1201", "ret63_pct", "contrib63_pp"]].to_string(index=False),
       "lowest 63-session correlation to KRE:\n" + R.nsmallest(8, "corr63")[["ticker", "weight_1201", "beta63", "corr63"]].to_string(index=False),
       f"reference: median LEAD share across members (10+ events) {LL[LL.events>=10].lead_share.median():.3f}; median LAG share {LL[LL.events>=10].lag_share.median():.3f}; median NONE share {(LL[LL.events>=10].NONE/LL[LL.events>=10].events).median():.3f}",
       "ten that most often LEAD (10+ events):\n" + lead10.to_string(index=False), "ten that most often LAG (10+ events):\n" + lag10.to_string(index=False),
       "POST-HOC CHANCE CHECK (added after the first run, not in the definition): " + chance(LL[LL.events >= 10]),
       "LABEL: SEEN for every name (descriptive; not a forecast test). Survivorship: 12/01 membership applied backwards; unadjusted closes; one vendor."]
(D / "q4_RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
