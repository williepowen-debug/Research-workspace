import sys, types, pathlib, tempfile, datetime as dt, difflib, importlib.util, csv
sys.dont_write_bytecode = True
R = pathlib.Path("/home/willi/Research-workspace"); S = pathlib.Path("/tmp/claude-1000/s/485374459829/scratchpad/wq979_reader")
TOOL = R / "PROME/tools/levels_page.py"; D = dt.date(2026, 12, 24); DESK = ("QUBE", "KREW")
def load(src, name):
    m = types.ModuleType(name); m.__file__ = str(TOOL); exec(compile(src, name, "exec"), m.__dict__); return m
oldsrc, newsrc = (S / "old_levels_page.py").read_bytes(), TOOL.read_bytes()
old, new = load(oldsrc.decode(), "old"), load(newsrc.decode(), "new")
a, b = oldsrc.split(b"\n"), newsrc.split(b"\n")
print("C1 lines", len(a), len(b), "differing line numbers:", [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y], "size delta", len(newsrc) - len(oldsrc))
notes = {t: new.exdiv_note(c["desk"]) for t, c in new.DESKS.items()}
o, n = old.build_calls(D, notes), new.build_calls(D, notes)
print("C2 real ledgers, with real ex-div notes: equal", o == n, "| without notes:", old.build_calls(D) == new.build_calls(D), "| calls", len(n), "| empty registered", sum(not r["registered"] for r in n))
real = {d: (R / f"AGENTS/{d}/workbook/PREDICTIONS.tsv").read_text(encoding="utf-8") for d in DESK}
def feed(texts, mod=new):
    root = pathlib.Path(tempfile.mkdtemp(dir=S))
    for d, t in texts.items():
        f = root / f"AGENTS/{d}/workbook/PREDICTIONS.tsv"; f.parent.mkdir(parents=True); f.write_text(t, encoding="utf-8")
    keep = mod.ROOT; mod.ROOT = root
    try: return mod.build_calls(D, notes)
    except Exception as e: return f"RAISED {type(e).__name__}: {e}"
    finally: mod.ROOT = keep
spec = importlib.util.spec_from_file_location("mv", R / "AGENTS/DAEDALUS/scripts/prediction_move.py"); mv = importlib.util.module_from_spec(spec); spec.loader.exec_module(mv)
moved = {d: mv.convert(real[d], True)[0] for d in DESK}
def diff(x, y): return "IDENTICAL" if x == y else [(p["id"], k, p[k], q[k]) for p, q in zip(x, y) for k in p if p[k] != q[k]] or f"rows {len(x)} vs {len(y)}"
# own re-heading, independent of the mover
def rehead(t, crit):
    L = t.split("\n"); h = next(i for i, l in enumerate(L) if l and l[0] != "#")
    return "\n".join(l if not l or l[0] == "#" else "\t".join((lambda c: c[:1] + (["Date_Made"] if i == h else [c[1]]) + c[2:6] + ["Resolution_Criteria" if i == h else crit] + c[6:])(l.split("\t"))) for i, l in enumerate(L))
mine = {d: rehead(real[d], "as written in Prediction and Notes") for d in DESK}
print("CE1 real rows moved by DAEDALUS's own mover vs unmoved:", diff(n, feed(moved)))
print("CE1b my own re-heading:", diff(n, feed(mine)), "| same text as mover:", mine == moved)
print("CE1c OLD tool on moved (the defect):", {r["registered"] for r in feed(moved, old)})
print("CE1d only KREW moved:", diff(n, feed({"KREW": moved["KREW"], "QUBE": real["QUBE"]})))
for tag, x in (("unmoved", n), ("moved", feed(moved))):
    new.OUT = S / f"out_{tag}"; new.write("calls.csv", x, ["id","ticker","desk","registered","resolve_by","confidence","level","side","status","call","mark","mark_date","caveat"])
