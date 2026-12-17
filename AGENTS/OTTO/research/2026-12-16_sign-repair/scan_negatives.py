"""Has any ledger exhibit ever printed a negative on a field the panel reads? A direct text scan; imports nothing from panel_10d.py.
Trailing signs and words are covered since 2026-12-17 (../2026-12-17_reader-batch/ACCEPTANCE_4.md, D4).
usage: python3 scan_negatives.py   (offline; reads exhibits_168.tar.xz beside this file)
Pass 1: after every print of each label below, the row's own cells must be plain positive figures; anything else is listed.
Pass 2: every figure printed as a negative (parentheses, or a minus before "$" or a digit) ANYWHERE in each exhibit, grouped by the
        words before it. The em dash is these issuers' empty cell: not counted here, but pass 1 lists it on a read field.
Pass 3: the scanner is tested: negatives planted after every label, in one exhibit per issuer, must be listed by pass 1."""
import collections, csv, io, re, tarfile
from html.parser import HTMLParser
from pathlib import Path
HERE = Path(__file__).resolve().parent
class T(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.o = []
    def handle_data(s, d): s.o.append(d)
def text(b):
    t = T(); t.feed(b.decode("utf-8")); return " ".join(" ".join(t.o).split())
BUCKET = ("61-90 days", "91-120 days", "over 120 days", "121 + days delinquent")   # read until 2026-12-16, then dropped
LABELS = {
 "exeter": ["Delinquency Rate as of the end of the Collection Period", "Cumulative net loss ratio", "Extension Rate", "Net losses during period",
   "Beginning of period Aggregate Principal Balance", "Receivables becoming Liquidated Receivables during period (including Cram Down Losses)",
   "Net Liquidation Proceeds collected during period", *BUCKET[:3]],
 "santander": ["Delinquency Percentage as of the End of the Collection Period", "Cumulative Net losses since Cut-off Date (end of period)",
   "Cumulative Net Loss Ratio (Net losses since the Cut-off Date / Pool Balance as of the Cut-off Date)", "Net losses during period",
   "Initial Purchase", "Pool Factor ({9}/ Original Pool Balance)", *BUCKET[:2], BUCKET[3]],
 "bridgecrest": ["Receivables greater than 60 days delinquent at end of Collection Period",
   "The aggregate amount of Net Charged-Off Receivables losses as of the last day of the current Collection Period",
   "Original Pool Balance as of Cutoff Date", "Net Charged-Off Receivables losses occurring in current Collection Period",
   "Beginning Pool Balance of the Collection Period", "Principal Balance of receivables extended in Collection Period (B)"]}
REF = re.compile(r"\{[^}]*\}+|\(\s*\d{1,2}\s*\)(?!\s*%)")          # {95}, (49 ), {(42)-(sum of ...)}
DASHES = "-‐‑‒–—−"; MIN = "-‐‑−–"
FIG = r"\$?\s*\d[\d,]*\.\d+(?: ?%)?"
# 2026-12-17 (second independent read): until then the figure could give back its last digit, so a sign printed AFTER it was never seen.
# Now the figure is taken whole and what follows it must be the next line's number and words, Santander's unit-count note, or a capitalised
# word that is not a credit, debit, negative or recovery word in any letter case. Anything else is listed.
WORD = r"(?!(?i:CR|DR|credit|debit|negative|neg|net\s+recovery)\b)[A-Z]"
AFTERFIG = {"exeter": r"(?= (?:\{\d+\} ?(?:[A-Z]|91-120 days|over 120 days|121 \+ days)|" + WORD + "))", "santander": r"(?= (?:\{\d+\} ?(?:[A-Z]|91-120 days|over 120 days|121 \+ days)|\(a\) Unit count|" + WORD + "))",
            "bridgecrest": r"(?= (?:\(\d+ ?\) ?[A-Z]|\(d\) Historical))"}
COUNT_DOLLARS = r"(?:[\d,]+|—) \$?\s*(?:[\d,]+\.\d\d|—) "    # a bucket row prints units and dollars first; Santander's empty bucket prints dashes
PLAIN = {i: re.compile(r"(?:[\d,]+ (?:\d\d/\d\d/\d{4} ){2}|[\d,]+ )?(?>" + FIG + ")" + x) for i, x in AFTERFIG.items()}
PLAIN_BUCKET = {i: re.compile(COUNT_DOLLARS + "(?>" + FIG + ")" + x) for i, x in AFTERFIG.items()}
NEG = re.compile(r"[(\[]\s*(?:US)?\$?\s*\d[\d,]*\.\d+\s*%?\s*[)\]]|(?<![\d\w])[" + MIN + r"]\s*\$?\s*\d[\d,]*\.\d+|\$\s*[" + MIN + r"]\s*\d[\d,]*\.\d+|\d[\d,]*\.\d+\s*CR\b")
def prints(t, l):
    pat = r"\s+".join(re.escape(w) for w in l.split()).replace(r"\{9\}", r"\{\d+\}")
    return [m for m in re.finditer(pat, t, re.I) if not t[m.end():].startswith(":")]     # "LABEL:" is a section heading
def check(t, l, i):
    rests = []
    for m in prints(t, l):                                  # only the references standing BEFORE the cell are passed over
        x = t[m.end():m.end() + 200].lstrip()
        while (k := REF.match(x)): x = x[k.end():].lstrip()
        rests.append(x)
    return len(rests), [x[:60] for x in rests if not (PLAIN_BUCKET if l in BUCKET else PLAIN)[i].match(x)]

tar = tarfile.open(HERE / "exhibits_168.tar.xz"); read = lambda n: tar.extractfile("ex/" + n).read()
idx = list(csv.DictReader(io.StringIO(read("INDEX.tsv").decode()), delimiter="\t"))
n, occ, missing, flagged, keep = collections.Counter(), collections.Counter(), [], [], {}
anyneg = collections.Counter(); where = collections.defaultdict(lambda: [set(), ""])
for r in idx:
    t = text(read(r["file"])); n[r["issuer"]] += 1; keep.setdefault(r["issuer"], t)
    for l in LABELS[r["issuer"]]:
        k, bad = check(t, l, r["issuer"]); occ[(r["issuer"], l)] += k
        if not k: missing.append((r["deal"], r["collection_period"], l))
        flagged += [(r["deal"], r["collection_period"], l, x) for x in bad]
    neg = list(NEG.finditer(t)); anyneg[r["issuer"]] += bool(neg)
    for m in neg:
        k = " ".join(re.sub(r"[\d,.$%{}()—-]+", " ", t[max(0, m.start() - 95):m.start()]).split())[-60:]
        w = where[(r["issuer"], k)]; w[0].add(r["file"]); w[1] = m.group(0)
print("exhibits scanned:", dict(n), "total", sum(n.values()))
for (i, l), c in occ.items(): print(f"  {i:12s} {c:4d} prints in {n[i]} exhibits  {l[:100]}")
print("label not found:", missing or "none")
print(f"PASS 1. prints on a read field that are not plain positive figures: {len(flagged)} of {sum(occ.values())}")
for f in flagged: print("   ", f)
print("PASS 2. exhibits with at least one negative figure anywhere:", dict(anyneg))
for (i, k), (s, e) in sorted(where.items(), key=lambda x: (x[0][0], -len(x[1][0]))): print(f"  {i:12s} {len(s):3d} exhibits  e.g. {e:18s} after: {k}")
planted = caught = 0
for i, t in keep.items():
    for l in LABELS[i]:
        for pre, post in (("(", " )"), ("-", ""), ("– ", ""), ("— ", ""), ("", "-"), ("", " -"), ("", " −"), ("", " CR"), ("", " (CR)"), ("", " Credit"),
                          ("", " CREDIT"), ("", " credit"), ("", " NEGATIVE"), ("", " Net Recovery"), ("", " (1)"), ("", " (a)")):
            m = prints(t, l)[0]
            v = list(re.finditer(FIG, t[m.end():m.end() + 200]))[1 if l in BUCKET and "—" not in t[m.end():m.end() + 25] else 0]
            u = t[:m.end() + v.start()] + pre + v.group(0) + post + t[m.end() + v.end():]
            ok = len(check(u, l, i)[1]) == 1; planted += 1; caught += ok
            if not ok: print("   NOT LISTED", i, l, repr(pre), repr(u[m.end():m.end() + 80]))
print(f"PASS 3. planted negatives listed: {caught} of {planted}")
