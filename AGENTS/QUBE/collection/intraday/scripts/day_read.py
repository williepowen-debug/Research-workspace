#!/usr/bin/env python3
"""QUBE intraday day read (descriptive only): which holdings drive QQQ's move, relative volume, broken levels, QQQ vs SPY.

Run from the repo root: .venv/bin/python -I AGENTS/QUBE/collection/intraday/scripts/day_read.py
Writes AGENTS/QUBE/collection/intraday/out/<date>_<HHMM>_day_read.txt. Will asked 2026-12-07 12:42 ET ("go", items 1-4).
Weights: the A2 drift estimate (N-PORT 9/30 shares x prices of 12/01, w_est_now_pct), re-drifted to the prior close by each
name's own move from its px_date to the prior close. ESTIMATE, not Invesco's daily holdings (not available free).
"""
import datetime as dt, pathlib
import numpy as np, pandas as pd, yfinance as yf

ROOT = pathlib.Path(__file__).resolve().parents[5]
Q = ROOT / "AGENTS" / "QUBE"
H = Q / "collection" / "2026-12-02_A2_holdings" / "holdings_nport.csv"
CHIPS = "NVDA AVGO AMD QCOM TXN MU AMAT LRCX KLAC ADI INTC MRVL NXPI MCHP ON ASML ARM GFS SNDK".split()
now = dt.datetime.now()
out = []
def say(s=""):
    print(s); out.append(str(s))

h = pd.read_csv(H).dropna(subset=["symbol", "w_est_now_pct"])
h["symbol"] = h.symbol.str.replace(".", "-", regex=False)
syms = sorted(set(h.symbol))
d = yf.download(syms + ["QQQ", "SPY"], period="10d", interval="1d", auto_adjust=False, progress=False, group_by="ticker", threads=True)
m = yf.download(syms + ["QQQ", "SPY"], period="1d", interval="1m", auto_adjust=False, progress=False, group_by="ticker", threads=True)
m.index = m.index.tz_convert("America/New_York")
today = m.index[-1].date()
say(f"QUBE day read, run {now:%Y-%m-%d %H:%M:%S} ET; session {today}; INTRADAY (Yahoo 1-minute, about 1 minute delayed); descriptive only")

rows = []
for _, r in h.iterrows():
    s = r.symbol
    try:
        dc = d[s]["Close"].dropna(); dc = dc[dc.index.date < today]
        prev = float(dc.iloc[-1]); pxd = pd.Timestamp(r.px_date)
        base = float(dc[dc.index.date <= pxd.date()].iloc[-1]) if (dc.index.date <= pxd.date()).any() else float(r.px_last)
        last = float(m[s]["Close"].dropna().iloc[-1])
        rows.append(dict(sym=s, w0=float(r.w_est_now_pct) * prev / base, ret=last / prev - 1))
    except Exception as e:
        say(f"  skipped {s}: {type(e).__name__}")
t = pd.DataFrame(rows); t["w"] = t.w0 / t.w0.sum() * 100; t["contrib"] = t.w * t.ret   # percentage points of QQQ
qp = float(d["QQQ"]["Close"].dropna()[lambda x: x.index.date < today].iloc[-1]); ql = float(m["QQQ"]["Close"].dropna().iloc[-1])
say(f"\n1. WHO IS MOVING QQQ ({len(t)} holdings priced)")
say(f"  QQQ {ql:.2f} vs prior close {qp:.2f}: {(ql/qp-1)*100:+.2f}%; sum of holding contributions {t.contrib.sum():+.2f} pp (estimate)")
ch = t[t.sym.isin(CHIPS)]
say(f"  chips ({len(ch)} names, weight {ch.w.sum():.1f}%): {ch.contrib.sum():+.2f} pp | everything else ({len(t)-len(ch)} names, {100-ch.w.sum():.1f}%): {t.contrib.sum()-ch.contrib.sum():+.2f} pp")
top10 = t.nlargest(10, "w")
say(f"  top 10 by weight ({top10.w.sum():.1f}%): {top10.contrib.sum():+.2f} pp | the other {len(t)-10}: {t.contrib.sum()-top10.contrib.sum():+.2f} pp")
say(f"  breadth: {int((t.ret<0).sum())} down, {int((t.ret>0).sum())} up; median holding {t.ret.median()*100:+.2f}%; equal-weight average {t.ret.mean()*100:+.2f}%")
say("  biggest drags (weight %, move %, contribution pp):")
for _, r in t.nsmallest(8, "contrib").iterrows(): say(f"    {r.sym:6s} {r.w:5.2f}%  {r.ret*100:+6.2f}%  {r.contrib:+.3f}")
say("  biggest helps:")
for _, r in t.nlargest(4, "contrib").iterrows(): say(f"    {r.sym:6s} {r.w:5.2f}%  {r.ret*100:+6.2f}%  {r.contrib:+.3f}")

