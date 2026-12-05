"""L1410 writer contract: `orch_log.py append` refuses a closeout block the reader cannot pair.

Temp files only, never production state. Run from the repository root:
    PYTHONPATH="$PWD/scripts" python3 -m unittest discover -s scripts/tests -p test_orch_log_resolves_L1410.py
Acceptance: PROME/tools/tests/ACCEPTANCE_orch_log_resolves_L1410_2026-12-04.md (A1 to A9, five neighbours).
"""
import contextlib
import datetime as dt
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import types
import unittest

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('orch', HERE / 'orch_log.py')
orch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(orch)
oc = orch.orch_closeout

NOW = dt.datetime(2026, 12, 2, 12, 0, tzinfo=dt.timezone.utc)
DAY = '2026-12-01'


def at(hhmm, day=DAY):
    return f'{day}T{hhmm}:00-05:00'


def block(state, session='s1', owner='PROME', t='10:00', o=None, day=DAY, **extra):
    b = {'owner': owner, 'session_id': session, 'touch_at': at(t, day), 'observed_at': at(o or t, day), 'state': state}
    if state in ('ASKED_WORKING', 'ASKED_RECEIPT'):
        b['ask'] = 'close out and reply'
    if state in ('ASKED_RECEIPT', 'ALREADY_CLOSED'):
        b['receipt'] = 'closed; pushed'
    b.update(extra)
    return b


def row(desk, touch, blk, trigger='t', date=DAY, notes_tail=''):
    notes = 'n closeout_v1=' + (json.dumps(blk) if isinstance(blk, dict) else blk) + notes_tail
    return [date, desk, 'subagent', touch, trigger, '', 'DELIVERED', 'OK', notes, '', '', '', '']


def key(r):
    return oc.touch_key(r)


