"""Reading upgrade. Isolated repositories and local bare remotes only."""
import contextlib
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import app
import test_desk


class ReadingTests(unittest.TestCase):
    def setUp(self):
        f = self.f = test_desk.DeskTests()
        f.setUp()
        self.addCleanup(f.doCleanups)
        self.desk = app.Desk(f.repo, Path(f.tmp.name) / "desk", True)

    def check(self, code):
        stream = io.StringIO()
        with patch("app.Repo", return_value=self.f.repo), patch("app.Desk", return_value=self.desk), contextlib.redirect_stdout(stream):
            self.assertEqual(app.main(["--check"]), code)
        return json.loads(stream.getvalue())["errors"]

    @patch("app.accepted", return_value=(True, ""))
    def test_missing_options_marked_without_blocking_written_replies_or_tasks(self, _):
        self.assertEqual(len(self.check(1)), 1)
        cards = {c["wq_id"]: c for c in self.desk.display()["cards"]}
        self.assertTrue(cards["901"]["can_respond"] and cards["902"]["can_respond"])
        self.assertIn("No options", cards["901"]["options_notice"])
        self.assertNotIn("options_notice", cards["902"])
        self.f.install_options()
        self.assertEqual(self.check(0), [])

    def test_broken_pointer_fails_check(self):
        self.f.install_options()
        self.f.put("PROME/proposals/fixture-options.md", "broken")
        self.f.commit(publish=True)
        self.assertIn("WQ-901", self.check(1)[0])

    @patch("app.accepted", return_value=(True, ""))
    def test_saved_response_needs_published_ruling_no_receipt_inferred(self, _):
        f = self.f
        event = self.desk.save(f.request())
        f.put(app.QUEUE, "\n".join(l for l in f.text.splitlines() if not l.startswith("| 901")))
        f.commit(publish=True)

        def current():
            return next(c for c in self.desk.display()["cards"] if c["wq_id"] == "901")

        self.assertEqual(current()["group"], "Follow-through")
        path = "PROME/registry/WQ_LEDGER.tsv"
        ruled = "wq\tstatus_after\n901\tRULED\n"
        f.put(path, ruled)
        f.commit()
        self.assertEqual(current()["group"], "Follow-through")
        f.git("push", "-q", "origin", "master")
        card = current()
        self.assertTrue(card["past_save"])
        self.assertEqual(card["group"], "History")
        self.assertEqual(card["last"], event)
        self.assertFalse(card["receipt"] or card["can_deliver"] or card["can_respond"])
        f.put(path, ruled + "901\tOPEN\n")
        f.commit(publish=True)
        self.assertEqual(current()["group"], "Follow-through")
        f.put(path, ruled)
        f.put(app.QUEUE, f.text)
        f.commit(publish=True)
        self.assertEqual(current()["group"], "Follow-through")
