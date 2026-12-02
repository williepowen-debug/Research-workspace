#!/usr/bin/env python3
"""Apply Production Review 11 re-cut cells to FLEET_MAP.tsv, writing each before-image to
FLEET_MAP_HISTORY.tsv first. Usage: apply_recut.py <recut.json> [...]. Run-local tool.
Refuses a desk with no map row, a cell containing a tab, or a file with CRLF line endings."""
import json, sys
from pathlib import Path
D = Path(__file__).resolve().parents[2]
MAP, HIST = D / "FLEET_MAP.tsv", D / "FLEET_MAP_HISTORY.tsv"
COLS = ["Agent", "Class", "Level", "Conf", "Classification_ref", "Last_scored", "Gaps", "Next_upgrade", "Notes"]
raw = MAP.read_bytes(); hraw = HIST.read_bytes()
assert b"\r\n" not in raw and b"\r\n" not in hraw, "CRLF present"
lines = raw.decode("utf-8").split("\n")
assert lines[0].split("\t") == COLS, lines[0]
idx = {l.split("\t")[0]: i for i, l in enumerate(lines) if l}
hist = hraw.decode("utf-8")
assert hist.endswith("\n")
done = []
for f in sys.argv[1:]:
    for desk, new in json.load(open(f)).items():
        assert desk in idx, f"no map row for {desk}"
        c = lines[idx[desk]].split("\t"); assert len(c) == 9, (desk, len(c))
        if c[5] == "2026-12-02" and c[6] == new["Gaps"]:
            continue
        for k in ("Gaps", "Next_upgrade", "Notes"):
            assert "\t" not in new.get(k, "") and "\n" not in new.get(k, ""), (desk, k)
        before = " | ".join(f"{k}={v}" for k, v in zip(COLS[1:], c[1:]))
        hist += f"{desk}\t2026-12-02\tPR11 before-image (Production Review #11, record upgrades/PRODUCTION_REVIEW_2026-12-02.md): {before}\n"
        was = (c[2], c[3])
        c[2], c[3], c[5], c[6], c[7] = new["Level"], new["Conf"], "2026-12-02", new["Gaps"], new["Next_upgrade"]
        if "Notes" in new: c[8] = new["Notes"]
        lines[idx[desk]] = "\t".join(c)
        done.append(f"{desk} {was[0]}/{was[1]} -> {c[2]}/{c[3]}" + ("  CHANGED" if was != (c[2], c[3]) else ""))
HIST.write_bytes(hist.encode("utf-8")); MAP.write_bytes("\n".join(lines).encode("utf-8"))
print("\n".join(done)); print(len(done), "rows re-cut")
