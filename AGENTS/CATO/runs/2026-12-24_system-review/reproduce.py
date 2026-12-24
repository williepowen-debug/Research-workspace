#!/usr/bin/env python3
"""Read-only reproduction of SR-1 and migration text retention at pinned revisions.

Run from the repository root with PYTHONDONTWRITEBYTECODE=1. No history grading,
network, live report generation, ledger edits, or writes are performed.
"""
import subprocess
import types
from pathlib import Path

ROOT = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
BASE = "eb8a6ec13ac4c6305d0da77bea37428be38718b9"
HEAD = "8ae43ea3ccb7415ae5347ef36fe270bbf68c3d9e"


def blob(ref, path):
    return subprocess.check_output(["git", "show", f"{ref}:{path}"], cwd=ROOT, text=True)


def module(path):
    m = types.ModuleType("cato_review_" + Path(path).stem)
    m.__file__ = str(ROOT / path)
    exec(compile(blob(HEAD, path), m.__file__, "exec"), m.__dict__)
    return m


changed = subprocess.check_output(["git", "diff", "--name-only", BASE, HEAD], cwd=ROOT, text=True).splitlines()
total = 0
for path in (p for p in changed if p.endswith("/PREDICTIONS.tsv")):
    def rows(ref):
        return [line.split("\t") for line in blob(ref, path).split("\n") if line.strip() and not line.startswith("#")]
    before, after = rows(BASE), rows(HEAD)
    assert len(before) == len(after), path
    for old, new in zip(before[1:], after[1:]):
        assert old[0] == new[0], (path, "row order/ID changed")
        for column, cell in zip(before[0], old):
            assert not cell.strip() or any(cell in value for value in new), (path, old[0], column)
    total += len(after) - 1
    print(path, len(after) - 1, "rows; all nonempty old cell text retained in corresponding row")
assert total == 96

fr = module("PROME/tools/forecast_report.py")
sc = module("AGENTS/DAEDALUS/scripts/scorecard.py")
path = "AGENTS/VIOLET/workbook/PREDICTIONS.tsv"
fr.registry_full = lambda: [(path, "Status", "Outcome", "Date_Resolved", "COLUMN", "extra")]
fr.owner_events = lambda _: {}  # VIOLET has no event-convention override relevant to this probe
for ref in (BASE, HEAD):
    text = blob(ref, path)
    def norm_rows(_, line_numbers):
        header, records = fr.split_ledger(text)
        line_numbers.extend(range(2, len(records) + 2))
        return header, records
    fr.norm_rows = norm_rows
    result, defects = fr.read_all(sc.bucket)
    dated = [(r["id"], str(r["resolved"])) for r in result if r["resolved"]]
    print(ref[:10], "resolution dates:", dated)
    assert not defects
    assert len(dated) == (0 if ref == BASE else 13)
    if ref == HEAD:
        assert all(d == "2026-12-24" for _, d in dated)
print("SR-1 reproduced: the bound 'before 2026-12-24' becomes an exact resolution date.")
