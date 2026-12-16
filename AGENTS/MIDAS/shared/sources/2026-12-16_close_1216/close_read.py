"""After-close read for Wed 2026-12-16 (DOCKET L1671), written BEFORE the close. Run from the repo root:
    .venv/bin/python AGENTS/MIDAS/shared/sources/2026-12-16_close_1216/close_read.py            # the 12/16 read
    .venv/bin/python AGENTS/MIDAS/shared/sources/2026-12-16_close_1216/close_read.py --replay   # 12/15 data, test only
Copper is scored under WQ-918 B (Will 17:22 ET 2026-12-15). Closes are FORGE fetch.py vendor daily bars, 2 decimals,
MIRROR, not exchange settles: the same basis as the 12/15 grade and the dated line table. Same arithmetic as
../2026-12-15_close_1215/grade.py. REFUSES the 12/16 read before 17:00 ET, and from 18:00 ET on (the evening session has
opened and the vendor's bar may belong to 12/17) unless --late is given after the bar has been checked by hand."""
import sys, csv, datetime, pathlib, zoneinfo, pandas as pd

def band(pct):                      # charter lines, unchanged: -5 / -12 / -20
    return "RED" if pct <= -20 else "ORANGE" if pct <= -12 else "YELLOW" if pct <= -5 else "none"
def i1(qoq, d200, lme):             # WQ-918 B
    b = band(min(qoq, d200))        # the worse of the two measures
    if b == "RED" and lme >= 100: return b, 5
    return b, {"RED": 3, "ORANGE": 2}.get(b, 1)

if __name__ == "__main__":
    replay = "--replay" in sys.argv; END = "2026-12-15" if replay else "2026-12-16"
    now = datetime.datetime.now(zoneinfo.ZoneInfo("America/New_York")); print("read", now.isoformat(timespec="seconds"), "for", END, "REPLAY, NOT A GRADE" if replay else "")
    if not replay:
        if now < datetime.datetime(2026, 12, 16, 17, 0, tzinfo=now.tzinfo): sys.exit("REFUSED: before the 17:00 ET futures close on 12/16")
        if now >= datetime.datetime(2026, 12, 16, 18, 0, tzinfo=now.tzinfo) and "--late" not in sys.argv: sys.exit("REFUSED: evening session open; check the 12/16 bar by hand, then --late")
    sys.path.insert(0, "FORGE/tools/market-data"); import fetch
    here = pathlib.Path(__file__).parent
    T = ["HGH27.CMX", "DX-Y.NYB", "GCG27.CMX", "GCH27.CMX", "SIH27.CMX", "PLF27.NYM", "PLJ27.NYM", "PAH27.NYM", "GLD", "SLV", "PPLT", "PALL"]
    h = fetch.price_history(T, days=420)
    S = {t: pd.Series({pd.Timestamp(r["date"]): r["close"] for r in h[t]["history"]}) for t in T}
    S = {t: s[s.index <= END] for t, s in S.items()}
    for t, s in S.items():
        print(t, {str(k.date()): float(v) for k, v in s.iloc[-2:].items()}, "" if str(s.index[-1].date()) == END else "!! NO BAR FOR " + END)
    if any(str(S[t].index[-1].date()) != END for t in T): print("!! a missing bar is UNKNOWN, never a grade")
    lme = float(sys.argv[sys.argv.index("--lme") + 1]) if "--lme" in sys.argv else 45.0   # 338,250 t on 12/15 vs 233,262 t median (Westmetall MIRROR)
    c = S["HGH27.CMX"]; base = c.iloc[-64]; q = (c.iloc[-1] / base - 1) * 100; d = (c.iloc[-1] / c.iloc[-200:].mean() - 1) * 100
    b, s = i1(q, d, lme)
    print(f"COPPER {c.index[-1].date()} {c.iloc[-1]} | 63 sessions back {c.index[-64].date()} {base}, red line {base*.8:.4f} | QoQ {q:+.2f}% | vs 200-day {d:+.2f}% | LME {lme:+.1f}% | band {b} | I1 under 918 B = {s}")
    x = S["DX-Y.NYB"]; run = 0
    for v in reversed(x.tolist()):
        if v < 105.0: break
        run += 1
    print("DOLLAR", {str(k.date()): float(v) for k, v in x.iloc[-6:].items()}, "| consecutive closes >= 105.0:", run, "| line fires at 5:", run >= 5)
    real = {}
    for f in ("par_real_2026_archive.csv", "par_real_current_month.csv"):
        for r in csv.DictReader(open(here / f)):
            real[pd.Timestamp(r["Date"])] = float(r[[k for k in r if k.strip().upper() == "10 YR"][0]])
    real = pd.Series(real).sort_index(); real = real[real.index <= END]
    g = S["GCG27.CMX"].iloc[-1]; ry = real.iloc[-1]
    print(f"GOLD GCG27 {g} | real 10Y {ry} ({real.index[-1].date()}) | under 4,050 with real >= 2.40: {g < 4050 and ry >= 2.40} | kill (under 3,317 and real < 2.6): {g < 3317 and ry < 2.6}, {100*(g/3317-1):+.2f}% above")
    print(f"RAIL interim 11/27 -> {END}: real {real['2026-11-27']} -> {ry}; GLD {S['GLD']['2026-11-27']} -> {S['GLD'].iloc[-1]} (graded only at 12/18)")
    for t in ("SLV", "PPLT", "PALL"):
        s = S[t]; print(t, "d200", round((s.iloc[-1] / s.iloc[-200:].mean() - 1) * 100, 2))
    print("GSR March pair", round(S["GCH27.CMX"].iloc[-1] / S["SIH27.CMX"].iloc[-1], 2))
