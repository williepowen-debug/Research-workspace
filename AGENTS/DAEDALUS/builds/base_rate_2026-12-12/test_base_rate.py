#!/usr/bin/env python3
"""Offline tests for FORGE/tools/market-data/base_rate.py (WQ-904 A). No network.
Run from the repository root: .venv/bin/python -m unittest AGENTS/DAEDALUS/builds/base_rate_2026-12-12/test_base_rate.py
To test another copy, point BASE_RATE_DIR at a directory holding base_rate.py beside fetch.py (added 2026-12-18).
"""
import io, os, re, subprocess, sys, types, unittest, contextlib, pathlib
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, os.environ.get("BASE_RATE_DIR", str(ROOT / "FORGE/tools/market-data")))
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
        n, skipped, end = br.sessions_to(date(2026, 12, 11), date(2026, 12, 31))
        self.assertEqual((n, skipped, end), (13, ["2026-12-25"], date(2026, 12, 31)))

    def test_thanksgiving_week(self):
        self.assertEqual(br.sessions_to(date(2026, 11, 20), date(2026, 11, 27))[0], 4)

    def test_ordinary_week(self):
        self.assertEqual(br.sessions_to(date(2026, 12, 11), date(2026, 12, 18)), (5, [], date(2026, 12, 18)))

    # Reader cautions 1 and 2 (2026-12-12 ledger rows 10, 11, 13)
    def test_zero_session_date_refused_not_crash(self):
        for last, target in ((date(2026, 12, 11), date(2026, 12, 12)),      # Saturday
                             (date(2026, 12, 11), date(2026, 12, 13)),      # Sunday
                             (date(2026, 12, 24), date(2026, 12, 25))):     # holiday
            with self.assertRaises(br.Refused) as cm:
                br.sessions_to(last, target)
            self.assertIn("no NYSE session", str(cm.exception))

    def test_weekend_date_reports_real_last_session(self):
        n, _, end = br.sessions_to(date(2026, 12, 11), date(2026, 12, 20))  # a Sunday
        self.assertEqual((n, end), (5, date(2026, 12, 18)))

    def test_date_capped_like_sessions(self):
        with self.assertRaises(br.Refused) as cm:
            br.sessions_to(date(2025, 1, 2), date(2027, 12, 31))
        self.assertIn("allowed 1 to 504", str(cm.exception))


class Stale(unittest.TestCase):
    """Reader caution 3: a feed behind the last completed session is flagged; a current one is not."""

    def test_expected_latest_session(self):
        f = br.expected_latest_session
        self.assertEqual(f(datetime(2026, 12, 12, 20, 0, tzinfo=ET)), date(2026, 12, 11))   # Saturday
        self.assertEqual(f(datetime(2026, 12, 14, 9, 0, tzinfo=ET)), date(2026, 12, 11))    # Monday morning
        self.assertEqual(f(datetime(2026, 12, 14, 16, 30, tzinfo=ET)), date(2026, 12, 14))  # Monday after close
        self.assertEqual(f(datetime(2026, 12, 25, 20, 0, tzinfo=ET)), date(2026, 12, 24))   # holiday

    def test_stale_flagged_and_current_clean(self):
        d, c = series(30, start=date(2026, 11, 2))
        d = [x for x in d if br.is_session(x)]
        c = c[:len(d)]
        self.assertEqual(d[-1], date(2026, 12, 11))
        _, _, notes = br.clean(d, c, NOW)
        self.assertFalse(any("STALE" in n for n in notes))
        _, _, notes = br.clean(d[:-3], c[:-3], NOW)
        self.assertTrue(any("STALE FEED" in n and "2026-12-08" in n and "2026-12-11" in n for n in notes))


class SecondRead(unittest.TestCase):
    """PROME's second reader, W2, W3, W5 and the two pre-existing crashes."""

    def test_w2_outside_holiday_table_says_so(self):
        d, c = series(10, start=date(2027, 12, 20))
        _, _, notes = br.clean(d, c, datetime(2028, 1, 5, 20, 0, tzinfo=ET))
        self.assertTrue(any("STALE-FEED CHECK NOT RUN" in n for n in notes))
        _, _, notes = br.clean(*series(10, start=date(2026, 12, 1)), NOW)
        self.assertFalse(any("NOT RUN" in n for n in notes))

    def test_w3_moves_before_since_not_listed(self):
        d, c = series(40, start=date(2026, 10, 1), f=lambda i: 100.0 if i < 5 else 50.0)
        self.assertTrue(any("ONE-DAY MOVES" in n for n in br.clean(d, c, NOW)[2]))
        self.assertFalse(any("ONE-DAY MOVES" in n for n in br.clean(d, c, NOW, since=d[10])[2]))

    def test_w5_holiday_after_last_session_not_listed(self):
        n, skipped, end = br.sessions_to(date(2026, 12, 23), date(2026, 12, 25))
        self.assertEqual((n, skipped, end), (1, [], date(2026, 12, 24)))
        self.assertEqual(br.sessions_to(date(2026, 12, 23), date(2026, 12, 28))[1], ["2026-12-25"])

    def test_zero_close_and_weekend_series_refused(self):
        d, c = series(30, start=date(2026, 10, 1)); c[7] = 0.0
        with self.assertRaises(br.Refused):
            br.clean(d, c, NOW)
        d = [date(2026, 12, 4) + timedelta(days=i) for i in range(5)]   # includes Sat and Sun
        with self.assertRaises(br.Refused) as cm:
            br.clean(d, [1.0] * 5, NOW)
        self.assertIn("weekend", str(cm.exception))
        br.clean(*series(30, start=date(2026, 10, 1)), NOW)   # ordinary series: no raise


