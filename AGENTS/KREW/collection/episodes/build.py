#!/usr/bin/env python3
"""SET 3A episode ledger, by the rule in collection/QUESTIONS.md § 3A and the EPISODES.tsv header (commit 11512196fe, before the table).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/episodes/build.py   (rewrites the data rows under the fixed header; Event column kept from events_at_low.tsv if present)"""
import pathlib, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists()); C = ROOT / "AGENTS/KREW/collection"
k = pd.read_csv(C / "prices/KRE.csv", index_col=0, parse_dates=True).Close.astype(float); k = k[~k.index.duplicated(keep="last")]
raw = pd.read_csv(C / "2026-12-02_price-history/source/yahoo_daily_full.csv", header=[0, 1], index_col=0, parse_dates=True)["Adj Close"]
src2 = C / "studies/2026-12-02_SET2C/source"
spy = pd.concat([raw.SPY.dropna(), pd.read_csv(src2 / "yahoo_SPY.csv", index_col=0, parse_dates=True)["Adj Close"].loc["2026-12-02":]])
kbwb = raw.KBWB.dropna()
fred = lambda s: pd.read_csv(src2 / f"fred_{s}.csv", index_col=0, parse_dates=True, na_values=".").iloc[:, 0].astype(float).dropna()
d2, d10 = fred("DGS2"), fred("DGS10"); curve = (d10 - d2).dropna()
shares = pd.read_csv(C / "2026-12-02_flows-history/shares_daily_with_5s_change.csv", index_col=0, parse_dates=True).shares
# breadth (12/01 membership applied backwards), as in studies/2026-12-02_Q2
h = pd.read_csv(C / "2026-12-02_holdings/holdings_2026-12-01.csv", dtype=str); P = C / "relationships/2026-12-02/constituents"; cl = {}
for t in h.Ticker.dropna():
    f = P / f"{t}.csv"
    if t != "-" and f.exists():
        s = pd.read_csv(f, index_col=0, parse_dates=True).Close.astype(float).dropna()
        if len(s): cl[t] = s[~s.index.duplicated(keep="last")]
M = pd.DataFrame(cl).reindex(k.index); avg = M.rolling(50, min_periods=50).mean(); ok = avg.notna() & M.notna()
nm = ok.sum(axis=1); breadth = ((M > avg) & ok).sum(axis=1) / nm * 100; breadth = breadth.where(nm >= 100)
asof = lambda s, d: s.loc[:d].iloc[-1] if len(s.loc[:d]) else np.nan
def ret(s, a, b):
    if a < s.index[0]: return np.nan
    return (asof(s, b) / asof(s, a) - 1) * 100
# zigzag, A1 rule unchanged
v = k.values; idx = k.index; rows = []; hi = lo = 0; mode = "up"
for i in range(1, len(v)):
    if mode == "up":
        if v[i] > v[hi]: hi = i
        elif v[i] <= v[hi] * 0.9: mode = "down"; lo = i
    else:
        if v[i] < v[lo]: lo = i
        elif v[i] >= v[lo] * 1.1: rows.append((hi, lo, i)); mode = "up"; hi = i
if mode == "down": rows.append((hi, lo, None))
fw = lambda i, n: round((v[i + n] / v[i] - 1) * 100, 2) if i + n < len(v) else np.nan
dk = pd.Series(v, idx).pct_change(); dy = d10.diff()
out = []
for n, (h_, l_, end) in enumerate(rows, 1):
    trig = h_ + int(np.argmax(v[h_:] <= v[h_] * 0.9)); after = v[l_:]; rec = np.flatnonzero(after >= v[h_])
    a, b = idx[h_], idx[l_]; spyr = ret(spy, a, b)
    cls = "MARKET-WIDE" if spyr <= -10 else ("BANK-LED" if spyr > -5 else "MIXED")
    w = pd.DataFrame({"k": dk.loc[a:b], "y": dy.reindex(idx).loc[a:b]}).dropna(); c10 = w.k.corr(w.y) if len(w) >= 10 else np.nan
    br = breadth.iloc[l_] if pd.notna(breadth.iloc[l_]) else np.nan
    out.append({"EP": f"EP-KRW-{n:02d}", "High_Date": a.date(), "High": round(v[h_], 2), "Trigger_Date": idx[trig].date(), "Low_Date": b.date(), "Low": round(v[l_], 2),
        "Depth_pct": round((v[l_] / v[h_] - 1) * 100, 2), "Sessions_Down": l_ - h_, "Rally_End_Date": idx[end].date() if end else "OPEN",
        "Recovery_Date": idx[l_ + rec[0]].date() if len(rec) else "NOT REGAINED", "Sessions_To_Recover": int(rec[0]) if len(rec) else "",
        "Class": cls, "SPY_pct": round(spyr, 2), "KBWB_pct": round(ret(kbwb, a, b), 2) if a >= kbwb.index[0] else "", "dDGS2_bp": round((asof(d2, b) - asof(d2, a)) * 100),
        "dDGS10_bp": round((asof(d10, b) - asof(d10, a)) * 100), "dCurve_bp": round((asof(curve, b) - asof(curve, a)) * 100), "Corr_KRE_d10Y": round(c10, 2),
        "Shares_pct": round(ret(shares, a, b), 2), "Breadth_At_Low_pct": round(br, 1) if pd.notna(br) else "",
        "Fwd21_Low": fw(l_, 21), "Fwd63_Low": fw(l_, 63), "Fwd126_Low": fw(l_, 126), "Fwd21_Trig": fw(trig, 21), "Fwd63_Trig": fw(trig, 63), "Fwd126_Trig": fw(trig, 126)})
