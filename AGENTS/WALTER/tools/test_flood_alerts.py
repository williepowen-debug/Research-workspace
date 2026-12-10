import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import flood_alerts as fa


def alert(i, event="Flash Flood Warning", desc="", refs=(), tag=None):
    return {"properties": {"id": i, "event": event, "description": desc, "headline": "", "areaDesc": "X", "sent": "", "references":
            [{"identifier": r} for r in refs], "parameters": {"flashFloodDamageThreat": [tag]} if tag else {}}}


class T(unittest.TestCase):
    def test_emergency_text_and_tag_fire(self):
        self.assertTrue(fa.emergency(alert("a", desc="...FLASH FLOOD EMERGENCY for X")["properties"]))
        self.assertTrue(fa.emergency(alert("a", tag="CATASTROPHIC")["properties"]))

    def test_plain_warning_and_other_events_do_not(self):
        self.assertFalse(fa.emergency(alert("a", desc="Call emergency services", tag="CONSIDERABLE")["properties"]))
        self.assertFalse(fa.emergency(alert("a", event="Flood Watch", desc="flash flood emergency")["properties"]))

    def test_new_then_seen_then_update_of_seen_then_upgrade(self):
        self.assertTrue(fa.rows([alert("a")], "FL", {})[0][0])
        self.assertFalse(fa.rows([alert("a")], "FL", {"a": []})[0][0])
        # WQ-809 D (Will 2026-12-02, fbff7a02ff): an Update of a seen alert is printed even with no flag word,
        # because an update can raise a forecast silently; this line expected the pre-12/02 silence until 12/09.
        self.assertEqual(fa.rows([alert("b", refs=["a"])], "FL", {"a": []})[0][0], "UPDATE")
        self.assertTrue(fa.rows([alert("b", desc="flash flood emergency", refs=["a"])], "FL", {"a": []})[0][0])

    def test_near_record_then_past_record_update_is_shown(self):
        # AEOLUS packet 2026-11-23: "may approach" then "has surpassed" both carry the word record
        seen = {"a": ["RECORD"]}
        upd = alert("b", event="Flood Warning", desc="has surpassed the record flood", refs=["a"])
        self.assertTrue(fa.rows([upd], "FL", seen)[0][0])
        self.assertFalse(fa.rows([alert("a", event="Flood Warning", desc="may approach its record flood")], "FL", seen)[0][0])

    def test_unwatched_event_ignored(self):
        self.assertEqual(fa.rows([alert("a", event="Coastal Flood Advisory")], "CA", {}), [])


if __name__ == "__main__":
    unittest.main()
