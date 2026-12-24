#!/usr/bin/env python3
"""Tests for the levels page's missing-day repair. Contract: ACCEPTANCE_levels_page_missing_day_2026-12-23.md (D1 to D12, and the patch's E1 to E4).

No network: a stand-in `yfinance` module serves frames the test made, to the present code and to the code before the
repair alike. The clock is fixed. Ledgers, desk price files and output folders are fixtures in a temporary folder.
The page is drawn in headless Chrome when Chrome and the rig's copy of d3 are on this machine; otherwise that test SKIPS.

Run from the repository root:  .venv/bin/python -m unittest PROME/tools/tests/test_levels_page_missing_day.py
"""
import contextlib, csv, datetime as real_dt, hashlib, html, importlib.util, io, math, os, pathlib, re, shutil, subprocess, sys, tempfile, types, unittest
from unittest import mock
import pandas as pd

REPO = next(p for p in pathlib.Path(__file__).resolve().parents if (p / ".git").exists())
TOOL = REPO / "PROME/tools/levels_page.py"
BEFORE = "53a8f6fa0a"  # the last commit of levels_page.py before this repair
REPAIR = "58ff7def6a"  # the repair as first committed, before the patch of the same evening (E1 to E3)
DESK = {"KRE": ("KREW", "AGENTS/KREW/collection/prices/KRE.csv"), "QQQ": ("QUBE", "AGENTS/QUBE/collection/prices/QQQ.csv")}
PEER = {"KRE": "KBWB", "QQQ": "SMH"}
NOW = real_dt.datetime(2026, 12, 23, 17, 0)
DAYS = pd.bdate_range(end="2026-12-23", periods=700)
PULLED = 502  # what a two-year pull holds
WINDOW0 = len(DAYS) - 495  # position of the window's first date


class FixedDatetime(real_dt.datetime):
    @classmethod
    def now(cls, tz=None):
        return cls(NOW.year, NOW.month, NOW.day, NOW.hour, NOW.minute, tzinfo=tz)


def load_module(source, name):
    m = types.ModuleType(name); m.__file__ = str(TOOL)
    exec(compile(source, name, "exec"), m.__dict__)
    m.dt = types.SimpleNamespace(datetime=FixedDatetime, date=real_dt.date, timedelta=real_dt.timedelta, timezone=real_dt.timezone)
    return m


def series(base):
    return pd.Series([round(base * (1 + 0.08 * math.sin(i / 23) + 0.01 * math.sin(i * 1.7)), 2) for i in range(len(DAYS))], index=DAYS)


FULL = {"KRE": series(60), "QQQ": series(650), "KBWB": series(80), "SMH": series(400)}


def bars(ticker):
    c = FULL[ticker].tail(PULLED)
    f = pd.DataFrame({"Close": c, "Adj Close": c * 0.97})
    f.index = f.index.tz_localize("America/New_York")
    return f


def at(i):
    """The date at position i, as the vendor's index writes it."""
    return DAYS[i].tz_localize("America/New_York")


def iso(i):
    return DAYS[i].date().isoformat()


