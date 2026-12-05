"""WQ-846: boot_read.py --section. Run: python3 -m unittest PROME/tools/tests/test_boot_read_section_WQ846.py"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import boot_read  # noqa: E402

DOC = """# Top
intro
## Alpha
a1
### Alpha child
a2
```
# not a heading
## Beta
```
## Beta
b1
## Dup
d1
## Dup
d2
# Second top
tail
"""


def run(*args):
    out = subprocess.run([sys.executable, str(TOOLS / "boot_read.py"), *args], capture_output=True, text=True)
    return out.returncode, json.loads(out.stdout)


class SectionTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = Path(self.dir.name) / "doc.md"
        self.path.write_text(DOC, encoding="utf-8")

    def tearDown(self):
        self.dir.cleanup()

    def test_s1_section_bounds_include_children_and_fence(self):
        rc, r = run(str(self.path), "--section", "Alpha")
        self.assertEqual(rc, 0)
        self.assertEqual(r["text"], "## Alpha\na1\n### Alpha child\na2\n```\n# not a heading\n## Beta\n```\n")
        self.assertTrue(r["eof"]); self.assertIsNone(r["next_offset"])

    def test_s1_hashes_and_spaces_ignored_last_section_to_eof(self):
        rc, r = run(str(self.path), "--section", "#  Second top ")
        self.assertEqual((rc, r["text"]), (0, "# Second top\ntail\n"))

    def test_s1_top_level_stops_at_next_top(self):
        rc, r = run(str(self.path), "--section", "Top")
        self.assertTrue(r["text"].endswith("d2\n")); self.assertNotIn("Second top", r["text"])

    def test_s1_child_stops_at_higher_level(self):
        rc, r = run(str(self.path), "--section", "Alpha child")
        self.assertEqual(r["text"], "### Alpha child\na2\n```\n# not a heading\n## Beta\n```\n")

    def test_s2_fenced_heading_is_not_a_second_match(self):
        rc, r = run(str(self.path), "--section", "Beta")
        self.assertEqual((rc, r["text"]), (0, "## Beta\nb1\n"))
        rc, r = run(str(self.path), "--section", "not a heading")
        self.assertEqual(rc, 2); self.assertIn("matched 0", r["error"])

    def test_s2_duplicate_none_empty_refuse(self):
        for title, count in (("Dup", "matched 2"), ("Gamma", "matched 0"), ("alpha", "matched 0")):
            rc, r = run(str(self.path), "--section", title)
            self.assertEqual(rc, 2); self.assertIn(count, r["error"]); self.assertFalse(r["eof"])
        rc, r = run(str(self.path), "--section", " ## ")
        self.assertEqual(rc, 2)
        plain = Path(self.dir.name) / "plain.txt"; plain.write_text("no headings here\n")
        self.assertEqual(run(str(plain), "--section", "x")[0], 2)

    def test_s3_long_section_pages_and_offsets_are_fenced(self):
        body = "".join(f"line {i:05d}\n" for i in range(1500))
        self.path.write_text("# A\nbefore\n## Long\n" + body + "## After\nz\n", encoding="utf-8")
        rc, r = run(str(self.path), "--section", "Long")
        text, pages = r["text"], 1
        self.assertFalse(r["eof"])
        while not r["eof"]:
            rc, r = run(str(self.path), "--section", "Long", "--offset", str(r["next_offset"]), "--sha256", r["sha256"])
            self.assertEqual(rc, 0); text += r["text"]; pages += 1
        self.assertEqual(text, "## Long\n" + body); self.assertGreater(pages, 2)
        for bad in (r["section_end"] + 1, r["section_start"] - 1):
            self.assertEqual(run(str(self.path), "--section", "Long", "--offset", str(bad), "--sha256", r["sha256"])[0], 2)
        self.assertEqual(run(str(self.path), "--section", "Long", "--offset", "30")[0], 2)

    def test_s4_digests_do_not_cross_and_change_refuses(self):
        rc, sec = run(str(self.path), "--section", "Alpha")
        rc, full = run(str(self.path))
        self.assertNotEqual(sec["sha256"], full["sha256"]); self.assertEqual(sec["source_sha256"], full["sha256"])
        self.assertEqual(run(str(self.path), "--section", "Alpha", "--offset", str(sec["section_start"]), "--sha256", full["sha256"])[0], 2)
        self.assertEqual(run(str(self.path), "--offset", "5", "--sha256", sec["sha256"])[0], 2)
        self.assertEqual(run(str(self.path), "--section", "Beta", "--offset", str(sec["section_start"]), "--sha256", sec["sha256"])[0], 2)
        self.path.write_text(DOC + "more\n", encoding="utf-8")
        self.assertEqual(run(str(self.path), "--section", "Alpha", "--offset", str(sec["section_start"]), "--sha256", sec["sha256"])[0], 2)

    def test_s5_never_a_completed_read(self):
        rc, r = run(str(self.path), "--section", "Alpha")
        self.assertIs(r["mandatory_read"], False); self.assertIs(r["partial"], True)
        state = Path(self.dir.name) / "state.json"
        for extra in (["--read-state", str(state), "--context-id", "c1"], ["--ack-read"], ["--reuse"], ["--context-id", "c1"]):
            rc, r = run(str(self.path), "--section", "Alpha", *extra)
            self.assertEqual(rc, 2, extra)
        self.assertFalse(state.exists())

    def test_s6_whole_read_unchanged(self):
        rc, r = run(str(self.path))
        self.assertEqual(sorted(r), ["eof", "next_offset", "offset", "path", "sha256", "text"])
        self.assertEqual(r["text"], DOC); self.assertEqual(r, boot_read.page(str(self.path)))

    def test_s7_orch_view_refused(self):
        self.assertEqual(run(str(self.path), "--section", "Alpha", "--view", "orch-compact-v1")[0], 2)

    def test_read1_indented_heading_is_a_boundary(self):
        self.path.write_text("# A\nx\n   ## B\ny\n    ## code\n# Z\n", encoding="utf-8")
        self.assertEqual(run(str(self.path), "--section", "A")[1]["text"], "# A\nx\n   ## B\ny\n    ## code\n")
        self.assertEqual(run(str(self.path), "--section", "B")[1]["text"], "   ## B\ny\n    ## code\n")
        self.assertEqual(run(str(self.path), "--section", "code")[0], 2)

    def test_read1_trailing_hash_in_title_is_kept(self):
        self.path.write_text("# C#\nsharp\n# C\nplain\n# D ##\nclosed\n# E #1\ne\n", encoding="utf-8")
        self.assertEqual(run(str(self.path), "--section", "C#")[1]["text"], "# C#\nsharp\n")
        self.assertEqual(run(str(self.path), "--section", "C")[1]["text"], "# C\nplain\n")
        self.assertEqual(run(str(self.path), "--section", "D")[1]["text"], "# D ##\nclosed\n")
        self.assertEqual(run(str(self.path), "--section", "E #1")[1]["text"], "# E #1\ne\n")

    def test_ordinary_real_document(self):
        root = TOOLS.parents[1]
        rc, r = run(str(root / "PROME" / "CLAUDE.md"), "--section", "Handoff Requirement")
        self.assertEqual(rc, 0); self.assertTrue(r["text"].startswith("## Handoff Requirement"))


if __name__ == "__main__":
    unittest.main()
