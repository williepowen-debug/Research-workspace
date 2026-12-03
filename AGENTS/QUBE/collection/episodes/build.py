#!/usr/bin/env python3
"""SET 3A episode ledger. Definitions: README.md § Definitions (commit d6df436997, before this script's first run).
Run from repo root: .venv/bin/python -I AGENTS/QUBE/collection/episodes/build.py
Inputs (saved, offline): A1 sources and derived drawdown tables; SET2C fred_DGS10.csv; events/sources/event_dates.tsv if present.
Prices: A1's Yahoo Close (unadjusted, as A1's drawdown table uses); dividends are not in the forward returns."""
import pathlib
import numpy as np, pandas as pd

HERE = pathlib.Path(__file__).resolve().parent; Q = HERE.parents[1]
A1 = Q / "collection/2026-12-02_A1_price-history"
def px(name):
    d = pd.read_csv(A1 / f"sources/yahoo_{name}.csv", index_col=0)
    d.index = pd.to_datetime(d.index, utc=True).tz_convert(None).normalize() if not isinstance(d.index, pd.DatetimeIndex) else d.index
    return d["Close"].astype(float)
qqq, ndx, smh, qqew = px("QQQ"), px("NDX"), px("SMH"), px("QQEW")
d10 = pd.read_csv(Q / "collection/studies/2026-12-02_SET2C_relationships/sources/fred_DGS10.csv", index_col=0, parse_dates=True).iloc[:, 0]
d10 = pd.to_numeric(d10, errors="coerce").dropna()
evf = Q / "collection/events/sources/event_dates.tsv"
ev = pd.read_csv(evf, sep="\t") if evf.exists() else None

dq = pd.read_csv(A1 / "derived/drawdowns_10pct_QQQ.csv"); dq["series"] = "QQQ"
dn = pd.read_csv(A1 / "derived/drawdowns_10pct_NDX.csv"); dn = dn[dn.peak < "1999-03-10"]; dn["series"] = "NDX"
E = pd.concat([dn, dq], ignore_index=True)

def at(s, d):          # value on or before date d
    s2 = s[:pd.Timestamp(d)]
    return s2.iloc[-1] if len(s2) else np.nan
def ret(s, a, b):
    x, y = at(s, a), at(s, b)
    return (y / x - 1) * 100 if pd.notna(x) and pd.notna(y) and pd.Timestamp(a) >= s.index[0] else np.nan
def fwd(s, d, n):
    i = s.index.searchsorted(pd.Timestamp(d))
    return (s.iloc[i + n] / s.iloc[i] - 1) * 100 if i < len(s) and i + n < len(s) and s.index[i] == pd.Timestamp(d) else np.nan

rows = []
for _, r in E.iterrows():
    s = qqq if r.series == "QQQ" else ndx
    pk, tr, cx = pd.Timestamp(r.peak), pd.Timestamp(r.trough), pd.Timestamp(r.cross_10)
    rec = pd.Timestamp(r.recovered) if r.recovered != "NOT YET" else s.index[-1]
    # rebound point: first close after the 10% cross >= 1.08 x lowest close since the peak and <= 0.95 x peak
    seg = s[pk:rec]; low = np.inf; rb = None
    for d, v in seg.items():
        low = min(low, v)
        if d > cx and v >= 1.08 * low and v <= 0.95 * r.peak_close:
            rb = d; break
    q_ret = ret(s, pk, tr)
    chips = ret(smh, pk, tr) - q_ret if pk >= smh.index[0] else np.nan
    br = ret(qqew, pk, tr) - q_ret if pk >= qqew.index[0] else np.nan
    brl = "" if pd.isna(br) else ("narrow" if br >= 2 else "broad" if br <= -2 else "even")
    y0, y1 = at(d10, pk), at(d10, tr)
    near = "PENDING (event file not yet built)"
    if ev is not None:
        ti = s.index.get_loc(tr); win = set(s.index[max(0, ti - 2):ti + 3].strftime("%Y-%m-%d"))
        col = "reaction_session" if "reaction_session" in ev.columns else "date"
        hit = ev[ev[col].astype(str).isin(win)]
        near = "; ".join(f"{c} {d}" for c, d in zip(hit["class"], hit[col])) if len(hit) else ("none" if tr >= pd.Timestamp("2015-01-01") else "UNKNOWN (event file covers 2015+)")
    rows.append(dict(series=r.series, peak=r.peak, peak_close=r.peak_close, cross_10=r.cross_10, trough=r.trough,
                     trough_close=r.trough_close, depth_pct=r.depth_pct, sessions_peak_to_trough=r.sessions_peak_to_trough,
                     recovered=r.recovered, era_1999_2003=bool(pd.Timestamp("1999-01-01") <= pk <= pd.Timestamp("2003-12-31")),
                     event_near_low=near, cause_sourced="UNKNOWN",
                     d10y_bp=round((y1 - y0) * 100, 0) if pd.notna(y0) and pd.notna(y1) else np.nan,
                     chips_rel_pp=round(chips, 2), breadth_pp=round(br, 2), breadth=brl,
                     fwd21_trough=fwd(s, tr, 21), fwd63_trough=fwd(s, tr, 63), fwd126_trough=fwd(s, tr, 126),
                     rebound_point=(rb.date() if rb is not None else ""),
                     fwd21_rb=fwd(s, rb, 21) if rb is not None else np.nan, fwd63_rb=fwd(s, rb, 63) if rb is not None else np.nan,
                     fwd126_rb=fwd(s, rb, 126) if rb is not None else np.nan))
L = pd.DataFrame(rows)
L.round(2).to_csv(HERE / "EPISODES.tsv", sep="\t", index=False)

# similarity
F = ["depth_pct", "sessions_peak_to_trough", "d10y_bp", "chips_rel_pp"]
cur = L.iloc[-1]; assert cur.recovered == "NOT YET"
elig = L.iloc[:-1]; elig = elig[(elig.peak >= "2004-01-01")].dropna(subset=F)
Z = pd.concat([elig, cur.to_frame().T])[F].astype(float)
Z = (Z - Z.mean()) / Z.std(ddof=0)
dist = np.sqrt(((Z.iloc[:-1] - Z.iloc[-1]) ** 2).sum(axis=1))
near3 = elig.assign(distance=dist).sort_values("distance").head(3)
out = [f"Episodes: {len(L)} ({(L.series=='NDX').sum()} ^NDX pre-1999, {(L.series=='QQQ').sum()} QQQ); eligible for similarity: {len(elig)}",
       "Present: " + ", ".join(f"{f} {cur[f]}" for f in F) + f", breadth {cur.breadth} ({cur.breadth_pp}), rebound point {cur.rebound_point}",
       "Three nearest (z-scored Euclidean over " + ", ".join(F) + "):",
       near3[["peak", "trough", "distance"] + F + ["breadth", "recovered", "fwd63_trough", "fwd63_rb", "fwd126_rb"]].round(2).to_string(index=False)]
print("\n".join(out)); (HERE / "similarity.txt").write_text("\n".join(out) + "\n")
print("\n", L[["series", "peak", "trough", "depth_pct", "d10y_bp", "chips_rel_pp", "breadth", "rebound_point", "fwd63_trough", "fwd63_rb", "fwd126_rb", "event_near_low"]].round(1).to_string(index=False))
