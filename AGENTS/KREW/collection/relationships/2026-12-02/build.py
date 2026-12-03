#!/usr/bin/env python3
"""KREW SET 1 relationships: one dated row per reading appended to workbook/RELATIONSHIPS.tsv (append-only; never edits a past row).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/relationships/2026-12-02/build.py [--append]
Common last date for every ratio: the last date present in ALL inputs a reading uses (printed per row)."""
import sys, pathlib, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists()); C = ROOT / "AGENTS/KREW/collection"
raw = pd.read_csv(C / "2026-12-02_price-history/source/yahoo_daily_full.csv", header=[0, 1], index_col=0, parse_dates=True)
cl, ad = raw["Close"], raw["Adj Close"]
fred = lambda s: pd.read_csv(D / "source" / f"{s}.csv", index_col=0, parse_dates=True, na_values=".")[s].astype(float).dropna()
d10, d2 = fred("DGS10"), fred("DGS2")
rows = []; DR = "2026-12-02"
def pct(series, v, since="2012-01-01"):
    s = series.loc[since:].dropna(); return f"percentile {(s < v).mean()*100:.0f} of {len(s)} readings since {s.index[0].date()} (overlapping)"
def add(rel, measure, value, asof, ctx, src, basis, notes=""):
    rows.append((rel, measure, value, str(pd.Timestamp(asof).date()), ctx, src, basis, notes))
A = "Yahoo daily adj closes (A1)"; R1 = "REPRODUCED (one vendor)"
r = ad.pct_change()
# 1 KRE vs KBWB: correlation and return gap
c21 = r.KRE.rolling(21).corr(r.KBWB).dropna(); add("KRE vs KBWB (the decoupling)", "21-session correlation of daily adj returns", f"{c21.iloc[-1]:.3f}", c21.index[-1], pct(c21, c21.iloc[-1]), A, R1)
for n in (21, 63):
    g = (ad.KRE / ad.KBWB).pct_change(n).dropna() * 100
    add("KRE vs KBWB (the decoupling)", f"KRE/KBWB adj ratio, {n}-session % change", f"{g.iloc[-1]:+.2f}%", g.index[-1], pct(g, g.iloc[-1]), A, R1)
# 2 KRE vs SPY and IWM: bank-specific or small-cap
for b in ("SPY", "IWM"):
    g = (ad.KRE / ad[b]).pct_change(63).dropna() * 100
    add(f"KRE vs {b} (bank-specific or small-cap)", f"KRE/{b} adj ratio, 63-session % change", f"{g.iloc[-1]:+.2f}%", g.index[-1], pct(g, g.iloc[-1]), A, R1)
    cc = r.KRE.rolling(63).corr(r[b]).dropna(); add(f"KRE vs {b} (bank-specific or small-cap)", f"63-session correlation of daily adj returns", f"{cc.iloc[-1]:.3f}", cc.index[-1], pct(cc, cc.iloc[-1]), A, R1)
# 3 rates: KRE beta to daily 10-year change (bp), FRED observation dates; and the curve
j = pd.concat([r.KRE * 100, d10.diff() * 100], axis=1, keys=["kre", "dy"], join="inner").dropna()
beta = j.kre.rolling(63).cov(j.dy) / j.dy.rolling(63).var()
add("KRE on 10-year moves", "63-session beta of KRE daily % return to daily DGS10 change (%/bp)", f"{beta.iloc[-1]:+.3f}", beta.index[-1], pct(beta.dropna(), beta.iloc[-1]),
    "FRED DGS10 (observation dates) + Yahoo adj closes", "REPRODUCED (FRED + one vendor)", "raw beta, no market control; REGINALD's 12/01 re-run measures KRE RELATIVE TO SPY per +10bp over 10/23-11/30 and is REGINALD's")
