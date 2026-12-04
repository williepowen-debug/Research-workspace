#!/usr/bin/env python3
"""L1359: a futures day-change that spans a contract roll is withheld.
Acceptance: ACCEPTANCE_fetch_roll_prev_close_L1359_2026-12-04.md. No network, no yfinance call."""
import contextlib
import datetime
import importlib.util
import io
import os
import pathlib
import sys
import tempfile
import types
import unittest
from unittest.mock import patch
from zoneinfo import ZoneInfo

SOURCE = pathlib.Path(__file__).resolve().parents[3] / "FORGE/tools/market-data/fetch.py"
ET = ZoneInfo("America/New_York")
NOON = int(datetime.datetime(2026, 12, 4, 12, 0, tzinfo=ET).timestamp())
BARS = ((2026, 12, 3), (2026, 12, 4))
MISSING = object()


class RollPrev(unittest.TestCase):
    def setUp(self):
        self.stack = contextlib.ExitStack()
        self.addCleanup(self.stack.close)
        self.stack.enter_context(patch.dict(os.environ, {
            "MKTDATA_REEXEC": "1", "FRED_API_KEY": "offline-fixture-only", "FORGE_CACHE_DIR": ""}))
        temp = pathlib.Path(self.stack.enter_context(tempfile.TemporaryDirectory()))
        module_path = temp / "FORGE/tools/market-data/fetch.py"
        module_path.parent.mkdir(parents=True)
        module_path.write_bytes(SOURCE.read_bytes())
        spec = importlib.util.spec_from_file_location("l1359_fetch", module_path)
        self.fetch = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.fetch)
        self.stack.enter_context(patch.object(self.fetch, "_audit_log"))
        self.stack.enter_context(patch.object(self.fetch, "_cache_get", return_value=None))
        self.stack.enter_context(patch.object(self.fetch, "_cache_set"))
        self.stack.enter_context(patch.object(self.fetch.time, "time", return_value=NOON + 600))
        real_strftime = self.fetch.time.strftime
        self.stack.enter_context(patch.object(
            self.fetch.time, "strftime",
            side_effect=lambda fmt, *a: "2026-12-04" if fmt == "%Y-%m-%d" and not a else real_strftime(fmt, *a)))
        owner = self
        self.vendor = {}
        self.info_calls = []

        class History:
            def __init__(self, dates):
                self.index = [datetime.datetime(*d, tzinfo=ET) for d in dates]
                self.empty = not dates

            def __len__(self):
                return len(self.index)

        class Ticker:
            def __init__(self, symbol):
                self.symbol = symbol

            @property
            def fast_info(self):
                return owner.vendor[self.symbol]["fast_info"]

            @property
            def history_metadata(self):
                return owner.vendor[self.symbol]["md"]

            @property
            def info(self):
                owner.info_calls.append(self.symbol)
                q = owner.vendor[self.symbol]["info"]
                if isinstance(q, Exception):
                    raise q
                return q

            def history(self, **kwargs):
                return History(owner.vendor[self.symbol]["bars"])

        yf = types.ModuleType("yfinance")
        yf.Ticker = Ticker
        self.stack.enter_context(patch.dict(sys.modules, {"yfinance": yf}))

    # --- fixtures ---------------------------------------------------------------------
    def row(self, sym, price, chart_prev, quote_prev=MISSING, kind="FUTURE", name="Crude Oil Jan 27",
            last_trade=NOON, underlying=None, info=None):
        md = {"symbol": sym, "regularMarketPrice": price, "regularMarketTime": last_trade,
              "shortName": name, "instrumentType": kind,
              "exchangeTimezoneName": "America/New_York", "gmtoffset": -18000}
        q = {} if quote_prev is MISSING else {"regularMarketPreviousClose": quote_prev}
        if underlying is not None:
            q["underlyingSymbol"] = underlying
        self.vendor[sym] = {"md": md, "bars": list(BARS), "info": q if info is None else info,
                            "fast_info": {"lastPrice": price, "regularMarketPreviousClose": chart_prev,
                                          "previousClose": chart_prev, "lastVolume": 100}}
        return self.fetch.price_fetch([sym])[sym]

    def table(self, sym, r):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            try:
                self.fetch.cmd_price([sym], {"delta": 0.0, "history": None, "json": False})
            except SystemExit:
                pass
        return buf.getvalue()

    # --- R1 ordinary ------------------------------------------------------------------
    def test_r1_agreeing_future_keeps_price_and_change(self):
        r = self.row("CL=F", 82.20, 84.36, 84.36)
        self.assertEqual(r["price"], 82.20)
        self.assertEqual(r["prev"], 84.36)
        self.assertEqual(r["change_pct"], -2.56)
        self.assertEqual(r["roll_check"], "agree")
        self.assertEqual(r["prev_quote"], 84.36)
        self.assertEqual(r["change_basis"], "regularMarketPreviousClose (prior bar 2026-12-03)")
        self.assertEqual(self.info_calls, ["CL=F"])

    def test_r1_dated_contract_is_checked_too(self):
        r = self.row("BZG27.NYM", 90.64, 92.94, 92.94, name="Brent Crude Oil Last Day Financ")
        self.assertEqual(r["roll_check"], "agree")
        self.assertEqual(r["change_pct"], -2.47)

    # --- R2 the defect, with the morning's live figures -----------------------------------
    def test_r2_brent_march_price_over_february_close_is_withheld(self):
        r = self.row("BZ=F", 87.90, 92.94, 90.27, name="Brent Crude Oil Last Day Financ", underlying="BZH27.NYM")
        self.assertEqual(r["price"], 87.90)                    # price kept
        self.assertIsNone(r["change_pct"])                     # neither -5.42 nor -2.63 is published
        self.assertEqual(r["roll_check"], "disagree")
        self.assertEqual(r["prev"], 92.94)
        self.assertEqual(r["prev_quote"], 90.27)
        self.assertTrue(r["change_basis"].startswith("withheld: previous closes disagree"))
        for piece in ("92.94", "90.27", "2.87%", "BZH27.NYM (unverified)"):
            self.assertIn(piece, r["change_basis"])

    def test_r2_corn_with_an_identified_month_is_withheld_too(self):
        r = self.row("ZC=F", 462.0, 450.0, 465.0, name="Corn Futures,Mar-2027")
        self.assertEqual(r["contract_month"], "Mar 2027")      # identity known does not excuse it
        self.assertIsNone(r["change_pct"])
        self.assertEqual(r["roll_check"], "disagree")

    def test_r2_thin_dated_contract_whose_last_trade_is_off_its_settle_is_withheld_too(self):
        # Live 2026-12-04: ZWZ26.CBT, volume 2, chart close 564.5 against a quote previous close of 561.5.
        r = self.row("ZWZ26.CBT", 566.0, 564.5, 561.5, name="Wheat Futures,Dec-2026")
        self.assertIsNone(r["change_pct"])
        self.assertEqual(r["roll_check"], "disagree")
        self.assertIn("On a dated contract", r["change_basis"])

    def test_r2_either_direction_withholds(self):
        self.assertIsNone(self.row("NG=F", 3.587, 3.659, 3.40, name="Natural Gas Jan 27")["change_pct"])
        self.assertIsNone(self.row("HO=F", 3.4528, 3.40, 3.5901, name="Heating Oil Jan 27")["change_pct"])

    # --- R3 missing information -----------------------------------------------------------
    def test_r3_unusable_quote_figure_withholds_and_says_the_check_did_not_run(self):
        for bad in (MISSING, None, "84.36", True, float("nan"), float("inf"), 0, 0.0, -84.36, [84.36]):
            with self.subTest(bad=repr(bad)):
                self.info_calls.clear()
                r = self.row("CL=F", 82.20, 84.36, bad)
                self.assertEqual(r["price"], 82.20)
                self.assertIsNone(r["change_pct"])
                self.assertEqual(r["roll_check"], "unavailable")
                self.assertTrue(r["change_basis"].startswith("withheld: roll check could not run"))
                self.assertIsNone(r["prev_quote"])

    def test_r3_quote_endpoint_raising_is_not_an_error_row_and_not_a_pass(self):
        for exc in (RuntimeError("401 crumb"), KeyError("quoteSummary"), ValueError("bad json")):
            with self.subTest(exc=type(exc).__name__):
                r = self.row("CL=F", 82.20, 84.36, info=exc)
                self.assertNotIn("error", r)
                self.assertEqual(r["price"], 82.20)
                self.assertIsNone(r["change_pct"])
                self.assertEqual(r["roll_check"], "unavailable")
                self.assertIn(type(exc).__name__, r["change_basis"])

    def test_r3_quote_endpoint_returning_a_non_mapping_withholds(self):
        for junk in (None, [], "text", 5):
            with self.subTest(junk=repr(junk)):
                self.vendor.clear()
                r = self.row("CL=F", 82.20, 84.36, 84.36)
                self.vendor["CL=F"]["info"] = junk
                r = self.fetch.price_fetch(["CL=F"])["CL=F"]
                self.assertIsNone(r["change_pct"])
                self.assertEqual(r["roll_check"], "unavailable")

    # --- R4 scope ---------------------------------------------------------------------------
    def test_r4_non_futures_make_no_extra_request_and_are_unchanged(self):
        for sym, kind, name in (("KRE", "ETF", "SPDR S&P Regional Banking ETF"), ("AAPL", "EQUITY", "Apple Inc."),
                                ("^VIX", "INDEX", "CBOE Volatility Index"), ("JPY=X", "CURRENCY", "USD/JPY")):
            with self.subTest(sym=sym):
                self.info_calls.clear()
                r = self.row(sym, 66.96, 67.01, 99.99, kind=kind, name=name)    # a wildly different quote figure
                self.assertEqual(self.info_calls, [])
                self.assertEqual(r["change_pct"], -0.07)
                for key in ("roll_check", "prev_quote"):
                    self.assertNotIn(key, r)

    # --- R5 overlap -------------------------------------------------------------------------
    def test_r5_evening_bar_keeps_its_own_reason_and_costs_no_request(self):
        eve = int(datetime.datetime(2026, 12, 4, 20, 47, tzinfo=ET).timestamp())
        r = self.row("CL=F", 82.20, 84.36, 80.00, last_trade=eve)
        self.assertEqual(r["session"], "evening-next-session")
        self.assertIsNone(r["change_pct"])
        self.assertIn("evening bar", r["change_basis"])
        self.assertNotIn("roll", r["change_basis"])
        self.assertEqual(r["roll_check"], "not-run")
        self.assertEqual(self.info_calls, [])

    def test_r5_the_check_never_restores_a_withheld_change(self):
        eve = int(datetime.datetime(2026, 12, 4, 20, 47, tzinfo=ET).timestamp())
        r = self.row("CL=F", 82.20, 84.36, 84.36, last_trade=eve)                # the two figures AGREE
        self.assertIsNone(r["change_pct"])
        f = self.fetch
        for c, q in ((92.94, 92.94), (92.94, 90.27), (92.94, None)):
            self.assertIn(f.roll_prev_check(c, q)["withhold"], (True, False))
            self.assertNotIn("change_pct", f.roll_prev_check(c, q))            # it returns a verdict, never a change

    # --- R6 boundary ------------------------------------------------------------------------
    def test_r6_tolerance_boundary_and_float_noise(self):
        f = self.fetch
        self.assertEqual(f._ROLL_PREV_TOL, 0.0001)
        self.assertEqual(f.roll_prev_check(100.0, 100.01)["state"], "agree")         # exactly 0.01%
        self.assertEqual(f.roll_prev_check(100.0, 99.99)["state"], "agree")
        self.assertEqual(f.roll_prev_check(100.0, 100.0101)["state"], "disagree")
        self.assertEqual(f.roll_prev_check(100.0, 99.9899)["state"], "disagree")
        self.assertEqual(f.roll_prev_check(94.19999694824219, 94.2)["state"], "agree")
        self.assertEqual(f.roll_prev_check(3770.89990234375, 3770.9)["state"], "agree")
        self.assertEqual(f.roll_prev_check(84.36, 84)["state"], "disagree")          # an int is a number
        for c in (None, 0, -1.0, float("nan"), True, "92.94"):
            self.assertEqual(f.roll_prev_check(c, 92.94)["state"], "unavailable")

    # --- R8 rendering -----------------------------------------------------------------------
    def test_r8_table_marks_the_row_and_prints_no_percentage(self):
        r = self.row("BZ=F", 87.90, 92.94, 90.27, name="Brent Crude Oil Last Day Financ")
        out = self.table("BZ=F", r)
        line = next(l for l in out.splitlines() if l.strip().startswith("BZ=F"))
        self.assertIn("N/A", line)
        self.assertIn("⚠roll?", line)
        self.assertNotIn("%", line)
        self.assertIn("withheld: previous closes disagree", out)
        self.assertNotIn("⚠gap", out)

    def test_r8_agreeing_row_prints_its_percentage_and_no_mark(self):
        r = self.row("CL=F", 82.20, 84.36, 84.36)
        out = self.table("CL=F", r)
        line = next(l for l in out.splitlines() if l.strip().startswith("CL=F"))
        self.assertIn("-2.56%", line)
        self.assertNotIn("⚠roll?", out)

    def test_r8_vendor_underlying_text_is_restricted_to_symbol_characters(self):
        for und, shown in (("BZH27.NYM", True), ("bzh27.nym", True), ("ZCH27.CBT; rm -rf", False),
                           ("\x1b[31mRED", False), ("A" * 40, False), (12345, False), ("", False)):
            with self.subTest(und=repr(und)):
                r = self.row("BZ=F", 87.90, 92.94, 90.27, name="Brent Crude Oil Last Day Financ", underlying=und)
                self.assertEqual("names the underlying" in r["change_basis"], shown)
                self.assertNotIn("\x1b", r["change_basis"])
                self.assertNotIn("rm -rf", r["change_basis"])


