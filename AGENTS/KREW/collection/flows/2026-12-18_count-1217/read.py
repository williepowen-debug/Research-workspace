"""State Street's 12/17 KRE share count against the expectation fixed 12/17 (74.0M to 75.4M) and the 12/14 frame lines (52.07M noise, 54.75M refill, NAV 62.58).
Run from the repo root: .venv/bin/python -I <this file>"""
import pathlib, pandas as pd
H = pathlib.Path(__file__).resolve().parent
def load(f):
    n = pd.read_excel(H / "source" / f, header=3); n["Date"] = pd.to_datetime(n["Date"], format="%d-%b-%Y", errors="coerce")
    n["Shares Outstanding"] = pd.to_numeric(n["Shares Outstanding"], errors="coerce")  # KBE file carries text cells
    n = n.dropna(subset=["Date"]).set_index("Date").sort_index(); return n[n["Shares Outstanding"] > 0]
n = load("kre_navhist.xlsx"); s, nav, tna = n["Shares Outstanding"], n["NAV"], n["Total Net Assets"]; p = s.pct_change()
print(n[["NAV", "Shares Outstanding", "Total Net Assets"]].tail(8).to_string())
d, c, v = s.index[-1], s.iloc[-1], nav.iloc[-1]
print(f"\ncount {d.date()}: {c:,.0f}; NAV {v:.6f}; TNA/(NAV x shares)-1 = {tna.iloc[-1]/(c*v)-1:+.2e}")
print(f"one-day {s.diff().iloc[-1]:+,.0f} ({p.iloc[-1]:+.1%}), about ${s.diff().iloc[-1]*v/1e6:,.0f}M at NAV")
print(f"expectation 74.0M to 75.4M: {'INSIDE' if 74.0e6 <= c <= 75.4e6 else 'OUTSIDE'}; under 70M (timing reading wrong): {c < 70e6}")
print(f"exit test (count < 52.07M AND NAV < 62.58): count leg {c < 52.07e6}, NAV leg {v < 62.58}; refill line 54.75M passed by {(c-54.75e6)/1e6:+.2f}M")
print(f"against 12/14 low {(c-s['2026-12-14'])/1e6:+.2f}M ({c/s['2026-12-14']-1:+.1%}), 12/09 {(c-s['2026-12-09'])/1e6:+.2f}M, 12/03 {(c-s['2026-12-03'])/1e6:+.2f}M; 21 sessions: shares {c/s.iloc[-22]-1:+.1%}, NAV {v/nav.iloc[-22]-1:+.1%}")
hi = s[s >= c]; print("last count this high:", hi.index[-2].date() if len(hi) > 1 else "none before")
k = load("kbe_navhist.xlsx")["Shares Outstanding"]; print(f"KBE {k.index[-1].date()}: {k.iloc[-1]:,.0f} ({k.diff().iloc[-1]:+,.0f}, {k.pct_change().iloc[-1]:+.1%})")
r3 = s / s.shift(3) - 1; x = r3["2012":]; print(f"three-count change {r3.iloc[-1]:+.1%}, rank {(x >= r3.iloc[-1]).sum()} of {len(x)} since 2012")
