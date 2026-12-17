"""Acceptance run for ACCEPTANCE_3.md and, since 2026-12-17, ../2026-12-17_reader-batch/ACCEPTANCE_4.md (its D1 to D8). No network: fetch() is replaced by the saved archive and anything else raises. Nothing in the
repository is written; main() runs on a copy of the ledger in a temporary folder. Exit 0 only if every check passes.
usage, from the repository root:  python3 AGENTS/OTTO/research/2026-12-16_sign-repair/run_acceptance.py"""
import contextlib, csv, hashlib, importlib.util, io, re, shutil, subprocess, sys, tarfile, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; OTTO = HERE.parents[1]; SRC = OTTO / "scripts/panel_10d.py"; LED = OTTO / "workbook/PANEL_10D.tsv"
TMP = Path(tempfile.mkdtemp()); fails = []
def ok(name, cond, extra=""):
    print(f"  {'PASS' if cond else 'FAIL'}  {name}{extra}"); fails.append(name) if not cond else None
def load(text, tag):
    """Import a version of the script from text, placed so its own paths still resolve."""
    f = TMP / f"{tag}.py"; f.write_text(text.replace("Path(__file__).resolve()", f"Path({str(SRC)!r})"))
    s = importlib.util.spec_from_file_location(tag, f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    m.real_fetch = m.fetch; m.fetch = fetch; return m
tar = tarfile.open(HERE / "exhibits_168.tar.xz")
IDX = {r["url"]: r for r in csv.DictReader(io.StringIO(tar.extractfile("ex/INDEX.tsv").read().decode()), delimiter="\t")}
def fetch(url, timeout=0):
    if url not in IDX: raise RuntimeError("offline: not in the archive")
    return tar.extractfile("ex/" + IDX[url]["file"]).read().decode("utf-8")
src = SRC.read_text(); before = hashlib.sha1(LED.read_bytes()).hexdigest(); p = load(src, "live")

print("1. C4: every ledger cell, from the saved exhibits")
out = subprocess.run([sys.executable, str(HERE / "replay_offline.py")], capture_output=True, text=True).stdout.strip()
print("     ", out); ok("840 metric cells and 504 others equal the ledger", "840 metric cells and 504 " in out and " 0 differ, 0 exhibits absent, 0 hash" in out)

print("2. C1, C2, C5 to C9: the script's own self-test")
def selftest(m):
    b = io.StringIO()
    with contextlib.redirect_stdout(b): rc = m.selftest()
    return rc, [l[8:] for l in b.getvalue().splitlines() if l.startswith("  FAIL")], b.getvalue().strip().splitlines()[-1].strip()
rc, bad, last = selftest(p); ok(last, rc == 0, "" if not bad else str(bad))

print("3. C3: each guard disabled in turn; the tests that name it must fail")
FIELDS = [f"{i}.{f}" for i in p.SPECS for f in p.SPECS[i]]
def mutant(tag, *pairs):
    t = src
    for a, b in pairs:
        assert t.count(a) == 1, (tag, t.count(a), a); t = t.replace(a, b)
    return load(t, tag)
DIRECT = ("cell.match(txt, e)", "cell.search(txt, e)")                    # go back to searching forward for a figure
AFTER = ('return re.compile(figure + r"(?=\s+(?:" + NEXT[issuer] + r"))")', "return re.compile(figure)")    # stop checking what follows the figure
LEFT = [('return r"\{(?P<n>\d+)\}\s*(?i:" + label + r")\s*\{(?P=n)\}"', 'return r"(?i:" + label + r")\s*\{\d+\}"'),   # stop checking what stands before the label
        ('return r"\(\s*(?P<n>\d+)\s*\)\s*(?i:" + label + r")\s*" + between + r"\(\s*(?P=n)\s*\)"', 'return r"(?i:" + label + r")\s*" + between + r"\(\s*\d+\s*\)"'),
        ('r"Pool\s+Balance\s+Initial Purchase', 'r"Initial Purchase')]
for tag, pairs, what in (("direct", [DIRECT], "the figure must stand directly after the row"), ("after", [AFTER], "what follows the figure"), ("left", LEFT, "the line number before the label")):
    bad = selftest(mutant(tag, *pairs))[1]
    for f in FIELDS:
        hit = [b for b in bad if b.startswith(f + ":")] if tag != "left" else [b for b in bad if b.startswith(f + " row identity") and "relabelled" in b]
        ok(f"[{what}] off: test of {f} fails", bool(hit), "  ->" + hit[0].split(";", 1)[1][:150] if hit else "")
        if tag == "after": ok(f"[{what}] off: cut-off test of {f} fails", any(b.startswith(f + " cut-off") for b in bad))
for tag, pair, want in (
    ("conflict", (") > 1:\n            misses.append(f\"{field}-conflicting", ") > 99:\n            misses.append(f\"{field}-conflicting"), "two different closing values"),
    ("ceiling", ("not 0 <= out[k] <= top", "False"), "backstop:"),
    ("named", ("    if not misses:  ", "    if False:  "), "a zero denominator"),
    ("rival", ("or rival or lost", "or lost"), "same-day filing from ANOTHER agent"),
    ("keep", ("lost and same and not accept_blanks", "False"), "same filing re-read with a blank"),
    ("changed", ("elif moved or good and not same:", "elif False:"), "same filing, changed figure: listed"),
    ("ceilings", ('"ext_rate_pct": 30}     # 7.85', '"ext_rate_pct": 300}     # 7.85'), "the five ceiling values"),
    ("decode", ('return raw.decode("cp1252", "replace")', 'return raw.decode("utf-8", "ignore")'), "a minus sent as the single byte"),
    ("invalid", ("elif moved or good and not same:", "elif good and (moved or not same):"), "and a figure it held that a clean re-read changes"),
    ("invalid2", ("and new[c] == \"\"]\n", "and new[c] == \"\"] if good else []\n"), "but a figure it held and lost is listed"),
    ("partial", ('            if new["status"] != "OK":\n                stats["partial"]', '            if False:\n                stats["partial"]'), "a NEW row with a named miss")):
    bad = selftest(mutant(tag, pair))[1]; ok(f"[{tag}] off: '{want}' fails", any(b.strip().startswith(want) for b in bad), f"  ({len(bad)} failed)")

print("4. Earlier versions on the same planted cells: e4bbfed05b (first read) and 27ac16384b (second read)")
for sha in ("e4bbfed05b", "27ac16384b"):
    old = load(subprocess.run(["git", "-C", str(OTTO), "show", sha + ":AGENTS/OTTO/scripts/panel_10d.py"], capture_output=True, text=True, check=True).stdout, "old" + sha)
    tot = wrong = 0
    for iss, (name, fields) in p.CELL_TESTS.items():
        txt = " ".join(p.flatten(tar.extractfile(name).read().decode()).split())
        for f, (words, cell) in fields.items():
            i = txt.index(cell, txt.index(words)); num = cell.strip("$% "); pc = "%" if "%" in cell else ""
            got = {x.format(num + pc): old.parse(txt[:i] + x.format(num + pc) + txt[i + len(cell):], iss)[0][f] for x in p.BEFORE + p.AFTER}
            w = [k for k, v in got.items() if v is not None]; tot += len(got); wrong += len(w)
            print(f"      {sha} {iss}.{f}: {len(w)} of {len(got)} unreadable prints read as a figure" + (f", e.g. {w[0]!r} reads {got[w[0]]}" if w else ""))
    ok(f"{sha} misreads {wrong} of {tot}; this version 0 (section 2)", wrong > 0)

print("5. C6, C8 to C10: main() end to end on a copy of the ledger, controls run for real from the archive")
rows = list(csv.DictReader(LED.open(), delimiter="\t", quoting=csv.QUOTE_NONE))
def last_row(deal): return max((r for r in rows if r["deal"] == deal), key=lambda r: r["collection_period"])
def run(m, deal, edit=lambda t: t, date=None, acc=None, form="10-D", args=(), drop=False, led=None, boom=False, ctrl=None):
    r = last_row(deal); L = TMP / "led.tsv"
    if led is None:
        L.write_text("".join(l for l in LED.open() if not (drop and r["source_url"] in l)))
    m.LEDGER = L; url = r["source_url"].replace(m.accession(r), acc) if acc else r["source_url"]
    m.deal_filings = lambda *a, **k: ([(date or r["filing_date"], "1", "x", form)], "x")
    m.exhibit_text = lambda c, a: (edit(m.flatten(fetch(r["source_url"]))), url)
    keep = m.run_control, m.write_ledger
    if ctrl is not None: m.run_control = lambda: ctrl
    if boom:
        def w(*a): raise OSError("disk full")
        m.write_ledger = w
    sys.argv = ["panel_10d.py", "--only", deal, *args]; b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): rc = m.main()
    except OSError: rc = "crash (Python exit 1)"
    finally: m.run_control, m.write_ledger = keep
    new = {(x["deal"], x["collection_period"]): x for x in csv.DictReader(L.open(), delimiter="\t", quoting=csv.QUOTE_NONE)}
    return rc, new.get((deal, r["collection_period"]), {}), r, b.getvalue()
