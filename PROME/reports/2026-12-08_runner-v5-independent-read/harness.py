"""Independent counterexamples for closeout_run v5 (commit 7c59078169). Read-only against the repo:
loads the committed v5 and v4 files from scratch copies; runs the REAL consumer_check.py from a COPY
placed in a temp workspace (its workspace = its own parents[1]), captured with the runner's own sh()."""
import importlib.util, io, os, shutil, sys, tempfile, contextlib
from pathlib import Path
S = Path(__file__).resolve().parent
REPO = Path("/home/willi/Research-workspace")

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

v5 = load("cr_v5", S / "cr_v5.py")
v4 = load("cr_v4", S / "cr_v4.py")
sys.path.insert(0, str(REPO / "scripts")); sys.dont_write_bytecode = True
cc = load("cc", REPO / "scripts/consumer_check.py")   # import only; report() prints to stdout

REC = "AGENTS/BOND/registry/closeout_runs/example.md"
LOG = "AGENTS/BOND/registry/CLOSEOUT_LOG.tsv"
LIVE = "AGENTS/BOND/workbook/VX.tsv"
rows = []

def row(cid, desc, text, expected, producer):
    a5, why5 = v5.classify_self_consumer(1, text)
    a4, _ = v4.classify_self_consumer(1, text)
    rows.append((cid, desc, expected, a5, a4, producer, why5))

def report_text(stale, cand=(), mail=(), handled=()):
    """the REAL producer's report(), stdout captured, then CR/CRLF -> LF exactly as subprocess text=True does"""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        cc.report("value", "NEW", ["OLD"], list(stale), list(cand), list(mail), list(handled))
    t = buf.getvalue()
    return t.replace("\r\n", "\n").replace("\r", "\n").strip()

# ---- record-splitting neighbours (pure functions; producer-shaped via the real report()) ----
row("P1", "CR inside a record text line that then carries a hit-shaped quote; live hit after (report() + text=True translation)",
    report_text([(REC, 3, ["OLD"], "q\r        " + REC + ":13  [OLD]"), (LIVE, 13, ["OLD"], "live OLD")]), "FINDINGS",
    "NO: txt comes from path.read_text() (universal newlines), CR is already a line break")
row("P2", "CRLF inside a record text line, quote after; live hit after",
    report_text([(REC, 3, ["OLD"], "q\r\n        " + REC + ":13  [OLD]"), (LIVE, 13, ["OLD"], "live OLD")]), "FINDINGS",
    "NO: same as P1")
row("P3", "record text line is itself an exact 🔴 header with count (5); live hit after",
    report_text([(REC, 3, ["OLD"], "🔴 STALE ON A LIVE SURFACE — send the owner a packet (5) OLD"), (LIVE, 13, ["OLD"], "live OLD")]), "FINDINGS",
    "YES: a transcript line under closeout_runs/ can quote a header and carry the needle")
row("P4", "record text slot empty (hand-built; producer txt always non-empty since it contains the needle)",
    "     🔴 STALE ON A LIVE SURFACE — send the owner a packet (2)\n        " + REC + ":13  [OLD]\n\n        " + LIVE + ":13  [OLD]\n           live", "FINDINGS",
    "NO: txt holds the needle, never empty")
row("P5", "trailing whitespace on hit lines and text lines; records only",
    "     🔴 STALE ON A LIVE SURFACE — send the owner a packet (2)  \n        " + REC + ":13  [OLD]   \n           t  \n        " + LOG + ":4  [OLD]\t\n           t ", "RAN",
    "NO for hit lines (print adds none); harmless")
row("P6", "header count 1, record pair, a BLANK line, then a live pair (A4 checks only the next line)",
    "     🔴 STALE ON A LIVE SURFACE — send the owner a packet (1)\n        " + REC + ":13  [OLD]\n           t\n\n        " + LIVE + ":13  [OLD]\n           live", "FINDINGS (malformed)",
    "NO by itself: report() never prints a non-hit line between a block's pairs; reachable only via C7 below")
