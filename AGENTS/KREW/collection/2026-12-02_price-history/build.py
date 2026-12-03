#!/usr/bin/env python3
"""KREW A1: KRE full daily price/volume history with peers; drawdowns and volatility regimes.
Run from repo root:  .venv/bin/python -I AGENTS/KREW/collection/2026-12-02_price-history/build.py [--fetch]
--fetch pulls Yahoo (yfinance) into source/; without it, rebuilds offline from the saved CSV."""
import sys, pathlib, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent
SRC = D / "source" / "yahoo_daily_full.csv"
NAV = D.parent / "refresh_2026-12-02" / "source" / "kre_navhist.xlsx"
TICK = ["KRE", "KBWB", "KBE", "XLF", "IWM", "SPY"]
if "--fetch" in sys.argv:
    import yfinance as yf
    raw = yf.download(TICK, start="2006-06-01", end="2026-12-03", auto_adjust=False, progress=False, actions=True)
    raw.to_csv(SRC)
raw = pd.read_csv(SRC, header=[0, 1], index_col=0, parse_dates=True)
c, a, v = raw["Close"], raw["Adj Close"], raw["Volume"]
k = c["KRE"].dropna(); ka = a["KRE"].dropna()
out = []
out.append(f"Yahoo KRE rows {len(k)}, {k.index[0].date()} to {k.index[-1].date()}")
# second source: State Street NAV (price basis, like Yahoo Close)
nav = pd.read_excel(NAV, header=3); nav["Date"] = pd.to_datetime(nav["Date"], format="%d-%b-%Y", errors="coerce")
nav = nav.dropna(subset=["Date"]).set_index("Date").sort_index()["NAV"]; nav = nav[nav > 0]
j = pd.concat([k, nav], axis=1, keys=["close", "nav"]).dropna()
prem = (j.close / j.nav - 1) * 100
out.append(f"Close vs NAV overlap {len(j)} days {j.index[0].date()}..{j.index[-1].date()}: premium/discount median {prem.median():.3f}%, 99th pct of |gap| {prem.abs().quantile(.99):.3f}%, max |gap| {prem.abs().max():.2f}% on {prem.abs().idxmax().date()}")
def drawdowns(s, thr=-10):
    peak = s.cummax(); dd = s / peak - 1; rows = []; i = 0; idx = s.index
    while i < len(s):
        if dd.iloc[i] < 0:
            st = i - 1
            j2 = i
            while j2 < len(s) and dd.iloc[j2] < 0: j2 += 1
            seg = dd.iloc[i:j2]; tr = seg.idxmin(); depth = seg.min() * 100
            if depth <= thr:
                rec = idx[j2].date().isoformat() if j2 < len(s) else "NOT RECOVERED"
                rows.append(dict(peak=idx[st].date().isoformat(), peak_px=round(s.iloc[st], 2), trough=tr.date().isoformat(), trough_px=round(s[tr], 2), depth_pct=round(depth, 2),
                    sessions_down=int(s.index.get_loc(tr) - st), sessions_to_recover=(int(j2 - s.index.get_loc(tr)) if j2 < len(s) else None), recovered=rec))
            i = j2
        else: i += 1
    return pd.DataFrame(rows)
ddc = drawdowns(k); ddn = drawdowns(nav); dda = drawdowns(ka)
ddc.to_csv(D / "drawdowns_close_yahoo.csv", index=False); ddn.to_csv(D / "drawdowns_nav_statestreet.csv", index=False); dda.to_csv(D / "drawdowns_total_return_yahoo_adj.csv", index=False)
out.append(f"drawdowns >=10%: Yahoo close {len(ddc)}, State Street NAV {len(ddn)}, Yahoo adj (total return) {len(dda)}")

def zigzag_declines(s, thr=0.10):
    """Every swing decline of thr or more: swing high -> swing low, where a thr rally (or the end) closes the leg."""
    rows = []; hi_i = 0; lo_i = 0; mode = "up"; vals = s.values; idx = s.index
    for i in range(1, len(s)):
        if mode == "up":
            if vals[i] > vals[hi_i]: hi_i = i
            elif vals[i] <= vals[hi_i] * (1 - thr): mode = "down"; lo_i = i
        else:
            if vals[i] < vals[lo_i]: lo_i = i
            elif vals[i] >= vals[lo_i] * (1 + thr):
                rows.append((hi_i, lo_i)); mode = "up"; hi_i = i
    if mode == "down": rows.append((hi_i, lo_i))
    out = []
    for h, l in rows:
        after = vals[l:]; rec = np.argmax(after >= vals[h]) if (after >= vals[h]).any() else None
        out.append(dict(swing_high=idx[h].date().isoformat(), high_px=round(vals[h], 2), swing_low=idx[l].date().isoformat(), low_px=round(vals[l], 2),
            depth_pct=round((vals[l] / vals[h] - 1) * 100, 2), sessions_down=int(l - h), sessions_to_regain_high=(int(rec) if rec is not None else None),
            regained=(idx[l + rec].date().isoformat() if rec is not None else "NOT REGAINED")))
    return pd.DataFrame(out)
zz = zigzag_declines(k); zz.to_csv(D / "swing_declines_10pct_close_yahoo.csv", index=False)
zzn = zigzag_declines(nav); zzn.to_csv(D / "swing_declines_10pct_nav_statestreet.csv", index=False)
m = zz.merge(zzn, on=["swing_high", "swing_low"], how="outer", suffixes=("_y", "_n"), indicator=True)
out.append(f"swing declines >=10% (zigzag, 10% reversal): Yahoo close {len(zz)}, State Street NAV {len(zzn)}; same high and low dates in both: {(m._merge=='both').sum()}")
cur = k.iloc[-1] / k.cummax().iloc[-1] - 1
out.append(f"current price drawdown from all-time closing high {k.cummax().iloc[-1]:.2f}: {cur*100:.2f}% (last {k.index[-1].date()} {k.iloc[-1]:.2f})")
r = ka.pct_change().dropna()
vol21 = r.rolling(21).std() * np.sqrt(252) * 100
vv = vol21.dropna(); now = vv.iloc[-1]
qs = vv.quantile([.1, .25, .5, .75, .9]).round(1).to_dict()
out.append(f"21-session realized vol (adj, annualized) now {now:.1f}% = {(vv < now).mean()*100:.1f}th percentile since {vv.index[0].date()}; quantiles {qs}")
reg = pd.cut(vv, [0, 20, 30, 45, 1e9], labels=["calm <20", "normal 20-30", "stressed 30-45", "crisis >45"])
out.append("share of sessions by regime: " + str((reg.value_counts(normalize=True) * 100).round(1).to_dict()))
vol21.to_frame("vol21_pct").to_csv(D / "kre_vol21.csv")
ret = {}
for t in TICK:
    s = a[t].dropna()
    ret[t] = {f"{n}d": round((s.iloc[-1] / s.iloc[-1 - n] - 1) * 100, 2) for n in (5, 21, 63, 252)}
out.append("adj-close returns to last bar: " + str(ret))
# volume percentile
kv = v["KRE"].dropna(); v20 = kv.rolling(20).mean()
out.append(f"KRE 20-session avg volume {v20.iloc[-1]:,.0f} = {(v20.dropna().loc['2016':] < v20.iloc[-1]).mean()*100:.1f}th pct since 2016")
(D / "SUMMARY.txt").write_text("\n".join(out) + "\n")
print("\n".join(out)); print(zz.to_string())
