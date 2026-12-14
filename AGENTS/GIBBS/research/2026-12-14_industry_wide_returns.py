#!/usr/bin/env python3
"""GIBBS 12/14: the 16 vs KBWB, KRE, SPY, 11/27 close to 12/14 close. Vendor daily closes (yfinance, the
FORGE market-data source), not exchange settles. Price return and total return (cash dividends with an ex-date
inside 11/28..12/14 added back). Applies the frame in research/2026-12-14_industry-wide-frame.md (cebaee346a).
Run from repo root with .venv/bin/python."""
import numpy as np, pandas as pd, yfinance as yf
from scipy.stats import spearmanr
W0, W1 = "2026-11-27", "2026-12-14"
MC6 = ["JPM", "BAC", "C", "WFC", "GS", "MS"]; CB4 = ["BK", "STT", "NTRS", "SCHW"]
SR5 = ["USB", "PNC", "TFC", "FITB", "COF"]; ALL = MC6 + CB4 + SR5 + ["AXP"]
ETF = ["KBWB", "KRE", "SPY"]
rows = {}
for s in ALL + ETF:
    t = yf.Ticker(s); h = t.history(start="2026-11-20", end="2026-12-15", auto_adjust=False)
    if h.empty or W1 not in h.index.strftime("%Y-%m-%d"):
        rows[s] = {"note": "NO VENDOR DATA / no 12/14 bar"}; continue
    h.index = h.index.strftime("%Y-%m-%d")
    c0, c1 = h.loc[W0, "Close"], h.loc[W1, "Close"]
    dv = h.loc["2026-11-28":W1, "Dividends"]; dv = dv[dv > 0]
    rows[s] = {"c1127": round(c0, 2), "c1214": round(c1, 2), "price_%": round(100*(c1/c0-1), 2),
               "total_%": round(100*((c1+dv.sum())/c0-1), 2), "div": round(dv.sum(), 3),
               "exdates": ",".join(dv.index), "d1214_%": round(100*(c1/h["Close"].iloc[-2]-1), 2),
               "last_bar": h.index[-1]}
df = pd.DataFrame(rows).T; print(df.to_string())
tr = pd.to_numeric(df["total_%"], errors="coerce")
have = [s for s in ALL if pd.notna(tr.get(s))]; miss = [s for s in ALL if s not in have]
L = tr[have]; MC, SR, CB = tr[[s for s in MC6 if s in have]].median(), tr[[s for s in SR5 if s in have]].median(), tr[[s for s in CB4 if s in have]].median()
KRE, SPY, KBWB = tr["KRE"], tr["SPY"], tr["KBWB"]; Lmed = L.median(); D = SR - MC; down = int((L < 0).sum())
print(f"\nwith data {len(have)}/16, missing {miss}; down {down}/{len(have)}")
print(f"Lmed {Lmed:.2f}  MC6 {MC:.2f}  SR5 {SR:.2f}  CB4 {CB:.2f}  AXP {tr.get('AXP')}  D=SR-MC {D:+.2f}")
print(f"KRE {KRE:.2f}  KBWB {KBWB:.2f}  SPY {SPY:.2f}  min {L.min():.2f} ({L.idxmin()})  max {L.max():.2f} ({L.idxmax()})  IQR {L.quantile(.25):.2f}..{L.quantile(.75):.2f}")
legs = {"breadth>=13": down >= 13, "Lmed<=KRE+3": Lmed <= KRE+3, "|D|<=4": abs(D) <= 4, "Lmed<=SPY-3": Lmed <= SPY-3}
print("INDUSTRY-WIDE legs:", legs)
print("REGIONAL-LED legs:", {"D<-4": D < -4, "MC>=KRE+4": MC >= KRE+4})
print("MONEY-CENTER-LED legs:", {"D>4": D > 4, "MC<=KRE": MC <= KRE})
lab = "INDUSTRY-WIDE" if all(legs.values()) else "REGIONAL-LED" if (D < -4 and MC >= KRE+4) else "MONEY-CENTER-LED" if (D > 4 and MC <= KRE) else "MIXED"
print("LABEL:", lab, "| within 3pp of SPY:", abs(Lmed-SPY) <= 3)
# daily path of group medians
p = yf.download(ALL + ETF, start="2026-11-25", end="2026-12-15", auto_adjust=False, progress=False)["Close"]
r = (p.pct_change()*100).loc["2026-11-30":W1]
path = pd.DataFrame({"MC6": r[[s for s in MC6 if s in r and r[s].notna().any()]].median(axis=1), "SR5": r[SR5].median(axis=1),
                     "CB4": r[[s for s in CB4 if r[s].notna().any()]].median(axis=1), "KRE": r["KRE"], "KBWB": r["KBWB"], "SPY": r["SPY"]})
print("\ndaily % (group medians):\n", path.round(2).to_string())
