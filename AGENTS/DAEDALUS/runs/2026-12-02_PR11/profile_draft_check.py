#!/usr/bin/env python3
"""Check a profile draft's evidence file against a pinned commit (Production Review 11, 2026-12-02).

Usage: profile_draft_check.py <DESK> [--commit 46bee4f26c]
Opens each cited path at the commit and looks for the quote within two lines of the cited line
(BYTES=<n> rows compare the blob size). Prints every failing row.

What a PASS means: each citation exists where the drafter said. It does NOT mean the claim built
on the citation is true, and it says nothing about statements the drafter did not cite.
rc 0 = every row found; rc 1 = at least one row not found or fewer than 25 rows; rc 2 = cannot run.
"""
import subprocess, sys
from pathlib import Path

ROOT = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip())


def show(commit, path):
    r = subprocess.run(["git", "show", f"{commit}:{path}"], capture_output=True, cwd=ROOT)
    return r.stdout if r.returncode == 0 else None


def main(argv):
    if not argv or argv[0].startswith("-"):
        print(__doc__); return 2
    desk = argv[0]
    commit = argv[argv.index("--commit") + 1] if "--commit" in argv else "46bee4f26c"
    ev = ROOT / "AGENTS/DAEDALUS/profiles/_drafts" / f"{desk}_2026-12-02.evidence.tsv"
    draft = ROOT / "AGENTS/DAEDALUS/profiles/_drafts" / f"{desk}_2026-12-02.md"
    if not ev.exists() or not draft.exists():
        print(f"PROFILE-DRAFT [{desk}] CANNOT-EVALUATE: looked for {draft.name} and {ev.name} in profiles/_drafts; at least one is missing"); return 2
    rows = [l.split("\t") for l in ev.read_text(encoding="utf-8").splitlines() if l.strip()]
    rows = [r for r in rows if r[0] != "section"]
    bad, cache = [], {}
    for n, r in enumerate(rows, 1):
        if len(r) < 5:
            bad.append((n, "row has fewer than 5 fields", "\t".join(r)[:120])); continue
        _, claim, path, line, quote = r[:5]
        if path not in cache:
            cache[path] = show(commit, path)
        blob = cache[path]
        if blob is None:
            bad.append((n, f"path not in {commit}", path)); continue
        if quote.startswith("BYTES="):
            want = int(quote[6:].replace(",", ""))
            if len(blob) != want:
                bad.append((n, f"size is {len(blob)} B, cited {want}", path))
            continue
        lines = blob.decode("utf-8", "replace").splitlines()
        try:
            ln = int(line)
        except ValueError:
            bad.append((n, "line is not a number", f"{path}:{line}")); continue
        window = "\n".join(lines[max(0, ln - 3):ln + 2])
        if quote.strip() not in window:
            where = [i + 1 for i, t in enumerate(lines) if quote.strip() in t]
            bad.append((n, "quote not within 2 lines of the cited line" + (f" (found at line {where[0]})" if where else " (found nowhere in the file)"), f"{path}:{line} «{quote[:60]}»"))
    size = draft.stat().st_size
    for n, why, what in bad:
        print(f"  ❌ row {n}: {why}: {what}")
    few = len(rows) < 25
    print(f"PROFILE-DRAFT [{desk}] at {commit}: {len(rows)} evidence rows, {len(rows) - len(bad)} found, {len(bad)} not found"
          f"{' — FEWER THAN 25 ROWS' if few else ''}; draft {size:,} B{' — OVER 16,000 B' if size > 16000 else ''}. "
          "A found row proves the citation exists, not that the claim is true.")
    return 1 if (bad or few) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