print("CE1e calls.csv byte-identical:", (S/"out_unmoved/calls.csv").read_bytes() == (S/"out_moved/calls.csv").read_bytes())
cur = list(csv.DictReader(open(R/"PROME/state/levels_page/calls.csv", encoding="utf-8")))
print("    vs calls.csv on disk (12/23 build):", diff(cur, n))
H = "\t".join(mv.COLUMNS)
def row(**k):
    b = dict(ID="KRW-09", Date_Made="2026-12-24", Prediction="KRE closes AT OR BELOW $60.00", Confidence="40% [2026-12-24]", Timeframe="x", Resolve_By="2026-12-31", Resolution_Criteria="Yahoo close", Status="OPEN", Date_Resolved="", Outcome="", If_Falsified_Action="", Notes=""); b.update(k)
    return "\t".join(b[c] for c in mv.COLUMNS)
empty = H + "\n"
def one(text, show=("id", "registered", "level", "status", "resolve_by")):
    x = feed({"QUBE": empty, "KREW": text}); return x if isinstance(x, str) else [{k: r[k] for k in show} for r in x]
print("CE2 six words + bracketed forms:", [r["status"] for r in one("\n".join([H] + [row(ID=f"K{i}", Status=s) for i, s in enumerate(["OPEN","HIT","MISS","NO-VERDICT","VOID","STUCK","OPEN (was ACTIVE)"])]))])
print("CE3 quote-led Resolution_Criteria, unclosed, 3 rows in:", one("\n".join([H, row(ID="K1", Resolution_Criteria='"Official close" per Yahoo'), row(ID="K2", Resolution_Criteria='"unclosed criteria'), row(ID="K3")])))
print("CE3b same quote in old-form Notes, old tool:", len(feed({"QUBE": empty, "KREW": "\n".join([H, row(ID="K2", Notes='"unclosed'), row(ID="K3")])}, old)), "of 2 rows")
print("CE4 bar moved out of Prediction into criteria:", one("\n".join([H, row(Prediction="KRE falls through its low", Resolution_Criteria="close AT OR BELOW $60.00")])))
print("CE5 BOM in Date_Made header:", one("\n".join([H.replace("Date_Made", "\ufeffDate_Made"), row()])))
print("CE5b trailing space in header:", one("\n".join([H.replace("Date_Made", "Date_Made "), row()])))
print("CE5c BOM at file start before '#':", one("\ufeff# LIVE\n" + H + "\n" + row()))
print("CE5d BOM at file start before ID:", one("\ufeff" + H + "\n" + row()))
B = H.replace("Date_Made", "Date\tDate_Made")
print("CE6 whitespace Date_Made beside filled Date:", one(B + "\n" + row(Date_Made="2026-12-01\t   ")))
print("CE7 short rows:", one(H + "\nK1\nK2\t2026-12-24\tKRE closes ABOVE $60\t40%"))
print("CE7b short row, old columns, old vs new tool:", [diff(feed({"QUBE": empty, "KREW": "ID\tDate\tPrediction\nK1\nK2\t2026-12-24"}, m), feed({"QUBE": empty, "KREW": "ID\tDate\tPrediction\nK1\nK2\t2026-12-24"}, new)) for m in (old,)], one("ID\tDate\tPrediction\nK1"))
print("CE8 extra column dropped-in row (11 cells under 12 headers):", one(H + "\n" + "\t".join(c for i, c in enumerate(row().split("\t")) if i != 6)))
print("CE9 Resolve_By MISSING:", one(H + "\n" + row(Resolve_By="MISSING")))
N = H.replace("Date_Made\t", "")
print("C5 neither column:", one(N + "\n" + "\t".join(c for i, c in enumerate(row().split("\t")) if i != 1)))
print("C4 both; empty Date_Made:", one(B + "\n" + row(Date_Made="2026-12-01\t2026-12-02") + "\n" + row(Date_Made="2026-12-01\t")))