def tsv(path, cols, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join("\t".join(r) for r in [cols] + rows) + "\n", encoding="utf-8")


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="lvmissing-")); self.addCleanup(shutil.rmtree, self.tmp)
        self.root, self.out = self.tmp / "root", self.tmp / "out"
        for t, (desk, rel) in DESK.items():
            mid = f"{FULL[t].iloc[-30]:.2f}"
            tsv(self.root / f"AGENTS/{desk}/workbook/CHART_MARKS.tsv", ["ID", "Date_Drawn", "Kind", "Anchors", "Why_It_Matters", "Status", "Notes", "Cites"],
                [[f"CM-{desk[:3]}-00{n}", "2026-12-01", "average", f"{w}-day average", "fixture", "OPEN (tracked level)", "", ""] for n, w in enumerate((20, 50, 200), 1)]
                + [[f"CM-{desk[:3]}-004", "2026-12-01", "low", f"{iso(-30)}@{mid}", "fixture", "OPEN", "", ""],
                   [f"CM-{desk[:3]}-005", "2026-12-01", "trend line", f"{iso(-200)}@50; {iso(-100)}@55", "fixture", "OPEN", "", ""]])
            tsv(self.root / f"AGENTS/{desk}/workbook/PREDICTIONS.tsv", ["ID", "Date", "Prediction", "Resolve_By", "Confidence", "Status"],
                [[f"{desk[:3]}-01", "2026-12-01", f"{t} closes ABOVE ${mid}", "2026-12-31", "40% [2026-12-20]", "OPEN"]])
            self.desk_file(t, [(d.date().isoformat(), repr(float(c))) for d, c in FULL[t].items()])
        tsv(self.root / "PROME/DOCKET.tsv", ["date", "what", "owner", "status"], [["2026-12-31", "KREW grades its call", "KREW", "PENDING"]])
        self.pulls = {t: bars(t) for t in FULL}
        self.mod = load_module(TOOL.read_text(encoding="utf-8"), "levels_page_now")

    def desk_file(self, t, rows, header="Date,Close,Volume"):
        p = self.root / DESK[t][1]; p.parent.mkdir(parents=True, exist_ok=True)
        if p.exists():
            p.chmod(0o644)
        p.write_text(header + "\n" + "".join(f"{d},{c},1\n" for d, c in rows), encoding="utf-8")
        p.chmod(0o444)  # an attempt to open it for writing raises

    def desk_rows(self, t):
        with open(self.root / DESK[t][1], encoding="utf-8", newline="") as f:
            return [[r["Date"], r["Close"]] for r in csv.DictReader(f)]

    def desk_change(self, t, i, value):
        rows = self.desk_rows(t); rows[i][1] = value; self.desk_file(t, rows)

    def desk_state(self):
        return {t: (hashlib.sha256((self.root / rel).read_bytes()).hexdigest(), (self.root / rel).stat().st_mtime_ns) if (self.root / rel).exists() else None for t, (_, rel) in DESK.items()}

    def drop(self, t, *positions):
        self.pulls[t] = self.pulls[t].drop([at(i) for i in positions])

    def run_tool(self, *args, mod=None, out=None):
        """(exit code, printed text). D9 is asserted on every run: the desk files are the same bytes, unwritten."""
        mod = mod or self.mod; mod.ROOT = self.root; self.asked = []
        def ticker(name):
            def history(**kw):
                self.asked.append(name)
                p = self.pulls[name]
                if isinstance(p, Exception):
                    raise p
                return p.copy()
            return types.SimpleNamespace(history=history)
        said, before, code = io.StringIO(), self.desk_state(), 0
        with mock.patch.dict(sys.modules, {"yfinance": types.SimpleNamespace(Ticker=ticker)}), \
                mock.patch.object(sys, "argv", ["levels_page.py", "--out", str(out or self.out), *args]), \
                contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
            try:
                mod.main()
            except SystemExit as e:
                code = e.code or 0
        self.assertEqual(before, self.desk_state(), "a desk file changed")
        return code, said.getvalue()

    def files(self, out=None):
        return {p.name: p.read_bytes() for p in sorted((out or self.out).iterdir())}

    def rows(self, name, out=None):
        with open((out or self.out) / name, encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))

    def summary(self, t, out=None):
        return next(r for r in self.rows("summary.csv", out) if r["ticker"] == t)

    def complete(self):
        """Output of the complete series, in its own folder, for comparison."""
        out = self.tmp / "complete"
        if not out.exists():
            keep, self.pulls = self.pulls, {t: bars(t) for t in FULL}
            code, said = self.run_tool(out=out); self.pulls = keep
            self.assertEqual(code, 0, said)
        return out

    def refuses(self, *needles):
        """Refuses beside an earlier build (left byte for byte) and into a folder that does not exist (not made)."""
        self.out.mkdir(exist_ok=True)
        for n in ("prices_qqq.csv", "prices_kre.csv", "levels_qqq.csv", "levels_kre.csv", "summary.csv", "calls.csv", "events.csv"):
            (self.out / n).write_text("an earlier build\n", encoding="utf-8")
        before = {p.name: (p.read_bytes(), p.stat().st_mtime_ns) for p in self.out.iterdir()}
        code, said = self.run_tool()
        self.assertNotEqual(code, 0, said); self.assertIn("REFUSED", said)
        self.assertEqual(before, {p.name: (p.read_bytes(), p.stat().st_mtime_ns) for p in self.out.iterdir()})
        fresh = self.tmp / "never"; self.assertNotEqual(self.run_tool(out=fresh)[0], 0); self.assertFalse(fresh.exists())
        for n in needles:
            self.assertIn(n, said)
        return said

    def builds(self):
        code, said = self.run_tool(); self.assertEqual(code, 0, said)
        return said


