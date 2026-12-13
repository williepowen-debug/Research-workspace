#!/usr/bin/env python3
"""Offline tests for FORGE/tools/market-data/base_rate.py (WQ-904 A). No network.
Run from the repository root: .venv/bin/python -m unittest AGENTS/DAEDALUS/builds/base_rate_2026-12-12/test_base_rate.py
"""
import io, re, subprocess, sys, types, unittest, contextlib, pathlib
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "FORGE/tools/market-data"))
import base_rate as br  # noqa: E402

ET = ZoneInfo("America/New_York")
NOW = datetime(2026, 12, 12, 20, 0, tzinfo=ET)


def series(n, start=date(2015, 1, 2), f=lambda i: 100 + (i % 7)):
    d, out = start, []
    while len(out) < n:
        if d.weekday() < 5:
            out.append(d)
        d += timedelta(days=1)
    return out, [float(f(i)) for i in range(n)]


def run_report(dates, closes, H, levels, since=None):
    return br.report("TEST", dates, closes, H, levels, since, "", [], NOW)


class Rates(unittest.TestCase):
    def test_hand_counts_exact(self):
        v = [100, 90, 100, 100, 110, 100]
        idx = range(4)
        # starts: 0 w=(90,100) min -10% ; 1 w=(100,100) vs 90 +11% ; 2 w=(100,110) 0% ; 3 w=(110,100) 0%
        r, f, n = br.rates(v, 2, -0.05, True, idx)
        self.assertEqual(r, 1)
        self.assertEqual(f, 0)
        r, f, n = br.rates(v, 2, 0.05, False, idx)
        # above +5%: 0 max 100/100 no; 1 max 100/90 +11% yes, finished 100/90 yes; 2 max 110 yes, finished 110 yes; 3 max 110 yes, finished 100 no
        self.assertEqual((r, f), (3, 2))


class Clean(unittest.TestCase):
    def test_today_bar_before_cutoff_dropped(self):
        d = [date(2026, 12, 10), date(2026, 12, 11)]
        now = datetime(2026, 12, 11, 15, 59, tzinfo=ET)
        d2, c2, notes = br.clean(d, [1.0, 2.0], now)
        self.assertEqual(d2, [date(2026, 12, 10)])
        self.assertTrue(any("not a close" in n for n in notes))

    def test_today_bar_after_cutoff_kept(self):
        d = [date(2026, 12, 10), date(2026, 12, 11)]
        now = datetime(2026, 12, 11, 16, 31, tzinfo=ET)
        d2, _, notes = br.clean(d, [1.0, 2.0], now)
        self.assertEqual(len(d2), 2)

    def test_yesterday_bar_kept_in_morning(self):
        d = [date(2026, 12, 10), date(2026, 12, 11)]
        now = datetime(2026, 12, 12, 9, 0, tzinfo=ET)
        self.assertEqual(len(br.clean(d, [1.0, 2.0], now)[0]), 2)

    def test_null_and_missing_session_named(self):
        d = [date(2026, 12, 7), date(2026, 12, 8), date(2026, 12, 10)]
        d2, c2, notes = br.clean(d, [1.0, float("nan"), 2.0], NOW)
        self.assertEqual(len(d2), 2)
        self.assertTrue(any("null close" in n for n in notes))
        self.assertTrue(any("MISSING SESSIONS" in n and "2026-12-08" in n for n in notes))


class Sessions(unittest.TestCase):
    def test_holiday_shortened_year_end(self):
        n, skipped = br.sessions_to(date(2026, 12, 11), date(2026, 12, 31))
        self.assertEqual((n, skipped), (13, ["2026-12-25"]))

    def test_thanksgiving_week(self):
        self.assertEqual(br.sessions_to(date(2026, 11, 20), date(2026, 11, 27))[0], 4)

    def test_ordinary_week(self):
        self.assertEqual(br.sessions_to(date(2026, 12, 11), date(2026, 12, 18)), (5, []))

    def test_past_table_refused(self):
        with self.assertRaises(br.Refused):
            br.sessions_to(date(2026, 12, 11), date(2028, 1, 5))

    def test_not_after_latest_refused(self):
        with self.assertRaises(br.Refused):
            br.sessions_to(date(2026, 12, 11), date(2026, 12, 11))


class Symbols(unittest.TestCase):
    def test_refused(self):
        for t in ("^GSPC", "CL=F", "EURUSD=X", "CL", "GOLD", "LDO.MI"):
            with self.subTest(t=t), self.assertRaises(br.Refused):
                br.check_symbol(t)

    def test_allowed(self):
        for t in ("KRE", "WAL", "BRK-B", "crwv"):
            br.check_symbol(t)


