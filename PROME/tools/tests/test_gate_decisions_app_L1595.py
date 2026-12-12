"""Tests for prome_gate.summarize_decisions_app / check_decisions_app — ACCEPTANCE_gate_decisions_app_L1595_2026-12-12.md."""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import prome_gate as pg  # noqa: E402


def body(**kw):
    base = {"cards": 18, "errors": [], "acceptance": "", "host": "X"}
    base.update(kw)
    return json.dumps(base, indent=2)


class GateDecisionsApp(unittest.TestCase):

    def test_a1_replies_off_is_flagged_with_the_apps_reason(self):
        ok, line = pg.summarize_decisions_app(
            body(acceptance="Replies are unavailable: This installed build is not yet enabled for replies"), 0)
        self.assertIs(ok, False)
        self.assertIn("REPLIES OFF", line)
        self.assertIn("not yet enabled for replies", line)

    def test_a2_ordinary_clean_names_the_card_count(self):
        ok, line = pg.summarize_decisions_app(body(), 0)
        self.assertIs(ok, True)
        self.assertIn("replies ON", line)
        self.assertIn("18 card(s)", line)

    def test_a3_overlap_off_and_card_errors_both_named(self):
        ok, line = pg.summarize_decisions_app(body(acceptance="Replies are unavailable: x", errors=["card 900 stale"]), 1)
        self.assertIs(ok, False)
        self.assertIn("REPLIES OFF", line)
        self.assertIn("1 card error(s)", line)
        self.assertIn("card 900 stale", line)

    def test_a4_missing_information_never_clean(self):
        for bad in ("", "Traceback (most recent call last):\n  boom", "[]", '"ok"', json.dumps({"cards": 3, "errors": []}),
                    json.dumps({"cards": 3, "acceptance": ""}), json.dumps({"errors": [], "acceptance": None}),
                    json.dumps({"errors": "none", "acceptance": ""}), "warning: x\n" + body()):
            with self.assertRaises(ValueError, msg=bad[:40]):
                pg.summarize_decisions_app(bad, 0)

    def test_a4_nonzero_rc_with_a_clean_looking_body_is_unknown(self):
        with self.assertRaises(ValueError):
            pg.summarize_decisions_app(body(), 2)

    def test_a1_blank_but_non_empty_reason_is_still_replies_off(self):
        # Read 1, ❌1: the first version stripped the reason and read "  " as replies ON (and this test asserted it).
        for blank in ("  ", " ", "\n", "\t "):
            ok, line = pg.summarize_decisions_app(body(acceptance=blank), 0)
            self.assertIs(ok, False, repr(blank))
            self.assertIn("REPLIES OFF: (blank reason)", line)

    def test_a5_card_errors_alone_flagged(self):
        ok, line = pg.summarize_decisions_app(body(errors=["a", "b"]), 1)
        self.assertIs(ok, False)
        self.assertIn("2 card error(s), first: a", line)
        self.assertNotIn("REPLIES OFF", line)

    def test_a4_a6_missing_app_file_records_an_advisory_unknown(self):
        saved, saved_results = pg.DECISIONS_APP, list(pg.results)
        try:
            pg.DECISIONS_APP = "AGENTS/CATO/prototypes/decisions/mvp/no_such_app.py"
            del pg.results[:]
            self.assertIs(pg.check_decisions_app(), False)
            (severity, name, ok, detail, owner), = pg.results
            self.assertEqual(severity, pg.ADVISE)
            self.assertIs(ok, False)
            self.assertIn("UNKNOWN", detail)
        finally:
            pg.DECISIONS_APP = saved
            pg.results[:] = saved_results


if __name__ == "__main__":
    unittest.main()