class Normal(Base):
    def test_d1_complete_inputs_match_the_code_before_the_repair(self):
        self.pulls["KRE"].loc[at(-40), "Close"] += 0.004  # inside the tolerance
        src = subprocess.run(["git", "-C", str(REPO), "show", f"{BEFORE}:PROME/tools/levels_page.py"], capture_output=True, text=True, check=True).stdout
        old_out = self.tmp / "old"; code, said = self.run_tool(mod=load_module(src, "levels_page_before"), out=old_out)
        self.assertEqual(code, 0, said); self.assertNotIn("fresh pull failed", said)
        self.builds(); old, new = self.files(old_out), self.files()
        self.assertEqual(set(old), set(new)); self.assertEqual(len(new), 7)
        for n in new:
            if n != "summary.csv":
                self.assertEqual(old[n], new[n], n)
        a, b = self.rows("summary.csv", old_out), self.rows("summary.csv")
        self.assertEqual(list(b[0]), list(a[0]) + ["source_note"])
        self.assertEqual([r.pop("source_note") for r in b], ["", ""]); self.assertEqual(a, b)

    def test_d2_one_two_three_missing_dates_are_filled(self):
        whole = self.complete()
        for case in ([-2], [-1], [-150], [-2, -1], [-300, -150], [-300, -2, -1], [-4, -3, -2]):
            for t in FULL.keys() & DESK.keys():
                with self.subTest(case=case, fund=t):
                    self.pulls = {k: bars(k) for k in FULL}; self.drop(t, *case); self.builds()
                    cut = lambda out: [{k: r[k] for k in ("date", "close", "sma20", "sma50", "sma200")} for r in self.rows(f"prices_{t.lower()}.csv", out)]
                    self.assertEqual(cut(self.out), cut(whole))
                    self.assertEqual(self.files()[f"levels_{t.lower()}.csv"], self.files(whole)[f"levels_{t.lower()}.csv"])
                    s, w = self.summary(t), self.summary(t, whole)
                    self.assertEqual([s[k] for k in ("last_date", "last_close", "chg_pct")], [w[k] for k in ("last_date", "last_close", "chg_pct")])
                    for i in case:
                        self.assertIn(f"{iso(i)} close {FULL[t].iloc[i]:.2f}", s["source_note"]); self.assertIn(iso(i), s["price_source"])
                    for words in (*DESK[t], "not a second source", "same vendor"):
                        self.assertIn(words, s["source_note"])
                    self.assertEqual(self.summary("KRE" if t == "QQQ" else "QQQ")["source_note"], "")

    def test_d2_each_fund_has_its_own_cap(self):
        self.drop("KRE", -2, -3, -4); self.drop("QQQ", -5, -6, -7); self.builds()
        self.assertIn("3 trading days", self.summary("KRE")["source_note"]); self.assertIn("3 trading days", self.summary("QQQ")["source_note"])

    def test_d3_d8_four_missing_dates_refuse(self):
        for t in DESK:
            with self.subTest(fund=t):
                self.pulls = {k: bars(k) for k in FULL}; self.drop(t, -2, -3, -150, -400)
                self.refuses(t, "missing 4 dates", *(iso(i) for i in (-2, -3, -150, -400)))

    def test_d4_d8_conflict_refuses_and_names_the_owning_desk(self):
        for t, (desk, rel) in DESK.items():
            with self.subTest(fund=t):
                self.pulls = {k: bars(k) for k in FULL}
                for i, by in ((-2, 0.02), (-90, -0.02)):
                    self.pulls[t].loc[at(i), "Close"] += by
                said = self.refuses(f"{t}: CONFLICT, for the owning desk {desk} ({rel})", "2 close(s)")
                for i, by in ((-2, 0.02), (-90, -0.02)):
                    v = FULL[t].iloc[i]
                    self.assertRegex(said, re.escape(iso(i)) + r"  fresh pull " + re.escape(f"{v + by:.4f}") + rf"  {desk} file " + re.escape(f"{v:.4f}"))

    def test_d4_one_cent_and_less_pass(self):
        for i, by in ((-2, 0.01), (-3, -0.01), (-4, 0.004), (-5, -0.004)):
            self.pulls["KRE"].loc[at(i), "Close"] += by; self.pulls["QQQ"].loc[at(i), "Close"] += by
        self.builds()

    def test_d4_d7_nothing_outside_the_window_is_compared_filled_or_counted(self):
        old = [WINDOW0 - 1, WINDOW0 - 2]  # held by the pull, older than the window
        self.pulls["KRE"].loc[at(old[0]), "Close"] += 5; self.drop("KRE", old[1])
        rows = self.desk_rows("KRE") + [["2026-12-24", "999.0"], ["2026-12-28", ""], ["2026-12-29", "1.0"]]; self.desk_file("KRE", rows)
        late = self.pulls["KRE"].iloc[[-1]] * 2; late.index = late.index + pd.Timedelta(days=1)  # a pulled bar after the settled cut
        self.pulls["KRE"] = pd.concat([self.pulls["KRE"], late])
        self.builds(); s = self.summary("KRE")
        self.assertEqual((s["last_date"], s["source_note"]), ("2026-12-23", ""))
        self.assertNotIn(iso(old[1]), [r["date"] for r in self.rows("prices_kre.csv")])

    def test_d4_the_windows_first_date_is_compared(self):
        self.pulls["KRE"].loc[at(WINDOW0), "Close"] += 0.02; self.refuses(iso(WINDOW0))

    def test_d7_a_pull_short_at_its_front(self):
        first = len(DAYS) - PULLED
        self.drop("KRE", *range(first, WINDOW0 + 3)); self.builds()
        self.assertEqual(self.rows("prices_kre.csv")[0]["date"], iso(WINDOW0))
        for i in range(WINDOW0, WINDOW0 + 3):
            self.assertIn(iso(i), self.summary("KRE")["source_note"])
        self.drop("KRE", WINDOW0 + 3); self.refuses("missing 4 dates", iso(WINDOW0), iso(WINDOW0 + 3))

    def test_d7_a_short_desk_file(self):
        rows = self.desk_rows("KRE"); self.desk_file("KRE", rows[-495:]); self.builds()
        self.desk_file("KRE", rows[-494:] + [["2026-12-24", "60.0"]]); self.refuses("KRE", "holds 494 dates", "495")

    def test_d5_d8_an_unusable_pull_refuses(self):
        good = bars("KRE")
        cases = {"raises": ConnectionError("vendor down"), "250 rows": good.tail(250), "empty": good.iloc[:0], "no adjusted column": good[["Close"]],
                 "a date twice": pd.concat([good, good.iloc[[-5]]])}
        for t in DESK:
            for name, frame in cases.items():
                with self.subTest(fund=t, case=name):
                    self.pulls = {k: bars(k) for k in FULL}; self.pulls[t] = frame
                    self.refuses(f"{t}: the fresh pull", "--offline")

    def test_d5_a_blank_pulled_close_is_a_missing_date(self):
        self.pulls["KRE"].loc[at(-2), "Close"] = float("nan"); self.builds()  # its Adj Close is still there and must not be used
        self.assertEqual(self.summary("KRE")["chg_pct"], self.summary("KRE", self.complete())["chg_pct"])
        self.assertIn(iso(-2), self.summary("KRE")["source_note"])
        self.assertEqual({r["date"]: r["rel"] for r in self.rows("prices_kre.csv")}[iso(-2)], "")
        self.drop("KRE", -3, -4, -5); self.refuses("missing 4 dates", iso(-2))

    def test_d5_d8_an_unusable_desk_file_refuses(self):
        for t, (desk, rel) in DESK.items():
            keep = self.desk_rows(t)
            for name in ("missing", "no Close", "no Date", "empty", "not a date"):
                with self.subTest(fund=t, case=name):
                    if name == "missing":
                        (self.root / rel).unlink()
                    elif name == "empty":
                        self.desk_file(t, [], header="")
                    elif name == "not a date":
                        self.desk_file(t, keep[:-1] + [["12/23/2026", keep[-1][1]]])
                    else:
                        self.desk_file(t, keep, header="Date,Last,Volume" if name == "no Close" else "Day,Close,Volume")
                    self.refuses(f"{t}: {desk}'s price file {rel}")
                    self.desk_file(t, keep)

    def test_d6_no_adjusted_value_on_a_filled_date(self):
        for t in DESK:
            self.pulls = {k: bars(k) for k in FULL}; self.drop(t, -2, -150); self.builds()
            rel = {r["date"]: r["rel"] for r in self.rows(f"prices_{t.lower()}.csv")}
            want = {r["date"]: r["rel"] for r in self.rows(f"prices_{t.lower()}.csv", self.complete())}
            for i in (-2, -150):
                self.assertNotEqual(want[iso(i)], ""); want[iso(i)] = ""
            self.assertEqual(rel, want)
            self.assertIn("The relative line has no value on those dates, because the file has no dividend-adjusted price.", self.summary(t)["source_note"])
            df = self.mod.check_and_fill(t, self.frame(t), self.mod.read_desk_closes(t))[0]
            self.assertEqual(list(df.index[df["Adj"].isna()]), [DAYS[-150], DAYS[-2]]); self.assertEqual(list(df.columns), ["Close", "Adj"])

    def frame(self, t):
        with mock.patch.object(self.mod, "pull_bars", lambda _: self.pulls[t]):
            return self.mod.read_pull(t)