T = pd.DataFrame(out)
ev = D / "events_at_low.tsv"
EV = pd.read_csv(ev, sep="\t", index_col=0) if ev.exists() else pd.DataFrame(columns=["Event", "Event_Date", "Source", "Status"])
T["Event_At_Low"] = T.EP.map({e: (f"{r.Event} ({r.Event_Date}; {r.Source})" if r.Status == "SOURCED" else r.Status) for e, r in EV.iterrows()}).fillna("NOT SEARCHED")
T["Notes"] = np.where(T.Breadth_At_Low_pct != "", "breadth survivorship-biased (12/01 membership)", "")
T.loc[T.Rally_End_Date == "OPEN", "Notes"] += "; OPEN: low provisional, forward returns incomplete"
hdr = [l for l in (D / "EPISODES.tsv").read_text().splitlines() if l.startswith("#")]
(D / "EPISODES.tsv").write_text("\n".join(hdr) + "\n" + T.to_csv(sep="\t", index=False))
# summaries
done = T[T.Rally_End_Date != "OPEN"]
base = {n: np.nanmedian([(v[i + n] / v[i] - 1) * 100 for i in range(len(v) - n)]) for n in (21, 63, 126)}
def summ(g, lab):
    s = f"{lab}: n={len(g)}"
    for c in ("Fwd21_Trig", "Fwd63_Trig", "Fwd126_Trig", "Fwd63_Low"):
        x = pd.to_numeric(g[c], errors="coerce").dropna(); s += f" | {c} median {x.median():+.2f} (n {len(x)}, up {(x > 0).mean()*100:.0f}%)" if len(x) else ""
    return s
res = [f"episodes {len(T)} ({len(done)} complete, 1 open); classes: " + T.Class.value_counts().to_dict().__repr__(),
       f"BASELINE every day: median 21 {base[21]:+.2f}%, 63 {base[63]:+.2f}%, 126 {base[126]:+.2f}%"]
for c in ("BANK-LED", "MIXED", "MARKET-WIDE"): res.append(summ(done[done.Class == c], c))
res.append(summ(done, "ALL (pooled, for reference only)"))
cur = T.iloc[-1]
S = done[(done.Depth_pct <= -10) & (done.Depth_pct > -20) & (done.Class != "MARKET-WIDE") & (done.Corr_KRE_d10Y < 0)]
S4 = S[pd.to_numeric(S.Breadth_At_Low_pct, errors="coerce") <= 20]
res += [f"PRESENT {cur.EP}: high {cur.High_Date} {cur.High}, low so far {cur.Low_Date} {cur.Low} ({cur.Depth_pct}%), class {cur.Class} (SPY {cur.SPY_pct}%), corr KRE-d10Y {cur.Corr_KRE_d10Y}, breadth at low {cur.Breadth_At_Low_pct}, dDGS10 {cur.dDGS10_bp} bp, dDGS2 {cur.dDGS2_bp} bp",
        summ(S, "SIMILAR S1+S2+S3"), "  " + ", ".join(f"{r.EP} {r.Low_Date} ({r.Depth_pct}%, {r.Class})" for r in S.itertuples()),
        summ(S4, "SIMILAR + S4 breadth<=20% (2016-03 on only)"), "  " + ", ".join(f"{r.EP} {r.Low_Date}" for r in S4.itertuples())]
(D / "RESULT.txt").write_text("\n".join(res) + "\n"); print("\n".join(res))
