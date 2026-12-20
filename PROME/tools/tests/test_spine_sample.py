"""Tests for PROME/tools/spine_sample.py and the date/sample guard in spine_audit.workflow.js.

Acceptance conditions: ACCEPTANCE_spine_sample_2026-12-20.md (DOCKET line 1777).
Run from the repo root:
    .venv/bin/python -W error::ResourceWarning -m unittest PROME/tools/tests/test_spine_sample.py
Fixtures are built in the test; no assertion reads the live DOCKET.
"""
import importlib.util
import json
import math
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TOOL = ROOT / "PROME" / "tools" / "spine_sample.py"
WORKFLOW = ROOT / "PROME" / "tools" / "spine_audit.workflow.js"
HARNESS = Path(__file__).resolve().parent / "spine_workflow_harness.mjs"

spec = importlib.util.spec_from_file_location("spine_sample", TOOL)
ss = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ss)


def old_rule(n, week):
    """The retired selection: STEP = max(1, floor(N/8)); 1-based index mod STEP == week mod STEP; first 8."""
    step = max(1, n // 8)
    r = week % step
    return [i - 1 for i in range(1, n + 1) if i % step == r][:8]


def row(date, desc, status, owner="X/PROME", source="src.md", notes="n"):
    return "\t".join([date, desc, owner, status, source, notes])


class Positions(unittest.TestCase):
    def test_empty_population_is_explicit(self):
        self.assertEqual(ss.positions(0, 2972), [])

    def test_fewer_than_eight_takes_each_once(self):
        for n in range(1, 8):
            for week in (0, 1, 2972, 2973):
                self.assertEqual(sorted(ss.positions(n, week)), list(range(n)), (n, week))

    def test_k_distinct_and_in_range_for_many_sizes(self):
        for n in list(range(1, 401)) + [997, 1024, 5000]:
            for week in (0, 5, 2972, 2999):
                p = ss.positions(n, week)
                self.assertEqual(len(p), min(8, n))
                self.assertEqual(len(set(p)), len(p), (n, week))
                self.assertTrue(all(0 <= x < n for x in p))

    def test_every_position_reached_in_a_complete_rotation_fixed_population(self):
        # Smaller, larger and uneven sizes (N not a multiple of 8), from several starting weeks.
        for n in [1, 7, 8, 9, 15, 16, 17, 63, 64, 65, 229, 230, 231, 233, 500, 1001]:
            k = min(8, n)
            rotation = math.ceil(n / k)
            for start in (0, 3, 2972, 2972 + 11):
                seen = set()
                for w in range(start, start + rotation):
                    seen.update(ss.positions(n, w))
                self.assertEqual(seen, set(range(n)), f"N={n} start={start} missed {sorted(set(range(n)) - seen)[:5]}")

    def test_dec20_population_reaches_the_tail_the_old_rule_could_not(self):
        n, tail = 230, set(range(224, 230))
        # Falsification: the retired rule never reaches the last six positions in ANY week.
        old_seen = set()
        for w in range(0, 28 * 3):
            old_seen.update(old_rule(n, w))
        self.assertEqual(tail & old_seen, set(), "the retired rule was expected to miss the tail")
        self.assertEqual(len(old_seen), 224)
        # The new rule reaches all six within one rotation from the 12/20 week.
        new_seen = set()
        for w in range(2972, 2972 + math.ceil(n / 8)):
            new_seen.update(ss.positions(n, w))
        self.assertTrue(tail <= new_seen)
        self.assertEqual(len(ss.positions(n, 2972)), 8)

    def test_run_seed_does_not_depend_on_the_gap_between_audits(self):
        # Runs 24, 25, 26... reach every position within ceil(N/k) runs whatever their dates:
        # the seed is the run's ordinal, so an every-other-week cadence loses nothing.
        for n in (16, 64, 230, 240):
            seen = set()
            for run in range(24, 24 + math.ceil(n / 8)):
                seen.update(ss.positions(n, run))
            self.assertEqual(seen, set(range(n)), n)

    def test_bad_run_numbers_raise(self):
        for bad in [None, 0, -1, 2.5, "24", True]:
            with self.assertRaises(ValueError, msg=repr(bad)):
                ss.parse_run(bad)
        self.assertEqual(ss.parse_run(24), 24)


class Dates(unittest.TestCase):
    def test_bad_dates_raise(self):
        for bad in [None, "", "UNSTAMPED", "2026-2-3", "2026-02-30", "2026-13-01", "2026-00-10", "2026-12-20 ", 20261220]:
            with self.assertRaises(ValueError, msg=repr(bad)):
                ss.parse_today(bad)

    def test_cli_exits_2_on_a_bad_date_and_prints_no_sample(self):
        r = subprocess.run(["python3", str(TOOL), "--today", "2026-02-30", "--run", "24", "--docket", str(TOOL)],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stdout, "")


class Eligibility(unittest.TestCase):
    def build(self, lines, today="2026-12-20"):
        return ss.build(today, ("\n".join(lines) + "\n").encode("utf-8"), "fixture", 24)

    def test_only_future_pending_six_column_rows_are_eligible(self):
        lines = [
            "# a comment line",
            row("2026-12-21", "future pending", "PENDING — registered"),          # eligible
            row("2026-12-20", "today is not after today", "PENDING"),              # no
            row("2026-12-01", "past pending", "PENDING"),                          # no
            row("2027-01-05", "resolved row that mentions PENDING", "RESOLVED 12/19. Was: PENDING"),  # no
            row("2026-12-19..2026-12-30", "range: the FIRST date decides", "PENDING"),  # no (first is past)
            row("2026-12-22..2026-12-30", "range starting tomorrow+", "PENDING"),  # eligible
            row("next-desk-touch", "undated session-keyed", "PENDING"),            # excluded, named
            "2026-12-25\tfive columns\tX\tPENDING\tsrc",                           # excluded, named
            row("2026-02-30", "impossible date", "PENDING"),                       # excluded, named
        ]
        out = self.build(lines)
        self.assertEqual(out["eligible_count"], 2)
        self.assertEqual(sorted(r["line"] for r in out["rows"]), [2, 7])
        reasons = {e["line"]: e["reason"] for e in out["excluded_pending_rows"]}
        self.assertEqual(set(reasons), {8, 9, 10})
        self.assertFalse(out["empty"])

    def test_empty_population(self):
        out = self.build([row("2026-12-01", "past", "PENDING"), row("2027-01-01", "done", "RESOLVED")])
        self.assertTrue(out["empty"])
        self.assertEqual((out["eligible_count"], out["k"], out["rows"], out["positions"]), (0, 0, [], []))

    def test_sample_records_the_evidence(self):
        lines = [row(f"2027-01-{d:02d}", f"row {d}", "PENDING") for d in range(1, 21)]
        out = self.build(lines)
        self.assertEqual((out["today"], out["run"], out["eligible_count"], out["k"]), ("2026-12-20", 24, 20, 8))
        self.assertEqual([r["position"] for r in out["rows"]], out["positions"])
        self.assertEqual([r["line"] for r in out["rows"]], [p + 1 for p in out["positions"]])
        self.assertIn("docket_crc32", out)
        self.assertIn("mod N", out["arithmetic"])


@unittest.skipUnless(shutil.which("node"), "node is not installed: the workflow guard is UNTESTED on this box")
class WorkflowGuard(unittest.TestCase):
    """The real workflow file, with agent(), parallel(), phase() and log() replaced by stubs."""

    def sample(self, n=20, today="2026-12-20"):
        lines = [row(f"2027-01-{(d % 28) + 1:02d}", f"row {d}", "PENDING") for d in range(n)]
        return ss.build(today, ("\n".join(lines) + "\n").encode("utf-8"), "fixture", 24)

    def run_wf(self, args, anchor_return="all"):
        r = subprocess.run(["node", str(HARNESS), str(WORKFLOW)],
                           input=json.dumps({"args": args, "anchorReturn": anchor_return}),
                           capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr)
        return json.loads(r.stdout)

    def assert_stopped(self, args, needle):
        out = self.run_wf(args)
        self.assertTrue(out["threw"], f"expected a stop for {str(args)[:80]}")
        self.assertEqual(out["agent_calls"], 0, "a reader was launched before the stop")
        self.assertEqual(out["phases"], 0)
        self.assertIn("SPINE AUDIT STOPPED", out["message"])
        self.assertIn(needle, out["message"])

    def test_missing_malformed_and_impossible_dates_stop_before_any_reader(self):
        good = self.sample()
        self.assert_stopped(None, "no args")
        self.assert_stopped({}, "args.today")
        self.assert_stopped({"sample": good}, "args.today")
        for bad in ["", "UNSTAMPED", "12/20/2026", "2026-02-30", "2026-13-01", "2026-00-10", "2027-02-29", 20261220, None]:
            self.assert_stopped({"today": bad, "run": 24, "sample": good}, "args.today")
        self.assert_stopped("not json at all", "no args")

    def test_sample_that_is_not_this_runs_stops(self):
        good = self.sample()
        self.assert_stopped({"today": "2026-12-20", "run": 24}, "args.sample")
        self.assert_stopped({"today": "2026-12-27", "run": 24, "sample": good}, "computed for")
        self.assert_stopped({"today": "2026-12-20", "run": 25, "sample": good}, "drawn for run")
        for bad in [None, 0, "24", 2.5]:
            self.assert_stopped({"today": "2026-12-20", "run": bad, "sample": good}, "args.run")
        short = dict(good, rows=good["rows"][:7])
        self.assert_stopped({"today": "2026-12-20", "run": 24, "sample": short}, "expected 8")
        dup = dict(good, rows=[good["rows"][0]] * 8)
        self.assert_stopped({"today": "2026-12-20", "run": 24, "sample": dup}, "repeated")
        self.assert_stopped({"today": "2026-12-20", "run": 24, "sample": "a string"}, "args.sample")

    def test_valid_run_launches_ten_and_hands_the_reader_the_selected_lines(self):
        good = self.sample()
        out = self.run_wf({"today": "2026-12-20", "run": 24, "sample": good})
        self.assertFalse(out["threw"], out.get("message"))
        self.assertEqual(out["agent_calls"], 10)
        self.assertEqual(out["models"], ["opus"])
        for r in good["rows"]:
            self.assertIn(f"DOCKET line {r['line']} ", out["anchor_prompt"])
        self.assertNotIn("STEP", out["anchor_prompt"])
        a = out["result"]["anchor"]
        self.assertEqual((a["today"], a["run"], a["eligible_count"], a["k"]), ("2026-12-20", 24, 20, 8))
        self.assertEqual([r["line"] for r in a["selected_rows"]], [r["line"] for r in good["rows"]])
        self.assertEqual((a["missing_lines"], a["not_covered_lines"], a["unrequested_lines"]), ([], [], []))

    def test_json_string_args_are_still_accepted(self):
        out = self.run_wf(json.dumps({"today": "2026-12-20", "run": 24, "sample": self.sample()}))
        self.assertFalse(out["threw"], out.get("message"))
        self.assertEqual(out["agent_calls"], 10)

    def test_a_leap_day_is_a_real_date(self):
        s = self.sample(today="2028-02-29")
        out = self.run_wf({"today": "2028-02-29", "run": 24, "sample": s})
        self.assertFalse(out["threw"], out.get("message"))

    def test_incomplete_reader_coverage_is_disclosed(self):
        good = self.sample()
        first = good["rows"][0]["line"]
        a = self.run_wf({"today": "2026-12-20", "run": 24, "sample": good}, "drop-one")["result"]["anchor"]
        self.assertEqual(a["missing_lines"], [first])
        a = self.run_wf({"today": "2026-12-20", "run": 24, "sample": good}, "could-not-check-one")["result"]["anchor"]
        self.assertEqual((a["missing_lines"], a["not_covered_lines"]), ([], [first]))
        a = self.run_wf({"today": "2026-12-20", "run": 24, "sample": good}, "none")["result"]["anchor"]
        self.assertFalse(a["reader_returned"])
        self.assertEqual(len(a["missing_lines"]), 8)

    def test_malformed_reader_returns_do_not_crash_and_are_not_counted_covered(self):
        good = self.sample()
        lines = [r['line'] for r in good['rows']]
        out = self.run_wf({'today': '2026-12-20', 'run': 24, 'sample': good}, 'bad-entries')
        self.assertFalse(out['threw'], out.get('message'))
        a = out['result']['anchor']
        self.assertEqual(a['missing_lines'], [lines[0]])
        self.assertEqual(a['not_covered_lines'], [lines[1], lines[2]])
        out = self.run_wf({'today': '2026-12-20', 'run': 24, 'sample': good}, 'empty-object')
        self.assertFalse(out['threw'], out.get('message'))
        self.assertEqual(len(out['result']['anchor']['missing_lines']), 8)

    def test_small_and_empty_populations(self):
        three = self.sample(n=3)
        out = self.run_wf({"today": "2026-12-20", "run": 24, "sample": three})
        self.assertEqual(out["agent_calls"], 10)
        self.assertEqual(out["result"]["anchor"]["k"], 3)
        empty = self.sample(n=0)
        out = self.run_wf({"today": "2026-12-20", "run": 24, "sample": empty})
        self.assertFalse(out["threw"], out.get("message"))
        self.assertEqual(out["agent_calls"], 9, "no calendar reader is launched for an empty population")
        self.assertTrue(out["result"]["anchor"]["empty_population"])
        self.assertEqual(out["result"]["anchor"]["missing_lines"], [])


if __name__ == "__main__":
    unittest.main()