class Neighbours(Base):
    def test_a_gap_and_a_conflict_are_both_reported(self):
        self.drop("KRE", -2); self.pulls["KRE"].loc[at(-9), "Close"] += 0.02; self.pulls["QQQ"] = OSError("down")
        self.refuses("CONFLICT", iso(-9), "also missing 1 date(s)", iso(-2), "QQQ: the fresh pull failed")

    def test_a_desk_date_twice(self):
        rows = self.desk_rows("KRE"); self.desk_file("KRE", rows + [rows[-2]]); self.drop("KRE", -2); self.builds()
        self.assertIn("1 trading day,", self.summary("KRE")["source_note"])
        self.desk_file("KRE", rows + [[iso(-2), "1.5"]]); self.refuses("more than once with different closes", iso(-2), "KREW")

    def test_a_desk_row_without_a_readable_close(self):
        for bad in ("", "n/a", "inf"):
            with self.subTest(close=bad):
                self.pulls = {k: bars(k) for k in FULL}
                self.desk_change("KRE", -2, bad); said = self.builds()
                self.assertIn("1 row(s) of KREW's file have no readable close", said); self.assertEqual(self.summary("KRE")["source_note"], "")
                self.drop("KRE", -2); self.refuses("no price in the fresh pull or in KREW's file", iso(-2))

    def test_pulled_dates_the_desk_file_lacks_are_printed_not_refused(self):
        self.desk_file("KRE", self.desk_rows("KRE")[:-1]); said = self.builds()
        self.assertIn("1 date(s) in the fresh pull are not in KREW's file", said); self.assertIn(iso(-1), said)
        self.assertEqual(self.summary("KRE")["last_date"], iso(-1))


