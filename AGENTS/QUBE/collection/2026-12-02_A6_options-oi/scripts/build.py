#!/usr/bin/env python3
"""A6 — QQQ listed options OPEN INTEREST, plain: one dated snapshot of every expiry from the vendor chain (Yahoo).
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/<folder>/scripts/build.py
⛔ Plain open interest only. Dealer positioning, gamma, flips and walls are HENRY's (scripts/gamma_flip.py); implied
volatility is VIOLET's. This script computes neither and saves no IV column.
Vintage: OCC publishes open interest once a day before the open, so a chain read after the close carries the PRIOR
session's end-of-day open interest (here, read the evening of 2026-12-02 = 12/01 end-of-day OI, as best the vendor states).
One vendor; Cboe's public chain was not tried (HENRY's 11/20 map records a Cboe 403).
"""
import pathlib, datetime as dt, time
import pandas as pd, yfinance as yf
HERE = pathlib.Path(__file__).resolve().parents[1]; SRC = HERE / "sources"; SRC.mkdir(exist_ok=True)
out = []
def say(s): print(s); out.append(str(s))
t = yf.Ticker("QQQ"); exps = t.options
say(f"A6 build run {dt.datetime.now().isoformat(timespec='seconds')} ET box; {len(exps)} expiries {exps[0]} .. {exps[-1]}")
allr = []
for e in exps:
    ch = t.option_chain(e)
    for side, df in (("call", ch.calls), ("put", ch.puts)):
        d = df[["contractSymbol", "strike", "openInterest", "volume", "lastTradeDate"]].copy(); d["expiry"] = e; d["side"] = side
        allr.append(d)
    time.sleep(0.15)
oi = pd.concat(allr); oi["openInterest"] = oi.openInterest.fillna(0).astype(int)
oi.to_csv(SRC / "qqq_chain_oi_vendor.csv", index=False)
say(f"latest lastTradeDate in the chain: {pd.to_datetime(oi.lastTradeDate).max()}")
tot = oi.groupby("side").openInterest.sum()
say(f"TOTAL open interest: calls {tot['call']:,}  puts {tot['put']:,}  put/call {tot['put']/tot['call']:.2f}")
by = oi.pivot_table(index="expiry", columns="side", values="openInterest", aggfunc="sum").fillna(0).astype(int)
by["total"] = by.sum(axis=1); by.to_csv(HERE / "oi_by_expiry.csv")
say("\nBy expiry (largest 12 by total):"); say(by.sort_values("total", ascending=False).head(12).to_string())
near = oi[oi.expiry <= sorted(exps)[min(len(exps)-1, 20)]]
k = near.pivot_table(index="strike", columns="side", values="openInterest", aggfunc="sum").fillna(0).astype(int)
k.to_csv(HERE / "oi_by_strike_first21expiries.csv")
say(f"\nLargest strikes by open interest, first 21 expiries (to {sorted(exps)[min(len(exps)-1, 20)]}) — plain OI, not a wall:")
for side in ("put", "call"):
    top = k[side].sort_values(ascending=False).head(6)
    say(f"  {side}s: " + ", ".join(f"{s:g} {v:,}" for s, v in top.items()))
(HERE / "summary.txt").write_text("\n".join(out) + "\n")
