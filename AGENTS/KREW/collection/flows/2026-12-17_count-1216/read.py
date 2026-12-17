"""State Street's 12/16 KRE share count beside the 12/15 exit call (frame ../2026-12-15_count-frame.md), a cross-check against the
fund's holdings file, and descriptive history (NOT pre-registered: looked at after the count was seen).
Run from the repo root: .venv/bin/python -I <this file>"""
import pathlib, pandas as pd
H = pathlib.Path(__file__).resolve().parent; C = H.parents[1]
n = pd.read_excel(H / "source/kre_navhist.xlsx", header=3); n["Date"] = pd.to_datetime(n["Date"], format="%d-%b-%Y", errors="coerce")
n = n.dropna(subset=["Date"]).set_index("Date").sort_index(); n = n[n["Shares Outstanding"] > 0]
s, nav, tna = n["Shares Outstanding"], n["NAV"], n["Total Net Assets"]; p = s.pct_change()
print(n[["NAV", "Shares Outstanding", "Total Net Assets"]].tail(8).to_string())
d, c, v = s.index[-1], s.iloc[-1], nav.iloc[-1]
print(f"\ncount {d.date()}: {c:,.0f}; NAV {v:.6f}; TNA/(NAV x shares)-1 = {tna.iloc[-1]/(c*v)-1:+.2e}")
print(f"one-day {s.diff().iloc[-1]:+,.0f} ({p.iloc[-1]:+.1%}), about ${s.diff().iloc[-1]*v/1e6:,.0f}M at NAV; refill line 54.75M: {'REFILL AFTER THE CALL' if c >= 54.75e6 else 'not reached'}, {(c-54.75e6)/1e6:+.2f}M")
print(f"against 12/09 {(c-s['2026-12-09'])/1e6:+.2f}M, 12/03 {(c-s['2026-12-03'])/1e6:+.2f}M; 21 sessions: shares {c/s.iloc[-22]-1:+.1%}, NAV {v/nav.iloc[-22]-1:+.1%}")
pp = p["2012":]; print(f"rank among one-day % changes since 2012: {(pp>=p.iloc[-1]).sum()} of {len(pp)} (the 2014-10-08 rise is the misprint's echo, OBS-KRW-112); highest count since {s[s>=c].index[-2].date()}")
print("one-day rises of 15% or more since 2012 and the change over the next 5 counts:")
for i in pp[pp >= .15].index:
    k = s.index.get_loc(i); print("  ", i.date(), f"{p[i]:+.1%}", f"next 1 {s.iloc[k+1]/s.iloc[k]-1:+.1%}, next 5 {s.iloc[k+5]/s.iloc[k]-1:+.1%}" if k+5 < len(s) else "n/a")

print("\nHOLDINGS CROSS-CHECK (shares held per KRE share, 12/16 file against 12/02 file)")
def held(path):
    h = pd.read_excel(path, header=None, nrows=4); a = pd.to_datetime(str(h.iloc[2, 1]).replace("As of ", ""))
    x = pd.read_excel(path, header=4); x = x[x["Ticker"].astype(str).str.fullmatch(r"[A-Z.]+")]
    x = x.assign(q=pd.to_numeric(x["Shares Held"], errors="coerce")).dropna(subset=["q"]).drop_duplicates("Ticker").set_index("Ticker")
    return a, x.q
a1, h1 = held(H / "source/holdings-daily-kre.xlsx"); a0, h0 = held(C / "rebalance/2026-12-18/source/holdings-daily-us-en-kre.xlsx")
r = (h1 / h0).dropna(); print(f"{a0.date()} to {a1.date()}: median change in shares held {r.median()-1:+.2%}, count change {s[a1]/s[a0]-1:+.2%}, names {len(r)}; spread of the ratio: min {r.min():.3f} max {r.max():.3f}")
per = r * s[a0] / s[a1]; print("per KRE share, largest moves:", per.sort_values().iloc[[0, 1, 2, -3, -2, -1]].round(3).to_dict())
print("count implied by the median holding:", f"{r.median()*s[a0]:,.0f}")

print("\nQUARTERLY REBALANCE AND EXPIRY WINDOWS (third Friday T; count at T+k; DESCRIPTIVE, found after looking)")
rows = []
for y in range(2012, 2027):
    for m in (3, 6, 9, 12):
        f = [q for q in pd.date_range(f"{y}-{m}-01", periods=31) if q.weekday() == 4 and q.month == m][2]; f = s.index[s.index <= f][-1]; k = s.index.get_loc(f)
        if f.year == y and f.month == m and k + 3 < len(s): rows.append([f] + [p.iloc[k + j] for j in range(-3, 4)])
w = pd.DataFrame(rows, columns=["T"] + [f"T{j:+d}" for j in range(-3, 4)]).set_index("T")
print(f"{len(w)} windows; all days since 2012: rises {(pp>0).mean():.0%}, median {pp.median():+.2%}")
print(pd.DataFrame({"rises": (w > 0).sum(), "median": w.median(), "rises of 10%+": (w >= .10).sum()}).to_string())
print("T+2 rises: 2012-18", int((w["T+2"][:"2018"] > 0).sum()), "of", len(w[:"2018"]), "| 2019-26", int((w["T+2"]["2019":] > 0).sum()), "of", len(w["2019":]))