class Offline(Base):
    def test_d10_offline_reads_the_running_files_and_says_so(self):
        self.assertEqual({t: k["saved"] for t, k in self.mod.DESKS.items()}, {t: rel for t, (_, rel) in DESK.items()})
        self.pulls = {k: AssertionError("offline must not pull") for k in FULL}
        code, said = self.run_tool("--offline"); self.assertEqual((code, self.asked), (0, []), said)
        for t, (desk, rel) in DESK.items():
            s, w = self.summary(t), FULL[t]
            self.assertEqual((s["last_date"], s["last_close"], s["chg_pct"]), (iso(-1), f"{w.iloc[-1]:.2f}", f"{(w.iloc[-1] / w.iloc[-2] - 1) * 100:+.2f}"))
            for words in ("Built offline", desk, rel, "not checked against a fresh pull"):
                self.assertIn(words, s["source_note"])
            self.assertIn("offline", s["price_source"]); self.assertTrue(all(r["rel"] == "" for r in self.rows(f"prices_{t.lower()}.csv")))

    def test_d10_offline_refuses_a_date_it_cannot_price(self):
        self.desk_change("KRE", -2, ""); code, said = self.run_tool("--offline")
        self.assertNotEqual(code, 0); self.assertIn(iso(-2), said); self.assertFalse(self.out.exists())