class Report(unittest.TestCase):
    def test_insufficient_history(self):
        d, c = series(400)
        text, any_fig = run_report(d, c, 13, [(90.0, True)])
        self.assertFalse(any_fig)
        self.assertIn("INSUFFICIENT HISTORY", text)
        self.assertIn("387 starting days", text)
        self.assertIn("Minimum for any figure: 500 starting days AND 30", text)
        self.assertNotRegex(text, r"\d+\.\d%")

    def test_min_starts_binding_alone(self):
        d, c = series(450)   # H=1: 449 starts, 449 independent windows; only the 500-start floor binds
        self.assertFalse(run_report(d, c, 1, [(90.0, True)])[1])
        d, c = series(520)
        self.assertTrue(run_report(d, c, 1, [(90.0, True)])[1])

    def test_long_window_needs_thirty_independent(self):
        d, c = series(600)
        text, any_fig = run_report(d, c, 60, [(90.0, True)])   # 540 starts but 9 windows
        self.assertFalse(any_fig)
        self.assertIn("INSUFFICIENT HISTORY", text)

    def test_ordinary_labels(self):
        d, c = series(900, f=lambda i: 100 * (1.001 ** i) + 5 * ((i % 11) - 5))
        text, any_fig = run_report(d, c, 13, [(c[-1] * 0.95, True), (c[-1] * 1.05, False)])
        self.assertTrue(any_fig)
        for s in ("DAILY CLOSE", "NOT finishing beyond the level on the named date", "NOT an intraday touch",
                  "NOT an option making money", "not a forecast", "no desk lean", "never combined",
                  "starting days", "non-overlapping", "Sample: closes"):
            self.assertIn(s, text)
        self.assertEqual(text.count("Reached at some daily close inside the window"),
                         text.count("Finished "))
        self.assertNotRegex(text.lower(), r"\b(buy|sell|recommend|lean (above|below)|should)\b")

    def test_already_beyond_computes_and_flags(self):
        d, c = series(900)
        last = c[-1]
        text, _ = run_report(d, c, 5, [(last + 50, True)])
        self.assertIn("ALREADY BEYOND", text)
        self.assertIn("not 'does it get there'", text)
        m = re.search(r"Reached at some daily close inside the window: ([\d.]+)%", text)
        self.assertIsNotNone(m)


class FakeYF:
    calls = 0

    def __init__(self, mode):
        self.mode = mode

    def module(self):
        outer = self
        m = types.ModuleType("yfinance")

        class T:
            def __init__(self, t):
                pass

            def history(self, **kw):
                FakeYF.calls += 1
                if outer.mode == "raise":
                    raise RuntimeError("Too Many Requests. Rate limited.")
                import pandas as pd
                return pd.DataFrame()
        m.Ticker = T
        return m


class Main(unittest.TestCase):
    def _run(self, mode, argv):
        FakeYF.calls = 0
        saved = sys.modules.get("yfinance")
        sys.modules["yfinance"] = FakeYF(mode).module()
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                rc = br.main(argv)
        finally:
            if saved is not None:
                sys.modules["yfinance"] = saved
            else:
                del sys.modules["yfinance"]
        return rc, buf.getvalue()

    def test_source_refused_one_request(self):
        rc, out = self._run("raise", ["KRE", "--below", "60", "--sessions", "10"])
        self.assertEqual(rc, 3)
        self.assertIn("SOURCE REFUSED", out)
        self.assertIn("no retry", out)
        self.assertEqual(FakeYF.calls, 1)

    def test_no_data(self):
        rc, out = self._run("empty", ["ZZQXW", "--below", "10", "--sessions", "10"])
        self.assertEqual(rc, 2)
        self.assertIn("NO DATA", out)
        self.assertIn("not a zero rate", out)

    def test_no_level_refused(self):
        rc, out = self._run("empty", ["KRE", "--sessions", "10"])
        self.assertEqual((rc, FakeYF.calls), (2, 0))


class KrewReproduction(unittest.TestCase):
    """A11 offline: the same KRE.csv KREW's script reads, both methods, same figures."""

    def test_matches_krew_on_its_own_csv(self):
        import pandas as pd
        csv = ROOT / "AGENTS/KREW/collection/prices/KRE.csv"
        krew = ROOT / "AGENTS/KREW/collection/odds/base_odds.py"
        if not csv.exists() or not krew.exists():
            self.skipTest("KREW's files absent")
        k = subprocess.run([sys.executable, "-I", str(krew), "13", "60", "68.32"], capture_output=True, text=True)
        want = re.findall(r"unconditional ([\d.]+)% \| volatility-matched ([\d.]+)%", k.stdout)
        c = pd.read_csv(csv, index_col=0, parse_dates=True).Close.dropna()
        dates = [x.date() for x in c.index]
        text, _ = run_report(dates, [float(x) for x in c], 13, [(60.0, True), (68.32, False)],
                             since=date(2012, 1, 1))
        got = re.findall(r"Reached at some daily close inside the window: ([\d.]+)%", text)
        # report prints levels in argument order: 60 below then 68.32 above; each level: unconditional, then vol-matched
        self.assertEqual(got, [want[0][0], want[0][1], want[1][0], want[1][1]])


if __name__ == "__main__":
    unittest.main()
