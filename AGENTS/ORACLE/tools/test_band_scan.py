"""Offline fixture test for routine_check.band_scan (DAEDALUS review 2026-11-29, findings 1-3).
Run: python3 tools/test_band_scan.py  -> ALL PASS / FAIL. Writes only to a temp dir."""
import sys, os, datetime as dt, importlib.util, tempfile
spec = importlib.util.spec_from_file_location("rc", os.path.join(os.path.dirname(os.path.abspath(__file__)), "routine_check.py"))
rc = importlib.util.module_from_spec(spec); spec.loader.exec_module(rc)
TMP = tempfile.mkdtemp()
H = "ts\tslug\tlabel\ttier\tyes_prob\tvolume\tliquidity\td1\td7\tend\tthin\n"
def run(rows, since):
    p = os.path.join(TMP, "odds.tsv")
    with open(p, "w") as f:
        f.write(H)
        for ts, slug, pr in rows:
            f.write(f"{ts}\t{slug}\tL\tT1\t{pr}\t1\t9000\t0\t0\t2027-01-01\tFalse\n")
    rc.ODDS = p
    return [l for _, l in rc.band_scan(since)]
ok = True
# A2: DAEDALUS fixture
out = run([("2026-12-01T14:00Z","x",0.50),("2026-12-01T20:00Z","x",0.75),("2026-12-02T08:00Z","x",0.55),("2026-12-02T20:00Z","x",0.80)], dt.date(2026,12,1))
v07 = [l for l in out if l.startswith("VX-ORC-07")]
print(*v07, sep="\n")
ok &= len(v07) == 2 and any("+30.0pp" in l and "Critical" in l for l in v07) and any("-20.0pp" in l and "Alert" in l for l in v07)
# Own counterexample: two overlapping negatives inside a +30 episode collapse to the larger negative only
out = run([("2026-12-01T14:00Z","y",0.50),("2026-12-01T18:00Z","y",0.78),("2026-12-01T20:00Z","y",0.75),("2026-12-02T08:00Z","y",0.56),("2026-12-02T20:00Z","y",0.80)], dt.date(2026,12,1))
v07 = [l for l in out if l.startswith("VX-ORC-07")]
print(*v07, sep="\n")
neg = [l for l in v07 if "pp" in l and l.split()[4].startswith("-")]
ok &= len(neg) == 1 and "-22.0pp" in neg[0]
# A3: 2027 date -> CANNOT-EVALUATE, no read line; slug matches VX-ORC-06 read band
s6 = "ai-industry-downturn-by-december-31-2026-857"
out = run([("2027-01-04T15:15Z", s6, 0.45), ("2026-12-01T15:15Z", s6, 0.45)], dt.date(2026,11,30))
print(*out, sep="\n")
ok &= any(l.startswith("CANNOT-EVALUATE  2027-01-04") for l in out) and not any("2027-01-04 read" in l for l in out) and any("2026-12-01 read 45.00" in l for l in out)
print("ALL PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
