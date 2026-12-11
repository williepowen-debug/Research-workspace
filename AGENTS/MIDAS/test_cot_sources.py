"""COT pullers: challenge guard and Public Reporting reader (added 2026-12-11)."""
from contextlib import redirect_stderr
import io
import json
import pathlib
import tempfile
import unittest
from unittest.mock import patch

import cot_gold
import cot_metals


class ChallengeGuardTests(unittest.TestCase):
    """WQ-897 (Will 12/11): use the flat file while it answers; stop on a challenge, not a name."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.stop = pathlib.Path(self.tmp.name) / "STOP.txt"
        self.p = patch.object(cot_gold, "STOP_FILE", self.stop)
        self.p.start()

    def tearDown(self):
        self.p.stop()
        self.tmp.cleanup()

    def run_fetch(self, flat):
        seen = []
        def fake_get(url):
            seen.append(url)
            if url == cot_gold.URL:
                return flat()
            return json.dumps([GOLD_1208])
        with patch.object(cot_gold, "_get", side_effect=fake_get), redirect_stderr(io.StringIO()):
            text = cot_gold.fetch()
        return text, seen

    def test_answering_flat_file_is_used(self):
        text, seen = self.run_fetch(lambda: "FLAT")
        self.assertEqual((text, seen), ("FLAT", [cot_gold.URL]))
        self.assertFalse(self.stop.exists())

    def test_challenge_records_a_stop_and_falls_back_once(self):
        def challenged():
            raise cot_gold.Challenge("HTTP 403 from flat")
        text, seen = self.run_fetch(challenged)
        self.assertTrue(self.stop.exists())
        self.assertEqual(len(seen), 2)
        self.assertTrue(seen[1].startswith(cot_gold.SOCRATA_URL))
        self.assertEqual(cot_gold.extract_gold(text)["report_date"], "2026-12-08")
        # the same day (session) never contacts the flat file again
        _, seen2 = self.run_fetch(lambda: self.fail("flat file contacted after a stop"))
        self.assertTrue(all(u.startswith(cot_gold.SOCRATA_URL) for u in seen2))

    def test_a_later_day_gets_one_logged_try_and_reopens_on_an_answer(self):
        self.stop.write_text("2026-12-01T16:00:00-05:00\tstop\tHTTP 403\tclient x\n")
        text, seen = self.run_fetch(lambda: "FLAT")
        self.assertEqual((text, seen), ("FLAT", [cot_gold.URL]))
        events = [r.split("\t")[1] for r in self.stop.read_text().splitlines()]
        self.assertEqual(events, ["stop", "try", "answered"])
        self.assertEqual(cot_gold._stop_state(), "open")

    def test_a_later_try_that_is_challenged_stops_again_for_the_day(self):
        self.stop.write_text("2026-12-01T16:00:00-05:00\tstop\tHTTP 403\tclient x\n")
        def challenged():
            raise cot_gold.Challenge("HTTP 429 from flat")
        _, seen = self.run_fetch(challenged)
        self.assertEqual(len(seen), 2)
        self.assertEqual(cot_gold._stop_state(), "stopped-today")

    def test_network_failure_falls_back_without_a_stop(self):
        def down():
            raise OSError("offline")
        _, seen = self.run_fetch(down)
        self.assertFalse(self.stop.exists())
        self.assertTrue(seen[1].startswith(cot_gold.SOCRATA_URL))

    def test_html_body_and_challenge_statuses_are_challenges(self):
        class R:
            status = 200
            def __init__(self, body): self.body = body
            def read(self): return self.body.encode()
            def __enter__(self): return self
            def __exit__(self, *a): return False
        with patch.object(cot_gold.urllib.request, "urlopen", return_value=R("<html>Just a moment</html>")):
            with self.assertRaises(cot_gold.Challenge):
                cot_gold._get(cot_gold.URL)
        for code in (403, 429, 503):
            err = cot_gold.urllib.error.HTTPError(cot_gold.URL, code, "x", {}, None)
            with patch.object(cot_gold.urllib.request, "urlopen", side_effect=err):
                with self.assertRaises(cot_gold.Challenge):
                    cot_gold._get(cot_gold.URL)


GOLD_1208 = {  # CFTC Public Reporting 6dca-aqww, gold 088691, as served 2026-12-11
    "market_and_exchange_names": "GOLD - COMMODITY EXCHANGE INC.",
    "report_date_as_yyyy_mm_dd": "2026-12-08T00:00:00.000", "cftc_contract_market_code": "088691",
    "open_interest_all": "352525", "noncomm_positions_long_all": "210058",
    "noncomm_positions_short_all": "49798", "noncomm_postions_spread_all": "51302",
    "comm_positions_long_all": "50115", "comm_positions_short_all": "231378",
    "tot_rept_positions_long_all": "311475", "tot_rept_positions_short": "332478",
    "nonrept_positions_long_all": "41050", "nonrept_positions_short_all": "20047"}


class PublicReportingReaderTests(unittest.TestCase):
    def test_rebuilt_row_passes_every_extraction_guard(self):
        d = cot_gold.extract_gold(cot_gold.socrata_to_legacy_text([GOLD_1208], ("088691",)))
        self.assertEqual((d["report_date"], d["oi"], d["net_nc"]), ("2026-12-08", 352525, 160260))
        self.assertAlmostEqual(d["net_over_oi"], 45.4606, places=4)

    def test_newest_row_per_code_wins_whatever_the_order(self):
        older = dict(GOLD_1208, report_date_as_yyyy_mm_dd="2026-12-01T00:00:00.000")
        for recs in ([older, GOLD_1208], [GOLD_1208, older]):
            d = cot_gold.extract_gold(cot_gold.socrata_to_legacy_text(recs, ("088691",)))
            self.assertEqual(d["report_date"], "2026-12-08")

    def test_renamed_field_fails_loud(self):
        bad = {k: v for k, v in GOLD_1208.items() if k != "noncomm_postions_spread_all"}
        with self.assertRaisesRegex(RuntimeError, "lacks field"):
            cot_gold.socrata_to_legacy_text([bad], ("088691",))

    def test_field_shift_is_caught_by_reconciliation(self):
        shifted = dict(GOLD_1208, nonrept_positions_long_all="41051")
        with self.assertRaisesRegex(RuntimeError, "RECONCILIATION"):
            cot_gold.extract_gold(cot_gold.socrata_to_legacy_text([shifted], ("088691",)))

    def test_absent_code_is_not_silently_filled(self):
        text = cot_gold.socrata_to_legacy_text([GOLD_1208], ("084691",))
        with self.assertRaisesRegex(RuntimeError, "exactly 1"):
            cot_metals.extract(cot_metals.parse(text), "silver")


if __name__ == "__main__":
    unittest.main()
