"""Write the producer's line-1 dead banner INTO the first non-blank line of each dated evidence record
(.md/.txt under analysis/ and reports/ whose own folder or file name starts YYYY-MM-DD <= CUTOFF).
No line is added, so every file:line citation keeps its target. --apply to write; default is a dry run."""
import re, sys, importlib.util
from pathlib import Path
ROOT = Path("/home/willi/Research-workspace"); BOND = ROOT / "AGENTS/BOND"
sys.path.insert(0, str(ROOT / "scripts")); sys.dont_write_bytecode = True
s = importlib.util.spec_from_file_location("cc", ROOT / "scripts/consumer_check.py"); cc = importlib.util.module_from_spec(s); s.loader.exec_module(cc)
CUTOFF, STAMP = "2026-12-08", "2026-12-09"
BANNER = f"FROZEN {STAMP} — dated record, not maintained; STATUS is canonical · "
DATED = re.compile(r"^(\d{4}-\d{2}-\d{2})")
apply = "--apply" in sys.argv
todo, skipped, already, refused = [], [], [], []
for top in ("analysis", "reports"):
    for p in sorted((BOND / top).rglob("*")):
        if not p.is_file() or p.suffix.lower() not in (".md", ".txt"):
            continue
        rel = p.relative_to(BOND)
        if "raw" in rel.parts:
            skipped.append((rel, "raw/ input")); continue
        m = DATED.match(rel.parts[1])
        if not m or m.group(1) > CUTOFF:
            skipped.append((rel, "undated or after cutoff")); continue
        if cc.file_is_dead(p, False):
            already.append(rel); continue
        b = p.read_bytes()
        lines = b.split(b"\n")
        k = next((i for i, l in enumerate(lines) if l.strip()), None)
        if k is None:
            skipped.append((rel, "empty")); continue
        line = lines[k].decode("utf-8")
        pre = re.match(r"^[#>*_\-| \t]*", line).group(0)
        if len(pre) > 12:
            pre = ""
        lines[k] = (pre + BANNER + line[len(pre):]).encode("utf-8")
        new = b"\n".join(lines)
        assert new.count(b"\n") == b.count(b"\n")
        todo.append((p, rel, new))
for p, rel, new in todo:
    if apply:
        p.write_bytes(new)
        if not cc.file_is_dead(p, False):
            refused.append(rel)
print(f"to banner: {len(todo)} · already dead: {len(already)} · skipped: {len(skipped)} · applied: {apply} · NOT recognized after write: {len(refused)}")
for r in refused: print("  NOT RECOGNIZED", r)
if not apply:
    for _, r, n in todo[:4]: print("  e.g.", r, "->", n.split(b"\n")[next(i for i,l in enumerate(n.split(b'\n')) if l.strip())][:110].decode("utf-8", "replace"))
    print("  skipped kinds:", sorted({w for _, w in skipped}))
