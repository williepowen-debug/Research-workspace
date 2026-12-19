"""Offline fixture test for routine_check.band_scan.
DAEDALUS review 2026-11-29 (findings 1-3) and the PROME independent read 2026-11-30 (rows 4, 6-8; repair 2026-12-01).
Run: python3 tools/test_band_scan.py  -> ALL PASS / FAIL. Writes only to a temp dir."""
import sys, os, io, contextlib, datetime as dt, importlib.util, tempfile
spec = importlib.util.spec_from_file_location("rc", os.path.join(os.path.dirname(os.path.abspath(__file__)), "routine_check.py"))
rc = importlib.util.module_from_spec(spec); spec.loader.exec_module(rc)
TMP = tempfile.mkdtemp()
rc.WATCHLIST = os.path.join(TMP, "watchlist.tsv")
with open(rc.WATCHLIST, "w") as f:
    f.write("# fixture\nE\tevent\tev\tT2\tPROME\nM\tmarket\tx\tT1\tPROME\n")
H = "ts\tslug\tlabel\ttier\tyes_prob\tvolume\tliquidity\td1\td7\tend\tthin\n"
def run(rows, since):
    p = os.path.join(TMP, "odds.tsv")
    with open(p, "w") as f:
        f.write(H)
        for r in rows:
            ts, slug, pr = r[:3]
            end = r[3] if len(r) > 3 else "2027-01-01"
            vol = r[4] if len(r) > 4 else 1
            f.write(f"{ts}\t{slug}\tL\tT1\t{pr}\t{vol}\t9000\t0\t0\t{end}\tFalse\n")
    rc.ODDS = p
    return [l for _, _, l in rc.band_scan(since)]
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)
# A2: DAEDALUS fixture
out = run([("2026-12-01T14:00Z","x",0.50),("2026-12-01T20:00Z","x",0.75),("2026-12-02T08:00Z","x",0.55),("2026-12-02T20:00Z","x",0.80)], dt.date(2026,12,1))
v07 = [l for l in out if l.startswith("VX-ORC-07")]
check("A2 opposite-sign pair prints", len(v07) == 2 and any("+30.0pp" in l and "Critical" in l for l in v07) and any("-20.0pp" in l and "Alert" in l for l in v07))
# Own counterexample: two overlapping negatives inside a +30 episode collapse to the larger negative only
out = run([("2026-12-01T14:00Z","y",0.50),("2026-12-01T18:00Z","y",0.78),("2026-12-01T20:00Z","y",0.75),("2026-12-02T08:00Z","y",0.56),("2026-12-02T20:00Z","y",0.80)], dt.date(2026,12,1))
neg = [l for l in out if l.startswith("VX-ORC-07") and l.split()[4].startswith("-")]
check("same-sign collapse", len(neg) == 1 and "-22.0pp" in neg[0])
# A3: 2028 date (no calendar; 2027 was added 2026-12-19) -> CANNOT-EVALUATE, no read line; slug matches VX-ORC-06 read band
s6 = "ai-industry-downturn-by-december-31-2026-857"
out = run([("2028-01-04T15:15Z", s6, 0.45), ("2026-12-01T15:15Z", s6, 0.45)], dt.date(2026,11,30))
check("A3 calendar", any(l.startswith("CANNOT-EVALUATE  2028-01-04") for l in out) and not any("2028-01-04 read" in l for l in out) and any("2026-12-01 read 45.00" in l for l in out))
# T2 (reader): Fri 40 -> Mon 65, no weekend rows -> UNKNOWN span, no touch
out = run([("2026-12-04T15:15Z","x",0.40),("2026-12-07T15:15Z","x",0.65)], dt.date(2026,12,4))
check("T2 weekend gap UNKNOWN", any(l.startswith("UNKNOWN  VX-ORC-07  12-04T15:15Z -> 12-07T15:15Z  1 pin") and "+25.0pp" in l for l in out) and not any(l.startswith("VX-ORC-07") for l in out))
# T3 (reader): 48h01m apart -> UNKNOWN; exactly 48h -> pair prints
out = run([("2026-11-30T15:15Z","x",0.40),("2026-12-02T15:16Z","x",0.65)], dt.date(2026,11,30))
check("T3 48h01m UNKNOWN", any(l.startswith("UNKNOWN") for l in out) and not any(l.startswith("VX-ORC-07") for l in out))
out = run([("2026-11-30T15:15Z","x",0.40),("2026-12-02T15:15Z","x",0.65)], dt.date(2026,11,30))
check("T3b exactly 48h prints", any(l.startswith("VX-ORC-07") and "+25.0pp" in l for l in out) and not any(l.startswith("UNKNOWN") for l in out))
# T4 (reader): Updated is a UTC stamp; 12/02T01:00Z = 12/01 ET
check("T4 Updated UTC -> ET date", rc.updated_et_date("2026-12-02T01:00Z") == dt.date(2026,12,1) and rc.updated_et_date("2026-11-30T22:5xZ") == dt.date(2026,11,30) and rc.updated_et_date("2026-12-01") == dt.date(2026,12,1))
out = run([("2026-12-01T15:15Z","x",0.40),("2026-12-02T02:00Z","x",0.55)], rc.updated_et_date("2026-12-02T01:00Z"))
check("T4 post-grade evening pair prints", any(l.startswith("VX-ORC-07") and "+15.0pp" in l for l in out))
# T1 (reader): event slug, end changes 12-07 -> 12-14, 55 -> 30 = leg switch, not a move
out = run([("2026-12-01T15:15Z","ev",0.55,"2026-12-07"),("2026-12-02T15:15Z","ev",0.30,"2026-12-14")], dt.date(2026,12,1))
check("T1 end-change leg switch not differenced", not any(l.startswith("VX-ORC-07") for l in out) and any("leg or end-date change" in l for l in out))
# Own: same end, cumulative volume falls (a different leg) -> leg switch
out = run([("2026-12-01T15:15Z","ev",0.55,"2026-12-31",50000),("2026-12-02T15:15Z","ev",0.20,"2026-12-31",8000)], dt.date(2026,12,1))
check("volume-drop leg switch not differenced", not any(l.startswith("VX-ORC-07") for l in out) and any("leg or end-date change" in l for l in out))
# Own: real move on an event pin (same end, volume rising) prints with the confirm-leg tag
out = run([("2026-12-01T15:15Z","ev",0.55,"2026-12-31",50000),("2026-12-02T15:15Z","ev",0.30,"2026-12-31",60000)], dt.date(2026,12,1))
check("event-pin move tagged", any(l.startswith("VX-ORC-07") and "-25.0pp" in l and "confirm same leg" in l for l in out))
# Own: market-type slug gets no tag
out = run([("2026-12-01T15:15Z","x",0.55),("2026-12-02T15:15Z","x",0.30)], dt.date(2026,12,1))
check("market pin untagged", any(l.startswith("VX-ORC-07") and "confirm" not in l for l in out))
# Repair 2026-12-05 (PROME packet 12/04): market pin, blank volume on either end or inside the pair -> tagged
out = run([("2026-12-01T15:15Z","x",0.55,"2027-01-01",""),("2026-12-02T15:15Z","x",0.30,"2027-01-01",60000)], dt.date(2026,12,1))
check("blank-volume market pair tagged (first row blank)", any(l.startswith("VX-ORC-07") and "-25.0pp" in l and "volume blank" in l for l in out))
out = run([("2026-12-01T15:15Z","x",0.55,"2027-01-01",50000),("2026-12-02T15:15Z","x",0.30,"2027-01-01","")], dt.date(2026,12,1))
check("blank-volume market pair tagged (last row blank)", any(l.startswith("VX-ORC-07") and "-25.0pp" in l and "volume blank" in l for l in out))
out = run([("2026-12-01T15:15Z","x",0.55,"2027-01-01",50000),("2026-12-01T20:00Z","x",0.50,"2027-01-01",""),("2026-12-02T15:15Z","x",0.30,"2027-01-01",8000)], dt.date(2026,12,1))
check("blank row hides a volume fall: pair across it tagged", any(l.startswith("VX-ORC-07") and "-25.0pp" in l and "volume blank" in l for l in out))
# Neighbour (overlap): blank volume OUTSIDE the pair does not tag it
out = run([("2026-11-28T15:15Z","x",0.90,"2027-01-01",""),("2026-12-01T15:15Z","x",0.55,"2027-01-01",50000),("2026-12-02T15:15Z","x",0.30,"2027-01-01",60000)], dt.date(2026,12,2))
pair = [l for l in out if l.startswith("VX-ORC-07") and "12-01T15:15Z -> 12-02T15:15Z" in l]
check("blank volume outside the pair: untagged", len(pair) == 1 and "volume blank" not in pair[0])
# Neighbour: event pin with blank volume keeps one tag, not two
out = run([("2026-12-01T15:15Z","ev",0.55,"2026-12-31",""),("2026-12-02T15:15Z","ev",0.30,"2026-12-31",60000)], dt.date(2026,12,1))
check("event pin + blank volume: one tag", any(l.startswith("VX-ORC-07") and l.count("confirm same leg") == 1 for l in out))
# Residue 1 of PROME's 12/11 independent read: a 'nan' / 'inf' volume cell is blank, not a number
check("_f: nan, NaN, inf are None; 0 and 5.5 are numbers", rc._f("nan") is None and rc._f("NaN") is None and rc._f("inf") is None and rc._f("0") == 0.0 and rc._f("5.5") == 5.5)
out = run([("2026-12-01T15:15Z","x",0.55,"2027-01-01",50000),("2026-12-01T20:00Z","x",0.50,"2027-01-01","nan"),("2026-12-02T15:15Z","x",0.30,"2027-01-01",8000)], dt.date(2026,12,1))
check("nan volume inside a market pair: tagged volume blank", any(l.startswith("VX-ORC-07") and "-25.0pp" in l and "volume blank" in l for l in out))
# Neighbour (missing information): a 'nan' yes_prob row is skipped, not differenced
out = run([("2026-12-01T15:15Z","x",0.55),("2026-12-01T20:00Z","x","nan"),("2026-12-02T15:15Z","x",0.30)], dt.date(2026,12,1))
check("nan yes_prob row skipped; real pair still prints", any(l.startswith("VX-ORC-07") and "-25.0pp" in l for l in out) and not any("nan" in l.lower() for l in out))
# Residue (DAEDALUS): CANNOT-EVALUATE is not counted as a touch in the summary
run([("2028-01-04T15:15Z", s6, 0.10)], dt.date(2026,12,1))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    rc.bands_main(["--since", "2026-12-01"])
txt = buf.getvalue()
check("residue: CANNOT not a touch", "BAND-SCAN 0 touches" in txt and "1 CANNOT-EVALUATE" in txt and "NOT clean" in txt)
# Float residue (2026-12-19): the bands are strict, so an exact 10.0 move is no touch and 10.1 is one.
pair = lambda a, b: [l for l in run([("2026-12-01T15:15Z","z",a),("2026-12-02T15:15Z","z",b)], dt.date(2026,12,1)) if l.startswith("VX-ORC-07")]
check("exact 10.0 is not a touch, 10.1 is", pair(0.56, 0.46) == [] and len(pair(0.561, 0.46)) == 1)
# A RETIRED row keeps its last Updated forever, so it must not hold the scan window open (2026-12-19).
rc.VX = os.path.join(TMP, "vx.tsv")
with open(rc.VX, "w") as f:
    f.write("ID\tCurrent\tUpdated\nVX-ORC-12\tRETIRED 2026-12-09 - x\t2026-12-09T19:14Z\nVX-ORC-07\tlive\t2026-12-19T21:40Z\n")
check("retired row does not set the window", rc.last_graded_date() == dt.date(2026,12,19))
# 2027 calendar (2026-12-19): an ordinary day is read; New Year's Day and an observed holiday are not.
out = run([(f"{d}T15:15Z", s6, 0.45) for d in ("2027-01-01", "2027-01-04", "2027-06-18", "2027-07-05", "2027-12-24")], dt.date(2026,12,1))
check("2027 calendar", [l.split()[1] for l in out if l.startswith("VX-ORC-06")] == ["2027-01-04"] and not any("CANNOT" in l for l in out))
# CATO RC14-5: every receipt of a day prints (12/14 had OK on one box and FAIL on the other).
R = lambda st, h: {"status": st, "host": h}
check("all attempts print", rc.attempts_text([R("OK","A"), R("FAIL","B")]) == "routine OK on A · FAIL on B")
check("one attempt, none", rc.attempts_text([R("OK","A")]) == "routine OK on A" and rc.attempts_text(None) == "live session (no routine row)")
print("ALL PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
