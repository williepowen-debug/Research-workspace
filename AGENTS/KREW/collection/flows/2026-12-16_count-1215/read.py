"""State Street's 12/15 KRE count against the frame committed 2026-12-14 (../2026-12-15_count-frame.md), plus the one-day-rebound
history with and without the 2014-10-07 row (CATO RC15-1). Run from the repo root: .venv/bin/python -I <this file>"""
import pathlib, pandas as pd
H = pathlib.Path(__file__).resolve().parent
n = pd.read_excel(H / "source/kre_navhist.xlsx", header=3); n["Date"] = pd.to_datetime(n["Date"], format="%d-%b-%Y", errors="coerce")
n = n.dropna(subset=["Date"]).set_index("Date").sort_index(); n = n[n["Shares Outstanding"] > 0]
s, nav, tna = n["Shares Outstanding"], n["NAV"], n["Total Net Assets"]
print(n[["NAV", "Shares Outstanding", "Total Net Assets"]].tail(8).to_string())
d = s.index[-1]; c, v = s.iloc[-1], nav.iloc[-1]
print(f"\ncount {d.date()}: {c:,.0f}; NAV {v:.6f}; TNA/(NAV x shares)-1 = {tna.iloc[-1]/(c*v)-1:+.2e}")
cls = "REFILL" if c >= 54.75e6 else "EXIT LEG MET" if c < 52.07e6 and v < 62.58 else "UNDECIDED"
print(f"class (advance test, strict: below 52.07M AND NAV below 62.58; refill 54.75M+): {cls}; {(52.07e6-c)/1e6:.2f}M under the noise line, {(54.75e6-c)/1e6:.2f}M under the refill line")
pc = s.pct_change(); p12 = pc.loc["2012-01-01":]
print(f"one-day change {s.diff().iloc[-1]:+,.0f} ({pc.iloc[-1]*100:+.2f}%); share of one-day changes since 2012 below it {(p12<pc.iloc[-1]).mean()*100:.1f}% of {len(p12)}")
print(f"from 12/09 {c/s['2026-12-09']-1:+.1%} ({(c-s['2026-12-09'])/1e6:+.2f}M); returned since 12/14: {(c-s['2026-12-14'])/(s['2026-12-09']-s['2026-12-14']):.1%} of the three legs")
print(f"21 sessions: shares {c/s.iloc[-22]-1:+.2%}, NAV {v/nav.iloc[-22]-1:+.2%}")
NEED = 52.07e6 / s["2026-12-14"] - 1; NEED_OLD = 52.07e6 / 46_002_585 - 1
for name, x in [("2014-10-07 row INCLUDED as published", s), ("2014-10-07 row EXCLUDED", s.drop(pd.Timestamp("2014-10-07")))]:
    x = x.loc["2012-01-01":"2026-12-14"]; f3 = x.pct_change(3); nx = x.pct_change().shift(-1)
    k = f3[(f3 <= -0.15)].index; k = [i for i in k if pd.notna(nx[i])]
    up = [i for i in k if nx[i] >= NEED]
    print(f"\n{name}: {len(up)} of {len(k)} three-count falls of 15%+ rose {NEED:.1%}+ at the next count")
    for i in k: print("  ", i.date(), f"three-count {f3[i]:+.1%}, next count {nx[i]:+.1%}", "REBOUND" if i in up else "")