B, S = "BLAST 2024-1", "SDART 2024-1"
same = lambda a, b: all(a.get(k) == b[k] for k in b if k != "run_ts")
txtB = p.flatten(fetch(last_row(B)["source_url"])); nl = re.search(r"Net Charged-Off Receivables losses occurring in current Collection Period.{0,60}?(\$\s*([\d,]+\.\d\d))", txtB)
neg = lambda t: t.replace(nl.group(0), nl.group(0)[:-len(nl.group(1))] + f"$ ({nl.group(2)} )")
lost = lambda t: t.replace("10.09", "—"); moved = lambda t: t.replace(" 10.09 ", " 10.19 ")
rc, n, r, o = run(p, B); ok("clean re-read: code 0, row identical", rc == 0 and same(n, r), f"  rc={rc}")
rc, n, r, o = run(p, B, neg); ok("reader's finding 1, same filing: code 3, earlier row whole, print shown", rc == 3 and same(n, r) and f"({nl.group(2)} )" in o, f"  rc={rc}")
rc, n, r, o = run(p, B, neg, drop=True); ok("  same, a NEW month: loss rate blank, OK-PARTIAL, code 3", rc == 3 and n["anl_pct"] == "" and n["status"] == "OK-PARTIAL" and n["cnl_pct"] == r["cnl_pct"], f"  rc={rc} miss={n['parse_misses']}")
rc, n, r, o = run(p, B, led=True); ok("  then read clean: the figure replaces the blank", n["anl_pct"] == r["anl_pct"] and n["status"] == "OK", f"  rc={rc}")
rc, n, r, o = run(p, B, led=True); ok("  and once more: nothing listed, code 0", rc == 0 and same(n, r), f"  rc={rc}")
# C9. With the forward search back (the reader's fault), the neighbour's number reaches the backstop. LIMIT, shown on the next line:
# with the follow check off as well, the cell's OWN number comes back without its sign, and no ceiling can see that.
rc, n, r, o = run(mutant("fwd", DIRECT), B, neg, drop=True); ok("backstop alone, forward search back on: the neighbour's number is refused", rc == 3 and n["anl_pct"] == "" and "implausible" in n["parse_misses"], f"  miss={n['parse_misses']}")
rc, n, r, o = run(mutant("both", DIRECT, AFTER), B, neg, drop=True); print(f"  NOTE  both cell guards off: anl_pct reads {n['anl_pct']}, code {rc}; the backstop does not see a lost sign on an ordinary-sized figure")
rc, n, r, o = run(p, S, lost); ok("reader's finding 4: 60+ rate unreadable, 10.09 kept, not 9.43", rc == 3 and n["dq_60plus_pct"] == "10.09", f"  rc={rc}")
rc, n, r, o = run(p, S, moved); ok("same filing, changed figure: replaced and listed, code 3", rc == 3 and n["dq_60plus_pct"] == "10.19" and "10.09 -> 10.19" in o, f"  rc={rc}")
rc, n, r, o = run(p, S, moved, date="2026-12-28", acc="000119312526499999"); ok("later ordinary 10-D, same period: listed with its form, code 3", rc == 3 and "(10-D, 000119312526499999)" in o, f"  rc={rc}")
rc, n, r, o = run(p, S, lost, date="2026-12-28", acc="000119312526499999", form="10-D/A"); ok("amendment with a blank: the blank stands and is listed, code 3", rc == 3 and n["dq_60plus_pct"] == "" and "BLANK WRITTEN" in o, f"  rc={rc}")
rc, n, r, o = run(p, S, moved, acc="000092963826000001"); ok("same day, another agent: earlier row kept, listed, code 3", rc == 3 and same(n, r), f"  rc={rc}")
rc, n, r, o = run(p, S, drop=True, ctrl=False); ok("control fails on a new month: INVALID row listed, code 3 (was 0)", rc == 3 and n["status"] == "INVALID", f"  rc={rc}")
rc, n, r, o = run(p, S, args=["--dry-run"]); ok("dry run, clean: code 0", rc == 0, f"  rc={rc}")
rc, n, r, o = run(p, S, lost, args=["--dry-run"]); ok("dry run, a refused figure: code 3", rc == 3 and same(n, r), f"  rc={rc}")
rc, n, r, o = run(p, S, lambda t: "garbage"); ok("live run, nothing readable: row not touched, NOT READ listed, code 3", rc == 3 and same(n, r) and "NOT READ this run" in o, f"  rc={rc}")
def hold(status, **kw):    # a copy of the ledger whose SDART 2024-1 last row carries `status` and the figures in kw
    L = TMP / "led.tsv"; r = last_row(S); x = dict(r) | {"status": status} | kw
    L.write_text("".join("\t".join(x[c] for c in p.COLUMNS) + "\n" if r["source_url"] in l else l for l in LED.open()))
