import importlib.util, sys, pathlib, tempfile, datetime as dt
p = pathlib.Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("lp", p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
FORM = ["ID","Date_Made","Prediction","Confidence","Timeframe","Resolve_By","Resolution_Criteria","Status","Date_Resolved","Outcome","If_Falsified_Action","Notes"]
OLD  = ["ID","Date","Prediction","Confidence","Timeframe","Resolve_By","Status","Date_Resolved","Outcome","If_Falsified_Action","Notes"]
def cells(cols, i, **over):
    base = {"ID": f"X-0{i}", "Date": "2026-12-01", "Date_Made": "2026-12-0%d" % (i+1), "Prediction": "QQQ closes ABOVE $650.5. Series: x", "Confidence": "40% [2026-12-20]",
            "Timeframe": "Dec", "Resolve_By": "2026-12-31", "Resolution_Criteria": "close", "Status": "OPEN", "Date_Resolved": "", "Outcome": "", "If_Falsified_Action": "", "Notes": ""}
    base.update(over); return [base[c] for c in cols]
def run(cols, rows, comment=True):
    root = pathlib.Path(tempfile.mkdtemp())
    for c in m.DESKS.values():
        f = root / f"AGENTS/{c['desk']}/workbook/PREDICTIONS.tsv"; f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(("# LIVE header comment\n" if comment else "") + "\n".join("\t".join(r) for r in [cols] + rows) + "\n", encoding="utf-8")
    m.ROOT = root
    return m.build_calls(dt.date(2026, 12, 24))
ok = True
def check(name, cond):
    global ok; ok &= bool(cond); print(("ok   " if cond else "FAIL ") + name)
a = run(FORM, [cells(FORM, 1), cells(FORM, 2)])
check("C3 form columns: registered = Date_Made", [r["registered"] for r in a if r["ticker"] == "QQQ"] == ["2026-12-02", "2026-12-03"])
b = run(OLD, [cells(OLD, 1, Date="2026-12-02"), cells(OLD, 2, Date="2026-12-03")])
strip = lambda rows: [{k: v for k, v in r.items()} for r in rows]
check("C3 every field equal to an old-column ledger with the same cells", strip(a) == strip(b))
BOTH = ["ID","Date","Date_Made"] + FORM[2:]
c = run(BOTH, [cells(BOTH, 1), cells(BOTH, 2, Date_Made="")])
check("C4 both columns: Date_Made wins; empty Date_Made falls back to Date", [r["registered"] for r in c if r["ticker"] == "QQQ"] == ["2026-12-02", "2026-12-01"])
NEI = ["ID"] + FORM[2:]
d = run(NEI, [cells(NEI, 1)])
check("C5 neither column: empty registered, no stop", [r["registered"] for r in d] == ["", ""])
e = run(FORM, [cells(FORM, 1, Date_Made="   ")])
print("note whitespace-only Date_Made ->", repr(e[0]["registered"]))
f = run(FORM, [["X-09"]])
print("note short row (ID only) ->", repr(f[0]["registered"]))
sys.exit(0 if ok else 1)