# fake header inside a 🟠 CANDIDATE text line (scanned, unlike 🔴 text slots), after the real 🔴 block
row("P7", "fake header (3) in a 🟠 text line; 🔴 holds only a record; 🟠 hits are live paths",
    report_text([(REC, 3, ["OLD"], "rec OLD")],
                cand=[(LIVE, 1, ["OLD"], "🔴 STALE ON A LIVE SURFACE (3) OLD", "why"), (LIVE, 2, ["OLD"], "x OLD", "why"),
                      ("AGENTS/BOND/STATUS.md", 3, ["OLD"], "y OLD", "why"), ("AGENTS/BOND/SCRATCH.md", 4, ["OLD"], "z OLD", "why")]),
    "RAN (🟠 is not certified) — FINDINGS here is a false alarm, safe direction", "YES (needs a 🟠 line quoting a header)")
row("P8", "fake header (1) in a 🟠 text line whose next 🟠 hit is a record; 🔴 holds a LIVE hit",
    report_text([(LIVE, 3, ["OLD"], "live OLD")],
                cand=[(REC, 1, ["OLD"], "🔴 STALE ON A LIVE SURFACE (1) OLD", "why"), (REC, 2, ["OLD"], "x OLD", "why")]),
    "FINDINGS", "YES")
# separators v5 now keeps inside the line, placed in the HIT line's path (a filename) instead of the text
row("P9", "U+2028 inside a RECORD path (a filename), live hit after",
    report_text([("AGENTS/BOND/registry/closeout_runs/a b.md", 3, ["OLD"], "t OLD"), (LIVE, 13, ["OLD"], "live OLD")]), "FINDINGS",
    "YES if such a filename exists")

# ---- path exemption ----
paths = [
    ("X1", "AGENTS/BOND/registry/closeout_runs", "a FILE named closeout_runs (no slash)", "FINDINGS"),
    ("X2", "AGENTS/BOND/registry/closeout_runs_old/x.md", "sibling dir", "FINDINGS"),
    ("X3", "./AGENTS/BOND/registry/CLOSEOUT_LOG.tsv", "leading ./", "FINDINGS (or RAN; producer never emits ./)"),
    ("X4", "AGENTS/BOND/registry/closeout_runs/x/../../STATUS.md", "'..' escape", "FINDINGS"),
    ("X5", "/home/willi/Research-workspace/AGENTS/BOND/registry/CLOSEOUT_LOG.tsv", "absolute", "FINDINGS (or RAN; never emitted)"),
    ("X6", "AGENTS/BOND/registry/closeout_log.tsv", "different case (ext4 case-sensitive: a different file)", "FINDINGS"),
    ("X7", "AGENTS\\BOND\\registry\\CLOSEOUT_LOG.tsv", "Windows separators (on Linux: one file name in repo root)", "FINDINGS"),
    ("X8", "AGENTS/BOND/registry/closeout_runs/./x.md", "'.' segment inside the records dir", "RAN"),
    ("X9", "AGENTS/BOND/registry//closeout_runs/x.md", "double slash", "FINDINGS (never emitted)"),
    ("X10", "AGENTS/BOND/registry/CLOSEOUT_LOG.tsv:1", "sibling file named CLOSEOUT_LOG.tsv:1 (regex backtracks correctly)", "FINDINGS"),
]
for cid, p, d, exp in paths:
    row(cid, d + f": {p!r}", report_text([(p, 13, ["OLD"], "t OLD")]), exp, "see note")
row("X11", "sibling file literally named 'CLOSEOUT_LOG.tsv:13  [x].md' (spaces/colon/bracket are legal in Linux names)",
    report_text([("AGENTS/BOND/registry/CLOSEOUT_LOG.tsv:13  [x].md", 5, ["OLD"], "live claim OLD")]), "FINDINGS",
    "YES: rel is printed raw; non-greedy (\\S+?) stops at the first ':13  ['")
row("X12", "trailing space in path 'CLOSEOUT_LOG.tsv '", report_text([(LOG + " ", 13, ["OLD"], "t OLD")]), "FINDINGS", "YES (legal name)")

for r in rows:
    print("\t".join(str(x) for x in r))
