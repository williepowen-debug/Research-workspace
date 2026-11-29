# WQ-291 dealer leg for the 11/24 5Y I' fire (91282CRZ6, KB-BND-594): FR2004 3-6Y coupon inventory.
# Window on the letter: PRE as-of 2026-11-18 < auction 2026-11-24 <= POST as-of 2026-11-25. MET iff POST - PRE >= +$8.6B.
# Same construction as analysis/2026-10-01_wq291_grade.py (the 9/23 window). Written 2026-11-29 by BOND (catch-up),
# PRE pinned at this run; POST expected about Thu 12/3 16:15 ET (NY Fed weekly release).
# Riders (travel with ANY verdict): net inventory != proof of warehousing · the funding window for the
# 11/24 fire was never set: UNGRADED · no predictive claim · the sleeve is flat, so a MET is a record and a
# recommendation via TERRY's card + Will, never a BOND action.
# rc: 0 = graded (MET or NOT MET) · 3 = GAP (POST not published) · 2 = fetch failure / PRE mismatch.
# Run from AGENTS/BOND: ../../.venv/bin/python analysis/2026-11-29_catchup/wq291_5y_1124_grade.py
import sys, datetime as dt
sys.path.insert(0, "monitors"); import fr2004_fetch as F

KEY, PRE_D, POST_D, STEP = "PDPOSGSC-G3L6", dt.date(2026, 11, 18), dt.date(2026, 11, 25), 8.6
PRE_EXPECTED = None if len(sys.argv) < 2 else float(sys.argv[1])  # pass the pinned PRE at grade time

try:
    sb = F.current_seriesbreak(dt.date.today())
    m = F.fetch(KEY, sb)
except Exception as e:
    print(f"[wq291] rc=2 FETCH FAILURE — NOT a verdict: {e!r}"); sys.exit(2)
ser = {(d if isinstance(d, dt.date) else dt.date.fromisoformat(str(d))): (float(v) / 1000 if float(v) > 1e4 else float(v)) for d, v in m.items()}
if not ser:
    print("[wq291] rc=2 EMPTY SERIES — NOT a verdict"); sys.exit(2)
latest = max(ser)
print(f"[wq291] {KEY} ({sb}) n={len(ser)} latest as-of {latest} = ${ser[latest]:.3f}B")
for d in sorted(ser)[-6:]:
    print(f"          as-of {d}  ${ser[d]:.3f}B")
pre = ser.get(PRE_D)
if pre is None:
    print(f"[wq291] rc=2 PRE as-of {PRE_D} missing"); sys.exit(2)
if PRE_EXPECTED is not None and abs(pre - PRE_EXPECTED) > 0.0015:
    print(f"[wq291] rc=2 PRE MISMATCH: as-of {PRE_D} = {pre:.3f} vs pinned ${PRE_EXPECTED}B — revised? stop, reconcile before grading"); sys.exit(2)
bar = round(pre + STEP, 3)
print(f"[wq291] PRE as-of {PRE_D} = ${pre:.3f}B  ⇒  MET bar = ${bar:.3f}B (PRE + $8.6B)")
post = ser.get(POST_D)
if post is None:
    print(f"[wq291] rc=3 GAP — as-of {POST_D} not published (latest {latest}). Report GAP, never a pass or a fail.")
    sys.exit(3)
d = post - pre
verdict = "MET" if d >= STEP else "NOT MET"
print(f"[wq291] POST as-of {POST_D} = ${post:.3f}B · Δ vs PRE {d:+.3f}B · step $8.6B · margin {d - STEP:+.3f}B ⇒ {verdict}")
print("[wq291] riders: net inventory ≠ proof of warehousing · funding window UNGRADED · no predictive claim · "
      + ("a MET is a RECOMMENDATION via TERRY's card + Will, never a BOND action (sleeve flat)" if verdict == "MET" else "NOT MET changes no position"))
sys.exit(0)
