#!/usr/bin/env python3
"""Run-local compare (Production Review 11, 2026-12-02): for each FLEET_MAP row, list the OPEN
rows of the desk's prediction ledger(s) at a commit and the IDs whose number does not appear in
the row's Gaps cell. Read-only. Usage, from the repository root:
    python3 AGENTS/DAEDALUS/runs/2026-12-02_PR11/open_list_compare.py <commit>
Limits: reads only tracked files named PREDICTIONS*.tsv (not archive, MIRROR or sub_agents) that
have a Status column and the exact token OPEN; a range such as "HAW-23 to 26" reads as missing
the middle IDs, so every "missing" line is a lead to read, never a verdict. Always exits 0."""
import re, subprocess, sys
C = sys.argv[1]
def sh(*a): return subprocess.run(a, capture_output=True, text=True).stdout
files = sh("git", "ls-tree", "-r", "--name-only", C, "--", "AGENTS").split("\n")
rows = [l.split("\t") for l in open("AGENTS/DAEDALUS/FLEET_MAP.tsv").read().split("\n") if l]
hdr = [i for i, r in enumerate(rows) if r[0] == "Agent"][0]
for r in rows[hdr + 1:]:
    d, gaps = r[0], (r[6] if len(r) > 6 else "")
    led = [f for f in files if f.startswith(f"AGENTS/{d}/") and re.search(r"PREDICTIONS[^/]*\.tsv$", f)
           and "sub_agents" not in f and "archive" not in f.lower() and "MIRROR" not in f]
    openids = []
    for f in led:
        h = None
        for l in sh("git", "show", f"{C}:{f}").split("\n"):
            c = l.split("\t")
            if h is None:
                low = [x.strip().lower() for x in c]
                if "status" in low: h = low.index("status")
                continue
            if len(c) > h and c[h].strip() == "OPEN": openids.append(c[0].strip())
    if not openids: continue
    nums = {n.lstrip("0") for n in re.findall(r"\d+", gaps)}
    missing = [i for i in openids if not re.search(r"(\d+)\D*$", i) or re.search(r"(\d+)\D*$", i).group(1).lstrip("0") not in nums]
    print(f"{d}: OPEN={len(openids)} ledgers={len(led)} number-not-in-cell={missing}")
