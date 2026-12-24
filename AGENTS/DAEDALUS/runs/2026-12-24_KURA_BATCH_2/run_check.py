#!/usr/bin/env python3
"""Read-only check of one KURA run, from the repository root: run_check.py DESK [--rev COMMIT] [--report PATH]
1. Every queue row has 10 tab-separated fields; QIDs are unique; every QID has a '### QID' section in a report.
2. Each quoted OLD text the report gives for a named row and field occurs exactly once in that field of KB.tsv
   (whole-cell fields and 'null' / '(empty)' are compared as the whole cell). Four report forms are read (two added for VIOLET's run): a
   '**ROW[, line N], Field**' heading followed by Old / New, and a table row '| ROW | line | Field | `old` | `new` |'.
3. KB.tsv has no uncommitted change.
It checks targeting only: that an edit can be applied where it says. It says nothing about whether the NEW text is true.
A heading it cannot pair with an Old text is counted UNPARSED, never as a pass. rc 0 clean, 1 a finding, 2 cannot check.
DAEDALUS, 2026-12-24."""
import glob, re, subprocess, sys
a = sys.argv[1:]
desk = a[0]
rev = a[a.index("--rev") + 1] if "--rev" in a else None
wb = f"AGENTS/{desk}/workbook"
reports = [a[a.index("--report") + 1]] if "--report" in a else sorted(glob.glob(f"{wb}/kura_runs/RUN_*.md"))
kbtxt = (subprocess.run(["git", "show", f"{rev}:{wb}/KB.tsv"], capture_output=True, text=True, check=True).stdout
         if rev else open(f"{wb}/KB.tsv", encoding="utf-8").read())
lines = kbtxt.split("\n")
hdr = next(l for l in lines if l.startswith("ID\t")).split("\t")
rows = {}
for l in lines:
    if l.startswith("KB-"):
        rows.setdefault(l.split("\t")[0], []).append(l.split("\t"))
bad = 0
q = [l.rstrip("\n").split("\t") for l in open(f"{wb}/KURA_QUEUE.tsv", encoding="utf-8") if l.strip()][1:]
nf = [r[0] for r in q if len(r) != 10]
dup = sorted({r[0] for r in q if [x[0] for x in q].count(r[0]) > 1})
rep = "\n".join(open(p, encoding="utf-8").read() for p in reports)
nosec = [r[0] for r in q if not re.search(rf"^### {re.escape(r[0])}\b", rep, re.M)]
print(f"[{desk}] queue rows {len(q)} · not 10 fields: {nf or 'none'} · duplicate QIDs: {dup or 'none'} · no report section: {nosec or 'none'}")
bad += bool(nf or dup or nosec)
WHOLE = {"Status", "Stale_By", "Epistemic", "Group", "Conf", "Date"}
def norm(rid):
    if rid in rows: return rid
    m = re.match(r"(KB-[A-Z]+-)0*(\d+)$", rid)
    for k in rows:
        mk = re.match(r"(KB-[A-Z]+-)0*(\d+)$", k)
        if m and mk and m.group(1) == mk.group(1) and int(m.group(2)) == int(mk.group(2)): return k
    return rid
def check(rid, field, old):
    rid = norm(rid)
    if rid not in rows: return "ROW-NOT-FOUND"
    if len(rows[rid]) != 1: return "ROW-ID-REPEATS"
    if field not in hdr: return "FIELD-NOT-FOUND"
    cell = rows[rid][0][hdr.index(field)] if hdr.index(field) < len(rows[rid][0]) else ""
    if old in ("(empty)", "null", "") or field in WHOLE:
        want = "" if old == "(empty)" else old
        return "OK" if cell.strip() == want.strip() else "CELL-DIFFERS"
    n = cell.count(old)
    return "OK" if n == 1 else f"OLD-FOUND-{n}-TIMES"
res, notes, unparsed = {}, [], 0
H = re.compile(r"\*\*(KB-[A-Z]+-\d+)(?:,? \(?(?:KB\.tsv )?line \d+\)?)?, `?([A-Za-z_]+)`?\*\*")
O = re.compile(r"Old(?: text)?:\*{0,2}[ \t]*(?:\n+```(?:text)?\n(.*?)\n```|`([^`\n]*)`)", re.S)
hs = list(H.finditer(rep))
for i, h in enumerate(hs):
    seg = rep[h.end(): hs[i + 1].start() if i + 1 < len(hs) else h.end() + 6000]
    m = O.search(seg)
    if not m:
        unparsed += 1; continue
    old = m.group(1) if m.group(1) is not None else m.group(2)
    k = check(h.group(1), h.group(2), old)
    res[k] = res.get(k, 0) + 1
    if k != "OK": notes.append(f"{k}: {h.group(1)} {h.group(2)} «{old[:70]}»")
# third form: 'ROW, Field. Old:' on one line, then a fenced block (VIOLET's run)
I = re.compile(r"^(KB-[A-Z]+-\d+), `?([A-Za-z_]+)`?\. Old:[ \t]*\n+```(?:text)?\n(.*?)\n```", re.M | re.S)
for t in I.finditer(rep):
    k = check(t.group(1), t.group(2), t.group(3))
    res[k] = res.get(k, 0) + 1
    if k != "OK": notes.append(f"{k}: {t.group(1)} {t.group(2)} «{t.group(3)[:70]}»")
# fourth form: a table row with no line column, '| ROW | Field | `old` | `new` or (empty) |'
T2 = re.compile(r"^\| *(KB-[A-Z]+-\d+) *\| *`?([A-Za-z_]+)`? *\| *`([^`]*)` *\| *(?:`[^`]*`|\(empty\)) *\|", re.M)
for t in T2.finditer(rep):
    k = check(t.group(1), t.group(2), t.group(3))
    res[k] = res.get(k, 0) + 1
    if k != "OK": notes.append(f"{k}: {t.group(1)} {t.group(2)} «{t.group(3)[:70]}»")
T = re.compile(r"^\| *(KB-[A-Z]+-\d+) *\| *\d+ *\| *`?([A-Za-z_]+)`? *\| *`([^`]*)` *\| *`([^`]*)` *\|", re.M)
for t in T.finditer(rep):
    k = check(t.group(1), t.group(2), t.group(3))
    res[k] = res.get(k, 0) + 1
    if k != "OK": notes.append(f"{k}: {t.group(1)} {t.group(2)} «{t.group(3)[:70]}»")
tot = sum(res.values())
print(f"[{desk}] old texts checked {tot}: {res or 'none'} · headings with no Old text read (UNPARSED): {unparsed}")
for n in notes[:25]: print("   " + n)
bad += any(k != "OK" for k in res)
if tot == 0:
    print(f"[{desk}] CANNOT CHECK: no old text was read from the report (form not recognised)"); sys.exit(2)
d = subprocess.run(["git", "status", "--porcelain", "--", f"{wb}/KB.tsv"], capture_output=True, text=True).stdout.strip()
print(f"[{desk}] KB.tsv uncommitted change: {d or 'none'}")
bad += bool(d) and not rev
sys.exit(1 if bad else 0)
