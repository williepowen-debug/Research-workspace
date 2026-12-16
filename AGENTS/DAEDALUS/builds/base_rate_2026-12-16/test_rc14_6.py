#!/usr/bin/env python3
"""Offline tests for the RC14-6 change to FORGE/tools/market-data/base_rate.py. No network.
From the repository root, once the patch is applied:
    .venv/bin/python AGENTS/DAEDALUS/builds/base_rate_2026-12-16/test_rc14_6.py
Before that, point BASE_RATE_DIR at a directory holding a patched base_rate.py beside fetch.py.
The KRE cases read KREW's saved file through 2026-12-11 and compare with a separate brute-force count."""
import contextlib, csv, io, math, os, pathlib, re, sys, types, unittest
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "FORGE").is_dir())
sys.path.insert(0, os.environ.get("BASE_RATE_DIR", str(ROOT / "FORGE/tools/market-data")))
import base_rate as br  # noqa: E402

NOW = datetime(2026, 12, 11, 17, 0, tzinfo=ZoneInfo("America/New_York"))
HOLIDAY, GONE = date(2026, 11, 26), date(2026, 12, 10)
CSV = ROOT / "AGENTS/KREW/collection/prices/KRE.csv"


def kre():
    with open(CSV) as f:
        rows = [(date.fromisoformat(r["Date"][:10]), float(r["Close"])) for r in csv.DictReader(f)]
    return [r for r in rows if r[0] <= date(2026, 12, 11)]


def sessions(start, n):
    out, d = [], start
    while len(out) < n:
        if br.is_session(d):
            out.append(d)
        d += timedelta(days=1)
    return out


def run(rows, argv):
    """main() on rows as if Yahoo had returned them; (rc, text, requests)."""
    import pandas as pd
    calls = []

    class T:
        def __init__(self, t): pass
        def history(self, **k):
            calls.append(1)
            return pd.DataFrame({"Close": [c for _, c in rows]}, index=pd.to_datetime([d for d, _ in rows]))
    fake = types.ModuleType("yfinance"); fake.Ticker = T
    keep, clock = sys.modules.get("yfinance"), br.now_eastern
    sys.modules["yfinance"] = fake; br.now_eastern = lambda: NOW
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            rc = br.main(argv)
    finally:
        br.now_eastern = clock
        if keep is None: del sys.modules["yfinance"]
        else: sys.modules["yfinance"] = keep
    return rc, buf.getvalue(), len(calls)


def count(text, start="Reached at some"):
    m = re.search(start + r".*?\(([\d,]+) of ([\d,]+) starting days", text)
    return tuple(int(x.replace(",", "")) for x in m.groups()) if m else None


def brute(rows, H, level, since, gone=()):
    """Separate count: H closes after each start, below level, start dropped if a gone date is inside."""
    d, v = [r[0] for r in rows], [r[1] for r in rows]
    cut, hit, n = level / v[-1] - 1, 0, 0
    for i in range(len(v) - H):
        if d[i] < since or any(d[i] < g < d[i + H] for g in gone):
            continue
        n += 1
        hit += any(x / v[i] - 1 <= cut for x in v[i + 1:i + H + 1])
    return hit, n


ARGS = ["KRE", "--since", "2012-01-01", "--below", "60", "--date", "2026-12-31"]
S12 = date(2012, 1, 1)


class CatoReplay(unittest.TestCase):
    def setUp(self):
        if not CSV.exists(): self.skipTest("KREW's KRE file absent")
        self.rows = kre(); self.rc, self.text, _ = run(self.rows, ARGS)

    def test_control(self):
        self.assertEqual(self.rc, 0)
        self.assertEqual(count(self.text), brute(self.rows, 13, 60, S12))
        for w in ("CLOSED-DAY", "MISSING SESSIONS", "Excluded:", "WITHHELD"):
            self.assertNotIn(w, self.text)

    def test_holiday_bar_changes_nothing(self):
        i = next(k for k, r in enumerate(self.rows) if r[0] > HOLIDAY)
        rc, text, _ = run(self.rows[:i] + [(HOLIDAY, self.rows[i - 1][1])] + self.rows[i:], ARGS)
        self.assertEqual(rc, 0)
        self.assertIn("CLOSED-DAY BARS dropped: 1 bar(s)", text); self.assertIn("2026-11-26", text)
        strip = lambda t: [l for l in t.splitlines() if "CLOSED-DAY" not in l]
        self.assertEqual(strip(text), strip(self.text))

    def test_missing_session(self):
        rows = [r for r in self.rows if r[0] != GONE]
        want = brute(rows, 13, 60, S12, [GONE])
        for given in (rows, [(d, math.nan if d == GONE else c) for d, c in self.rows]):   # no row; null row
            rc, text, _ = run(given, ARGS)
            self.assertEqual(rc, 0)
            self.assertEqual(count(text), want)
            self.assertIn("MISSING SESSIONS (1;", text); self.assertIn("2026-12-10", text)
            self.assertIn("Excluded: 1 of", text); self.assertIn("Volatility-matched: WITHHELD", text)
            self.assertIsNone(count(text, "Volatility-matched: reached"))

    def test_null_row_before_table_reaches_the_count(self):
        old = date(2015, 3, 11)
        rc, text, _ = run([(d, math.nan if d == old else c) for d, c in self.rows], ARGS)
        self.assertEqual(count(text), brute([r for r in self.rows if r[0] != old], 13, 60, S12, [old]))
        self.assertIn("Excluded: 13 of", text); self.assertNotIn("WITHHELD", text)


