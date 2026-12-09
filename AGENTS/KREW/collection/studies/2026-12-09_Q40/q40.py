"""Q40 (QUESTIONS.md, cd9b7fb8c8): buying footprint of the refills in KRE's holdings, by Q38's measures."""
import pathlib, numpy as np, pandas as pd
H = pathlib.Path(__file__).resolve().parent; C = H.parents[1]; Q38 = C / "studies" / "2026-12-09_Q38"; out = []
def say(s=""): print(s); out.append(s)
def load(folder, tickers):
    vo = {}
    for t in tickers:
        d = pd.read_csv(folder / f"{t}.csv", index_col=0); d.index = pd.to_datetime(d.index.str[:10]); vo[t] = d.Volume
    return pd.DataFrame(vo).sort_index()
h = pd.read_csv(C / "2026-12-02_holdings" / "holdings_2026-12-01.csv"); hold = list(h[h.Ticker.str.match(r"^[A-Z.]+$", na=False)].Ticker)
ctrl = ["BAC","BNY","C","FCNCA","FITB","JPM","KEY","NTRS","PNC","USB","WFC"]
hv = load(C / "studies" / "2026-12-09_Q36" / "source_full", hold); cv = load(Q38 / "source_control", ctrl)
def roll_L(v):
    m = v.rolling(60).median().shift(1); return (v / m).median(axis=1).where(m.notna().sum(axis=1) > 0)
Lh, Lc = roll_L(hv), roll_L(cv); ok = Lh.notna() & Lc.notna(); Lh, Lc = Lh[ok], Lc[ok]; R = Lh / Lc
k = pd.read_csv(C / "prices" / "KRE.csv", parse_dates=["Date"]).set_index("Date")
kr = (((k.Close + k.Dividends) / k.Close.shift(1) - 1) * 100).reindex(Lh.index)
excl = set(pd.date_range("2026-11-17", "2026-11-24")) | set(pd.date_range("2026-12-03", "2026-12-08"))
pool = [d for d in Lh.index if d not in excl]
res = {}
def test(d, role):
    d = pd.Timestamp(d); s = [x for x in pool if abs(kr.loc[x] - kr.loc[d]) <= 0.75]
    lh, rr = Lh.loc[s], R.loc[s]
    pl, pr = (lh < Lh.loc[d]).mean() * 100, (rr < R.loc[d]).mean() * 100
    big = Lh.loc[d] > lh.quantile(.9) and R.loc[d] > rr.quantile(.9); low = Lh.loc[d] <= lh.quantile(.75)
    say(f"  {role:22s} {d.date()} KRE {kr.loc[d]:+.2f}% | L_h {Lh.loc[d]:.3f} (pct {pl:3.0f}; 75th {lh.quantile(.75):.3f}, 90th {lh.quantile(.9):.3f}) | "
        f"L_c {Lc.loc[d]:.3f} | R {R.loc[d]:.3f} (pct {pr:3.0f}; 90th {rr.quantile(.9):.3f}) | set n {len(s)}")
    res[d] = (big, low)
say(f"Q40 run. Rolling 60-session base; usable {Lh.index[0].date()} to {Lh.index[-1].date()}; comparison sets: KRE return within ±0.75 pts, episodes left out")
say("December episode:"); [test(d, r) for d, r in (("2026-12-07","creation order day"),("2026-12-08","session after"))]
say("November episode:"); [test(d, r) for d, r in (("2026-11-20","creation order day 1"),("2026-11-23","creation order day 2"),("2026-11-24","session after"))]
say("Calibration (redemption order days):"); [test(d, r) for d, r in (("2026-12-03","redemption 12/03"),("2026-11-19","redemption 11/19"),("2026-11-17","redemption 11/17"))]
def lab(days):
    if any(res[pd.Timestamp(d)][0] for d in days): return "BOUGHT IN SIZE"
    if all(res[pd.Timestamp(d)][1] for d in days): return "NO FOOTPRINT"
    return "INCONCLUSIVE"
say(f"LABEL December (12/07, 12/08): {lab(['2026-12-07','2026-12-08'])}")
say(f"LABEL November (11/20, 11/23, 11/24): {lab(['2026-11-20','2026-11-23','2026-11-24'])}")
(H / "RESULT.txt").write_text("\n".join(out) + "\n")