up = j.loc[j.index[-21]:]; add("KRE on 10-year moves", "last 21 sessions: KRE mean % on DGS10-up days vs down days", f"up {up[up.dy>0].kre.mean():+.2f}% (n={int((up.dy>0).sum())}); down {up[up.dy<0].kre.mean():+.2f}% (n={int((up.dy<0).sum())})", j.index[-1], "", "FRED DGS10 + Yahoo", "REPRODUCED (FRED + one vendor)", "small sample")
cv = (d10 - d2).dropna(); add("Yield curve", "DGS10 minus DGS2 (percentage points)", f"{cv.iloc[-1]:+.2f}", cv.index[-1], pct(cv, cv.iloc[-1], "1990-01-01") + f"; 63-session change {cv.iloc[-1]-cv.iloc[-64]:+.2f}", "FRED DGS10, DGS2", "REPRODUCED (FRED)", "level of the curve; what moves it is BOND's")
# 4 shares vs NAV (A2)
nav = pd.read_excel(C / "refresh_2026-12-02/source/kre_navhist.xlsx", header=3); nav["Date"] = pd.to_datetime(nav["Date"], format="%d-%b-%Y", errors="coerce")
nav = nav.dropna(subset=["Date"]).set_index("Date").sort_index(); nav = nav[nav["Shares Outstanding"] > 0]
s21 = nav["Shares Outstanding"].pct_change(21) * 100; n21 = nav.NAV.pct_change(21) * 100
state = "ALIGNED DOWN" if s21.iloc[-1] < 0 and n21.iloc[-1] < 0 else "ALIGNED UP" if s21.iloc[-1] > 0 and n21.iloc[-1] > 0 else "DIVERGENT"
add("Shares outstanding vs NAV", "21-session % change: shares; NAV", f"shares {s21.iloc[-1]:+.2f}%; NAV {n21.iloc[-1]:+.2f}% ({state})", nav.index[-1], "shares " + pct(s21.dropna(), s21.iloc[-1]), "State Street navhist workbook", "REPRODUCED (official, one source)")
# 5 short interest share and put/call open interest
si = pd.read_csv(C / "2026-12-02_short-interest/short_interest_vs_shares.csv", index_col=0, parse_dates=True)
add("Short interest", "FINRA short interest as % of shares outstanding", f"{si.si_pct_of_shares.iloc[-1]:.1f}%", si.index[-1], pct(si.si_pct_of_shares, si.si_pct_of_shares.iloc[-1], "2017-01-01"), "FINRA consolidated short interest; State Street shares", "REPRODUCED (FINRA + official)", "settlement date; published about 7 business days later")
oi = pd.read_csv(C / "2026-12-02_options-oi/oi_by_expiry.csv"); pc = oi.put.sum() / oi.call.sum()
add("Options open interest", "put/call open-interest ratio, all expiries (plain counts)", f"{pc:.2f}", "2026-12-01", "first reading; no history held", "Yahoo option chain read 2026-12-02 21:26 ET", "REPORTED-ONLY (one vendor)", "as of the prior OCC report; dealer positioning HENRY's, implied vol VIOLET's")
# 6 participation (point-in-time membership where held)
P = D / "constituents"
def members(path, xlsx=False):
    h = pd.read_excel(path, header=4, dtype=str) if xlsx else pd.read_csv(path, dtype=str)
    return sorted(t for t in h.Ticker.dropna() if t not in ("-",) and (P / f"{t}.csv").exists()), len([t for t in h.Ticker.dropna() if t != "-"])
def breadth(tickers, day):
    a50 = a200 = n = 0
    for t in tickers:
        s = pd.read_csv(P / f"{t}.csv", index_col=0, parse_dates=True).Close.loc[:day]
        if len(s) < 200 or s.index[-1] != pd.Timestamp(day): continue
        n += 1; a50 += s.iloc[-1] > s.iloc[-50:].mean(); a200 += s.iloc[-1] > s.iloc[-200:].mean()
    return n, a50, a200
if P.exists() and any(P.iterdir()):
    for label, path, xl, day in (("12/01 holdings", C / "2026-12-02_holdings/holdings_2026-12-01.csv", False, "2026-12-01"),
                                  ("10/09 holdings (REGINALD's file, cross-check)", ROOT / "AGENTS/REGINALD/domain/sources/2026-10-12_KRE_holdings/holdings-daily-us-en-kre.xlsx", True, "2026-10-09")):
        tk, listed = members(path, xl); n, a50, a200 = breadth(tk, day)
        add("Participation across holdings", f"share of members above own 50-day / 200-day simple average of unadjusted closes ({label})",
            f"50-day {a50}/{n} ({a50/n*100:.0f}%); 200-day {a200}/{n} ({a200/n*100:.0f}%)", day, f"{listed} listed members, {n} with a close on that date and 200+ sessions",
            "Yahoo constituent closes (pulled once 2026-12-02); State Street membership", "REPRODUCED (one vendor)", "unweighted count; REGINALD's 10/12 basis = raw vendor Close and simple averages, count of banks, cash excluded: same basis")
T = pd.DataFrame(rows, columns=["Relationship", "Measure", "Value", "As_Of", "Context", "Source", "Basis", "Notes"])
print(T.to_string(index=False))
if "--append" in sys.argv:
    WB = ROOT / "AGENTS/KREW/workbook/RELATIONSHIPS.tsv"
    if not WB.exists():
        WB.write_text("# LIVE — Last real data refresh: 2026-12-02 | one dated row per reading; never edit a past row. Script: collection/relationships/<date>/build.py. Readings are descriptive: never a gate, trigger or rule. Other desks' figures are quoted with owner, never restated as KREW's.\nID\tDate_Read\tRelationship\tMeasure\tValue\tAs_Of\tContext\tSource\tBasis\tNotes\n")
    ex = [l for l in WB.read_text().splitlines() if l.startswith("REL-KRW-")]; k = len(ex)
    with open(WB, "a") as f:
        for i, row in enumerate(T.itertuples(index=False), start=k + 1): f.write("\t".join([f"REL-KRW-{i:03d}", DR] + [str(x) for x in row]) + "\n")
    print("appended", len(T), "rows")