hold("INVALID", cnl_pct="9.99"); rc, n, r, o = run(p, S, led=True); ok("D5: an INVALID row's 9.99, then a clean read: replaced, listed, code 3", rc == 3 and same(n, r) and "cnl_pct 9.99 -> " + r["cnl_pct"] in o, f"  rc={rc}")
hold("INVALID"); rc, n, r, o = run(p, S, lost, led=True); ok("  an INVALID row's figure lost on the re-read: blank written, listed, code 3", rc == 3 and n["dq_60plus_pct"] == "" and "dq_60plus_pct was " + r["dq_60plus_pct"] in o, f"  rc={rc}")
hold("INVALID"); rc, n, r, o = run(p, S, led=True); ok("  an INVALID row with the same figures: validated, code 0", rc == 0 and same(n, r), f"  rc={rc}")
class Resp(io.BytesIO): pass
raw = tar.extractfile("ex/" + IDX[last_row(B)["source_url"]]["file"]).read(); cell = nl.group(2).encode(); assert raw.count(cell) >= 1
keep = p.urllib.request.urlopen; k = raw.index(cell, raw.index(b"Net Charged-Off Receivables losses occurring")); p.urllib.request.urlopen = lambda *a, **kw: Resp(raw[:k] + b"\x96" + raw[k:])
try: got = p.read_exhibit(p.flatten(p.real_fetch("https://www.sec.gov/stub")), "bridgecrest")
finally: p.urllib.request.urlopen = keep
ok("D7: byte 0x96 before the figure, through the script's own fetch(): loss rate blank, named", got[0]["anl_pct"] is None and any(m.startswith("net_loss_period") for m in got[1]), f"  miss={got[1]}")
rc, n, r, o = run(p, S, lambda t: "garbage", args=["--dry-run"]); ok("dry run, nothing readable: code 3 (was 0)", rc == 3, f"  rc={rc}")
age = lambda t: lost(t).replace("Months Seasoned:", "Months Seasoned: 9 ")
rc, n, r, o = run(p, S, age, date="2026-12-28", acc="000119312526499999", form="10-D/A"); ok("blank amendment plus an age defect: code 2, nothing written, no 'BLANK WRITTEN' line", rc == 2 and same(n, r) and "BLANK WRITTEN" not in o, f"  rc={rc}")
rc, n, r, o = run(p, S, moved, boom=True); ok("a crash while writing is Python's code 1, never 3", str(rc).startswith("crash") and same(n, r))
ok("the real ledger file is byte-identical", hashlib.sha1(LED.read_bytes()).hexdigest() == before, "  sha1 " + before)
shutil.rmtree(TMP); print(f"\n{'ALL PASS' if not fails else str(len(fails)) + ' FAILED: ' + str(fails)}"); sys.exit(1 if fails else 0)