class Rendered(Base):
    def test_d11_the_page_shows_the_note_and_nothing_when_empty(self):
        spec = importlib.util.spec_from_file_location("levels_page_rig", REPO / "PROME/tools/tests/levels_page_rig.py")
        rig = importlib.util.module_from_spec(spec); spec.loader.exec_module(rig)
        chrome = rig.chrome_path(); temp = pathlib.Path(f"/mnt/c/Users/{os.environ.get('USER', 'user')}/AppData/Local/Temp"); d3 = temp / "lvtest/d3.min.js"
        if not chrome or not d3.exists():
            self.skipTest("no Chrome, or the rig has not yet put d3 in its work folder")
        work = pathlib.Path(tempfile.mkdtemp(prefix="lvnote-", dir=temp)); self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        shutil.copyfile(d3, work / "d3.min.js"); self.drop("KRE", -2); self.builds(); rig.build_harness(self.out, work)
        page = subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-first-run", "--window-size=1300,900", "--virtual-time-budget=4000", "--dump-dom",
                               rig.as_url(work, "harness.html", "")], capture_output=True, text=True, timeout=120).stdout
        note = lambda t: html.unescape(re.search(rf'</p>\s*<p [^>]*id="sourcenote-{t}"[^>]*>(.*?)</p>', page, re.S)[1])
        self.assertIn('id="lv-results"', page, "the page was not drawn")
        self.assertEqual(note("kre"), self.summary("KRE")["source_note"]); self.assertIn(iso(-2), note("kre")); self.assertEqual(note("qqq"), "")
        for t in ("qqq", "kre"):  # directly under the status line; the class hides an empty one
            self.assertRegex(page, rf'id="status-{t}"(?:(?!</p>).)*</p>\s*<p class="lv-note lv-opt" id="sourcenote-{t}"')
        self.assertIn(".lv-opt:empty{display:none}", page)


