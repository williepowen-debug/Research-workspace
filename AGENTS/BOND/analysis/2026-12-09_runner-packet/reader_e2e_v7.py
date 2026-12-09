"""Real consumer_check.py (copied, unmodified) in a temp workspace inside THIS folder; classified by frozen v5/v6. Writes only to a temp dir that is removed."""
import importlib.util, os, shutil, sys, tempfile
from pathlib import Path
sys.dont_write_bytecode = True
S = Path(__file__).resolve().parent; REPO = Path("/home/willi/Research-workspace")
def load(n, f):
    sp = importlib.util.spec_from_file_location(n, S / f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
v6 = load("v6", "closeout_run_v6_at_35af0985d2.py"); v7 = load("v7", "closeout_run_v7.py")
OLD, NEW = "QZOLDTOKEN-A", "QZNEWTOKEN-B"
R = "AGENTS/BOND/registry/closeout_runs/"
LIVE = ("AGENTS/BOND/workbook/VX.tsv", f"score\t{OLD}\tlive claim\n")
REC = (R + "2026-12-01.transcript.md", f"args: superseded {OLD}\n")
def run(cid, desc, files, expected):
    with tempfile.TemporaryDirectory(dir=S) as td:
        ws = Path(td); (ws / "scripts").mkdir()
        for f in ("consumer_check.py", "ledger_staleness.py"): shutil.copy2(REPO / "scripts" / f, ws / "scripts" / f)
        for rel, c in files:
            p = ws / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(c.encode())
        rc, out = v6.sh([sys.executable, "-B", "scripts/consumer_check.py", "--agent", "BOND", "--strict", "--self", "--old", OLD, "--new", NEW], cwd=ws)
        a5, _ = v6.classify_self_consumer(rc, out); a6, w6 = v7.classify_self_consumer(rc, out, v7.odd_names(ws / "AGENTS/BOND"))
        print(f"=== {cid}: {desc}\n  expected={expected} v7={a6} v6={a5} rc={rc}  {'<<< DANGEROUS (v7 RAN with a live hit present)' if a6=='RAN' and expected=='FINDINGS' else ''}\n  v7 reason: {w6}")
        for l in [l for l in out.split("\n") if "STALE ON" in l or l.startswith("        ") or l.startswith("           ")][:16]: print("    " + repr(l))
run("E0", "control record+live", [REC, LIVE], "FINDINGS")
run("E0b", "control record only", [REC], "RAN")
run("E3", "sibling 'CLOSEOUT_LOG.tsv:13  [x].md'", [("AGENTS/BOND/registry/CLOSEOUT_LOG.tsv:13  [x].md", f"live {OLD}\n")], "FINDINGS")
inj = f"{R}q:1  [x]\nz\n        {R}r:1  [x]\nz\nzz.md"
run("E4", "LF in dir names (author/reader E4)", [(inj, f"t {OLD}\n"), LIVE], "FINDINGS")
run("E5", "CR in dir names", [(inj.replace("\n", "\r"), f"t {OLD}\n"), LIVE], "FINDINGS")
# reader's own variant X1: longer injection so the first line AFTER the n read pairs is text-shaped, not hit-shaped
inj2 = f"{R}q:1  [x]\n           z\n        {R}r:1  [x]\n           z\n           y\nzz.md"
run("X1", "LF-injected path whose tail begins with a TEXT-shaped line (after-block check sees no hit)", [(inj2, f"t {OLD}\n"), LIVE], "FINDINGS")
# X2: same with CR
run("X2", "X1 with CR", [(inj2.replace("\n", "\r"), f"t {OLD}\n"), LIVE], "FINDINGS")
