import re, sys, importlib.util
from pathlib import Path
sys.dont_write_bytecode = True
S = Path(__file__).resolve().parent
v5 = (S / "cr_v5.py").read_text(); v4 = (S / "cr_v4.py").read_text()
blk = lambda t: re.search(r"(def self_hits_split.*?)(?=\ndef classify_self_consumer)", t, re.S).group(1)
hyb = v5.replace(blk(v5), blk(v4))
hyb = hyb.replace("RUNNER_RECORDS = (", "RUNNER_RECORDS = (", 1)
hyb = hyb.replace('REPO = BOND.parent.parent', 'REPO = Path("/home/willi/Research-workspace")')
p = S / "_hybrid_v4funcs_v5fixtures.py"; p.write_text(hyb)
spec = importlib.util.spec_from_file_location("hyb", p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
names = [n for n, _ in m.FIXTURES]
start = next(i for i, n in enumerate(names) if "CATO 12/05 defect 1" in n)
end = next(i for i, n in enumerate(names) if n.startswith("self: rc 0"))
new = m.FIXTURES[start:end] + m._producer_format_test()
fails = [n for n, ok in new if not ok]
print(f"old functions vs v5's new checks: {len(new)} checks, {len(fails)} fail, {len(new)-len(fails)} pass")
for n, ok in new: print(("FAIL " if not ok else "pass ") + n)