class KnownDates(Base):
    """E1 and E2. A blank, zero or negative close leaves its date known: priced from the desk's file, or the build refuses."""
    BAD = (float("nan"), 0.0, -61.25)

    def blank(self, t, *positions, value=float("nan")):
        for i in positions:
            self.pulls[t].loc[at(i), "Close"] = value

    def desk_without(self, t, *positions):
        gone = {iso(i) for i in positions}; self.desk_file(t, [r for r in self.desk_rows(t) if r[0] not in gone])

    def reset(self):
        self.pulls = {k: bars(k) for k in FULL}
        for t in DESK:
            self.desk_file(t, [(d.date().isoformat(), repr(float(c))) for d, c in FULL[t].items()])

    def test_e1a_e2a_a_pulled_date_without_a_valid_close_is_filled_and_named(self):
        for t in DESK:
            for value in self.BAD:
                for i in (-1, -2, -150):
                    with self.subTest(fund=t, close=value, position=i):
                        self.reset(); self.blank(t, i, value=value); self.builds()
                        s, w = self.summary(t), self.summary(t, self.complete())
                        self.assertEqual([s[k] for k in ("last_date", "last_close", "chg_pct")], [w[k] for k in ("last_date", "last_close", "chg_pct")])
                        self.assertIn(f"{iso(i)} close {FULL[t].iloc[i]:.2f}", s["source_note"])
                        cut = lambda out: [{k: r[k] for k in ("date", "close", "sma20", "sma50", "sma200")} for r in self.rows(f"prices_{t.lower()}.csv", out)]
                        self.assertEqual(cut(self.out), cut(self.complete()))
                        self.assertEqual({r["date"]: r["rel"] for r in self.rows(f"prices_{t.lower()}.csv")}[iso(i)], "")

    def test_e1b_e2a_e2b_a_known_date_the_desk_file_cannot_price_refuses(self):
        for t, (desk, _) in DESK.items():
            for value in self.BAD:
                for held in (None, "", "n/a", "0", "-61.25"):  # the desk file lacks the date, or holds it with no valid close
                    with self.subTest(fund=t, pulled=value, desk_file=held):
                        self.reset(); self.blank(t, -40, value=value)
                        if held is None:
                            self.desk_without(t, -40)
                        else:
                            self.desk_change(t, -40, held)
                        self.refuses(f"{t}: no price in the fresh pull or in {desk}'s file", iso(-40))

    def test_e1c_second_to_last_date_blank_in_the_pull_and_absent_from_the_desk_file_refuses(self):
        """The counterexample: the code before the patch builds it, with a one-day change that spans two sessions."""
        self.blank("KRE", -2); self.desk_without("KRE", -2)
        src = subprocess.run(["git", "-C", str(REPO), "show", f"{REPAIR}:PROME/tools/levels_page.py"], capture_output=True, text=True, check=True).stdout
        old = self.tmp / "old"; code, said = self.run_tool(mod=load_module(src, "levels_page_repair"), out=old); self.assertEqual(code, 0, said)
        c = FULL["KRE"]; self.assertEqual(self.summary("KRE", old)["chg_pct"], f"{(c.iloc[-1] / c.iloc[-3] - 1) * 100:+.2f}")
        self.assertNotEqual(self.summary("KRE", old)["chg_pct"], self.summary("KRE", self.complete())["chg_pct"])
        self.refuses("KRE", iso(-2))

    def test_e1d_blank_dates_count_toward_the_cap_with_every_other_missing_date(self):
        self.blank("KRE", -2, -3, -4); self.builds(); self.assertIn("3 trading days", self.summary("KRE")["source_note"])
        self.drop("KRE", -150); self.refuses("missing 4 dates", *(iso(i) for i in (-2, -3, -4, -150)))
        self.reset(); self.blank("KRE", -2, -3, -4, -5); self.desk_without("KRE", -5)
        self.refuses("missing 4 dates", "no price in the fresh pull or in KREW's file for a date one of them holds: " + iso(-5))

    def test_e1e_a_blank_date_older_than_the_window(self):
        old = WINDOW0 - 2
        for value in self.BAD:
            with self.subTest(close=value):
                self.reset(); self.blank("KRE", old, value=value); self.builds()
                self.assertIn(f"{iso(old)} close {FULL['KRE'].iloc[old]:.2f}", self.summary("KRE")["source_note"])
                self.assertEqual([r["close"] for r in self.rows("prices_kre.csv")], [r["close"] for r in self.rows("prices_kre.csv", self.complete())])
                self.drop("KRE", -2, -3, -4); self.refuses("missing 4 dates", iso(old))
                self.reset(); self.blank("KRE", old, value=value); self.desk_change("KRE", old, "0"); self.refuses("no price", iso(old))
                self.desk_without("KRE", old); self.refuses("no price", iso(old))

    def test_e1_a_blank_row_after_the_settled_cut_is_left_out(self):
        for value in self.BAD:
            late = self.pulls["KRE"].iloc[[-1]].copy(); late["Close"] = value; late.index = late.index + pd.Timedelta(days=1)
            with self.subTest(close=value):
                self.pulls["KRE"] = pd.concat([bars("KRE"), late]); self.builds(); s = self.summary("KRE")
                self.assertEqual((s["last_date"], s["source_note"]), ("2026-12-23", ""))

    def test_e1_a_blank_date_and_a_conflict_are_both_reported(self):
        self.blank("KRE", -2); self.pulls["KRE"].loc[at(-9), "Close"] += 0.02
        self.refuses("CONFLICT", iso(-9), "also missing 1 date(s)", iso(-2))

    def test_e2b_a_desk_close_of_zero_or_below_is_never_a_fill(self):
        for t, (desk, _) in DESK.items():
            for bad in ("0", "0.0", "-61.25"):
                for i in (-1, -2, -150):
                    with self.subTest(fund=t, close=bad, position=i):
                        self.reset(); self.drop(t, i); self.desk_change(t, i, bad); self.refuses(f"in {desk}'s file", iso(i))

    def test_e2c_a_desk_close_of_zero_or_below_beside_a_valid_pulled_close_is_counted_not_compared(self):
        self.desk_change("KRE", -2, "0"); self.desk_change("KRE", -9, "-61.25"); self.desk_change("KRE", -20, ""); said = self.builds()
        self.assertIn(f"3 row(s) of KREW's file have no readable close and were not compared: {iso(-20)}, {iso(-9)}, {iso(-2)}", said)
        self.assertNotIn("CONFLICT", said); self.assertEqual(self.files(), self.files(self.complete()))

    def test_e2d_offline_refuses_a_close_of_zero_or_below(self):
        for t in DESK:
            for bad in ("0", "-61.25"):
                for n in (-1, -2, WINDOW0):
                    with self.subTest(fund=t, close=bad, position=n):
                        self.reset(); self.desk_change(t, n, bad); code, said = self.run_tool("--offline")
                        self.assertNotEqual(code, 0); self.assertIn("REFUSED", said); self.assertIn(iso(n), said); self.assertFalse(self.out.exists())


