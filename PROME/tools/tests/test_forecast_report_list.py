#!/usr/bin/env python3
"""--list of forecast_report.py: the source rows behind a count the report prints.
Contract: ACCEPTANCE_forecast_report_list_2026-12-23.md (F1 to F8). F4's byte comparison is a run on the live
ledgers, recorded in REPORT_forecast_report_list_2026-12-23.md; it is not a unit test.

  .venv/bin/python -m unittest PROME/tools/tests/test_forecast_report_list.py     fixture tree only
  .venv/bin/python PROME/tools/tests/test_forecast_report_list.py --live-check    read-only, the live ledgers
"""
import importlib.util, os, re, subprocess, sys, tempfile, unittest
from unittest import mock

TOOL = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "forecast_report.py")
STATUS = {"open": "Open", "partial": "PARTIAL", "no-verdict": "NO-VERDICT", "annulled": "ANNULLED",
          "resolved-untyped": "RESOLVED-UNTYPED", "unmapped": "UNMAPPED"}
BAND = {"under-30": "Under 30%", "30-49": "30–49%", "50-69": "50–69%", "70-89": "70–89%", "90-plus": "90%+"}
NAMES = list(STATUS) + ["decided", "scored", "no-probability"] + list(BAND)
HEADER = ["desk", "id", "file", "line", "status", "class", "probability_cell", "probability_read", "resolved", "prediction_first_120"]

SCORECARD = '''def bucket(s):
    s = (s or "").strip().upper()
    if not s or s.startswith("OPEN"):
        return None
    for k in ("HIT", "MISS", "PARTIAL", "NO-VERDICT", "ANNULLED"):
        if s.startswith(k):
            return k
    return "RESOLVED-UNTYPED" if s == "RESOLVED" else "UNMAPPED"
'''
HDR = "ID\tDate_Made\tPrediction\tConfidence\tStatus\tDate_Resolved\tOutcome\n"
LONG = "L" * 119 + "MNOP"
LEDGERS = {
    "AGENTS/BETA/PREDICTIONS.tsv": "# a comment\n\n" + HDR +                                      # header on line 3
        "B-1\t\tedge thirty\t30%\tHIT\t2026-05-02\t\n"                                             # line 4
        "B-2\t\tedge fifty\t50%\tMISS\t2026-05-01\t\n"
        "# between rows\n"
        "B-3\t\tedge seventy\t70% [2026-05-01] (was 20%)\tHIT\t\t\n"                               # line 7
        "B-4\t\tedge ninety\t90%\tHIT\t2026-05-02\t\n"
        "B-5\t\t" + LONG + "\t29%\tRESOLVED\t2026-04-01\tMISS: printed\n"                          # typed by the outcome cell
        "B-6\t\t\t\tHIT\t\t\n"                                                                     # no probability, date or text
        "B-7\t\tcertain\t100%\tMISS\t2026-05-03\t\n",
    "AGENTS/ALPHA/PREDICTIONS.tsv": (HDR +
        "A-1\t\tnot scored\tUNSCORED\tMISS\t2026-05-02\t\n"
        "A-2\t\tstill open\t95%\tOPEN\t\t\n"
        "A-3\t\tin part\t60%\tPARTIAL\t2026-05-02\t\n"
        "A-4\t\tuntyped\t60%\tRESOLVED\t2026-05-02\tprose\n"
        "A-5\t\tstuck\t60%\tSTUCK\t\t\n"
        "A-6\t\tform feed\x0cinside\t49.9%\tHIT\t2026-05-02\t\n").replace("\n", "\r\n"),
    "AGENTS/WATT/workbook/PREDICTIONS.tsv": HDR + "W-1\t\tlive copy\t55%\tHIT\t2026-05-02\t\n",
    "AGENTS/WATT/workbook/PREDICTIONS_ARCHIVE.tsv": HDR + "W-1\t\tarchive copy\t95%\tMISS\t2026-05-02\t\n"
                                                          "W-2\t\tarchive only\t88%\tMISS\t2026-05-02\t\n",
}
# Written by hand from the ledgers above. No ANNULLED or NO-VERDICT row: those two are the zero counts.
# A-6: a form feed ends a line for the report's reader, so A-6 is cut there: no status, so open; the rest is a row too.
WANT = {"open": ["A-2", "A-6", "inside"], "partial": ["A-3"], "no-verdict": [], "annulled": [], "resolved-untyped": ["A-4"], "unmapped": ["A-5"],
        "decided": ["B-5", "B-2", "A-1", "B-1", "B-4", "W-1", "W-2", "B-7", "B-3", "B-6"],
        "scored": ["B-5", "B-2", "B-1", "B-4", "W-1", "W-2", "B-7", "B-3"], "no-probability": ["A-1", "B-6"],
        "under-30": ["B-5"], "30-49": ["B-1"], "50-69": ["B-2", "W-1"], "70-89": ["W-2", "B-3"], "90-plus": ["B-4", "B-7"]}


