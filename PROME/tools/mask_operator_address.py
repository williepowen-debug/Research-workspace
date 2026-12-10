#!/usr/bin/env python3
"""mask_operator_address.py — replace the operator's personal address in named files (WQ-884 A, Will 2026-12-10).

The address is never typed: it is read from the ignored local setting SEC_CONTACT
(`scripts/sec_contact.py`, FORGE/tools/market-data/.env) and this tool prints counts
only. Root `CLAUDE.md` § Data Hygiene, Blocked sites: the address is never written in
a committed file, a command, a message or a log.

  mask_operator_address.py PATH [PATH ...]   replace every occurrence (any letter case) in
                                             each named file with the placeholder; bytes
                                             outside the match are untouched (line endings kept)
  mask_operator_address.py --count PATH ...  count only, change nothing
  mask_operator_address.py --scan            list every tracked file that still holds it,
                                             with its count (slow: reads the whole repository)

rc 0 done · rc 2 the local setting holds no address (cannot evaluate; nothing changed).
Run from anywhere inside the repository. A desk names ONLY its own files.
"""
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
sys.path.insert(0, str(ROOT / "scripts"))
PLACEHOLDER = b"[address removed, WQ-884]"
ADDRESS = re.compile(r"[A-Za-z0-9._+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")


def own_address():
    import sec_contact
    m = ADDRESS.search(sec_contact._read())
    return m.group(0) if m else None


def main(argv):
    own = own_address()
    if own is None:
        print("MASK ✗ rc 2 — SEC_CONTACT holds no address on this machine: cannot evaluate, nothing changed "
              "(see PROME/MACHINE_LOCAL.md)")
        return 2
    pat = re.compile(re.escape(own.encode("utf-8")), re.I)
    if argv == ["--scan"]:
        fd, name = tempfile.mkstemp(prefix="mask-", dir=os.environ.get("XDG_RUNTIME_DIR") or None)
        try:
            os.write(fd, own.encode("utf-8") + b"\n")
            os.close(fd)
            out = subprocess.run(["git", "grep", "-I", "-c", "-i", "-F", "-f", name, "--", "."],
                                 cwd=ROOT, capture_output=True, text=True).stdout
        finally:
            os.unlink(name)
        rows = [l.rsplit(":", 1) for l in out.splitlines() if l]
        for path, n in sorted(rows):
            print(f"{int(n):>3}  {path}")
        print(f"MASK scan: {len(rows)} tracked file(s) hold the address, {sum(int(n) for _, n in rows)} line(s)")
        return 0
    count_only = argv[:1] == ["--count"]
    paths = argv[1:] if count_only else argv
    if not paths:
        print(__doc__)
        return 0
    total = 0
    for p in paths:
        f = Path(p) if Path(p).is_absolute() else Path.cwd() / p
        raw = f.read_bytes()
        new, n = pat.subn(PLACEHOLDER, raw)
        total += n
        if n and not count_only:
            f.write_bytes(new)
        print(f"{n:>3} {'found' if count_only else 'replaced'}  {p}")
    print(f"MASK {'count' if count_only else 'done'}: {total} occurrence(s) in {len(paths)} file(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