# 2. volume: Yahoo's 5-minute volume disagrees with its own daily bars (12/07 check: 5-minute sum 329.9M vs daily bar 22.3M
#    at 12:43; 11/23 220.2M vs 85.3M), so the 5-minute series is NOT used. Today's daily-bar volume so far vs recent full days.
cut = m.index[-1].strftime("%H:%M")
dv = d["QQQ"]["Volume"].dropna(); tv = float(dv[dv.index.date == today].iloc[-1]); prior = dv[dv.index.date < today]
el = (m.index[-1] - m.index[-1].normalize() - pd.Timedelta(hours=9, minutes=30)).total_seconds() / 23400
say(f"\n2. VOLUME (QQQ shares; Yahoo daily bar so far, at {cut} ET, {el*100:.0f}% of the session's clock time)")
say(f"  today so far {tv/1e6:.1f}M; last {len(prior)} full sessions: median {prior.median()/1e6:.1f}M, range {prior.min()/1e6:.1f}-{prior.max()/1e6:.1f}M; so far = {tv/prior.median()*100:.0f}% of a median full day")
say("  ⚠️ Yahoo's 5-minute volume disagrees with its daily bars and is not used; volume is heavier at the open and close, so a share of a full day is only a rough pace")
# 3. levels
say(f"\n3. LEVELS (from the 12/04 chart read and ledger; QQQ last {ql:.2f})")
for lv, name in [(651.34, "bottom of the 12/04 open gap CM-QUB-010"), (650.00, "QUB-01 line, put wall (run 5)"), (643.64, "VWAP from the 11/20 low (as of 12/04, daily bars)"),
                 (642.15, "today's 09:32 low"), (640.00, "bottom of QUBE's 640-700 range"), (636.72, "top of the open gap CM-QUB-009"), (633.93, "11/25 higher-low close"), (608.45, "11/20 low close")]:
    say(f"  {lv:7.2f}  {'BELOW' if ql < lv else 'above'}  ({(ql/lv-1)*100:+.2f}%)  {name}")

# 4. QQQ vs SPY through the day
qq = m["QQQ"]["Close"].dropna(); sp = m["SPY"]["Close"].dropna(); spp = float(d["SPY"]["Close"].dropna()[lambda x: x.index.date < today].iloc[-1])
say("\n4. QQQ vs SPY (percent from Friday's close; gap = QQQ minus SPY)")
for hh in ["09:35", "10:00", "10:30", "11:00", "11:30", "12:00", "12:30", cut]:
    try:
        a = qq.loc[:f"{today} {hh}"].iloc[-1] / qp - 1; b = sp.loc[:f"{today} {hh}"].iloc[-1] / spp - 1
        say(f"  {hh}  QQQ {a*100:+.2f}%  SPY {b*100:+.2f}%  gap {(a-b)*100:+.2f}")
    except Exception: pass
f = Q / "collection" / "intraday" / "out" / f"{now:%Y-%m-%d_%H%M}_day_read.txt"
f.write_text("\n".join(out) + "\n"); print(f"saved {f.relative_to(ROOT)}")