class ResolvesContract(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.ledger = str(Path(self.tmp.name) / 'ledger.tsv')
        self.view = str(Path(self.tmp.name) / 'view.md')

    def seed(self, *rows):
        Path(self.ledger).write_text('\t'.join(orch.COLS) + '\n' + ''.join('\t'.join(r) + '\n' for r in rows))
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(orch.write_view(self.ledger, self.view), 0)

    def append(self, r, standalone=False):
        args = types.SimpleNamespace(**dict(zip(orch.COLS, r)), acknowledge_unobserved=None, standalone_closeout=standalone)
        with contextlib.redirect_stdout(io.StringIO()) as out:
            rc = orch.append(args, self.ledger, self.view, _now=NOW)
        return rc, out.getvalue()

    def ok(self, r, standalone=False):
        rc, out = self.append(r, standalone)
        self.assertEqual(rc, 0, out)
        return out

    def refused(self, r, *needles, standalone=False):
        before = Path(self.ledger).read_bytes(), Path(self.view).read_bytes()
        rc, out = self.append(r, standalone)
        self.assertEqual(rc, 2, out)
        self.assertEqual(before, (Path(self.ledger).read_bytes(), Path(self.view).read_bytes()), 'refusal wrote something')
        self.assertIn('L1410', out)
        for n in needles:
            self.assertIn(n, out)
        return out

    def state_of(self, k):
        results, _ = oc.reconcile(oc.read_touches(self.ledger, dt.date(2026, 12, 2)), NOW)
        return {r['key']: r['state'] for r in results}[k]

    # 1 Ordinary
    def test_one_key_list_appends_and_reader_closes_launch(self):
        launch = row('VULCAN', '1-SPAWN', block('ASKED_WORKING'))
        self.seed(launch)
        self.ok(row('VULCAN', '2-RECEIPT', block('ASKED_RECEIPT', t='11:00', resolves=[key(launch)])))
        self.assertEqual(self.state_of(key(launch)), 'ASKED_RECEIPT')

    def test_two_key_list_closes_launch_and_ping(self):
        launch = row('ISHM', '1-SPAWN', block('ASKED_WORKING'))
        ping = row('ISHM', '2-CLOSEOUT-PING', block('ASKED_WORKING', t='10:30'))
        self.seed(launch, ping)
        self.ok(row('ISHM', '3-RECEIPT', block('ALREADY_CLOSED', t='11:00', resolves=[key(launch), key(ping)])))
        self.assertEqual({self.state_of(key(launch)), self.state_of(key(ping))}, {'ALREADY_CLOSED'})

    def test_single_row_record_with_no_open_launch_still_appends(self):
        self.seed(row('VULCAN', '1-SPAWN', block('ASKED_RECEIPT', session='other', day='2026-11-30', t='09:00'), date='2026-11-30'))
        self.ok(row('ARGUS', '1', block('ASKED_RECEIPT', session='argus-1')))

    def test_rows_without_a_closeout_block_are_untouched(self):
        self.seed(row('VULCAN', '1-SPAWN', block('ASKED_WORKING')))
        r = ['2026-12-01', 'VULCAN', 'subagent', '2', 't', '1', 'DELIVERED', 'OK', 'prose only', '', '', '', '']
        self.ok(r)

    # 2 Overlap
    def test_later_correction_of_a_resolved_launch_appends(self):
        launch = row('VULCAN', '1-SPAWN', block('ASKED_WORKING'))
        self.seed(launch)
        self.ok(row('VULCAN', '2-RECEIPT', block('ASKED_WORKING', t='11:00', resolves=[key(launch)])))
        self.ok(row('VULCAN', '3-RECEIPT', block('ASKED_RECEIPT', t='12:00', resolves=[key(launch)])))
        self.assertEqual(self.state_of(key(launch)), 'ASKED_RECEIPT')

    def test_tied_second_receipt_for_a_resolved_launch_is_refused(self):
        launch = row('VULCAN', '1-SPAWN', block('ASKED_WORKING'))
        self.seed(launch, row('VULCAN', '2-RECEIPT', block('ASKED_RECEIPT', t='11:00', resolves=[key(launch)])))
        self.refused(row('VULCAN', '3-RECEIPT', block('ALREADY_CLOSED', t='11:00', resolves=[key(launch)])),
                     'out-of-order or ambiguous tied correction')

    def test_duplicate_first_five_cells_refused(self):
        launch = row('VULCAN', '1-SPAWN', block('ASKED_WORKING'))
        self.seed(launch)
        self.refused(row('VULCAN', '1-SPAWN', block('ASKED_WORKING', t='10:05')), 'duplicate touch key')

    def test_row_the_reader_cannot_read_refused_unless_the_ledger_already_fails_it(self):
        self.seed(row('VULCAN', '1-SPAWN', block('ASKED_WORKING')))
        plain = lambda date, touch: [date, 'X', 's', touch, 't', '', 'd', 'OK', 'prose', '', '', '', '']
        self.refused(plain('2026-12-4', '1'), 'invalid touch date')
        self.refused(plain('2026-12-01', '0'), 'invalid TOUCH/CLOSE token')
        self.seed(plain('2026-12-4', '1'))          # legacy ledger the reader already refuses: not judged on this ground
        self.ok(plain('2026-12-01', '1'))

    def test_duplicate_close_summary_without_time_correction_is_not_keyed(self):
        close = ['2026-12-01', 'PROME', 'session', 'CLOSE', 't', '0', 'd', 'OK', 'n', '', '', '', '']
        self.seed(close)
        self.ok(close)

    # 3 Wrong owner
    def test_other_desk_key_refused(self):
        other = row('TERRY', '1-SPAWN', block('ASKED_WORKING'))
        mine = row('VULCAN', '1-SPAWN', block('ASKED_WORKING'))
        self.seed(other, mine)
        out = self.refused(row('VULCAN', '2-RECEIPT', block('ASKED_RECEIPT', t='11:00', resolves=[key(other)])),
                           "belongs to desk 'TERRY'", key(mine))
        self.assertIn('"resolves": ["%s"]' % key(mine), out)

    def test_other_session_key_refused(self):
        old = row('VULCAN', '1-SPAWN', block('ASKED_WORKING', session='s0'))
        self.seed(old)
        self.refused(row('VULCAN', '2-RECEIPT', block('ASKED_RECEIPT', t='11:00', resolves=[key(old)])),
                     "session_id 's0'")

    def test_other_owner_key_refused(self):
        will = row('VULCAN', '1-WINDOW', block('ASKED_WORKING', owner='WILL'))
        self.seed(will)
        self.refused(row('VULCAN', '2-RECEIPT', block('ASKED_RECEIPT', t='11:00', resolves=[key(will)])), 'owner WILL')

    def test_key_of_a_resolution_row_refused(self):
        launch = row('VULCAN', '1-SPAWN', block('ASKED_WORKING'))
        receipt = row('VULCAN', '2-RECEIPT', block('ASKED_WORKING', t='10:30', resolves=[key(launch)]))
        self.seed(launch, receipt)
        self.refused(row('VULCAN', '3-RECEIPT', block('ASKED_RECEIPT', t='11:00', resolves=[key(receipt)])),
                     'is a resolution row, not a launch')

    def test_key_of_no_row_refused(self):
        self.seed(row('VULCAN', '1-SPAWN', block('ASKED_WORKING')))
        self.refused(row('VULCAN', '2-RECEIPT', block('ASKED_RECEIPT', t='11:00', resolves=['0' * 64])),
                     'is the key of no earlier ledger row')

    # 4 Missing information
    def test_absent_resolves_with_open_same_session_launch_refused_with_the_fix(self):
        launch = row('VULCAN', '1-SPAWN', block('ASKED_WORKING'))
        self.seed(launch)
        out = self.refused(row('VULCAN', '2-RECEIPT', block('ASKED_RECEIPT', t='11:00')),
                           'resolves absent', 'orch_closeout.py --date 2026-12-01')
        self.assertIn('"resolves": ["%s"]' % key(launch), out)
        self.refused(row('VULCAN', '2-RECEIPT', block('ASKED_RECEIPT', t='11:00')), standalone=True)

    def test_malformed_resolves_forms_refused(self):
        launch = row('VULCAN', '1-SPAWN', block('ASKED_WORKING'))
        self.seed(launch)
        for bad in ([], 's1', key(launch), ['s1'], [key(launch), key(launch)], [key(launch).upper()], [7], None):
            with self.subTest(resolves=bad):
                self.refused(row('VULCAN', '2-RECEIPT', block('ASKED_RECEIPT', t='11:00', resolves=bad)),
                             'Offending value: resolves=' + json.dumps(bad)[:20])

    def test_same_day_other_session_launch_needs_its_session_or_the_override(self):
        launch = row('VULCAN', '1-SPAWN', block('ASKED_WORKING', session='vulcan-a'))
        self.seed(launch)
        receipt = row('VULCAN', '2-RECEIPT', block('ASKED_RECEIPT', session='vulcan-b', t='11:00'))
        self.refused(receipt, "session_id 'vulcan-a'", '--standalone-closeout', key(launch))
        self.ok(receipt, standalone=True)
        self.assertIn('STANDALONE-CLOSEOUT; n closeout_v1=', Path(self.ledger).read_text())
        self.assertEqual(self.state_of(key(launch)), 'ASKED_WORKING')

    def test_override_refused_when_not_needed_or_contradictory(self):
        launch = row('VULCAN', '1-SPAWN', block('ASKED_WORKING'))
        self.seed(launch)
        self.refused(row('ARGUS', '1', block('ASKED_RECEIPT', session='argus-1')), 'omit the flag', standalone=True)
        self.refused(row('VULCAN', '2-RECEIPT', block('ASKED_RECEIPT', t='11:00', resolves=[key(launch)])),
                     'contradicts', standalone=True)
        self.refused(['2026-12-01', 'X', 's', '1', 't', '', 'd', 'OK', 'prose', '', '', '', ''], 'no closeout_v1 block',
                     standalone=True)

    def test_older_open_launch_of_another_session_does_not_block_a_single_row_record(self):
        old = row('ARGUS', '1-SPAWN', block('ASKED_WORKING', session='prome-73', day='2026-11-20', t='09:00'), date='2026-11-20')
        self.seed(old)
        self.ok(row('ARGUS', '1', block('ASKED_RECEIPT', session='prome-92')))

    def test_receipt_the_reader_reads_unknown_refused(self):
        launch = row('VULCAN', '1-SPAWN', block('ASKED_WORKING'))
        self.seed(launch)
        no_receipt = block('ASKED_RECEIPT', t='11:00', resolves=[key(launch)])
        del no_receipt['receipt']
        self.refused(row('VULCAN', '2-RECEIPT', no_receipt), 'reads this ASKED_RECEIPT row as UNKNOWN')
        future = block('ASKED_RECEIPT', t='11:00', o='23:59', resolves=[key(launch)], day='2026-12-02')
        self.refused(row('VULCAN', '2-RECEIPT', future, date='2026-12-02'), 'as UNKNOWN')
        self.refused(row('VULCAN', '2-RECEIPT', block('ASKED_RECEIPT', t='11:00', day='2026-11-30', resolves=[key(launch)])),
                     'touch date mismatches')

    def test_broken_json_block_refused_but_not_json_convention_untouched(self):
        launch = row('VULCAN', '1-SPAWN', block('ASKED_WORKING'))
        self.seed(launch)
        self.refused(row('VULCAN', '2-RECEIPT', block('ASKED_RECEIPT', t='11:00', resolves=[key(launch)]),
                         notes_tail=' (receipt pasted after)'), 'not one JSON object')
        self.ok(row('KREW', '2-RECEIPT', "not-applicable (Will's window)"))

    def test_resolves_on_a_close_row_refused(self):
        launch = row('VULCAN', '1-SPAWN', block('ASKED_WORKING'))
        self.seed(launch)
        close = row('VULCAN', 'CLOSE', block('ASKED_RECEIPT', t='11:00', resolves=[key(launch)]))
        self.refused(close, 'on a CLOSE row')

    # Legacy rows stay valid
    def test_legacy_bad_rows_stay_and_unrelated_rows_append(self):
        launch = row('HAWK', '1-SPAWN', block('ASKED_WORKING', session='hawk-1'))
        legacy = [launch,
                  row('HAWK', '2-RECEIPT', block('ASKED_RECEIPT', session='hawk-1', t='11:00', resolves='hawk-1')),
                  row('DEWEY', '2-RECEIPT', block('ASKED_RECEIPT', session='dewey-1', t='11:00'), notes_tail=' trailing'),
                  row('LIQUID', '1-SPAWN', block('ASKED_WORKING', session='liquid-1')),
                  row('LIQUID', '2-RECEIPT', block('ASKED_RECEIPT', session='liquid-1', t='11:00'))]
        self.seed(*legacy)
        before = Path(self.ledger).read_text()
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(orch.check(self.ledger)[0], 0)
        self.ok(row('TERRY', '1-SPAWN', block('ASKED_WORKING', session='terry-1')))
        self.assertTrue(Path(self.ledger).read_text().startswith(before))
        # the open legacy launch can still be closed correctly, in one step, from the refusal's own text
        out = self.refused(row('HAWK', '3-RECEIPT-LINK', block('ASKED_RECEIPT', session='hawk-1', t='11:30')))
        fix = json.loads(out.split('"resolves": ', 1)[1].split('\n', 1)[0])
        self.ok(row('HAWK', '3-RECEIPT-LINK', block('ASKED_RECEIPT', session='hawk-1', t='11:30', resolves=fix)))
        self.assertEqual(self.state_of(key(launch)), 'ASKED_RECEIPT')

    # 5 Concurrent activity
    def test_two_processes_racing_tied_receipts_land_exactly_one(self):
        launch = row('VULCAN', '1-SPAWN', block('ASKED_WORKING'))
        self.seed(launch)
        env = dict(os.environ, PYTHONPATH=str(HERE))
        procs = []
        for trig in ('race-a', 'race-b'):
            r = row('VULCAN', '2-RECEIPT', block('ASKED_RECEIPT', t='11:00', resolves=[key(launch)]), trigger=trig)
            cmd = [sys.executable, str(HERE / 'orch_log.py'), 'append', '--ledger', self.ledger, '--view-path', self.view]
            for c, v in zip(orch.COLS, r):
                cmd += [f'--{c}', v]
            procs.append(subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env))
        rcs = sorted(p.wait() for p in procs)
        for p in procs:
            p.stdout.close()
        self.assertEqual(rcs, [0, 2])
        self.assertEqual(Path(self.ledger).read_text().count('\tVULCAN\tsubagent\t2-RECEIPT\t'), 1)


if __name__ == '__main__':
    unittest.main()
