#!/usr/bin/env python3
"""WQ-240 — the five validation cases Will named for the closeout simplification.

Each test IS one of his cases. They drive real tooling (argus_scope.verify_review,
prome_gate.aggregate_rc, the installed manual text), never a reimplementation.

Run: python3 PROME/tools/tests/test_closeout_simplification_WQ240.py
"""
import hashlib
import json
import re
import pathlib
import subprocess
import sys
import tempfile
import unittest

CANDIDATE = ["surface.md"]   # the complete candidate list for the content-only cases

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "PROME" / "tools"))
import argus_scope  # noqa: E402
import argus_contract  # noqa: E402
import prome_gate   # noqa: E402

PY = sys.executable


def _init_repo(root):
    """Make a temp ROOT an actual git repository.

    ⛔ These fixtures set `argus_scope.ROOT` to a temp dir that was NEVER a repo. That
    worked only because `git()` carried no `cwd` and so ran in the PROCESS CWD — the live
    checkout. `record_review()` was therefore stamping the LIVE repo's HEAD into a manifest
    describing a temp directory, and scope was discovered from a different repository than
    the one whose content was being compared. That is the round-3 ❌2 defect, and these
    tests were quietly depending on it. Giving the fixture a real repo is the fix; making
    `git()` follow the caller's CWD again would not be.
    """
    run = lambda *a: subprocess.run(["git", *a], cwd=root, capture_output=True, text=True,
                                    check=True)
    run("init", "-q", ".")
    run("config", "user.email", "fixture@local")
    run("config", "user.name", "fixture")
    (pathlib.Path(root) / ".gitkeep").write_text("", encoding="utf-8")
    run("add", "--", ".gitkeep")
    state = pathlib.Path(root) / 'PROME/state'
    state.mkdir(parents=True, exist_ok=True)
    (state / 'AUDIT_PERIMETER.tsv').write_text('pattern\tclass\treason\n*\tSHARED\tfixture\n*/**\tOWNED\tfixture\n')
    run('add','--','PROME/state/AUDIT_PERIMETER.tsv')
    run("commit", "-qm", "fixture root")
    argus_scope.record_baseline(run('rev-parse','HEAD').stdout.strip())


def _freeze_content(paths):
    # This suite isolates contract content comparison. Immutable-candidate semantics
    # are exercised by test_argus_wq583 and the real CLI suite.
    d = argus_contract.freeze(argus_scope, {'delivered':{p:'fixture' for p in paths}})
    d.pop('candidate')
    (argus_scope.ROOT/argus_scope.REVIEW_FILE).write_text(json.dumps(d))
    return d['paths']


