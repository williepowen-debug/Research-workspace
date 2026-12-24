"""Which news searches earn a card? Joins manifest dispositions to the lane's titles by item number.
A batch joins if its source names a news.json whose committed version has exactly that many titles.
Where the manifest kept title text, the text must match (over 90%), which tests the numbering order."""
import collections, csv, json, re, subprocess
csv.field_size_limit(10**9)
RI = "/home/willi/Research-Intake"
def git(*a): return subprocess.run(["git", "-C", RI, *a], capture_output=True, text=True).stdout
def walk(x):
    if isinstance(x, list):
        for i in x: yield from walk(i)
    elif isinstance(x, dict):
        if "title" in x: yield x
        else:
            for v in x.values(): yield from walk(v)
vers = []
for line in git("log", "--since=2026-11-20", "--format=%h", "--name-only", "--", "data/*/news.json").split("\n\n"):
    pass
for h in git("log", "--since=2026-11-20", "--format=%h").split():
    for f in git("show", "--name-only", "--format=", h).split():
        if f.endswith("/news.json"): vers.append((h, f, list(walk(json.loads(git("show", f"{h}:{f}"))))))
norm = lambda s: re.sub(r"[^a-z0-9]+", "", s.lower())
misnumbered = []
import functools, glob
@functools.lru_cache(None)
def card(sig):
    f = glob.glob(f"BOARD/{sig}*.md"); return norm2(open(f[0], errors="replace").read()) if f else set()
def norm2(s): return {w for w in re.findall(r"[a-z]{5,}", s.lower())}
def aligned(items, tl):
    """Mean share of a used title's words found on its own card, against the same card and every other title."""
    own, other, k = 0, 0, 0
    words = [norm2(x["title"].rsplit(" - ", 1)[0]) for x in tl]
    for n, (b, c) in items.items():
        m = re.search(r"SIG-W-\d{8}-\d{3}", c)
        if b in ("DISPATCH", "FOLD") and m and card(m[0]) and words[n - 1]:
            cw = card(m[0]); k += 1
            own += len(words[n - 1] & cw) / len(words[n - 1])
            other += sum(len(w & cw) / len(w) for w in words if w) / sum(1 for w in words if w)
    return (own / k, other / k, k) if k else (0, 0, 0)
tested = passed = 0; used = []
use, per = 0, collections.defaultdict(collections.Counter); skipped = []
rows = list(csv.reader(open("AGENTS/WALTER/registry/BATCH_MANIFEST.tsv"), delimiter="\t"))
for r in rows[1:]:
    if r[0] < "BM-20261124" or "news.json" not in r[2]: continue
    items = {int(a): (b, c) for a, b, c in re.findall(r"(?:^|;)(\d+)=([A-Z-]+):(.*?)(?=;\d+=|$)", r[6])}
    paths = re.findall(r"data/\d{4}-\d\d-\d\d/news\.json", r[2])
    fit = [v for v in vers if v[1] in paths and len(v[2]) == int(r[3])]
    probe = [(n, c.split(": ", 1)[-1]) for n, (b, c) in items.items() if b == "NO-ACTION" and ": " in c
             and "held position" not in c]        # boilerplate notes carry no title to test
    good = []
    for h, f, tl in fit:
        if len(probe) >= 20:
            tested += 1
            if sum(norm(p)[:25] == norm(tl[n - 1]["title"])[:25] for n, p in probe if n <= len(tl)) / len(probe) <= 0.9: continue
            passed += 1
        good.append(tl)
    if not good or max(items, default=0) > len(good[0]): skipped.append(r[0]); continue
    if len({tuple(x["title"] for x in g) for g in good}) > 1: skipped.append(r[0]); continue   # two versions fit: ambiguous
    best = (1, good[0])
    ok, base, k = aligned(items, best[1])
    if k < 8 or ok < 0.45 or ok < 1.8 * base:
        misnumbered.append(f"{r[0]}({ok:.2f}/{base:.2f}/{k})"); continue
    use += 1
    used += [best[1][n - 1]["title"] for n, (b, _) in items.items() if b in ("DISPATCH", "FOLD")]
    for n, (b, _) in items.items(): per[best[1][n - 1]["label"]][b] += 1
print("failed the card-word test (own/other/n):", misnumbered); print("batches joined", use, "not joinable", len(skipped), "| order tests passed", passed, "of", tested); tot = collections.Counter()
for l, c in sorted(per.items(), key=lambda kv: ((kv[1]["DISPATCH"] + kv[1]["FOLD"]) / sum(kv[1].values()), -sum(kv[1].values()))):
    tot += c; print(f"{l:28} read {sum(c.values()):4}  carded {c['DISPATCH']:3}  folded {c['FOLD']:3}  dup {c['DUP']:3}  nothing {c['NO-ACTION']+c['NOTE']+c['KILL']:4}")
print(sum(tot.values()), dict(tot))
src = open("AGENTS/WALTER/research/2026-12-24_system-upgrades/noise_test.py").read(); ns = {"re": re}
exec(src[src.index("NEW = ["):src.index("def walk")], ns)
print("carded or folded titles the new filter would have removed:", [u for u in used if any(q.search(u) for q in ns["RX"])], "of", len(used))

