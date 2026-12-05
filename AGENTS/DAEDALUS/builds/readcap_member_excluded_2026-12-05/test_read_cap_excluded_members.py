"""WQ-850 A: MEMBER EXCLUDED on a reader's own CLASS row. Isolated tempdir inputs."""
import importlib.util
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SUBJECT = Path(os.environ.get("READ_CAP_SUBJECT") or
               Path(__file__).resolve().parents[3] / "scripts/read_cap_check.py")
SPEC = importlib.util.spec_from_file_location("read_cap_excluded_subject", SUBJECT)
cap = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(cap)

HDR = "row_kind\treader\tpath\tmode\tsource_boot_step\tdeclared_by\tdeclared_on\tnotes\n"
ATT = "ATTESTATION\tD\t.\tmanifest-complete\tboot\tD\t2026-12-05\tdeclared"


class ExcludedMemberTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "BOARD").mkdir()
        self.big = "BOARD/SIG-W-20260619-008-long-title.md"       # over budget, under the cap
        self.small = "BOARD/SIG-W-20260620-001-short.md"           # within budget
        self.huge = "BOARD/SIG-W-20260621-001-huge.md"             # over the cap
        self.other = "BOARD/SIG-W-20260622-001-also-big.md"        # over budget, not excluded
        (self.root / self.big).write_text("x" * (cap.BUDGET_BYTES + 5000))
        (self.root / self.small).write_text("x" * 1000)
        (self.root / self.huge).write_text("x" * (cap.CAP_BYTES + 10))
        (self.root / self.other).write_text("x" * (cap.BUDGET_BYTES + 100))

    def row(self, notes, step="selected", path="BOARD/SIG-W-*.md"):
        return f"READ\tD\t{path}\twhole\t{step}\tD\t2026-12-05\t{notes}"

    def run_rows(self, rows):
        manifest = self.root / "READS.tsv"
        manifest.write_text(HDR + "\n".join(rows) + "\n")
        return cap.declared_reads("D", str(manifest), str(self.root))

    def full(self, rel):
        return str(self.root / rel)

    def defects(self, result):
        return [m for sev, m in result[2] if sev == cap.P_DEFECT]

    def test_valid_exclusion_removes_only_the_named_member(self):
        r = self.run_rows([ATT, self.row(f"MEMBER EXCLUDED 2026-12-05 [{self.big}] reader attests never selected")])
        self.assertNotIn(self.full(self.big), r[0])
        for kept in (self.small, self.huge, self.other):
            self.assertIn(self.full(kept), r[0])
        self.assertTrue(any(v[0] == self.big and "EXCLUDED" in v[1] for v in r[1]))
        self.assertEqual(self.defects(r), [])

    def test_no_token_keeps_every_member(self):
        r = self.run_rows([ATT, self.row(f"member excluded earlier, see history [{self.big}]")])
        self.assertIn(self.full(self.big), r[0])
        self.assertEqual(self.defects(r), [])

    def test_unattested_never_excludes(self):
        r = self.run_rows([self.row(f"MEMBER EXCLUDED 2026-12-05 [{self.big}]")])
        self.assertIn(self.full(self.big), r[0])

    def test_malformed_entry_retains_and_reports(self):
        for notes in (f"MEMBER EXCLUDED {self.big}", f"MEMBER EXCLUDED [{self.big}]",
                      f"MEMBER EXCLUDED 12/05 [{self.big}]", "MEMBER EXCLUDED 2026-12-05 []"):
            r = self.run_rows([ATT, self.row(notes)])
            self.assertIn(self.full(self.big), r[0], notes)
            self.assertTrue(self.defects(r), notes)

    def test_non_member_missing_or_escaping_path_retains_and_reports(self):
        outside = self.root / "outside.md"
        outside.write_text("x" * (cap.BUDGET_BYTES + 1))
        for rel in ("BOARD/SIG-W-20990101-001-absent.md", "outside.md", "BOARD/../outside.md",
                    "../outside.md"):
            r = self.run_rows([ATT, self.row(f"MEMBER EXCLUDED 2026-12-05 [{rel}]")])
            self.assertIn(self.full(self.big), r[0], rel)
            self.assertTrue(self.defects(r), rel)

    def sized(self, rel, n):
        (self.root / rel).write_text("x" * n)
        return self.run_rows([ATT, self.row(f"MEMBER EXCLUDED 2026-12-05 [{rel}]")])

    def test_budget_boundary_matches_grade(self):
        rel = "BOARD/SIG-W-20260701-001-edge.md"
        for n, excluded in ((1000, False), (cap.BUDGET_BYTES - 1, False),
                            (cap.BUDGET_BYTES, True), (cap.BUDGET_BYTES + 1, True)):
            r = self.sized(rel, n)
            self.assertEqual(self.full(rel) not in r[0], excluded, n)
            self.assertEqual(bool(self.defects(r)), not excluded, n)
            self.assertEqual(cap.grade(n)[0] in ("🟠", "🔴"), excluded, n)   # same edge grade() uses

    def test_cap_boundary_matches_grade(self):
        rel = "BOARD/SIG-W-20260701-001-edge.md"
        for n, excluded in ((cap.CAP_BYTES - 1, True), (cap.CAP_BYTES, False), (cap.CAP_BYTES + 10, False)):
            r = self.sized(rel, n)
            self.assertEqual(self.full(rel) not in r[0], excluded, n)
            self.assertEqual(any("truncate" in m for m in self.defects(r)), not excluded, n)
            self.assertEqual(cap.grade(n)[0] == "🔴", not excluded, n)

    def test_absolute_unnormalised_or_bad_date_is_refused(self):
        for entry in (f"MEMBER EXCLUDED 2026-12-05 [{self.full(self.big)}]",
                      "MEMBER EXCLUDED 2026-12-05 [BOARD/./SIG-W-20260619-008-long-title.md]",
                      "MEMBER EXCLUDED 2026-12-05 [BOARD//SIG-W-20260619-008-long-title.md]",
                      "MEMBER EXCLUDED 2026-12-05 [BOARD/../BOARD/SIG-W-20260619-008-long-title.md]",
                      f"MEMBER EXCLUDED 2026-99-99 [{self.big}]", f"MEMBER EXCLUDED 2026-02-30 [{self.big}]"):
            r = self.run_rows([ATT, self.row(entry)])
            self.assertIn(self.full(self.big), r[0], entry)
            self.assertTrue(self.defects(r), entry)

    def test_good_entry_beside_a_malformed_one_is_refused(self):
        for tail in (f"MEMBER EXCLUDED [{self.other}]", "the phrase MEMBER EXCLUDED used in prose"):
            r = self.run_rows([ATT, self.row(f"MEMBER EXCLUDED 2026-12-05 [{self.big}]; {tail}")])
            self.assertIn(self.full(self.big), r[0], tail)
            self.assertTrue(self.defects(r), tail)

    def test_duplicate_entry_excludes_once_and_prints_once(self):
        e = f"MEMBER EXCLUDED 2026-12-05 [{self.big}]"
        r = self.run_rows([ATT, self.row(f"{e}; {e}")])
        self.assertNotIn(self.full(self.big), r[0])
        self.assertEqual(sum(1 for v in r[1] if v[0] == self.big), 1)
        self.assertEqual(self.defects(r), [])

    def test_desk_charter_cannot_be_excluded(self):
        rel = "AGENTS/X/CLAUDE.md"
        (self.root / "AGENTS/X").mkdir(parents=True)
        for n in (cap.BUDGET_BYTES + 5000, 52000, cap.CAP_BYTES - 1):   # inside and above its ceiling
            (self.root / rel).write_text("x" * n)
            r = self.run_rows([ATT, self.row(f"MEMBER EXCLUDED 2026-12-05 [{rel}]", path="AGENTS/*/CLAUDE.md")])
            self.assertIn(self.full(rel), r[0], n)
            self.assertTrue(any("desk charter" in m for m in self.defects(r)), n)

    def test_bad_date_is_refused_in_either_position_of_a_duplicate(self):
        good, bad = (f"MEMBER EXCLUDED 2026-12-05 [{self.big}]", f"MEMBER EXCLUDED 2026-02-30 [{self.big}]")
        for notes in (f"{bad}; {good}", f"{good}; {bad}"):
            r = self.run_rows([ATT, self.row(notes)])
            self.assertIn(self.full(self.big), r[0], notes)
            self.assertTrue(any("calendar date" in m for m in self.defects(r)), notes)

    def test_member_already_taken_by_an_exception_gets_its_own_message(self):
        row = {"path": "BOARD/SIG-W-*.md", "source_boot_step": "selected",
               "notes": f"MEMBER EXCLUDED 2026-12-05 [{self.big}]"}
        everything = [self.full(m) for m in (self.big, self.small, self.other)]
        measuring = [m for m in everything if m != self.full(self.big)]      # an exception took it
        kept, vis, problems = cap.excluded_members(row, measuring, str(self.root), everything)
        self.assertEqual(kept, measuring)
        self.assertEqual(vis, [])
        self.assertTrue(any("already handled by a MEMBER EXCEPTION" in m for sev, m in problems))
        kept, vis, problems = cap.excluded_members(row, measuring, str(self.root), measuring)
        self.assertTrue(any("not a current member" in m for sev, m in problems))

    def test_programmatic_class_row_is_covered(self):
        row = f"READ\tD\tBOARD/SIG-W-*.md\tprogrammatic\tselected\tD\t2026-12-05\tMEMBER EXCLUDED 2026-12-05 [{self.big}]"
        r = self.run_rows([ATT, row])
        self.assertNotIn(self.full(self.big), r[0])
        self.assertEqual(self.defects(r), [])

    def run_script(self, notes):
        """End to end: the script itself, in a fixture repository, exit code and result line."""
        repo = self.root / "repo"
        shutil.rmtree(repo, ignore_errors=True)
        (repo / "scripts").mkdir(parents=True)
        shutil.copy(SUBJECT, repo / "scripts/read_cap_check.py")
        (repo / "PROME/registry").mkdir(parents=True)
        (repo / "AGENTS/D").mkdir(parents=True)
        (repo / "AGENTS/D/CLAUDE.md").write_text("# D\n")
        (repo / "BOARD").mkdir()
        (repo / self.big).write_text("x" * (cap.BUDGET_BYTES + 5000))
        (repo / self.small).write_text("x" * 1000)
        (repo / "PROME/registry/READS.tsv").write_text(HDR + "\n".join([ATT, self.row(notes)]) + "\n")
        p = subprocess.run([sys.executable, str(repo / "scripts/read_cap_check.py"), "--agent", "D"],
                           capture_output=True, text=True)
        return p.returncode, p.stdout

    def test_end_to_end_exit_code_and_printed_lines(self):
        rc, out = self.run_script(f"MEMBER EXCLUDED 2026-12-05 [{self.big}]")
        last = out.strip().splitlines()[-1]
        self.assertEqual(rc, 0, out)
        self.assertIn("over_budget=0", last)
        self.assertIn("manifest_defects=0", last)
        self.assertTrue(any("EXCLUDED" in ln and f"{cap.BUDGET_BYTES + 5000:,} B" in ln for ln in out.splitlines()), out)
        self.assertFalse(any("EXCLUDED from the measurement" in ln and "not cap-bearing" in ln
                             for ln in out.splitlines()), out)
        self.assertIn("or declared excluded", out)
        rc, out = self.run_script("no exclusion declared")
        self.assertEqual(rc, 1, out)
        self.assertIn("over_budget=1", out.strip().splitlines()[-1])
        rc, out = self.run_script(f"MEMBER EXCLUDED 2026-12-05 [{self.small}]")
        last = out.strip().splitlines()[-1]
        self.assertEqual(rc, 1, out)
        self.assertIn("manifest_defects=1", last)
        self.assertIn("over_budget=1", last)
        self.assertIn("MEMBER EXCLUDED invalid", out)

    def test_one_bad_entry_retains_all(self):
        notes = (f"MEMBER EXCLUDED 2026-12-05 [{self.big}]; MEMBER EXCLUDED 2026-12-05 [{self.small}]")
        r = self.run_rows([ATT, self.row(notes)])
        self.assertIn(self.full(self.big), r[0])
        self.assertTrue(self.defects(r))

    def test_two_good_entries_both_leave(self):
        notes = (f"MEMBER EXCLUDED 2026-12-05 [{self.big}]; MEMBER EXCLUDED 2026-12-05 [{self.other}]")
        r = self.run_rows([ATT, self.row(notes)])
        self.assertNotIn(self.full(self.big), r[0])
        self.assertNotIn(self.full(self.other), r[0])
        self.assertEqual(self.defects(r), [])

    def test_another_whole_declaration_still_measures_it_both_orders(self):
        excl = self.row(f"MEMBER EXCLUDED 2026-12-05 [{self.big}]")
        for target in (self.big, "BOARD/*.md"):
            extra = self.row("no exclusion here", step="other-step", path=target)
            for rows in ([ATT, excl, extra], [ATT, extra, excl]):
                r = self.run_rows(rows)
                self.assertIn(self.full(self.big), r[0], (target, rows.index(excl)))
                # the OTHER row is the one grading it, and the excluding row did exclude it
                self.assertEqual(r[0][self.full(self.big)][1], "other-step", (target, rows.index(excl)))
                self.assertTrue(any(v[0] == self.big and "EXCLUDED" in v[1] for v in r[1]))
                self.assertEqual(self.defects(r), [])

    def test_exclusion_on_a_non_cap_bearing_row_changes_nothing(self):
        row = f"READ\tD\tBOARD/SIG-W-*.md\tsummary\tselected\tD\t2026-12-05\tMEMBER EXCLUDED 2026-12-05 [{self.big}]"
        r = self.run_rows([ATT, row])
        self.assertNotIn(self.full(self.big), r[0])       # summary rows never measure members
        self.assertFalse(any("EXCLUDED" in v[1] for v in r[1]))


if __name__ == "__main__":
    unittest.main()