# --- dashboard.py side: the withheld state keeps its own label (R8) ---------------------------
DASH = pathlib.Path(__file__).resolve().parents[3] / "FORGE/tools/market-data/dashboard.py"


class DashboardRoll(unittest.TestCase):
    def setUp(self):
        fake_fetch = types.ModuleType("fetch")
        fake_fetch.fred_fetch = lambda *a, **k: []
        fake_fetch.price_fetch = lambda *a, **k: {}
        fake_fetch.eia_fetch = lambda *a, **k: []
        fake_config = types.ModuleType("config")
        fake_config.SERIES = []
        fake_config.classify = lambda v, s: "green"
        fake_config.get_emoji = lambda z: "x"
        fake_config.get_tier = fake_config.get_agent = lambda *a: None
        fake_config.format_value = lambda v, s: f"{v}"
        with patch.dict(sys.modules, {"fetch": fake_fetch, "config": fake_config,
                                      "yfinance": types.ModuleType("yfinance")}), \
                patch.dict(os.environ, {"MKTDATA_REEXEC": "1"}):
            spec = importlib.util.spec_from_file_location("l1359_dashboard", DASH)
            self.d = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(self.d)
        real = self.d.time.strftime
        p = patch.object(self.d.time, "strftime",
                         side_effect=lambda fmt, *a: "2026-12-04" if fmt == "%Y-%m-%d" and not a else real(fmt, *a))
        p.start()
        self.addCleanup(p.stop)

    def entry(self, **pd):
        s = {"name": "BZ=F", "agent": "X", "tier": 1, "direction": "higher_worse", "source": "price", "id": "BZ=F"}
        base = dict(price=87.90, prev=92.94, asof="2026-12-04", is_future=True, session="day", trade_date="2026-12-04")
        base.update(pd)
        with patch.object(self.d, "price_fetch", return_value={"BZ=F": base}):
            return self.d.fetch_all([s])[0]

    def test_roll_disagreement_withholds_the_change_under_its_own_label(self):
        e = self.entry(change_pct=None, roll_check="disagree", change_basis="withheld: previous closes disagree (...)")
        self.assertIsNone(e["change"])                           # not 87.90 - 92.94
        self.assertEqual(e["value"], 87.90)
        self.assertIn("⚠roll suspected, Δ withheld", e["flags"])
        self.assertNotIn("⚠prior-bar gap, Δ withheld", e["flags"])

    def test_roll_check_failure_has_its_own_label(self):
        e = self.entry(change_pct=None, roll_check="unavailable", change_basis="withheld: roll check could not run (...)")
        self.assertIsNone(e["change"])
        self.assertIn("⚠roll check could not run, Δ withheld", e["flags"])

    def test_prior_bar_gap_keeps_its_label(self):
        e = self.entry(change_pct=None, roll_check="not-run", change_basis="withheld: prior bar is '2026-12-02'")
        self.assertIn("⚠prior-bar gap, Δ withheld", e["flags"])

    def test_agreeing_future_shows_its_change_and_no_flag(self):
        e = self.entry(price=82.20, prev=84.36, change_pct=-2.56, roll_check="agree",
                       change_basis="regularMarketPreviousClose (prior bar 2026-12-03)")
        self.assertEqual(e["change"], -2.16)
        self.assertEqual(e["flags"], [])


if __name__ == "__main__":
    unittest.main()
