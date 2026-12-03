#!/usr/bin/env python3
"""KREW A6: KRE listed options, PLAIN open interest snapshot (Yahoo via yfinance). No dealer-positioning claim (HENRY's), no implied-volatility read (VIOLET's).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/2026-12-02_options-oi/build.py [--fetch]"""
import sys, time, pathlib, datetime as dt, pandas as pd
D = pathlib.Path(__file__).resolve().parent; SRC = D / "source" / "yahoo_kre_option_chain.csv"
if "--fetch" in sys.argv:
    import yfinance as yf
    tk = yf.Ticker("KRE"); frames = []
    for e in tk.options:
        ch = tk.option_chain(e)
        for side, f in (("call", ch.calls), ("put", ch.puts)):
            f = f[["contractSymbol", "strike", "openInterest", "volume", "lastTradeDate"]].copy(); f["expiry"] = e; f["side"] = side; frames.append(f)
        time.sleep(0.3)
    c = pd.concat(frames); c["read_at"] = dt.datetime.now().astimezone().isoformat(timespec="minutes"); c.to_csv(SRC, index=False)
c = pd.read_csv(SRC); c["openInterest"] = c.openInterest.fillna(0)
out = [f"read {c.read_at.iloc[0]}; {c.expiry.nunique()} expiries {c.expiry.min()}..{c.expiry.max()}; {len(c)} contracts",
       "⚠️ Yahoo open interest is the vendor's figure, normally as of the prior session's OCC report; one vendor"]
tot = c.groupby("side").openInterest.sum(); out.append(f"total OI: calls {tot.get('call',0):,.0f}, puts {tot.get('put',0):,.0f}, put/call OI ratio {tot.get('put',0)/max(tot.get('call',1),1):.2f}")
by_e = c.pivot_table(index="expiry", columns="side", values="openInterest", aggfunc="sum").fillna(0).astype(int); by_e["put_call"] = (by_e.put / by_e.call.replace(0, pd.NA)).round(2)
by_e.to_csv(D / "oi_by_expiry.csv"); out.append("by expiry (call, put):\n" + by_e.to_string())
top = c.sort_values("openInterest", ascending=False).head(15)[["expiry", "side", "strike", "openInterest"]]
top.to_csv(D / "oi_top15_strikes.csv", index=False); out.append("largest open-interest lines:\n" + top.to_string(index=False))
by_k = c.pivot_table(index="strike", columns="side", values="openInterest", aggfunc="sum").fillna(0).astype(int); by_k.to_csv(D / "oi_by_strike_all_expiries.csv")
(D / "SUMMARY.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
