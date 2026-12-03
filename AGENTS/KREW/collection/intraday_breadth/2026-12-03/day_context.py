#!/usr/bin/env python3
"""12/03 intraday context for KRE: how big today's move is against history, today's volume against the same clock time on recent days, sister funds. Descriptive, one vendor (Yahoo), nothing graded."""
import pathlib, sys, pandas as pd, numpy as np, yfinance as yf
HERE = pathlib.Path(__file__).resolve().parent; C = HERE.parents[1]
stamp = pd.Timestamp.now(tz="America/New_York")
raw = pd.read_csv(C / "2026-12-02_price-history/source/yahoo_daily_full.csv", header=[0, 1], index_col=0, skiprows=[2])
raw.index = pd.to_datetime(raw.index)
px = pd.DataFrame({"Close": raw[("Close", "KRE")], "Volume": raw[("Volume", "KRE")]}).dropna(subset=["Close"])
col = "Close"
r = px[col].pct_change().dropna() * 100
kprev = 68.45
q = yf.Ticker("KRE").history(period="1d", interval="1m", prepost=False)
now = q.Close.iloc[-1]; lo = q.Low.min(); hi = q.High.max(); vol_sess = q.Volume.sum()
chg = (now / kprev - 1) * 100; chg_lo = (lo / kprev - 1) * 100
print(f"read {stamp:%Y-%m-%d %H:%M} ET; KRE last {now:.2f} ({chg:+.2f}%), session low {lo:.2f} ({chg_lo:+.2f}%), high {hi:.2f}; regular-session volume so far {vol_sess/1e6:.1f}M (1-minute bars)")
print(f"history: {r.index[0]:%Y-%m-%d} to {r.index[-1]:%Y-%m-%d}, {len(r)} daily close-to-close changes (Yahoo unadjusted closes)")
for x in [chg, chg_lo]:
    print(f"  a close at {x:+.2f}% would be worse than {(r > x).mean()*100:.1f}% of all days; days at or below: all {int((r<=x).sum())}; since 2024 {int((r[r.index>='2024-01-01']<=x).sum())} of {int((r.index>='2024-01-01').sum())}; 2026 {int((r[r.index>='2026-01-01']<=x).sum())} of {int((r.index>='2026-01-01').sum())}")
sd21 = r.iloc[-21:].std(); sd252 = r.iloc[-252:].std()
print(f"  in standard moves: {chg/sd21:.1f} x the last-21-day daily sd ({sd21:.2f}%), {chg/sd252:.1f} x the 1-year sd ({sd252:.2f}%)")
last3 = r[r <= -3].tail(5); print("  last five days with a close down 3% or more:", ", ".join(f"{d:%Y-%m-%d} {v:+.2f}%" for d, v in last3.items()))
if "Volume" in px.columns:
    v = px.Volume; print(f"  daily volume: last 20-day median {v.iloc[-20:].median()/1e6:.1f}M, 1-year median {v.iloc[-252:].median()/1e6:.1f}M, 1-year max {v.iloc[-252:].max()/1e6:.1f}M on {v.iloc[-252:].idxmax():%Y-%m-%d}")
# same-clock volume on recent days
b = yf.download("KRE", period="60d", interval="5m", prepost=False, auto_adjust=False, progress=False)
b.index = b.index.tz_convert("America/New_York"); vv = b["Volume"].squeeze()
cut = stamp.time()
by = vv[vv.index.time < cut].groupby(vv[vv.index.time < cut].index.date).sum()
full = vv.groupby(vv.index.date).sum()
today = stamp.date(); past = by.drop(today, errors="ignore")
frac = (past / full.reindex(past.index)).median()
print(f"same clock (09:30 to {cut:%H:%M}): today {by.get(today, np.nan)/1e6:.1f}M; prior {len(past)} sessions median {past.median()/1e6:.1f}M, max {past.max()/1e6:.1f}M on {past.idxmax()}; ratio {by.get(today,np.nan)/past.median():.1f}x; by this time a median day has done {frac*100:.0f}% of its volume -> today's pace projects about {by.get(today,np.nan)/frac/1e6:.0f}M for the session (rough)")
sis = ["KRE", "KBE", "IAT", "KBWR", "KBWB", "XLF", "IWM", "SPY", "IBIT"]
s = yf.download(sis, period="5d", interval="1d", auto_adjust=False, progress=False, group_by="ticker", threads=False)
print("sister funds and context (today's last vs prior close, Yahoo daily bar, intraday):")
for t in sis:
    c = s[t]["Close"].dropna(); vt = s[t]["Volume"].dropna()
    print(f"  {t:5s} {c.iloc[-1]:9.2f} {(c.iloc[-1]/c.iloc[-2]-1)*100:+6.2f}%  vol so far {vt.iloc[-1]/1e6:7.2f}M  (prior day {vt.iloc[-2]/1e6:.2f}M)")
