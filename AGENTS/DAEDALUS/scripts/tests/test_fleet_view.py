"""WQ-655 behavioral neighbours, with real temporary Git history."""
import datetime as dt
import importlib.util
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location('fleet_view', Path(__file__).parents[1] / 'fleet_view.py')
fv = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(fv)
NOW = dt.datetime(2026, 11, 9, 20, tzinfo=dt.timezone.utc)


class FleetView(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        # An inherited GIT_DIR, GIT_WORK_TREE or GIT_INDEX_FILE outranks `git -C`: with one exported, the
        # fixture commits and the user.email write landed in THAT repository (independent read 2026-11-30, F1).
        # Drop them for the test's duration, for the fixture calls and for fleet_view's own git reads.
        env = patch.dict(os.environ)
        env.start()
        self.addCleanup(env.stop)
        for key in [k for k in os.environ if k.startswith('GIT_')]:
            del os.environ[key]
        self.run_git('init', '-q')
        self.run_git('config', 'user.email', 'test@example.invalid')
        self.run_git('config', 'user.name', 'test')
        self.write('PROME/ROSTER.md', '## ACTIVE\n| Agent | Domain |\n| AAA | Test |\n## TIER-2\n## DORMANT\n## RETIRED\n## SPECIAL\n**PROME** — coordinator\n')
        self.write('PROME/DOCKET.tsv', '2026-11-09\tTask\tAAA\tPENDING\t\t\n')
        self.write('PROME/GATES.tsv', 'gate_id\tregistered\towner\tcondition\tconsequence_on_fire\tstate\tlast_checked\tsource\tconsumed_by\treview_by\nGATE-AAA-TEST\t2026-11-01\tAAA\ttest\ttest\tLIVE\t2026-11-09\ttest\t\t2026-11-09\n')
        self.write('PROME/state/ORCH_LOG.tsv', '\t'.join(fv.orch_log.COLS)+'\n')
        self.write('AGENTS/AAA/STATUS.md', 'test\n')
        self.write('AGENTS/AAA/inbox/README.md', '# Readme\n')
        self.write('PROME/inbox/.gitkeep', '')
        self.commit('AAA: fixture')

    def write(self, path, text):
        target = self.root/path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)

    def run_git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.root), *args], stderr=subprocess.STDOUT).decode()

    def commit(self, subject, when=NOW):
        self.run_git('add', '.')  # isolated fixture repo only
        # Stamp fixture commits at NOW: the same-day rename scan compares commit dates with
        # collect()'s today, so a wall-clock stamp made this test pass only on 2026-11-09.
        stamp = when.isoformat()
        subprocess.check_output(['git', '-C', str(self.root), 'commit', '-qm', subject], stderr=subprocess.STDOUT,
                                env={**os.environ, 'GIT_AUTHOR_DATE': stamp, 'GIT_COMMITTER_DATE': stamp})

    def collect(self, inv=None):
        return fv.collect(self.root, NOW, inv or (lambda: {'coverage': 'fixture only', 'observed_at': NOW.isoformat(), 'processes': [], 'error': 'unavailable'}))

    def test_scaffold_only_and_one_collection_two_views(self):
        self.write('AGENTS/AAA/inbox/PROTOCOL.md', '# Mail Processing Protocol\n')
        self.write('AGENTS/AAA/inbox/RECEIPT.md', '# Inbox Processing Receipt — today\n')
        data = self.collect()
        self.assertEqual([], data['desks']['AAA']['inbox'])
        self.assertEqual([], data['returns'])
        self.assertIn('No matches in checked inputs', fv.render(data))
        self.assertNotIn('Full roster', fv.render(data))
        self.assertIn('Full roster', fv.render(data, True))
        self.assertEqual(2, len(data['due']))

    def test_committed_return_remains_presence(self):
        self.write('PROME/inbox/2026-11-09_from-AAA_test.md', 'D:L1 result\n')
        self.commit('AAA: D:L1 return')
        data = self.collect()
        self.assertEqual(1, len(data['returns']))
        self.assertIn('RETURN FOUND', data['due'][0]['message'])
        self.assertIn('never completion', data['due'][0]['message'])

    def test_trim_preserves_details_and_unknowns(self):
        self.write('PROME/DOCKET.tsv',
                   '2026-11-09\tTask\tAAA\tPENDING (COVERED: test)\t\t\n'
                   'TBD\tUndated one\tAAA\tPENDING\t\t\n'
                   'TBD\tUndated two\tAAA\tPENDING\t\t\n')
        self.write('AGENTS/AAA/inbox/one.md', 'one')
        self.write('AGENTS/AAA/inbox/WALTER/two.md', 'two')
        data = self.collect()
        # Controlled ORCH records isolate display aggregation from ledger matching.
        for n in (2, 3):
            data['unknown'].append(dict(stamp=NOW.isoformat(),
                message=f'AAA: unreconciled ORCH in-flight claim, event 2026-11-09/{n}; actual activity UNKNOWN',
                source=f'PROME/state/ORCH_LOG.tsv:{n}'))
        data['due'].append(dict(stamp=NOW.isoformat(),
            message='D:L99 · AAA · covered=True · UNCHECKED (coverage incomplete: UNKNOWN)',
            source='PROME/DOCKET.tsv:99'))
        opening, full = fv.render(data), fv.render(data, True)
        self.assertIn('D:L99', opening)
        self.assertIn('coverage incomplete: UNKNOWN', opening)
        self.assertIn('2 AAA: inbox files present', opening)
        self.assertIn('1 covered due obligations', opening)
        self.assertIn('2 open undated obligations; due dates UNKNOWN', opening)
        self.assertIn('2 unreconciled current/future-day ORCH claims', opening)
        self.assertNotIn('inbox/one.md', opening)
        self.assertIn('inbox/one.md', full)
        self.assertIn('inbox/WALTER/two.md', full)
        self.assertIn('PROME/DOCKET.tsv:2', full)
        self.assertIn('PROME/state/ORCH_LOG.tsv:3', full)
        for r in fv.opening_rows(data, 'returns'):
            self.assertTrue(r['stamp'])
            self.assertEqual('AGENTS/AAA/inbox/', r['source'])
        for text in (opening, full):
            self.assertNotIn('pending consumption', text.lower())
            self.assertNotIn('pending candidates', text.lower())
            self.assertNotIn('unread', text.lower())
            self.assertNotIn('unconsumed', text.lower())
            self.assertNotIn('unfinished', text.lower())
            self.assertIn('Current turn activity UNKNOWN', text)

    def test_named_protocol_scaffolds_and_unknown_protocol(self):
        for name in ('CYPHER', 'FLG', 'GIBBS', 'ISHM'):
            path = self.root/f'AGENTS/{name}/inbox/PROTOCOL.md'
            self.write(str(path.relative_to(self.root)), f'# {name} — INBOX PROTOCOL\n')
            self.assertTrue(fv.scaffold(path))
        self.write('AGENTS/AAA/inbox/PROTOCOL.md', '# A new protocol request\n')
        self.assertFalse(fv.scaffold(self.root/'AGENTS/AAA/inbox/PROTOCOL.md'))

    def test_wrong_owner_prefix_never_becomes_owned_work(self):
        self.write('AGENTS/BBB/STATUS.md', 'other\n')
        self.commit('AAA: foreign only')
        history = fv.commits(self.root, 'HEAD')
        self.assertNotEqual(history[0]['sha'], fv.attribution('AAA', history)['sha'])
        self.assertIsNone(fv.attribution('BBB', history))

    def test_missing_and_malformed_are_unknown(self):
        (self.root/'PROME/GATES.tsv').unlink()
        (self.root/'AGENTS/AAA/inbox/README.md').unlink()
        (self.root/'AGENTS/AAA/inbox').rmdir()
        data = self.collect()
        text = fv.render(data)
        self.assertIn('GATES UNKNOWN', text)
        self.assertIn('AAA: inbox UNKNOWN', text)
        self.write('PROME/DOCKET.tsv', '2026-11-09\tbroken\n')
        self.assertIn('DOCKET UNKNOWN', fv.render(self.collect()))

    def test_real_packet_named_receipt_not_hidden(self):
        self.write('AGENTS/AAA/inbox/RECEIPT.md', '# A request from a colleague\n')
        self.assertEqual(1, len(self.collect()['returns']))

    def test_sessions_are_observation_not_activity_and_concurrency_visible(self):
        def inventory():
            self.write('PROME/DOCKET.tsv', '2026-11-10\tTask\tAAA\tPENDING\t\t\n')
            return {'coverage': 'visible processes only', 'observed_at': NOW.isoformat(), 'processes': [{'runtime': 'codex', 'cwd': str(self.root/'AGENTS/AAA')}]}
        data = self.collect(inventory)
        text = fv.render(data, True)
        self.assertIn('codex process observed', text)
        self.assertIn('current activity UNKNOWN', text)
        self.assertIn('Source changed during collection', text)

    def test_output_symlink_cannot_overwrite_ledger(self):
        output = self.root/'PROME/state/FLEET.md'
        ledger = self.root/'PROME/state/ORCH_LOG.tsv'
        before = ledger.read_bytes()
        output.symlink_to(ledger)
        with self.assertRaises(ValueError):
            fv.write_output(output, 'corruption', self.root)
        self.assertEqual(before, ledger.read_bytes())

    def test_foreign_only_citation_discloses_unknown_ownership(self):
        self.write('AGENTS/BBB/STATUS.md', 'foreign work')
        self.commit('AAA: D:L1 done')
        text = fv.render(self.collect())
        self.assertIn('RETURN FOUND; first-owner prefix-based citation; owned-work attribution UNKNOWN', text)

    def test_no_source_writes(self):
        before = {str(p.relative_to(self.root)):p.read_bytes() for p in self.root.rglob('*') if p.is_file() and '.git' not in p.parts}
        self.collect()
        after = {str(p.relative_to(self.root)):p.read_bytes() for p in self.root.rglob('*') if p.is_file() and '.git' not in p.parts}
        self.assertEqual(before, after)

    def test_foreign_inbox_rename_with_arrow_subject(self):
        self.write('AGENTS/BBB/inbox/packet.md', 'packet\n')
        self.commit('BBB: packet')
        (self.root/'AGENTS/BBB/inbox/processed').mkdir()
        self.run_git('mv', 'AGENTS/BBB/inbox/packet.md', 'AGENTS/BBB/inbox/processed/packet.md')
        self.commit('AAA -> BBB: swept rename')
        data = self.collect()
        self.assertTrue(any('AAA: foreign-desk rename' in r['message'] for r in data['conflicts']))

    def test_prior_day_foreign_rename_is_not_flagged(self):
        # The scan is same-day by design; without this case a build that dropped the date filter passed all tests.
        self.write('AGENTS/BBB/inbox/packet.md', 'packet\n')
        self.commit('BBB: packet', NOW - dt.timedelta(days=2))
        (self.root/'AGENTS/BBB/inbox/processed').mkdir()
        self.run_git('mv', 'AGENTS/BBB/inbox/packet.md', 'AGENTS/BBB/inbox/processed/packet.md')
        self.commit('AAA -> BBB: swept rename', NOW - dt.timedelta(days=1))
        data = self.collect()
        self.assertFalse(any('foreign-desk rename' in r['message'] for r in data['conflicts']))

    def test_same_day_is_the_eastern_day(self):
        # NOW is 15:00 ET on 11/09. A rename committed at 02:00 UTC on 11/10 is 21:00 ET on 11/09: the same
        # Eastern day, a different UTC day. A build that compared UTC dates passed every other test.
        self.write('AGENTS/BBB/inbox/packet.md', 'packet\n')
        self.commit('BBB: packet')
        (self.root/'AGENTS/BBB/inbox/processed').mkdir()
        self.run_git('mv', 'AGENTS/BBB/inbox/packet.md', 'AGENTS/BBB/inbox/processed/packet.md')
        self.commit('AAA -> BBB: swept rename', NOW + dt.timedelta(hours=6))
        data = self.collect()
        self.assertTrue(any('AAA: foreign-desk rename' in r['message'] for r in data['conflicts']))

    def test_inherited_git_environment_does_not_redirect_fixture(self):
        with tempfile.TemporaryDirectory() as other:
            subprocess.check_output(['git', '-C', other, 'init', '-q'], stderr=subprocess.STDOUT)
            stray_index = Path(other)/'stray.index'
            for inherited in ({'GIT_DIR': str(Path(other)/'.git')},
                              {'GIT_DIR': str(Path(other)/'.git'), 'GIT_WORK_TREE': other},
                              {'GIT_INDEX_FILE': str(stray_index)}):
                with patch.dict(os.environ, inherited):
                    self.setUp()   # a further fixture, built while the variable(s) point elsewhere
                    self.write('AGENTS/AAA/extra.md', 'x\n')
                    self.commit('AAA: extra')
                    log = self.run_git('log', '--format=%s')
                self.assertIn('AAA: extra', log)
                self.assertFalse(stray_index.exists())
            probe = subprocess.run(['git', '-C', other, 'log', '--format=%s'], capture_output=True, text=True)
            self.assertNotIn('AAA:', probe.stdout)
            email = subprocess.run(['git', '-C', other, 'config', '--local', 'user.email'], capture_output=True, text=True)
            self.assertEqual(email.stdout.strip(), '')


if __name__ == '__main__':
    unittest.main()