def run(*args, root=None, **env):
    e = dict(os.environ, **env)
    e.pop("FORECAST_REPORT_ROOT", None)
    if root:
        e["FORECAST_REPORT_ROOT"] = root
    return subprocess.run([sys.executable, TOOL, *args], capture_output=True, text=True, env=e, cwd=root or os.path.dirname(TOOL))


def printed(body):
    """{name: the number the report prints}, read from the report's own text."""
    first = next(l for l in body.splitlines() if l.startswith("**Rows read:**"))
    out = {n: int(re.search(r"(?:\. |· )" + re.escape(lab) + r" (\d+)", first).group(1)) for n, lab in STATUS.items()}
    m = re.search(r"\*\*Scored:\*\* (\d+) of (\d+) decided calls carry a usable probability; (\d+) do not", body)
    out["scored"], out["decided"], out["no-probability"] = map(int, m.groups())
    for n, lab in BAND.items():
        m = re.search(r"^\| " + re.escape(lab) + r" \| (\d+) \|", body, re.M)
        out[n] = int(m.group(1)) if m else None         # the table is not printed when nothing is scored
    return out


def compare(root=None):
    """[(name, rows listed, number in the '#' line, number the report prints)]"""
    p = printed(run("--no-history", root=root).stdout)
    out = []
    for n in run("--list", "help", root=root).stdout.split():
        L = run("--list", n, root=root).stdout.splitlines()
        out.append((n, len(L) - 2, int(re.match(r"# \S+: (\d+) rows", L[0]).group(1)), p.get(n)))
    return out


class Fixture(unittest.TestCase):
    ledgers = LEDGERS

    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root = t.name
        reg = "path\tstatus_col\tdate_col\tdate_source\toutcome_col\tstatus\n" + "".join(
            f"{p}\tStatus\tDate_Resolved\tCOLUMN\tOutcome\tLIVE\n" for p in list(self.ledgers)[:3] + ["AGENTS/GONE/PREDICTIONS.tsv"])
        for p, text in {"AGENTS/DAEDALUS/scripts/scorecard.py": SCORECARD, "AGENTS/DAEDALUS/scorecards/LEDGERS.tsv": reg, **self.ledgers}.items():
            f = os.path.join(self.root, p)
            os.makedirs(os.path.dirname(f), exist_ok=True)
            with open(f, "w", encoding="utf8", newline="") as h:
                h.write(text)

    def rows(self, name):
        r = run("--list", name, root=self.root)
        self.assertEqual((r.returncode, r.stderr), (0, ""))
        return [dict(zip(HEADER, l.split("\t"))) for l in r.stdout.rstrip("\n").split("\n")[2:]]

    def module(self):
        with mock.patch.dict(os.environ, FORECAST_REPORT_ROOT=self.root):
            sp = importlib.util.spec_from_file_location("forecast_report_under_test", TOOL)
            m = importlib.util.module_from_spec(sp)
            sp.loader.exec_module(m)
        return m

    def tree(self):
        out = {}
        for d, _s, fs in os.walk(self.root):
            for f in fs:
                p = os.path.join(d, f)
                with open(p, "rb") as h:
                    out[p] = (os.stat(p).st_mtime_ns, h.read())
        return out