class BigMove(unittest.TestCase):
    """Reader caution 6: an unadjusted 2:1 step is listed; an ordinary series is not."""

    def test_step_listed_and_flat_clean(self):
        d, c = series(40, start=date(2026, 10, 1), f=lambda i: 100.0 if i < 20 else 50.0)
        _, _, notes = br.clean(d, c, NOW)
        self.assertTrue(any("ONE-DAY MOVES" in n and "-50.0%" in n and "second source" in n for n in notes))
        d, c = series(40, start=date(2026, 10, 1))
        self.assertFalse(any("ONE-DAY MOVES" in n for n in br.clean(d, c, NOW)[2]))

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
        m = re.search(r"Reached \(ALREADY BEYOND[^)]*\) at some daily close inside the window \[[^\]]*\]: ([\d.]+)%", text)
        self.assertIsNotNone(m)

    # Reader cautions 4 and 5: every percentage line stands alone
    def test_every_figure_line_carries_range_and_basis(self):
        d, c = series(1500, f=lambda i: 100 * (1.0005 ** i) + 5 * ((i % 11) - 5))
        text, _ = run_report(d, c, 13, [(c[-1] * 0.97, True), (c[-1] + 50, True)])
        lines = [l for l in text.splitlines() if re.search(r": \d+\.\d% \(", l)]
        self.assertGreaterEqual(len(lines), 6)
        self.assertTrue(any("Volatility-matched" in l for l in lines))
        for l in lines:
            self.assertRegex(l, r"starting days (from|scattered between) \d{4}-\d\d-\d\d to \d{4}-\d\d-\d\d")
            self.assertIn("not as the dollar level", l)
            self.assertRegex(l, r"\[\$[\d,.]+ at or (below|above), [+-]\d+\.\d\d% from the latest close \$")
        vm = [l for l in lines if "Volatility-matched" in l]
        self.assertTrue(all("scattered between" in l for l in vm))
        # W1: on a two-level run each line names its own level
        l1, l2 = f"${c[-1] * 0.97:,.2f}", f"${c[-1] + 50:,.2f}"
        self.assertTrue(any(l1 in l for l in lines) and any(l2 in l for l in lines))
        self.assertFalse(any(l1 in l and l2 in l for l in lines))
        beyond = text.split("ALREADY BEYOND: the latest close")[1]
        for l in beyond.splitlines():
            if re.search(r"eached .*: \d+\.\d% \(", l):
                self.assertIn("ALREADY BEYOND", l)

    def test_since_after_data_named(self):
        d, c = series(900)
        text, _ = run_report(d, c, 13, [(90.0, True)], since=date(2030, 1, 1))
        self.assertIn("--since 2030-01-01 leaves no starting day", text)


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
                if outer.mode == "data":
                    d, c = series(1300, start=date(2021, 12, 20))
                    d = [x for x in d if br.is_session(x) or x.year < 2024]
                    while d[-1] > date(2026, 12, 11):
                        d.pop()
                    return pd.DataFrame({"Close": c[:len(d)]}, index=pd.to_datetime(d))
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

    def test_zero_session_date_is_rc2_with_message(self):
        saved = br.now_eastern
        br.now_eastern = lambda: NOW
        try:
            rc, out = self._run("data", ["KRE", "--below", "60", "--date", "2026-12-12"])
            self.assertEqual(rc, 2)
            self.assertIn("no NYSE session", out)
            self.assertNotIn("Traceback", out)
            rc, out = self._run("data", ["KRE", "--below", "60", "--date", "2026-12-20"])
            self.assertEqual(rc, 0)
            self.assertIn("ending at the close of 2026-12-18", out)
            self.assertIn("--date 2026-12-20 is not an NYSE session", out)
            rc, out = self._run("data", ["KRE", "--below", "60", "--date", "2026-12-18"])
            self.assertEqual(rc, 0)
            self.assertIn("ending at the close of 2026-12-18", out)
            self.assertNotIn("is not an NYSE session", out)
            self.assertNotIn("STALE", out)
        finally:
            br.now_eastern = saved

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
        got = re.findall(r"(?i)reached at some daily close inside the window \[[^\]]*\]: ([\d.]+)%", text)
        # report prints levels in argument order: 60 below then 68.32 above; each level: unconditional, then vol-matched
        self.assertEqual(got, [want[0][0], want[0][1], want[1][0], want[1][1]])


if __name__ == "__main__":
    unittest.main()
