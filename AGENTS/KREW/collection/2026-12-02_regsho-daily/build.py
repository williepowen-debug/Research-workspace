#!/usr/bin/env python3
"""KREW: KRE daily short-sale VOLUME from FINRA's consolidated Reg SHO files (rows saved by fetch.sh), set against Yahoo consolidated volume.
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/2026-12-02_regsho-daily/build.py
Short-sale VOLUME is trades marked short on FINRA-reported venues that day (includes market makers' hedging shorts); it is NOT short interest."""
import pathlib, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists())
v = pd.read_csv(D / "kre_rows.txt", sep="|", header=None, names=["Date", "Symbol", "ShortVolume", "ShortExemptVolume", "TotalVolume", "Market"], dtype={"Date": str})
v["Date"] = pd.to_datetime(v.Date, format="%Y%m%d"); v = v.drop_duplicates("Date").set_index("Date").sort_index()
v["short_share_pct"] = (v.ShortVolume / v.TotalVolume * 100).round(1)
px = pd.read_csv(ROOT / "AGENTS/KREW/collection/prices/KRE.csv", index_col=0, parse_dates=True)
v["consolidated_volume_yahoo"] = px.Volume.reindex(v.index); v["finra_share_of_consolidated_pct"] = (v.TotalVolume / v.consolidated_volume_yahoo * 100).round(1)
v["close"] = px.Close.reindex(v.index)
v.to_csv(D / "kre_short_volume_daily.csv")
s = v.short_share_pct; last = v.index[-1]; r20 = s.rolling(20).mean()
out = [f"KRE FINRA daily short-sale volume, {v.index[0].date()} to {last.date()}: {len(v)} trading days",
       f"short share of FINRA-reported volume: median {s.median():.1f}%, 10th-90th pct {s.quantile(.1):.1f}% to {s.quantile(.9):.1f}%",
       f"last day {last.date()}: {s.iloc[-1]:.1f}% (percentile {(s < s.iloc[-1]).mean()*100:.0f} of {len(s)}); 20-day mean {r20.iloc[-1]:.1f}% (percentile {(r20.dropna() < r20.iloc[-1]).mean()*100:.0f} of {r20.notna().sum()})",
       f"FINRA venues' share of consolidated volume: median {v.finra_share_of_consolidated_pct.median():.1f}% (the rest trades on exchanges and is not in this file)",
       "Top five short-share days: " + "; ".join(f"{d.date()} {x:.1f}% (close {v.close[d]:.2f})" for d, x in s.nlargest(5).items()),
       "What this is not: short interest (positions held; see 2026-12-02_short-interest/), nor a measure of bearish bets: market makers' short sales to fill buyers dominate ETF short volume."]
(D / "SUMMARY.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
