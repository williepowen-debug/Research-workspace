"""Which convergence totals were written down, and when? Reads every committed STATUS.md. The commit is the timestamp."""
import subprocess, re, collections
g = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True).stdout
F = "AGENTS/VIOLET/STATUS.md"; L = [l.split("|") for l in g("log", "--reverse", "--format=%H|%ad", "--date=format:%Y-%m-%d %H:%M", "--", F).splitlines()]
cat = subprocess.run(["git", "cat-file", "--batch"], input="".join(f"{h}:{F}\n" for h, _ in L).encode(), capture_output=True).stdout
pos = 0; rows = []
for h, d in L:
    e = cat.index(b"\n", pos); hd = cat[pos:e].split()
    if hd[-1] == b"missing": pos = e + 1; continue
    n = int(hd[2]); t = cat[e+1:e+1+n].decode("utf8", "replace"); pos = e + 2 + n
    i = t.upper().find("CONVERGENCE MATRIX"); i = t.upper().find("## CONVERGENCE") if "## CONVERGENCE" in t.upper() else i
    sec = t[i:] if i >= 0 else ""; m = re.search(r"\n## ", sec[5:]); sec = sec[:m.start() + 5] if m else sec
    tot = re.findall(r"\b(\d{1,2})\s*/\s*(\d{2})\b", sec); tot = [(int(a), int(b)) for a, b in tot if int(b) % 5 == 0 and int(b) >= 25 and int(a) <= int(b)]
    v = tuple(re.sub(r"[^A-Za-z0-9 /&-]", "", r.split("|")[1]).strip()[:28] for r in sec.splitlines() if r.startswith("|") and r.count("|") >= 4 and not re.match(r"\|[\s:-]+\|", r))[1:]
    rows.append((d, h[:9], tot[0] if tot else None, v))
print(f"{len(rows)} committed versions, {rows[0][0]} to {rows[-1][0]}; with a total: {sum(r[2] is not None for r in rows)}")
last = None; chg = []
for d, h, t, v in rows:
    if t and t != last: chg.append((d, h, t, len(v))); last = t
print("changes in the total:", len(chg)); print("\n".join(f" {d} {h} {t[0]}/{t[1]} = {t[0]/t[1]:.0%} rows {n}" for d, h, t, n in chg))
print("denominators:", dict(collections.Counter(t[1] for *_, t, _ in rows if t))); sets = []
for d, h, t, v in rows:
    if t and v and (not sets or set(v) != set(sets[-1][1])): sets.append((d, v))
print("distinct component lists in sequence:", len(sets)); print("first:", sets[0]); print("last:", sets[-1])
