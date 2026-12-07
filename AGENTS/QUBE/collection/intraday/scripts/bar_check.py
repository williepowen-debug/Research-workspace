#!/usr/bin/env python3
"""D:L1435 item 4: is the vendor's daily bar the 09:30-16:00 ET regular session, or folded with extended / overnight trading?
Run from the repo root after 16:15 ET: .venv/bin/python -I AGENTS/QUBE/collection/intraday/scripts/bar_check.py [TICKER ...]
Compares, per ticker, the Yahoo daily bar for today with (a) the 09:30-16:00 one-minute bars and (b) all one-minute bars
including extended hours (prepost=True). Prints which the daily high/low/open/close match. Read-only; one vendor."""
import sys, datetime as dt, pathlib
import pandas as pd, yfinance as yf

T = sys.argv[1:] or ["QQQ", "SPY", "KRE", "HYG", "CRWV"]
now = dt.datetime.now()
out = []
def say(s=""):
    print(s); out.append(str(s))
say(f"QUBE bar check (D:L1435 item 4), run {now:%Y-%m-%d %H:%M:%S} ET; Yahoo via yfinance; read-only")
cols = ["ticker", "d_open", "d_high", "d_low", "d_close", "d_vol", "s_open", "s_high", "s_low", "s_last", "x_high", "x_low", "x_first", "x_last", "n_pre", "n_post"]
say("\t".join(cols))
for t in T:
    d = yf.Ticker(t).history(period="5d", interval="1d", auto_adjust=False)
    x = yf.Ticker(t).history(period="1d", interval="1m", prepost=True)
    day = x.index[-1].date(); d = d[d.index.date == day].iloc[-1]
    s = x.between_time("09:30", "15:59")
    pre = x[x.index.time < dt.time(9, 30)]; post = x[x.index.time >= dt.time(16, 0)]
    row = [t, d.Open, d.High, d.Low, d.Close, int(d.Volume), s.Open.iloc[0], s.High.max(), s.Low.min(), s.Close.iloc[-1],
           x.High.max(), x.Low.min(), x.index[0].strftime("%H:%M"), x.index[-1].strftime("%H:%M"), len(pre), len(post)]
    say("\t".join(f"{v:.4f}" if isinstance(v, float) else str(v) for v in row))
    hi = "SESSION" if abs(d.High - s.High.max()) < 0.005 else ("EXTENDED" if abs(d.High - x.High.max()) < 0.005 else f"NEITHER (diff vs session {d.High - s.High.max():+.4f})")
    lo = "SESSION" if abs(d.Low - s.Low.min()) < 0.005 else ("EXTENDED" if abs(d.Low - x.Low.min()) < 0.005 else f"NEITHER (diff vs session {d.Low - s.Low.min():+.4f})")
    op = "first 1m bar" if abs(d.Open - s.Open.iloc[0]) < 0.005 else f"differs from first 1m bar by {d.Open - s.Open.iloc[0]:+.4f}"
    say(f"  {t}: daily high = {hi}; daily low = {lo}; daily open {op}; extended-hours range {x.Low.min():.2f}-{x.High.max():.2f} vs session {s.Low.min():.2f}-{s.High.max():.2f}; earliest 1m bar {x.index[0]:%H:%M}")
f = pathlib.Path(__file__).resolve().parents[1] / "out" / f"{now:%Y-%m-%d_%H%M}_bar_check.txt"
f.write_text("\n".join(out) + "\n"); print(f"saved {f}")
