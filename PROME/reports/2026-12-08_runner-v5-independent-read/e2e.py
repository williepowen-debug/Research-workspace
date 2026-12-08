"""End-to-end: the REAL consumer_check.py (copied, unmodified, into a temp workspace) run exactly as the
runner runs it (--agent BOND --strict --self --old OLD --new NEW), captured by the runner's own sh(),
classified by v5 and v4 classify_self_consumer. Nothing is written inside the repository."""
import importlib.util, os, shutil, sys, tempfile, hashlib
from pathlib import Path
S = Path(__file__).resolve().parent
REPO = Path("/home/willi/Research-workspace")
sys.dont_write_bytecode = True
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
v5 = load("cr_v5", S / "cr_v5.py"); v4 = load("cr_v4", S / "cr_v4.py")
OLD, NEW = "QZOLDTOKEN-A", "QZNEWTOKEN-B"   # text needles: 🔴 'exact by construction'

def run(cid, desc, files, symlinks=(), expected="", producer=""):
    with tempfile.TemporaryDirectory(dir=S) as td:
        ws = Path(td)
        (ws / "scripts").mkdir()
        for f in ("consumer_check.py", "ledger_staleness.py"):
            shutil.copy2(REPO / "scripts" / f, ws / "scripts" / f)
        for rel, content in files:
            p = ws / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(content.encode())
        for link, target in symlinks:
            p = ws / link; p.parent.mkdir(parents=True, exist_ok=True); os.symlink(target, p)
        env_cmd = [sys.executable, "-B", "scripts/consumer_check.py", "--agent", "BOND", "--strict", "--self", "--old", OLD, "--new", NEW]
        rc, out = v5.sh(env_cmd, cwd=ws)
        a5, why5 = v5.classify_self_consumer(rc, out)
        a4, _ = v4.classify_self_consumer(rc, out)
        stale_lines = [l for l in out.split("\n") if "STALE ON" in l or l.startswith("        ")]
        print(f"=== {cid}: {desc}\n  expected={expected} | v5={a5} | v4={a4} | rc={rc}\n  v5 reason: {why5}\n  producer: {producer}")
        print("  captured block (repr):")
        for l in stale_lines[:14]:
            print("    " + repr(l))
        return a5

L = "AGENTS/BOND/workbook/VX.tsv"
live = (L, f"score\t{OLD}\tlive claim\n")
rec = ("AGENTS/BOND/registry/closeout_runs/2026-12-01.transcript.md", f"args: superseded {OLD}\n")

run("E0", "control: a record hit and a live hit", [rec, live], expected="FINDINGS", producer="YES")
run("E0b", "control: record hits only", [rec, ("AGENTS/BOND/registry/CLOSEOUT_LOG.tsv", f"row\t{OLD}\n")], expected="RAN", producer="YES")
run("E1", "FF/NEL/LS inside the record's source line, live hit after", [("AGENTS/BOND/registry/closeout_runs/a.md", f"q\x0c\x85         AGENTS/BOND/registry/closeout_runs/a.md:1  [{OLD}]\n"), live], expected="FINDINGS", producer="YES")
run("E2", "CR and CRLF inside the record source file, quoted hit line after the CR; live hit after",
    [("AGENTS/BOND/registry/closeout_runs/a.md", f"q {OLD}\r        AGENTS/BOND/registry/closeout_runs/a.md:1  [{OLD}]\r\nz {OLD}\n"), live], expected="FINDINGS", producer="YES (this IS the producer)")
run("E3", "sibling FILE named 'CLOSEOUT_LOG.tsv:13  [x].md' carrying a live claim; the only hit",
    [("AGENTS/BOND/registry/CLOSEOUT_LOG.tsv:13  [x].md", f"live claim {OLD}\n")], expected="FINDINGS", producer="YES")
# filename-injection: a record path whose directory names contain LF; 2 extra lines; a live hit after it
inj = f"AGENTS/BOND/registry/closeout_runs/q:1  [x]\nz\n        AGENTS/BOND/registry/closeout_runs/r:1  [x]\nz\nzz.md"
run("E4", "record path whose dir names contain 4 LFs (2 hit-shaped segments); live hit sorts after it",
    [(inj, f"t {OLD}\n"), live], expected="FINDINGS", producer="YES (legal Linux names, all physically under closeout_runs/)")
inj_cr = inj.replace("\n", "\r")
run("E5", "same as E4 with CR instead of LF in the names (sh() text=True turns CR into LF)",
    [(inj_cr, f"t {OLD}\n"), live], expected="FINDINGS", producer="YES")
inj1 = f"AGENTS/BOND/registry/closeout_runs/q:1  [x]\n        AGENTS/BOND/registry/closeout_runs/r.md"
run("E6", "one LF in a record path (odd shift); live hit after", [(inj1, f"t {OLD}\n"), live], expected="FINDINGS", producer="YES")
run("E7", "symlink closeout_runs/alias.md -> ../../workbook/VX.tsv (target is itself scanned)", [rec, live],
    symlinks=[("AGENTS/BOND/registry/closeout_runs/alias.md", "../../workbook/VX.tsv")], expected="FINDINGS", producer="YES")
run("E8", "symlink closeout_runs/alias.md -> a live file under BOND/archive/ (excluded from scan) ",
    [rec, ("AGENTS/BOND/archive/old.md", f"x {OLD}\n")], symlinks=[("AGENTS/BOND/registry/closeout_runs/alias.md", "../../archive/old.md")],
    expected="RAN (archive/ is historical by design)", producer="YES")
run("E9", "a record transcript line quoting a full 🔴 header with a count and the needle; live hit after",
    [("AGENTS/BOND/registry/closeout_runs/a.md", f"     🔴 STALE ON A LIVE SURFACE — send the owner a packet (3) {OLD}\n"), live], expected="FINDINGS", producer="YES")
