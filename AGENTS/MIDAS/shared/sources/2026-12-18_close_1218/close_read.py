"""After-close read for Fri 2026-12-18 (DOCKET L1625). Run from the repo root with .venv/bin/python.
Same arithmetic as ../2026-12-16_close_1216/close_read.py and ../2026-12-11_rail_1211/grade.py. Closes are FORGE fetch.py
vendor daily bars (Yahoo, 2 decimals, MIRROR), read after 17:00 ET; Friday has no evening session, so the 12/18 bar is
12/18's last trade, not an exchange settlement. Real 10Y: Treasury par real curve (PRIMARY). CME never contacted."""
import sys, csv, datetime, pathlib, zoneinfo, pandas as pd
sys.path.insert(0, "FORGE/tools/market-data"); import fetch
here = pathlib.Path(__file__).parent; END = "2026-12-18"
now = datetime.datetime.now(zoneinfo.ZoneInfo("America/New_York"))
if now < datetime.datetime(2026, 12, 18, 17, 0, tzinfo=now.tzinfo): sys.exit("REFUSED: before 17:00 ET")
print("read", now.isoformat(timespec="seconds"))
def band(p): return "RED" if p <= -20 else "ORANGE" if p <= -12 else "YELLOW" if p <= -5 else "none"
T = ["HGH27.CMX", "DX-Y.NYB", "GCG27.CMX", "GCH27.CMX", "SIH27.CMX", "PLF27.NYM", "PLJ27.NYM", "PAH27.NYM", "GLD", "SLV", "PPLT", "PALL"]
h = fetch.price_history(T, days=420)
S = {t: pd.Series({pd.Timestamp(r["date"]): r["close"] for r in h[t]["history"]}) for t in T}
V = {t: {r["date"]: r.get("volume") for r in h[t]["history"]} for t in T}
S = {t: s[s.index <= END] for t, s in S.items()}
for t, s in S.items():
    print(t, {str(k.date()): (float(v), V[t].get(str(k.date()))) for k, v in s.iloc[-4:].items()}, "" if str(s.index[-1].date()) == END else "!! NO BAR FOR " + END)
c = S["HGH27.CMX"]
for end in ("2026-12-17", END):
    x = c[:end]; base = x.iloc[-64]; q = (x.iloc[-1]/base-1)*100; d = (x.iloc[-1]/x.iloc[-200:].mean()-1)*100; b = band(min(q, d))
    print(f"COPPER {end} {x.iloc[-1]} | 63 back {x.index[-64].date()} {base}, red line {base*.8:.4f} | QoQ {q:+.2f}% | d200 {d:+.2f}% | band {b} | I1 (918 B) {dict(RED=3, ORANGE=2).get(b, 1)}")
idx = list(c.index); print("COPPER next red lines (0.8 x close 63 sessions back):", [(str(idx[-63+i].date()), round(float(c.iloc[-63+i])*.8, 4)) for i in range(0, 8)])
x = S["DX-Y.NYB"]; run = 0
for v in reversed(x.tolist()):
    if v < 105.0: break
    run += 1
print("DOLLAR", {str(k.date()): float(v) for k, v in x.iloc[-8:].items()}, "run >= 105.0:", run)
real = {}
for f in ("par_real_2026_archive.csv", "par_real_current_month.csv"):
    for r in csv.DictReader(open(here / f)):
        real[pd.Timestamp(r["Date"])] = float(r[[k for k in r if k.strip().upper() == "10 YR"][0]])
real = pd.Series(real).sort_index()
gld = S["GLD"]; fr = ["2026-11-27", "2026-12-04", "2026-12-11", END]
for a, b in list(zip(fr, fr[1:])) + [(fr[0], fr[-1])]:
    print(f"RAIL {a} -> {b}: real {real[a]} -> {real[b]} ({(real[b]-real[a])*100:+.0f} bp); GLD {gld[a]} -> {gld[b]} ({(gld[b]/gld[a]-1)*100:+.2f}%) both up {bool(real[b] > real[a] and gld[b] > gld[a])}" + (" <== ENDPOINT TEST" if (a, b) == (fr[0], fr[-1]) else " (diagnostic)"))
print(f"NEXT window 12/04 -> 12/25 (Christmas) base real {real['2026-12-04']}, GLD {gld['2026-12-04']}")
for k in S["GCG27.CMX"].index[-3:]:
    g = S["GCG27.CMX"][k]; ry = real[k]
    print(f"GOLD {k.date()} GCG27 {g} real {ry} | hold on (under 4,050 and real >= 2.40): {bool(g < 4050 and ry >= 2.40)} | to 4,050 {100*(4050/g-1):+.2f}% | vs 3,317 {100*(g/3317-1):+.2f}%, kill {bool(g < 3317 and ry < 2.6)}")
for t in ("SLV", "PPLT", "PALL"):
    s = S[t]; print(t, {str(s.index[i].date()): round((s.iloc[i]/s.iloc[i-199:(i+1) or None].mean()-1)*100, 2) for i in (-2, -1)}, "dd252", round((s.iloc[-1]/s.iloc[-252:].max()-1)*100, 2))
for i in (-2, -1): print("GSR March pair", S["GCH27.CMX"].index[i].date(), round(S["GCH27.CMX"].iloc[i]/S["SIH27.CMX"].iloc[i], 2))
