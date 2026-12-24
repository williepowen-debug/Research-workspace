#!/usr/bin/env python3
"""SR-1 closure test (CATO's, applied to DAEDALUS's readers). Read-only on the repository: every write is in a temp dir.

Moves COPIES of HAWK's and ZHAO's live ledgers with the real mover (prediction_move.convert, in memory), then reads
the moved copies with scorecard.py and dark_window_check.py at v1.4 (taken from git at PIN) and at the working-tree
version. Passes when, at the working-tree version:
  C1  no row is resolved in the window because of the mover's bound, and every such row is listed date NOT-SEEN;
  C2  every row v1.4 dated from an ordinary exact date is dated the same way now (nothing else moved);
  C3  an ordinary exact 2026-12-24 appended to each copy still reads and counts;
  C4  in dark-window replay as of 2026-12-01 (one date) no closed, marked row is counted open.
C2 compares 2026 dates only. This is a PRE-MOVE test: once HAWK's or ZHAO's real ledger is moved, or a desk fills its
empty closed dates, there is nothing for it to see and it says CANNOT-TEST, rc 2, never a pass.
Usage (repository root): python3 AGENTS/DAEDALUS/runs/2026-12-24_SCORECARD_V1_5_REPAIR/closure_test.py
rc 0 = all four hold on every ledger · rc 1 = a condition failed · rc 2 = CANNOT-TEST
"""
import importlib.util
import os
import subprocess
import sys
import tempfile
import datetime as dt

PIN = "ff499e689f"   # last commit carrying scorecard.py v1.4 and the unrepaired dark_window_check.py
ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip()
SCR = os.path.join(ROOT, "AGENTS", "DAEDALUS", "scripts")
LEDGERS = ["AGENTS/HAWK/thesis/PREDICTIONS.tsv", "AGENTS/ZHAO/workbook/PREDICTIONS.tsv"]
MARK = "before 2026-12-24"
sys.path.insert(0, SCR)
import prediction_move  # noqa: E402


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def main():
    fails = 0

    def chk(ok, msg):
        nonlocal fails
        fails += not ok
        print(("  PASS " if ok else "  FAIL ") + msg)

    with tempfile.TemporaryDirectory() as td:
        for f in ("scorecard.py", "dark_window_check.py"):       # v1.4 pair, side by side so the old checker imports the old reader
            src = subprocess.run(["git", "show", f"{PIN}:AGENTS/DAEDALUS/scripts/{f}"], capture_output=True, text=True, check=True, cwd=ROOT).stdout
            os.makedirs(os.path.join(td, "old"), exist_ok=True)
            open(os.path.join(td, "old", f), "w", encoding="utf-8").write(src)
        reg = os.path.join(td, "LEDGERS.tsv")
        lines = ["# r", "path\tstatus_col\tdate_col\tdate_source\toutcome_col\tstatus"]
        marked = {}
        for rel in LEDGERS:
            desk = rel.split("/")[1]
            try:
                text, n, _mp, _extra = prediction_move.convert(open(os.path.join(ROOT, rel), encoding="utf-8").read())
            except SystemExit as exc:
                print(f"SR-1 CLOSURE CANNOT-TEST: the mover refused {rel}: {exc}")
                return 2
            rows = [ln.split("\t") for ln in text.split("\n") if ln.strip() and not ln.startswith("#")]
            h = rows[0]
            marked[desk] = [r[0].strip() for r in rows[1:] if r[h.index("Date_Resolved")].startswith(MARK)]
            ctl = dict(zip(h, [""] * len(h)))
            ctl.update(ID=f"CTL-{desk}", Date_Made="2026-12-01", Prediction="control", Status="HIT", Date_Resolved="2026-12-24", Outcome="control")
            text = text.rstrip("\n") + "\n" + "\t".join(ctl[c] for c in h) + "\n"
            os.makedirs(os.path.dirname(os.path.join(td, rel)))
            open(os.path.join(td, rel), "w", encoding="utf-8").write(text)
            lines.append(f"{rel}\tStatus\tDate_Resolved\tCOLUMN\tOutcome\tLIVE")
            print(f"moved copy {desk}: {n} rows, {len(marked[desk])} carry the bound: {', '.join(marked[desk]) or 'none'}")
            if not marked[desk]:
                print(f"SR-1 CLOSURE CANNOT-TEST: {desk}'s moved copy carries no bound, so the defect cannot be shown on it")
                return 2
        open(reg, "w", encoding="utf-8").write("\n".join(lines) + "\n")
        open(os.path.join(td, "GATES.tsv"), "w").write("gate_id\tregistered\towner\tcondition\tconsequence_on_fire\tstate\n")

        out = {}
        for tag, d in (("v1.4", os.path.join(td, "old")), ("now", SCR)):
            sys.path.insert(0, d)
            for m in ("scorecard", "dark_window_check"):
                sys.modules.pop(m, None)
            sc = load("scorecard", os.path.join(d, "scorecard.py"))
            dw = load("dark_window_check", os.path.join(d, "dark_window_check.py"))
            sys.path.remove(d)
            sc.ROOT, sc.REGISTRY = td, reg
            dw.ROOT = td
            for win in (("2026-12-18", "2026-12-24"), ("2026-01-01", "2026-12-31")):
                res, _nf, cannot = sc.col2_forecasts(*win)
                assert not cannot, cannot
                out[tag, win] = {r["path"].split("/")[1]: ({x[0]: x[2] for x in r["in_window"]}, [x[0] for x in r["date_not_seen"]]) for r in res}
            tests, _c, _e = dw.open_tests(reg, dt.date(2026, 12, 1), False)
            out[tag, "replay"] = tests
            print(f"[{tag}] {sc.VERSION[:22]}")

        wk, yr = ("2026-12-18", "2026-12-24"), ("2026-01-01", "2026-12-31")
        for desk in marked:
            old_in, _ = out["v1.4", wk][desk]
            new_in, new_ns = out["now", wk][desk]
            by_mark_old = sorted(i for i in old_in if i in marked[desk])
            print(f"{desk} window 12/18 to 12/24 · v1.4 counted as resolved: {sorted(old_in)} · now: {sorted(new_in)}")
            chk(by_mark_old == sorted(marked[desk]), f"{desk} control: v1.4 DID count every marked row as resolved 2026-12-24 ({by_mark_old}), so the test can see the defect")
            chk(not [i for i in new_in if i in marked[desk]] and all(i in new_ns for i in marked[desk]),
                f"{desk} C1: now no marked row is resolved in the window; all {len(marked[desk])} are listed date NOT-SEEN")
            oy, ny = out["v1.4", yr][desk][0], out["now", yr][desk][0]
            same = {i: d for i, d in oy.items() if i not in marked[desk]}
            chk(ny == same, f"{desk} C2: the {len(same)} rows dated from an exact date in 2026 read identically at both versions; only the marked rows left the set")
            chk(new_in.get(f"CTL-{desk}") == "2026-12-24", f"{desk} C3: an ordinary exact 2026-12-24 still reads and counts")
            ro = [i for i in out["v1.4", "replay"].get(desk, []) if i in marked[desk]]
            rn = [i for i in out["now", "replay"].get(desk, []) if i in marked[desk]]
            chk(not rn and ro == marked[desk], f"{desk} C4: replay as of 2026-12-01 · v1.4 counted {len(ro)} closed marked row(s) as open · now {len(rn)}")
    print("SR-1 CLOSURE " + ("PASS" if not fails else f"FAIL ({fails})"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