class Inputs(unittest.TestCase):
    def test_level_not_finite_refused_before_request(self):
        for side in ("--below", "--above"):
            for x in ("nan", "inf", "-inf", "0"):
                rc, text, calls = run([], ["KRE", f"{side}={x}", "--sessions", "13"])
                self.assertEqual((rc, calls), (2, 0), (side, x)); self.assertIn("finite positive", text)

    def test_bad_source_rows_refused(self):
        d = sessions(date(2026, 1, 2), 40)
        ok = [(x, 100.0) for x in d]
        for rows in (ok[:5] + [(d[5], math.inf)] + ok[6:], ok[:6] + [(d[5], 100.0)] + ok[6:]):
            with self.assertRaises(br.Refused):
                br.clean([r[0] for r in rows], [r[1] for r in rows], NOW)


class Crossing(unittest.TestCase):
    def test_hand_counted(self):
        full = sessions(date(2025, 2, 3), 12)
        d = [x for i, x in enumerate(full) if i != 6]           # closes 0..5 before, 6..10 after the hole
        self.assertEqual(br.known_missing(d), [full[6]])
        self.assertEqual(br.crossing(d, [full[6]], 0, 3), {3, 4, 5})      # start 2 ends at 5, start 6 is after
        self.assertEqual(br.crossing(d, [full[6]], 2, 0), {6, 7})         # two-close lookback
        d2 = [x for i, x in enumerate(full) if i not in (6, 7)]
        self.assertEqual(br.crossing(d2, br.known_missing(d2), 0, 3), {3, 4, 5})   # two holes, counted once

    def test_matched_subset_drops_contaminated_volatility(self):
        d = sessions(date(2024, 1, 2), 740); hole = d[300]
        c = [100 * (1 + 0.01 * ((i * 7) % 5 - 2)) for i in range(740)]
        rows = [(x, y) for x, y in zip(d, c) if x != hole]
        D, V = [r[0] for r in rows], [r[1] for r in rows]
        text, _ = br.report("T", D, V, 5, [(V[-1] * .99, True)], None, "", [], NOW)
        self.assertNotIn("WITHHELD", text)
        rv = br.realized_vol(V); now = rv[-1]
        want = sum(1 for i in range(len(V) - 5) if rv[i] and abs(rv[i] - now) <= .25 * now
                   and not D[i] < hole < D[i + 5] and not (i >= 21 and D[i - 21] < hole < D[i]))
        self.assertEqual(count(text, "Volatility-matched: reached")[1], want)
        self.assertLess(want, count(text)[1])

    def test_every_window_cut(self):
        d = sessions(date(2025, 2, 3), 12); d.pop(6)
        text, fig = br.report("T", d, [100.0] * 11, 8, [(90.0, True)], None, "", [], NOW)
        self.assertFalse(fig); self.assertIn("every window crosses", text)


class Calendar(unittest.TestCase):
    def notes(self, start, n, since=None, drop=None):
        d = [x for x in sessions(start, n) if x != drop]
        return br.clean(d, [100.0] * len(d), NOW, since)[2]

    def test_limit_stated_only_when_reached(self):
        self.assertTrue(any("CALENDAR LIMIT" in n for n in self.notes(date(2022, 6, 1), 600)))
        self.assertFalse(any("CALENDAR LIMIT" in n for n in self.notes(date(2024, 1, 2), 600)))
        self.assertFalse(any("CALENDAR LIMIT" in n for n in self.notes(date(2022, 6, 1), 600, since=date(2024, 2, 1))))

    def test_year_past_table_not_read_as_missing(self):
        d = [x for x in sessions(date(2027, 12, 1), 60) if x != date(2028, 1, 17)]   # a 2028 holiday
        self.assertEqual(br.known_missing(d), [])
        self.assertTrue(any("CALENDAR LIMIT" in n for n in br.clean(d, [1.0] * len(d), NOW)[2]))

    def test_null_row_before_table_is_known_missing(self):
        d = sessions(date(2015, 3, 2), 20)
        self.assertEqual(br.known_missing(d[:8] + d[9:], [d[8]]), [d[8]])
        self.assertEqual(br.known_missing(d[:8] + d[9:]), [])          # no null row: not detectable, as stated


if __name__ == "__main__":
    unittest.main()
