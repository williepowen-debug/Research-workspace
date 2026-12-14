#!/usr/bin/env python3
"""Outcomes (same measures as streaks.py, Yahoo close-plus-dividend index) for the two 8-runs that exist on the State Street NAV basis only."""
import pathlib, pandas as pd, numpy as np
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists())
k = pd.read_csv(ROOT / "AGENTS/KREW/collection/prices/KRE.csv", index_col=0, parse_dates=True); k = k[~k.index.duplicated(keep="last")]
k["tr"] = (k.Close + k.Dividends.fillna(0)) / k.Close.shift() - 1; idx = (1 + k.tr.fillna(0)).cumprod(); I = idx.index
out = []
for first, last in (("2018-12-13", "2018-12-24"), ("2025-07-23", "2025-08-01")):
    i = I.get_loc(pd.Timestamp(first)); j = I.get_loc(pd.Timestamp(last)); s = i - 1; st = idx.iloc[s]
    f = lambda h: (idx.iloc[j + h] / idx.iloc[j] - 1) * 100
    rec = next((t for t in range(j + 1, len(idx)) if idx.iloc[t] >= st), None)
    seg = idx.iloc[j + 1:rec] if rec else idx.iloc[j + 1:]
    ff = min(seg.min() / idx.iloc[j] - 1, 0) * 100 if len(seg) else 0.0
    w = idx.iloc[j + 1:j + 21]
    yahoo_len = int((k.tr.iloc[i:j + 1] < 0).sum())
    out.append(f"NAV-only run {first}..{last}: Yahoo TR down {yahoo_len} of {j-i+1} sessions; depth {(idx.iloc[j]/st-1)*100:+.2f}%; next up {k.tr.iloc[j+1]>0}; "
               f"r1 {f(1):+.2f} r5 {f(5):+.2f} r10 {f(10):+.2f} r20 {f(20):+.2f}; further fall before recovery {ff:+.2f}% ; "
               f"sessions to recover {rec - j if rec else 'none'} ({I[rec].date() if rec else '-'}); lowest within 20 {(w.min()/idx.iloc[j]-1)*100:+.2f}%")
txt = "\n".join(out); print(txt); (D / "OUTPUT_nav_extra.txt").write_text(txt + "\n")