class ListTest(Fixture):
    def test_f1_names(self):
        r = run("--list", "help", root=self.root)
        self.assertEqual((r.returncode, r.stdout.split()), (0, NAMES))
        for bad in ("hit", "miss", "ALPHA", "", "Open", "stopped"):
            r = run("--list", bad, root=self.root)
            self.assertNotEqual(r.returncode, 0, bad)
            self.assertEqual(r.stdout, "")
            self.assertEqual(r.stderr.split()[-len(NAMES):], NAMES)

    def test_f2_listed_equals_printed_for_every_name(self):
        got = compare(self.root)
        self.assertEqual([g[0] for g in got], NAMES)
        for n, listed, head, shown in got:
            self.assertEqual((listed, head), (shown, shown), n)
        self.assertEqual(printed(run("--no-history", root=self.root).stdout), printed(run(root=self.root).stdout))

    def test_f2_members_order_and_edges(self):
        for n in NAMES:                                 # 0.30, 0.50, 0.70, 0.90 open their band; the live copy of W-1 wins
            self.assertEqual([r["id"] for r in self.rows(n)], WANT[n], n)
        self.assertEqual([r["file"] for r in self.rows("decided") if r["id"] == "W-1"], ["AGENTS/WATT/workbook/PREDICTIONS.tsv"])

    def test_f3_one_copy_of_each_test(self):
        """Change a shared test and the report's number and the listing move together."""
        m = self.module()
        lines = []
        rows, defects = m.read_all(m.load_bucket(), lines)
        def both():
            p = printed(m.render(rows, defects))
            for n in NAMES:
                self.assertEqual(len(m.render_list(n, rows, lines).splitlines()) - 2, p[n], n)
            return p
        base = both()
        for attr, new, moved in (("has_prob", lambda r: r["p"] is not None and r["p"] < .9, "no-probability"),
                                 ("in_band", lambda r, lo, hi: lo < r["p"] <= hi, "90-plus"),
                                 ("CALL", ("HIT",), "decided"),
                                 ("in_class", lambda r, *c: r["bucket"] in c and r["id"] != "A-2", "open")):
            with mock.patch.object(m, attr, new):
                self.assertNotEqual(both()[moved], base[moved], attr)

    def test_f4_row_records_and_reader_unchanged(self):
        """Asking for line numbers returns the same rows, and no line number enters the row that --sample writes."""
        m = self.module()
        b = m.load_bucket()
        plain, lines = m.read_all(b), []
        self.assertEqual(m.read_all(b, lines), plain)
        self.assertEqual(len(lines), len(plain[0]))
        self.assertNotIn("line", plain[0][0])

    def test_f5_each_row_can_be_traced(self):
        d = {r["id"]: r for r in self.rows("decided")}
        self.assertEqual(d["B-3"], dict(zip(HEADER, ["BETA", "B-3", "AGENTS/BETA/PREDICTIONS.tsv", "7", "HIT", "HIT",
                                                     "70% [2026-05-01] (was 20%)", "0.7", "", "edge seventy"])))
        self.assertEqual((d["B-5"]["status"], d["B-5"]["class"], d["B-5"]["prediction_first_120"]), ("RESOLVED", "MISS", LONG[:120]))
        self.assertEqual((d["A-1"]["probability_cell"], d["A-1"]["probability_read"]), ("UNSCORED", ""))
        for n in NAMES:                                 # the line number is the one an editor shows, in every ledger
            for r in self.rows(n):
                with open(os.path.join(self.root, r["file"]), encoding="utf8", newline="") as h:
                    self.assertIn(r["id"], h.read().split("\n")[int(r["line"]) - 1])

    def test_f6_no_desk_filter_and_no_per_desk_figure(self):
        for extra in (["--desk", "BETA"], ["BETA"], ["--by-desk"]):
            self.assertNotEqual(run("--list", "decided", *extra, root=self.root).returncode, 0)
        out = run("--list", "decided", root=self.root).stdout.splitlines()
        self.assertRegex(out[0], r"^# decided: 10 rows, as of \d{4}-\d\d-\d\d$")
        self.assertTrue(all(len(l.split("\t")) == len(HEADER) for l in out[1:]))   # nothing but the header and rows

    def test_f7_writes_nothing_reads_no_git_refuses_combinations(self):
        fake = os.path.join(self.root, "bin")
        os.makedirs(fake)
        log = os.path.join(self.root, "git_was_called")
        with open(os.path.join(fake, "git"), "w") as h:
            h.write(f"#!/bin/sh\necho called >> '{log}'\n")
        os.chmod(os.path.join(fake, "git"), 0o755)
        env = dict(PATH=fake + os.pathsep + os.environ["PATH"], PYTHONDONTWRITEBYTECODE="")
        before = self.tree()
        for n in NAMES + ["help"]:
            self.assertEqual(run("--list", n, root=self.root, **env).returncode, 0)
        out = os.path.join(self.root, "out")
        for extra in (["--write", out], ["--sample", "1", "--sample-out", out], ["--sample", "0"], ["--sample-out", out]):
            for n in ("open", "help"):
                r = run("--list", n, *extra, root=self.root, **env)
                self.assertNotEqual(r.returncode, 0)
                self.assertEqual(r.stdout, "")
                self.assertIn("cannot be combined", r.stderr)
        self.assertEqual(self.tree(), before)

    def test_f8_shape_and_breaks_inside_a_cell(self):
        out = run("--list", "open", root=self.root).stdout.split("\n")
        self.assertTrue(out[0].startswith("# open: "))
        self.assertEqual(out[1].split("\t"), HEADER)
        m = self.module()
        row = {"desk": "D", "id": "D-1", "path": "x", "status": "a\tb", "bucket": "OPEN", "conf": "c\r\nd", "p": None,
               "resolved": None, "pred": "e\nf\u2028g"}
        got = m.render_list("open", [row], [1]).splitlines()
        self.assertEqual(got[2:], ["D\tD-1\tx\t1\ta b\tOPEN\tc  d\t\t\te f g"])

    def test_missing_information(self):
        r = run("--list", "annulled", root=self.root)       # a zero count; GONE is registered and absent from disk
        self.assertEqual((r.returncode, len(r.stdout.splitlines())), (0, 2))
        self.assertIn("AGENTS/GONE/PREDICTIONS.tsv: missing file", run("--no-history", root=self.root).stdout)
        b6 = next(r for r in self.rows("no-probability") if r["id"] == "B-6")
        self.assertEqual([b6[k] for k in HEADER[6:]], ["", "", "", ""])


class NothingScored(Fixture):
    """With nothing scored the report prints no band table; the band listings are empty, not an error."""
    ledgers = {p: HDR for p in list(LEDGERS)[:3]}

    def test_bands_empty(self):
        for n, listed, head, shown in compare(self.root):
            self.assertEqual((listed, head, shown), (0, 0, None if n in BAND else 0), n)


def live_check():
    bad = 0
    print("name\tlisted\tprinted\tresult")
    for n, listed, head, shown in compare():
        ok = listed == head == shown
        bad += not ok
        print(f"{n}\t{listed}\t{shown}\t{'OK' if ok else 'MISMATCH'}")
    return 1 if bad else 0


if __name__ == "__main__":
    if "--live-check" in sys.argv:
        sys.exit(live_check())
    unittest.main()
