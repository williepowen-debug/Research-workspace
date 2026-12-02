"""DAEDALUS runs of MIDAS's 2026-11-06 guard repairs (M-F1, M-F3, M-F4), capable and clean cases.
Disposable inputs only; network calls stubbed; nothing in AGENTS/MIDAS is written."""
import sys, tempfile, types
from pathlib import Path
from datetime import datetime, timedelta, date
sys.dont_write_bytecode = True
M = Path("/home/willi/Research-workspace/AGENTS/MIDAS"); sys.path.insert(0, str(M))
import boot, metals_watch as mw
tmp = Path(tempfile.mkdtemp(dir=sys.argv[1]))
def show(tag, got, want): print(f"{'OK  ' if got == want else 'FAIL'} {tag}: got {got!r} want {want!r}")

# M-F1 predictions_due
def led(text):
    p = tmp / "PRED.tsv"; p.write_text(text, encoding="utf-8"); boot.PREDICTIONS = p; return boot.predictions_due()[0]
past = (date.today() - timedelta(days=3)).isoformat(); fut = (date.today() + timedelta(days=30)).isoformat()
H = "id\tclaim\tresolve_date\tstatus\n"
show("M-F1 capable: open row, unreadable date", led(H + "X-1\tc\tnext Tuesday\tOPEN\n"), 2)
show("M-F1 capable: established ledger, no status column", led("id\tclaim\tresolve_date\nX-1\tc\t" + past + "\n"), 2)
show("M-F1 capable: valid row past due", led(H + f"X-1\tc\t{past}\tOPEN\n"), 1)
show("M-F1 capable: bad date beside a due row", led(H + f"X-1\tc\t{past}\tOPEN\nX-2\tc\tTBD\tACTIVE\n"), 2)
show("M-F1 clean: open row in the future", led(H + f"X-1\tc\t{fut}\tOPEN\n"), 0)
show("M-F1 clean: closed row with a bad date is ignored", led(H + "X-1\tc\tn/a\tRESOLVED\n"), 0)
show("M-F1 clean: empty file (newborn)", led(""), 0)

# M-F3 gold same-vintage value change
def cot(ledger_ratio, live_date, live_ratio, ledger_date="2026-11-24"):
    p = tmp / "cot.tsv"; p.write_text("# c\nreport_date\ta\tb\tc\td\tnet_over_oi\n" + f"{ledger_date}\t1\t2\t3\t4\t{ledger_ratio}\n", encoding="utf-8")
    boot.COT_VINTAGES = p
    fake = types.ModuleType("cot_gold"); fake.fetch = lambda: None
    fake.extract_gold = lambda _: {"report_date": live_date, "net_over_oi": live_ratio}
    sys.modules["cot_gold"] = fake
    rc, lines = boot.cot_vintage_leg(); return rc, [l.strip()[:60] for l in lines if "SAME VINTAGE" in l or "already consumed" in l or "UNCONSUMED" in l or "OLDER" in l]
show("M-F3 capable: same vintage 47 -> 48", cot(47.0, "2026-11-24", 48.0)[0], 1); print("     ", cot(47.0, "2026-11-24", 48.0)[1])
show("M-F3 capable: same vintage, change of 0.001pp", cot(47.0, "2026-11-24", 47.001)[0], 1)
show("M-F3 clean: same vintage, same value", cot(47.0, "2026-11-24", 47.0)[0], 0); print("     ", cot(47.0, "2026-11-24", 47.0)[1])
show("M-F3 capable: newer vintage", cot(47.0, "2026-12-01", 47.0)[0], 1)
show("M-F3 capable: source older than ledger", cot(47.0, "2026-11-17", 47.0)[0], 2)
del sys.modules["cot_gold"]

# M-F4 copper baseline coverage
def base(rows_by_year):
    yrs = iter(rows_by_year)
    def fetch(url): return next(yrs)
    mw._fetch_westmetall = fetch
    mw._parse_westmetall_table = lambda rows: rows
    try: med, n, latest = mw.read_lme_copper_baseline(); return ("ok", n)
    except ValueError as e: return ("raise", str(e)[:70])
now = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
def series(n, start_age=1, v=100000): return [(now - timedelta(days=start_age + i), "", v + i) for i in range(n)]
full = series(500)
show("M-F4 clean: 500 fresh unique rows", base([full, [], []])[0], "ok")
show("M-F4 capable: 60 rows (old floor passed this)", base([series(60), [], []])[0], "raise"); print("     ", base([series(60), [], []])[1])
show("M-F4 capable: 500 rows, newest 40 days old", base([series(500, start_age=40), [], []])[0], "raise"); print("     ", base([series(500, start_age=40), [], []])[1])
dup = series(300); show("M-F4 capable: 300 rows served twice (600 raw, 300 unique)", base([dup, dup, []])[0], "raise"); print("     ", base([dup, dup, []])[1])
conf = full + [(full[5][0], "", 1)]; show("M-F4 capable: one date with two different values", base([conf, [], []])[0], "raise"); print("     ", base([conf, [], []])[1])
show("M-F4 clean: 500 rows served twice, identical", base([full, full, []]), ("ok", 500))
show("M-F4 edge: exactly 450 unique rows in window", base([series(450), [], []])[0], "ok")
show("M-F4 edge: 449 unique rows", base([series(449), [], []])[0], "raise")
