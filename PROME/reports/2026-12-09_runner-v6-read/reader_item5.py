import importlib.util, sys, re
from pathlib import Path
sys.dont_write_bytecode = True
S = Path(__file__).resolve().parent
def load(n, f):
    sp = importlib.util.spec_from_file_location(n, S / f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
v6 = load("v6", "closeout_run_v6_at_35af0985d2.py"); v5 = load("v5", "closeout_run_v5_parent.py")
D = Path("/home/willi/Research-workspace/AGENTS/BOND/registry/closeout_runs")
files = sorted(p for p in D.rglob("*") if p.is_file())
print("files:", len(files), "(top-level:", len([p for p in D.iterdir() if p.is_file()]), ")")
shape = re.compile(r"^ {8}\S+:\d+  \[")
tot = dict(files_with_hdr=0, hitshaped=0, v6_rec=0, v6_other=0, v6_incomplete=0, v5_rec=0, v5_other=0, v5_incomplete=0)
for p in files:
    t = p.read_text(errors="replace")
    hs = [l for l in t.split("\n") if shape.match(l)]
    r6 = v6.self_hits_split(t); r5 = v5.self_hits_split(t)
    if "STALE ON A LIVE SURFACE" in t: tot["files_with_hdr"] += 1
    tot["hitshaped"] += len(hs)
    tot["v6_rec"] += len(r6[0]); tot["v6_other"] += len(r6[1]); tot["v6_incomplete"] += (not r6[2]) and ("STALE ON A LIVE" in t)
    tot["v5_rec"] += len(r5[0]); tot["v5_other"] += len(r5[1]); tot["v5_incomplete"] += (not r5[2]) and ("STALE ON A LIVE" in t)
    if len(hs) or r6[1] or ((not r6[2]) and "STALE ON A LIVE" in t): print(p.name, "hitshaped", len(hs), "v6", len(r6[0]), len(r6[1]), r6[2], "v5", len(r5[0]), len(r5[1]), r5[2])
print(tot)
