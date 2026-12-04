#!/usr/bin/env python3
"""v2 2026-12-03 (CATO KR-A1, KR-A2): business-calendar month turns; KRE entry on the publication day. v1 in *_v1_superseded.
Funding-squeeze cases, descriptive (README, 214a089bba). Run from repo root:
.venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-03_funding-cases/run.py"""
import pathlib, subprocess, hashlib, datetime, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists()); SRC = D / "source"
Q24 = ROOT / "AGENTS/KREW/collection/studies/2026-12-03_Q24/source"
def fred(s, path=None):
    f = path or SRC / f"fred_{s}.csv"
    if not f.exists():
        b = subprocess.run(["curl", "-sS", "-m", "90", f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}"], capture_output=True, check=True).stdout
        f.write_bytes(b); (SRC / "MANIFEST.tsv").open("a").write(f"{s}\t{datetime.datetime.now().astimezone():%Y-%m-%d %H:%M %Z}\t{hashlib.sha256(b).hexdigest()}\n")
    return pd.read_csv(f, index_col=0, parse_dates=True, na_values=".").iloc[:, 0].astype(float).dropna()
s99 = fred("SOFR99", Q24 / "fred_SOFR99.csv"); iorb = fred("IORB", Q24 / "fred_IORB.csv"); ioer = fred("IOER", Q24 / "fred_IOER.csv")
fac = fred("RPONTTLD", Q24 / "fred_RPONTTLD_1928.csv"); baa = fred("BAA10Y"); res = fred("WRESBAL")
floor = pd.concat([ioer[ioer.index < "2021-07-29"], iorb[iorb.index >= "2021-07-29"]]).sort_index()
sp = ((s99 - floor.reindex(s99.index).ffill()) * 100).dropna()
import sys; sys.path.insert(0, str(ROOT / "AGENTS/KREW/collection/scripts")); import fundcal
cal = fundcal.month_turn(sp.index)  # v2 (CATO KR-A1)
px = {t: pd.read_csv(ROOT / f"AGENTS/KREW/collection/prices/{t}.csv", index_col=0, parse_dates=True).Close for t in ("KRE", "SPY")}
K, S = px["KRE"], px["SPY"]
def kday(d):
    x = K.index[K.index >= d]; return x[0] if len(x) else None
def cause(d):
    tags = []
    if (d.month, d.day) in [(m, dd) for m in (4, 6, 9, 12) for dd in range(13, 19)] or (d.month == 4 and 13 <= d.day <= 19): tags.append("tax/settle mid-month")
    if cal.get(d, False): tags.append("year-end" if d.month in (12, 1) and (d.day > 20 or d.day < 4) else ("quarter-end" if d.month in (3, 4, 6, 7, 9, 10, 12, 1) and (d.day > 25 or d.day < 4) else "month-end"))
    return ", ".join(tags) or "none"
def feats(d, kind):
    kd = kday(fundcal.published(d))  # v2: entry on the publication day (CATO KR-A2)
    if kd is None: return None
    i = K.index.get_loc(kd); j = S.index.get_loc(kd)
    pre20 = K.iloc[i] / K.iloc[i - 20] - 1; spre = S.iloc[j] / S.iloc[j - 20] - 1
    dd = K.iloc[i] / K.iloc[i - 251:i + 1].max() - 1
    after = lambda h: (K.iloc[i + h] / K.iloc[i] - 1) if i + h < len(K) else np.nan
    safter = (S.iloc[j + 19] / S.iloc[j] - 1) if j + 19 < len(S) else np.nan
    mn = (K.iloc[i + 1:i + 20].min() / K.iloc[i] - 1) if i + 19 < len(K) else np.nan
    nxt = sp.loc[d:].iloc[1:6]; spill = int(((nxt >= 15) & ~cal.reindex(nxt.index)).sum())
    b = baa.loc[:d]; b20 = b.iloc[-1] - b.iloc[-21] if len(b) > 21 else np.nan
    r = res.loc[:d]; r13 = (r.iloc[-1] / r.iloc[-14] - 1) if len(r) > 14 else np.nan
    return dict(date=d.date(), kind=kind, spread=sp.get(d, np.nan), spill5=spill, facility=fac.get(d, np.nan), cause=cause(d),
                kre_pre20=pre20 * 100, rel_pre20=(pre20 - spre) * 100, kre_dd=dd * 100, baa=b.iloc[-1], baa_ch20=b20 * 100,
                reserves_T=r.iloc[-1] / 1e6, res_ch13=r13 * 100, kre_5=after(5) * 100, kre_19=after(19) * 100, kre_min19=mn * 100, rel_19=(after(19) - safter) * 100)
rows = []
ok = (sp >= 15) & ~cal; trig = ok & ok.shift(1, fill_value=False); last = None
for d in sp.index[trig]:
    if last is None or (d - last).days > 27: rows.append(feats(d, "ORDINARY x2 (Q24 MILD)")); last = d
for d in sp.index[(sp >= 20) & cal]:
    near = sp.loc[d - pd.Timedelta(days=5):d + pd.Timedelta(days=5)]
    if not (((near >= 15) & ~cal.reindex(near.index)).any()):
        if not rows or all(abs((pd.Timestamp(r["date"]) - d).days) > 20 for r in rows if r and r["kind"] == "MONTH-END ONLY"): rows.append(feats(d, "MONTH-END ONLY"))
for d in fac.loc["2021-08-01":][fac.loc["2021-08-01":] >= 15].index:
    if all(abs((pd.Timestamp(r["date"]) - d).days) > 10 for r in rows if r and r["kind"] == "FACILITY >= $15B"): rows.append(feats(d, "FACILITY >= $15B"))
rows.append(feats(pd.Timestamp("2026-12-02"), "NOW (12/02)"))
T = pd.DataFrame([r for r in rows if r]).sort_values(["kind", "date"]); T.round(2).to_csv(D / "cases.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
print(T.round(1).to_string(index=False))
base = pd.DataFrame({"k19": (K.shift(-19) / K - 1) * 100}).loc["2018-04-02":].dropna()
print(f"\nKRE all days 2018-04 on: median 19-session {base.k19.median():+.2f}%, share down {(base.k19 < 0).mean():.0%}")