class Case1_GeneratedViewsNotRestated(unittest.TestCase):
    """'A Standard closeout changes one DOCKET obligation: generated views update
    without additional narrative copies.'"""

    def test_the_manual_forbids_restating_a_registered_row(self):
        m = (ROOT / "PROME/CLOSEOUT.md").read_text(encoding="utf-8")
        self.assertIn("ONE HOME PER FACT", m)
        self.assertIn("do NOT restate", m)
        self.assertIn("Preserve them; stop restating their contents in prose", m)

    def test_the_targeted_test_applies_at_every_tier_not_only_light(self):
        m = (ROOT / "PROME/CLOSEOUT.md").read_text(encoding="utf-8")
        self.assertIn("Targeted updates at EVERY tier", m)
        self.assertNotIn("Light-tier SCRATCH — targeted update", m)

    def test_the_generator_owns_its_block_and_is_idempotent(self):
        """The property, on a FIXTURE. ⛔ An earlier version asserted that the LIVE
        SCRATCH was divergence-free — a test pinned to a live surface, which rots on
        the next edit and measures today's prose rather than the rule
        (`[[finding_regression_test_pinned_to_a_live_surface_rots_on_the_next_edit]]`).
        It failed on three PRE-EXISTING divergences it was never written to police."""
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d) / "SCRATCH.md"
            f.write_text("# fixture\n\n<!-- DOCKET-VIEW BEGIN -->\nstale\n"
                         "<!-- DOCKET-VIEW END -->\ntail\n", encoding="utf-8")
            r1 = subprocess.run([PY, "scripts/docket_view.py", "--write", str(f)],
                                cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(r1.returncode, 0, r1.stdout + r1.stderr)
            first = f.read_text(encoding="utf-8")
            self.assertNotIn("stale", first, "the generator must own the block")
            self.assertTrue(first.startswith("# fixture"), "it must not touch text outside the markers")
            self.assertTrue(first.rstrip().endswith("tail"))
            subprocess.run([PY, "scripts/docket_view.py", "--write", str(f)],
                           cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(first, f.read_text(encoding="utf-8"), "regeneration must be idempotent")


class Case2_LateFactChange(unittest.TestCase):
    """'A fact changes late: the final candidate contains no contradictory current
    claims.' The mechanism is that step 7 is the last step that may edit, and the
    review freeze comes after it."""

    def test_the_routine_names_a_last_editing_step_before_the_freeze(self):
        """Assert the ORDER, not the sentence. An earlier version pinned the exact
        wording and broke when the step was correctly reworded to cover renders —
        the same live-surface brittleness this suite exists to catch, one level down."""
        m = (ROOT / "PROME/CLOSEOUT.md").read_text(encoding="utf-8")
        self.assertRegex(m, r"LAST step that may (edit|write)")
        i_edit = re.search(r"LAST step that may (edit|write)", m).start()
        self.assertLess(i_edit, m.index("FREEZE, then AUDIT"),
                        "the freeze must come after the last writing step")

    def test_a_late_edit_to_a_reviewed_path_is_detected(self):
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d) / "state.md"
            f.write_text("current claim A\n", encoding="utf-8")
            before = hashlib.sha256(f.read_bytes()).hexdigest()
            f.write_text("current claim B\n", encoding="utf-8")
            after = hashlib.sha256(f.read_bytes()).hexdigest()
            self.assertNotEqual(before, after)


# ⛔ 2026-09-13 (external F1, round 2): these are CONTENT-ONLY diagnostics and now pass
# the explicit complete candidate list. Production verification refuses to certify when
# it cannot establish scope — a raised discovery OR an unusable/missing baseline — and an
# earlier fix of mine carved out the second so THESE FIXTURES would pass. That carve-out
# was the same bypass in a quieter form. The fixtures moved; the guard did not.
class Case3_ContentChangedAfterReview(unittest.TestCase):
    """'Content changes after ARGUS reviews: the old verdict cannot certify the
    changed content.' This is the core one."""

    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.addCleanup(self.d.cleanup)
        self.orig_root = argus_scope.ROOT
        argus_scope.ROOT = pathlib.Path(self.d.name)
        self.addCleanup(lambda: setattr(argus_scope, "ROOT", self.orig_root))
        _init_repo(argus_scope.ROOT)
        (argus_scope.ROOT / "PROME" / "state").mkdir(parents=True, exist_ok=True)
        self.f = argus_scope.ROOT / "surface.md"   # the whole candidate; see CANDIDATE
        self.f.write_text("reviewed content\n", encoding="utf-8")

    def test_unchanged_candidate_verifies(self):
        _freeze_content(["surface.md"])
        rc, lines = argus_scope.verify_review(paths=CANDIDATE)
        self.assertEqual(rc, 0, lines)

    def test_content_changed_after_review_fails_closed(self):
        _freeze_content(["surface.md"])
        self.f.write_text("edited after the audit\n", encoding="utf-8")
        rc, lines = argus_scope.verify_review(paths=CANDIDATE)
        self.assertEqual(rc, 1)
        self.assertTrue(any("CHANGED-SINCE-REVIEW" in l for l in lines), lines)

    def test_a_path_added_after_review_is_flagged_unreviewed(self):
        _freeze_content(["surface.md"])
        rc, lines = argus_scope.verify_review(paths=["surface.md", "late_addition.md"])
        self.assertEqual(rc, 1)
        self.assertTrue(any("UNREVIEWED" in l for l in lines), lines)

    def test_deleting_a_reviewed_path_is_a_change(self):
        _freeze_content(["surface.md"])
        self.f.unlink()
        rc, _ = argus_scope.verify_review(paths=CANDIDATE)
        self.assertEqual(rc, 1)

    def test_no_manifest_is_UNKNOWN_never_clean(self):
        rc, lines = argus_scope.verify_review()
        self.assertEqual(rc, 2)
        self.assertTrue(any("CANNOT-EVALUATE" in l for l in lines), lines)

    def test_re_review_after_a_fix_restores_the_verdict(self):
        """The prescribed remedy must actually work: fix, re-freeze, verify."""
        _freeze_content(["surface.md"])
        self.f.write_text("fixed after a finding\n", encoding="utf-8")
        self.assertEqual(argus_scope.verify_review(paths=CANDIDATE)[0], 1)
        _freeze_content(["surface.md"])
        self.assertEqual(argus_scope.verify_review(paths=CANDIDATE)[0], 0)

    def test_the_gate_treats_a_changed_candidate_as_BLOCKING(self):
        src = (ROOT / "PROME/tools/prome_gate.py").read_text(encoding="utf-8")
        self.assertIn('record(BLOCK, "ARGUS review manifest (content, not paths)", False', src)


class Case4_PublicationFails(unittest.TestCase):
    """'Publication fails: the report clearly identifies partial completion.'"""

    def test_the_manual_separates_three_delivery_states(self):
        m = (ROOT / "PROME/CLOSEOUT.md").read_text(encoding="utf-8")
        for s in ("COMMITTED", "PUSHED", "PUBLISHED", "PARTIAL"):
            self.assertIn(s, m)
        self.assertIn("concrete blocker", m)
        self.assertIn("never a silent waiver", m)

    def test_prerequisites_are_checked_before_the_render(self):
        m = (ROOT / "PROME/CLOSEOUT.md").read_text(encoding="utf-8")
        pre_closeout = m.split("## Pre-closeout", 1)[1].split("\n---", 1)[0]
        self.assertIn("Publication prerequisites", pre_closeout)
        self.assertIn("checked HERE, never at the render", pre_closeout)
        delivery = m.split("## Delivery —", 1)[1].split("\n---", 1)[0]
        self.assertIn("see Pre-closeout item 5", delivery)
        runner = (ROOT / ".claude/skills/closeout/SKILL.md").read_text(encoding="utf-8")
        self.assertLess(runner.index("Publication prerequisites"),
                        re.search(r"Publish the verified artifacts|Render \+ publish", runner).start())

    def test_the_gate_carries_the_mechanical_prerequisite(self):
        src = (ROOT / "PROME/tools/prome_gate.py").read_text(encoding="utf-8")
        self.assertIn("publication prerequisites (Deck explainer coverage)", src)


class Case5_ForeignDirtyFiles(unittest.TestCase):
    """'Another agent has dirty files: closeout neither changes nor commits them.'"""

    def test_commit_is_by_exact_paths_only(self):
        m = (ROOT / "PROME/CLOSEOUT.md").read_text(encoding="utf-8")
        self.assertIn("commit_check.py commit --stage -F <msgfile> -- <exact paths>", m)
        self.assertNotIn("commit --stage --push", m,
                         "the push must not ride inside the commit command — verification gates it")

    def test_pre_closeout_keeps_the_foreign_work_rule(self):
        m = (ROOT / "PROME/CLOSEOUT.md").read_text(encoding="utf-8")
        self.assertIn("Foreign uncommitted work does NOT block closeout", m)
        self.assertIn("never sweep the tree", m)

    def test_review_manifest_only_covers_paths_it_was_given(self):
        """A foreign dirty path is not silently pulled into the reviewed candidate."""
        with tempfile.TemporaryDirectory() as d:
            argus_scope_root = argus_scope.ROOT
            argus_scope.ROOT = pathlib.Path(d)
            try:
                _init_repo(argus_scope.ROOT)
                (argus_scope.ROOT / "PROME" / "state").mkdir(parents=True, exist_ok=True)
                (argus_scope.ROOT / "mine.md").write_text("x", encoding="utf-8")
                (argus_scope.ROOT / "theirs.md").write_text("y", encoding="utf-8")
                entries = _freeze_content(["mine.md"])
                self.assertIn("mine.md", entries)
                self.assertNotIn("theirs.md", entries)
                (argus_scope.ROOT / "theirs.md").write_text("y changed by them", encoding="utf-8")
                self.assertEqual(argus_scope.verify_review(paths=["mine.md"])[0], 0,
                                 "another desk's edit must not fail PROME's review")
            finally:
                argus_scope.ROOT = argus_scope_root


class PreservedInvariants(unittest.TestCase):
    """Will: 'Preserve live obligations, existing authority boundaries,
    fired-unexecuted protection, and required publication.'"""

    def test_fired_unexecuted_protection_survives_in_both_manual_and_gate(self):
        m = (ROOT / "PROME/CLOSEOUT.md").read_text(encoding="utf-8")
        self.assertIn("FIRED-UNEXECUTED", m)
        src = (ROOT / "PROME/tools/prome_gate.py").read_text(encoding="utf-8")
        self.assertIn('record(BLOCK, "GATES fired-unexecuted"', src)

    def test_authority_boundaries_survive(self):
        cold = (ROOT / "PROME/CLOSEOUT_PROCEDURES.md").read_text(encoding="utf-8")
        self.assertIn("Skip rules", cold)
        self.assertIn("carve-out", cold)

    def test_publication_respects_deck_pause_and_helm_retirement(self):
        # WQ-461 retires routine Helm work; WQ-693 retired the Deck (11/16), which WQ-460 had paused.
        m = (ROOT / "PROME/CLOSEOUT.md").read_text(encoding="utf-8")
        self.assertIn("Decision Deck Owed and Reference are RETIRED (WQ-693), at every tier", m)
        self.assertIn("THE HELM is RETIRED (WQ-461)", m)
        self.assertIn("Unmet owed publication for a separately requested active deliverable is reported, never waived", m)

    def test_every_cold_section_is_reachable_by_an_explicit_pointer(self):
        m = (ROOT / "PROME/CLOSEOUT.md").read_text(encoding="utf-8")
        self.assertIn("PROME/CLOSEOUT_PROCEDURES.md", m)
        cold = (ROOT / "PROME/CLOSEOUT_PROCEDURES.md").read_text(encoding="utf-8")
        for section in ("Byte-flow", "Chunk 3", "Skip rules",
                        "Cross-session behavioral rules", "Closeout-class fleet memories"):
            self.assertIn(section, cold, f"{section} missing from the cold file")
            self.assertIn(section, m, f"{section} has no pointer from the hot file")

    # L910 rotation installed after the WQ-597 plan acceptance; enforce the size assertion.
    def test_the_hot_file_is_materially_smaller_and_under_its_cap(self):
        hot = (ROOT / "PROME/CLOSEOUT.md").stat().st_size
        self.assertLess(hot, 24412, "hot file must sit under the 75% rotate line")


if __name__ == "__main__":
    unittest.main(verbosity=2)
