#!/usr/bin/env python3
"""DOCKET line 1451: the quote/chart price join accepts the chart endpoint's own rounding.
Acceptance: ACCEPTANCE_fetch_price_join_rounding_L1451_2026-12-04.md. No network, no yfinance call."""
import datetime
import importlib.util
import pathlib
import sys
import types
import unittest
from zoneinfo import ZoneInfo

PATH = pathlib.Path(__file__).resolve().parents[3] / "FORGE/tools/market-data/fetch.py"
ET = ZoneInfo("America/New_York")
LAST = int(datetime.datetime(2026, 12, 4, 11, 0, tzinfo=ET).timestamp())
NOW = int(datetime.datetime(2026, 12, 4, 11, 5, tzinfo=ET).timestamp())


def load():
    sys.modules.setdefault("yfinance", types.ModuleType("yfinance"))
    spec = importlib.util.spec_from_file_location("fetch_l1451", PATH)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class PriceJoinRounding(unittest.TestCase):
    def setUp(self):
        self.f = load()

    def sess(self, quote, chart):
        md = {"regularMarketPrice": chart, "regularMarketTime": LAST,
              "exchangeTimezoneName": "America/New_York", "gmtoffset": -18000}
        return self.f.futures_bar_session(md, "2026-12-04", "2026-12-03", quote, now=NOW)

    def joined(self, quote, chart):
        r = self.sess(quote, chart)
        return "price mismatch" not in r["session_basis"]

    # condition 1 and 6: the two measured pairs (and a 4-decimal form) join, and the row says how
    def test_measured_rounded_pairs_join_and_say_so(self):
        for q, c in ((105.921875, 105.922), (95.7125015258789, 95.713), (105.921875, 105.9219)):
            r = self.sess(q, c)
            self.assertEqual(r["session"], "day", (q, c, r))
            self.assertIn("within the chart endpoint's rounding", r["session_basis"])
            self.assertIn(repr(c), r["session_basis"])

    # condition 2: one tick or more never joins
    def test_one_tick_differences_do_not_join(self):
        for q, c in ((7294.5, 7295.5), (7294.75, 7295.0), (105.921875, 105.906), (105.921875, 105.938),
                     (95.7125, 95.714), (95.7125, 95.71)):
            self.assertFalse(self.joined(q, c), (q, c))
            self.assertEqual(self.sess(q, c)["session"], "unverified")

    # condition 3: half a unit in the last printed decimal, and 1 part in 100,000
    def test_allowance_limits(self):
        self.assertFalse(self.joined(1.08205, 1.082))        # 3-decimal rounding, but 4.6 parts in 100,000
        self.assertFalse(self.joined(0.0062275, 0.006227))   # fine-tick, low price
        self.assertFalse(self.joined(105.9226, 105.922))     # over half a unit in the third decimal
        self.assertTrue(self.joined(105.9224, 105.922))

    # condition 4: only the chart side may be coarse
    def test_coarse_quote_does_not_join(self):
        self.assertFalse(self.joined(105.922, 105.921875))

    # condition 5 and the overlap neighbour: the old path is unchanged and carries no rounding note
    def test_old_joins_and_refusals_unchanged(self):
        r = self.sess(94.19999694824219, 94.2)
        self.assertEqual(r["session"], "day")
        self.assertNotIn("rounding", r["session_basis"])
        r = self.sess(105.922, 105.922)
        self.assertNotIn("rounding", r["session_basis"])
        r = self.sess(101.81640625, 101.8164)   # measured ZT pair: inside the old single-precision test
        self.assertEqual(r["session"], "day")
        self.assertNotIn("rounding", r["session_basis"])
        for q, c, words in ((None, 95.0, "join unavailable"), (95.0, True, "join unavailable"),
                            ("x", 95.0, "nonnumeric"), (float("nan"), 95.0, "nonfinite"),
                            (95.0, float("inf"), "nonfinite")):
            r = self.sess(q, c)
            self.assertEqual(r["session"], "unverified")
            self.assertIn(words, r["session_basis"])

    # missing information: printed decimals that cannot be determined never join
    def test_undeterminable_decimals_do_not_join(self):
        self.assertFalse(self.f._chart_rounding_join(1.00000000000004e-05, 1e-05))
        self.assertFalse(self.f._chart_rounding_join(105.9218750000001, 105.9218750000002))
        self.assertFalse(self.f._chart_rounding_join(7294.9999, 7295.0))


if __name__ == "__main__":
    unittest.main()
