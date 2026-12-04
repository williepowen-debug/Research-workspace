"""Falsification run for brent_pin.resolve (ACCEPTANCE A1, A2, A4). Stub expiries = vendor expireDate
values read live 2026-12-04 11:16 EST: BZF27 2026-12-01, BZG27 2026-12-31, BZH27 2027-02-01, BZJ27 2027-03-01;
BZZ26 2026-11-02 (STATUS/REGISTRY header record); later months assumed one month apart."""
import datetime as dt, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "scripts"))
import brent_pin as bp
D = dt.date
EXP = {"BZZ26.NYM": D(2026,11,2), "BZF27.NYM": D(2026,12,1), "BZG27.NYM": D(2026,12,31), "BZH27.NYM": D(2027,2,1),
       "BZJ27.NYM": D(2027,3,1), "BZK27.NYM": D(2027,4,1), "BZM27.NYM": D(2027,5,3), "BZN27.NYM": D(2027,6,1)}
stub = lambda s: EXP.get(s)
fails = 0
def check(label, got, want):
    global fails
    ok = got == want; fails += (not ok)
    print(f"{'PASS' if ok else 'FAIL'}  {label}: got {got!r}, want {want!r}")
for day, want in [(D(2026,11,26), "BZF27.NYM"), (D(2026,11,27), "BZF27.NYM"), (D(2026,11,30), "BZG27.NYM"),
                  (D(2026,12,4), "BZG27.NYM"), (D(2026,12,29), "BZG27.NYM"), (D(2026,12,30), "BZH27.NYM")]:
    info, why = bp.resolve(day, stub)
    check(f"A1 pin on {day}", info and info["symbol"], want)
i, _ = bp.resolve(D(2026,12,4), stub); check("A4 no roll window 12/04", i["roll_window"], None)
i, _ = bp.resolve(D(2026,12,28), stub); check("A4 roll window 12/28 (2 weekdays before G27 last trade 12/30)", bool(i["roll_window"]), True)
i, _ = bp.resolve(D(2027,1,1), stub); check("A4 roll window 1/01 (2 weekdays after switch)", bool(i["roll_window"]), True)
i, _ = bp.resolve(D(2027,1,4), stub); check("A4 roll window closed 1/04", i["roll_window"], None)
i, w = bp.resolve(D(2026,12,4), lambda s: None); check("A2 fail closed on no expiries", (i, bool(w)), (None, True))
i, w = bp.resolve(D(2026,12,4), lambda s: D(2026,1,1)); check("A2 fail closed when all expired", i, None)
gap = dict(EXP); del gap["BZG27.NYM"]
i, w = bp.resolve(D(2026,12,4), lambda s: gap.get(s)); check("A2 fail closed on a GAP before the pin (G27 unknown, H27 known): no skip to H27", i, None)
nof = dict(EXP); del nof["BZF27.NYM"]
i, _ = bp.resolve(D(2026,12,1), lambda s: nof.get(s)); check("A4 post-switch window via exchange-rule date when vendor drops F27 (12/01)", bool(i and i["roll_window"] and "approximate" in i["roll_window"]), True)
print("FAILS:", fails); sys.exit(1 if fails else 0)