class RelativeEnd(Base):
    """E3, in headless Chrome like D11. The page before the patch is drawn from the same files for comparison."""
    def setUp(self):
        super().setUp()
        spec = importlib.util.spec_from_file_location("levels_page_rig", REPO / "PROME/tools/tests/levels_page_rig.py")
        self.rig = importlib.util.module_from_spec(spec); spec.loader.exec_module(self.rig)
        temp = pathlib.Path(f"/mnt/c/Users/{os.environ.get('USER', 'user')}/AppData/Local/Temp"); d3 = temp / "lvtest/d3.min.js"
        if not self.rig.chrome_path() or not d3.exists():
            self.skipTest("no Chrome, or the rig has not yet put d3 in its work folder")
        self.work = pathlib.Path(tempfile.mkdtemp(prefix="lvend-", dir=temp)); self.addCleanup(shutil.rmtree, self.work, ignore_errors=True)
        shutil.copyfile(d3, self.work / "d3.min.js")

    def lower(self, width=1163, before=False):
        """The lower chart as drawn, by fund: (its whole markup, the text at the line's end, the accessible label)."""
        page = None
        if before:
            page = self.tmp / "before.html"
            page.write_bytes(subprocess.run(["git", "-C", str(REPO), "show", f"{REPAIR}:PROME/state/levels_page/index.html"], capture_output=True, check=True).stdout)
        self.rig.build_harness(self.out, self.work, page)
        dom = subprocess.run([self.rig.chrome_path(), "--headless=new", "--disable-gpu", "--no-first-run", "--window-size=1300,900", "--virtual-time-budget=4000", "--dump-dom",
                              self.rig.as_url(self.work, "harness.html", f"widths={width}&shot={width}")], capture_output=True, text=True, timeout=120).stdout
        self.assertIn('id="lv-results"', dom, "the page was not drawn"); got = {}
        for t in DESK:
            svg = re.search(rf'id="chart-{t.lower()}".*?(<svg class="lv-svg lv-relsvg".*?</svg>)', dom, re.S)[1]
            got[t] = (svg, html.unescape(re.findall(r'<text class="lv-lab"[^>]*>(.*?)</text>', svg)[-2]), html.unescape(re.search(r'aria-label="([^"]*)"', svg)[1]))
        return got

    def end_value(self, t):
        rel = [float(r["rel"]) for r in self.rows(f"prices_{t.lower()}.csv")[-252:] if r["rel"]]
        return f"{rel[-1] / rel[0] * 100:.1f}"

    def test_e3_same_date_the_lower_chart_is_what_it_was(self):
        self.drop("QQQ", -2); self.builds()  # a filled date in the middle is still a line that ends on the last close
        for width in (1163, 320):
            now, was = self.lower(width), self.lower(width, before=True)
            for t in DESK:
                with self.subTest(fund=t, width=width):
                    self.assertEqual(now[t], was[t]); v = self.end_value(t)
                    self.assertEqual(now[t][1], v); self.assertTrue(now[t][2].endswith(f"; {v} at the last close"), now[t][2])

    def test_e3_earlier_date_is_shown_beside_the_number_and_in_the_label(self):
        for name in ("final date filled", "comparison fund lacks the final date"):
            self.pulls = {k: bars(k) for k in FULL}; self.drop("KRE" if name.startswith("final") else "KBWB", -1); self.builds()
            self.assertEqual(self.summary("KRE")["last_date"], "2026-12-23"); v = self.end_value("KRE")
            was = self.lower(before=True)["KRE"]; self.assertEqual(was[1], v); self.assertIn("at the last close", was[2])  # the fault, before the patch
            for width, date in ((1163, "Dec 22, 2026"), (320, "12/22")):
                with self.subTest(case=name, width=width):
                    got = self.lower(width); self.assertEqual(got["KRE"][1], f"{v} · {date}")
                    self.assertTrue(got["KRE"][2].endswith(f"; {v} on Dec 22, 2026"), got["KRE"][2]); self.assertNotIn("at the last close", got["KRE"][2])
                    self.assertTrue(got["QQQ"][2].endswith("at the last close"))

    def test_e3_the_dated_number_stays_inside_the_chart_at_every_width(self):
        self.drop("KRE", -1); self.drop("QQQ", -1); self.builds(); self.rig.build_harness(self.out, self.work)
        res = self.rig.load(self.rig.chrome_path(), self.work, ""); self.assertIsNotNone(res); tally = self.rig.Tally()
        self.rig.check_grid(tally, res, "dated end", {}); self.assertEqual((tally.bad, res["faults"]), ([], [])); self.assertEqual(len(res["grid"]), 24)


if __name__ == "__main__":
    unittest.main()
