"""Tests for PROME/tools/broker_file_reader.py — acceptance: ACCEPTANCE_broker_file_reader_2026-12-04.md.

Throwaway directories only; every account number here is synthetic. Run from the repo root:
  .venv/bin/python -W error::ResourceWarning -m unittest PROME/tools/tests/test_broker_file_reader.py
"""
import contextlib
import io
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import broker_file_reader as B  # noqa: E402

os.environ[B.WITHHELD_ENV] = '1'   # the tool is WITHHELD from use; only this suite may run it

HEADER = ','.join(B.POS_LAYOUTS[0])
ACCT_A, ACCT_B = '777123456', 'Z55559999'
FOOT = ['', '"Disclaimer text, not data."', '', '"Date downloaded Dec-04-2026 4:15 p.m ET"']


def pos_row(acct, name, sym, desc, qty, last, value, total, basis, avg, today='+$1.00', pct='10.00%'):
    return f'{acct},{name},,{sym},{desc},{qty},{last},+$0.01,{value},{today},+0.10%,{total},+1.00%,{pct},{basis},{avg},Cash,'


def cash_row(acct, name, value):
    return f'{acct},{name},,SPAXX,HELD IN MONEY MARKET,,,,{value},,,,,50.00%,,,Cash,'


def good_rows(acct=ACCT_A, name='Traditional IRA'):
    return [cash_row(acct, name, '$1000.00'),
            pos_row(acct, name, 'GLD', 'SPDR GOLD', '18', '$400.10', '$7201.80', '+$201.80', '$7000.00', '$388.89'),
            pos_row(acct, name, ' -KRE261218P60', 'KRE DEC 18 2026 $60 PUT', '3', '$1.25', '$375.00', '-$25.00', '$400.00', '$1.33'),
            f'{acct},{name},,Pending activity,,,,,-$10.50,,,,,,,,,']


def write(folder, name, lines):
    p = Path(folder) / name
    p.write_bytes(('﻿' + '\r\n'.join(lines) + '\r\n').encode('utf-8'))
    return p


def positions(folder, rows=None, header=HEADER, foot=FOOT, name='Portfolio_Positions_Dec-04-2026.csv'):
    return write(folder, name, [header] + (good_rows() if rows is None else rows) + foot)


ACT_HEADER = ('Run Date,Account,Account Number,Action,Symbol,Description,Type,Quantity,Price ($),Commission ($),'
              'Fees ($),Accrued Interest ($),Amount ($),Cash Balance ($),Settlement Date')


def activity(folder, rows, header=ACT_HEADER, name=f'History_for_Account_{ACCT_A}.csv'):
    return write(folder, name, ['', '', header] + rows + ['', '"Disclaimer."'])


def run_main(*argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = B.main(list(argv))
    return rc, out.getvalue() + err.getvalue()


class Positions(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)

    def test_missing_date_downloaded_stops(self):                       # A3
        with self.assertRaisesRegex(B.Stop, 'as-of is unknown'):
            B.build(positions(self.d, foot=['', '"Disclaimer."']))

    def test_dropped_column_stops(self):                                # A3
        hdr = HEADER.replace(',Sleeve Name', '')
        rows = [r.replace(',,', ',', 1) for r in good_rows()]
        with self.assertRaisesRegex(B.Stop, "missing \\['Sleeve Name'\\]"):
            B.build(positions(self.d, rows=rows, header=hdr))

    def test_reordered_known_columns_still_read_by_name(self):          # A3 neighbour: order is not relied on
        cols = list(B.POS_LAYOUTS[0])
        i, j = cols.index('Quantity'), cols.index('Last Price')
        cols[i], cols[j] = cols[j], cols[i]
        rows = []
        for r in good_rows():
            c = r.split(',')
            c[i], c[j] = c[j], c[i]
            rows.append(','.join(c))
        text, bad, _ = B.build(positions(self.d, rows=rows, header=','.join(cols)))
        self.assertEqual(bad, [])
        self.assertIn('| 18 | $400.10 |', text)

    def test_wrong_field_count_stops(self):                             # A3
        rows = good_rows()
        rows[1] = rows[1].replace('SPDR GOLD', 'SPDR, GOLD')
        with self.assertRaisesRegex(B.Stop, 'fields where the header has'):
            B.build(positions(self.d, rows=rows))

    def test_blank_required_cell_stops_never_zero(self):                # A3
        rows = good_rows()
        rows[1] = rows[1].replace(',$400.10,', ',,')
        with self.assertRaisesRegex(B.Stop, 'required cell "Last Price" is blank'):
            B.build(positions(self.d, rows=rows))

    def test_non_number_cell_stops(self):                               # A3
        rows = good_rows()
        rows[1] = rows[1].replace(',18,', ',eighteen,')
        with self.assertRaisesRegex(B.Stop, 'cell "Quantity" is not a number'):
            B.build(positions(self.d, rows=rows))

    def test_unknown_blank_quantity_line_stops(self):                   # A3: not silently treated as cash
        rows = good_rows() + [f'{ACCT_A},Traditional IRA,,XYZ,SOMETHING NEW,,,,$5.00,,,,,,,,Cash,']
        with self.assertRaisesRegex(B.Stop, 'not a known cash line'):
            B.build(positions(self.d, rows=rows))

    def test_option_symbol_and_description_disagree_stops(self):        # A3
        rows = good_rows()
        rows[2] = rows[2].replace('KRE DEC 18 2026 $60 PUT', 'KRE DEC 31 2026 $60 PUT')
        with self.assertRaisesRegex(B.Stop, 'disagree'):
            B.build(positions(self.d, rows=rows))

    def test_basis_not_given_is_written_as_not_given(self):             # A3 neighbour: a cell the broker leaves out
        rows = good_rows()
        rows[1] = pos_row(ACCT_A, 'Traditional IRA', 'GLD', 'SPDR GOLD', '18', '$400.10', '$7201.80', 'n/a', '--', '--')
        text, bad, _ = B.build(positions(self.d, rows=rows))
        self.assertEqual(bad, [])
        self.assertIn('| not given | not given |', text)
        self.assertIn('1 of 1 exact; 1 give no basis or no gain', text)

    def test_value_that_does_not_tie_fails_and_writes_nothing(self):    # A2
        rows = good_rows()
        rows[1] = rows[1].replace('$7201.80', '$7201.81')
        positions(self.d, rows=rows)
        out = self.d / 'out.md'
        rc, msg = run_main('--dir', str(self.d), '--no-activity', '--out', str(out))
        self.assertEqual(rc, 1)
        self.assertIn('value is not last', msg)
        self.assertFalse(out.exists())

    def test_gain_that_does_not_tie_fails(self):                        # A2
        rows = good_rows()
        rows[2] = rows[2].replace('-$25.00', '-$24.00')
        _, bad, _ = B.build(positions(self.d, rows=rows))
        self.assertEqual(len(bad), 1)
        self.assertIn('total gain is not value', bad[0])


class Privacy(unittest.TestCase):
    def test_guard_fires_on_token_and_on_separated_digits(self):        # A4: falsify the guard itself
        with self.assertRaises(B.Stop):
            B.privacy_check(f'text {ACCT_B} text', {ACCT_B})
        with self.assertRaises(B.Stop):
            B.privacy_check('qty 5 777-123-456 more', {ACCT_A})
        B.privacy_check('account •3456, value $7,201.80, expiry 2026-12-18', {ACCT_A})


class Activity(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        self.rows = [
            f' 12/03/2026,Traditional IRA,{ACCT_A},YOU SOLD CLOSING TRANSACTION PUT (KRE) (Cash), -KRE261218P60,PUT (KRE) DEC 18 26 $60,Cash,-1,1.30,0.65,0.03,,129.32,1129.32,12/04/2026',
            f' 12/02/2026,Traditional IRA,{ACCT_A},JOURNALED FROM {ACCT_B} (Cash),,NO DESCRIPTION,Cash,,,,,,500.00,1000.00,12/02/2026',
            f' 12/01/2026,Traditional IRA,{ACCT_A},EXPIRED PUT (QQQ) as of 11/28/2026, -QQQ261128P600,PUT (QQQ) NOV 28 26 $600,Cash,1,,,,,,500.00,',
        ]

    def test_activity_missing_amount_column_stops(self):                # A8
        hdr = ACT_HEADER.replace(',Amount ($)', '')
        rows = [','.join(r.split(',')[:12] + r.split(',')[13:]) for r in self.rows]
        with self.assertRaisesRegex(B.Stop, 'Amount'):
            B.build(positions(self.d), activity(self.d, rows, header=hdr))

    def test_activity_account_absent_from_positions_is_reported(self):  # A6
        self.rows.append(f' 11/30/2026,Individual,{ACCT_B},DIVIDEND RECEIVED,AAPL,APPLE INC,Cash,,,,,,3.00,,')
        text, _, _ = B.build(positions(self.d), activity(self.d, self.rows))
        self.assertIn('| •9999 | account in the activity file and not in the positions file | reported, not dropped |', text)


class Folder(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)

    def test_folder_inside_the_repository_stops(self):                  # A5
        rc, msg = run_main('--dir', str(B.REPO / 'PROME' / 'data'), '--check')
        self.assertEqual(rc, 2)
        self.assertIn('inside the repository', msg)

    def test_no_positions_file_stops(self):                             # A3
        rc, msg = run_main('--dir', str(self.d), '--check')
        self.assertEqual(rc, 2)
        self.assertIn('no positions file', msg)

    def test_two_candidates_stop_with_masked_names(self):               # A7
        positions(self.d)
        positions(self.d, name='Portfolio_Positions_Dec-03-2026.csv')
        activity(self.d, [])
        rc, msg = run_main('--dir', str(self.d), '--check')
        self.assertEqual(rc, 2)
        self.assertIn('2 candidates', msg)
        rc, msg = run_main('--dir', str(self.d), '--positions', 'Portfolio_Positions_Dec-04-2026.csv', '--no-activity', '--check')
        self.assertEqual(rc, 0)
        self.assertNotIn(ACCT_A, msg)

    def test_named_file_cannot_leave_the_folder(self):                  # A5 neighbour
        positions(self.d)
        sub = self.d / 'sub'
        sub.mkdir()
        rc, msg = run_main('--dir', str(sub), '--positions', '../Portfolio_Positions_Dec-04-2026.csv', '--no-activity', '--check')
        self.assertEqual(rc, 2)
        self.assertIn('not a plain file in the folder', msg)

    def test_existing_output_is_never_overwritten(self):                # A10
        positions(self.d)
        out = self.d / 'out.md'
        out.write_text('keep me', encoding='utf-8')
        rc, msg = run_main('--dir', str(self.d), '--no-activity', '--out', str(out))
        self.assertEqual(rc, 2)
        self.assertEqual(out.read_text(encoding='utf-8'), 'keep me')

    def test_write_then_check_only_writes_nothing(self):                # A1, A10
        positions(self.d)
        out = self.d / 'out.md'
        rc, msg = run_main('--dir', str(self.d), '--no-activity', '--check', '--out', str(out))
        self.assertEqual(rc, 0)
        self.assertFalse(out.exists())
        rc, msg = run_main('--dir', str(self.d), '--no-activity', '--out', str(out))
        self.assertEqual(rc, 0)
        self.assertIn('•3456 total $8,566.30', msg)
        self.assertNotIn(ACCT_A, out.read_text(encoding='utf-8'))


class ReadOne(unittest.TestCase):
    """Counterexamples from independent read 1 (2026-12-04): B1 to B4, M1, M2, M5."""
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)

    def test_b1_data_row_after_a_blank_line_stops(self):
        big = pos_row(ACCT_A, 'Traditional IRA', 'BIG', 'BIG CO', '1000', '$100.00', '$100000.00', '+$0.00', '$100000.00', '$100.00')
        lines = [HEADER, cash_row(ACCT_A, 'Traditional IRA', '$1000.00'), '', big] + FOOT
        with self.assertRaisesRegex(B.Stop, 'never skipped'):
            B.build(write(self.d, 'Portfolio_Positions_Dec-04-2026.csv', lines))

    def test_b1_data_row_between_footer_lines_stops(self):
        big = pos_row(ACCT_A, 'Traditional IRA', 'BIG', 'BIG CO', '1000', '$100.00', '$100000.00', '+$0.00', '$100000.00', '$100.00')
        with self.assertRaisesRegex(B.Stop, 'never skipped'):
            B.build(positions(self.d, foot=['', big] + FOOT))

    def test_b1_activity_row_after_a_blank_line_stops(self):
        rows = [f' 12/03/2026,Traditional IRA,{ACCT_A},DIVIDEND RECEIVED,AAPL,APPLE INC,Cash,,,,,,3.00,103.00,',
                '', f' 12/02/2026,Traditional IRA,{ACCT_A},DIVIDEND RECEIVED,AAPL,APPLE INC,Cash,,,,,,5.00,100.00,']
        with self.assertRaisesRegex(B.Stop, 'never skipped'):
            B.build(positions(self.d), activity(self.d, rows))

    def test_b2_own_number_split_by_tabs_stops_as_a_control_character(self):
        rows = good_rows()
        rows[1] = rows[1].replace('SPDR GOLD', 'ACCT 777\t123\t456')
        with self.assertRaisesRegex(B.Stop, 'control character'):
            B.build(positions(self.d, rows=rows))

    def test_b3_number_in_the_as_of_line_stops(self):
        with self.assertRaisesRegex(B.Stop, 'known shape'):
            B.build(positions(self.d, foot=['', '"Date downloaded Dec-04-2026 4:15 p.m ET 888777666"']))

    def test_b3_activity_symbol_and_settlement_cells(self):
        base = f' 12/03/2026,Traditional IRA,{ACCT_A},DIVIDEND RECEIVED,SYM,APPLE INC,Cash,,,,,,3.00,,SETTLE'
        for sym, settle, why in (('888777666', '', 'symbol cell is not in the known shape'),
                                 ('AAPL', '888777666', 'cell "Settlement Date"'),
                                 ('AAPL', '12/04/2026 888777666', 'cell "Settlement Date"')):
            with self.subTest(sym=sym, settle=settle), tempfile.TemporaryDirectory() as d:
                with self.assertRaisesRegex(B.Stop, why):
                    B.build(positions(d), activity(d, [base.replace('SYM', sym).replace('SETTLE', settle)]))

    def test_b3_the_last_check_alone_stops_an_unknown_account_shaped_word(self):
        for leak in ('desc 888777666 x', '| X12345678 |', 'ref (Z12-345678-1).'):
            with self.subTest(leak=leak):
                with self.assertRaisesRegex(B.Stop, 'account-shaped word'):
                    B.privacy_check(leak, set())
        B.privacy_check('expiry 2026-12-18, code -KRE261218P60, $1,234,567.00, 12/18/2026, 1,000,000 shares', set())

    def test_b3_a_stop_message_never_prints_a_number(self):
        positions(self.d, header=HEADER.replace('Sleeve Name', '888777666'))
        rc, msg = run_main('--dir', str(self.d), '--no-activity', '--check')
        self.assertEqual(rc, 2)
        self.assertIn('not a known layout', msg)
        self.assertNotIn('888777666', msg)

    def test_b4_nan_infinity_and_exponent_stop_with_exit_2(self):
        for bad in ('NaN', 'Infinity', '-Infinity', 'sNaN', '1E1', '1e-3', '0x10', '1_000'):
            with self.subTest(bad=bad), tempfile.TemporaryDirectory() as d:
                rows = good_rows()
                rows[1] = rows[1].replace(',18,', f',{bad},')
                positions(d, rows=rows)
                rc, msg = run_main('--dir', d, '--no-activity', '--check')
                self.assertEqual(rc, 2)
                self.assertIn('is not a number', msg)

    def test_b4_unexpected_error_is_exit_2_without_a_traceback(self):
        positions(self.d)
        real = B.render
        B.render = lambda *a, **k: 1 / 0
        self.addCleanup(setattr, B, 'render', real)
        rc, msg = run_main('--dir', str(self.d), '--no-activity', '--check')
        self.assertEqual(rc, 2)
        self.assertIn('unexpected ZeroDivisionError', msg)
        self.assertNotIn('Traceback', msg)

    def test_m2_line_break_inside_a_quoted_cell_stops(self):
        rows = good_rows()
        rows[1] = rows[1].replace('SPDR GOLD', '"LINE1\r\nLINE2"')
        with self.assertRaisesRegex(B.Stop, 'line break'):
            B.build(positions(self.d, rows=rows))

    def test_m5_linked_file_is_never_followed(self):
        real = positions(self.d, name='elsewhere.csv')
        (self.d / 'Portfolio_Positions_Dec-04-2026.csv').symlink_to(real)
        rc, msg = run_main('--dir', str(self.d), '--no-activity', '--check')
        self.assertEqual(rc, 2)
        self.assertIn('links are never followed', msg)
        rc, msg = run_main('--dir', str(self.d), '--positions', 'Portfolio_Positions_Dec-04-2026.csv', '--no-activity', '--check')
        self.assertEqual(rc, 2)

    def test_m5_missing_output_folder_stops_cleanly(self):
        positions(self.d)
        rc, msg = run_main('--dir', str(self.d), '--no-activity', '--out', str(self.d / 'nope' / 'out.md'))
        self.assertEqual(rc, 2)
        self.assertIn('output folder does not exist', msg)


class ReadTwo(unittest.TestCase):
    """Counterexamples from independent read 2 (2026-12-04): R1 pipe, R2 look-alike characters, R3 odd forms, R4 numbers."""
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)

    def desc(self, text):
        rows = good_rows()
        rows[1] = rows[1].replace('SPDR GOLD', text)
        return rows

    def test_r1_the_last_check_alone_sees_through_a_pipe(self):
        for leak in ('| 2 | GLD | NOTE 777|123|456 END | 18 |', '| 2 | NOTE 777 | 123 | 456 |', 'Z5555|9999'):
            with self.subTest(leak=leak):
                with self.assertRaisesRegex(B.Stop, 'privacy check'):
                    B.privacy_check(leak, {ACCT_A, ACCT_B})

    def test_r2_look_alike_characters_stop(self):
        wide = ''.join(chr(ord(c) + 0xFEE0) for c in ACCT_B)                # full-width letter and digits
        for text in (wide, '\uff17\uff17\uff17123456', 'caf\u00e9', '777\u200b123456', '\u0663 shares', 'X\u2212Y'):
            with self.subTest(text=ascii(text)), tempfile.TemporaryDirectory() as d:
                with self.assertRaisesRegex(B.Stop, 'outside plain ASCII'):
                    B.build(positions(d, rows=self.desc(text)))
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(B.Stop, 'outside plain ASCII'):
                B.build(positions(d, rows=good_rows(ACCT_B, 'Roth ' + wide)))

    def test_r3_unknown_number_in_odd_forms_never_reaches_the_output(self):
        n = '888777666'
        forms = ('REF888777666', '888777666REF', 'AB888777666', 'ref:888777666', 'ref=888777666', '[888777666]',
                 '~888777666', '888777666x', '888777666/', '888/777/666', '888_777_666', '888 777 666', '888,777,666',
                 '88877 7666', '$888777666', '888.777.666', '8-8-8-7-7-7-6-6-6', '(888)777-666 1')
        for form in forms:
            for where in ('pos', 'act_action', 'act_desc', 'name'):
                with self.subTest(form=form, where=where), tempfile.TemporaryDirectory() as d:
                    try:
                        if where == 'pos':
                            text, _, _ = B.build(positions(d, rows=self.desc(f'NOTE {form} END')))
                        elif where == 'name':
                            text, _, _ = B.build(positions(d, rows=good_rows(ACCT_A, f'IRA {form}')))
                        else:
                            cells = {'act_action': (f'FEE {form}', 'APPLE INC'), 'act_desc': ('DIVIDEND RECEIVED', f'REF {form}')}[where]
                            row = f' 12/03/2026,Traditional IRA,{ACCT_A},{cells[0]},AAPL,{cells[1]},Cash,,,,,,3.00,,'
                            if ',' in form:
                                row = f' 12/03/2026,Traditional IRA,{ACCT_A},"{cells[0]}",AAPL,"{cells[1]}",Cash,,,,,,3.00,,'
                            text, _, _ = B.build(positions(d), activity(d, [row]))
                    except B.Stop:
                        continue
                    self.assertNotIn(n, B.alnum(text), form)

    def test_r3_activity_symbol_must_be_a_symbol(self):
        for sym in ('ref:888777666', 'X 888777666', 'AAPL|X', '888777', 'ABCDEFGHIJKLMNOPQ'):
            with self.subTest(sym=sym), tempfile.TemporaryDirectory() as d:
                row = f' 12/03/2026,Traditional IRA,{ACCT_A},DIVIDEND RECEIVED,{sym},APPLE INC,Cash,,,,,,3.00,,'
                with self.assertRaisesRegex(B.Stop, 'symbol cell is not in the known shape'):
                    B.build(positions(d), activity(d, [row]))

    def test_r4_malformed_numbers_stop(self):
        for bad in ('(-5)', '(5', '5)', '+-5', '-+5', '1,00', '12,34', '1,,5', ',5', '5,', '$5%', '5%', '$-5', '1,2345',
                    '0,001', '(', '$', '-', '5 5', '$ 5', '1.2.3', '(($5))'):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(B.Stop, 'is not a number'):
                    B.money(bad, 'Amount', 'row 1')
        with self.assertRaisesRegex(B.Stop, 'is not a number'):
            B.build(positions(self.d), activity(self.d, [
                f' 12/03/2026,Traditional IRA,{ACCT_A},DIVIDEND RECEIVED,AAPL,APPLE INC,Cash,,,,,,"1,00",,']))

    def test_r4_well_formed_numbers_keep_their_value_and_sign(self):
        D = B.Decimal
        for cell, want in (('-$5.00', '-5.00'), ('($5.00)', '-5.00'), ('(5)', '-5'), ('+$1,234.56', '1234.56'), ('.5', '.5'),
                           ('1,234,567.89', '1234567.89'), ('18', '18'), ('-2', '-2'), ('$0.00', '0.00'), (' $7,201.80 ', '7201.80'),
                           ('+12.00', '12.00'), ('-.5', '-.5'), ('1234567', '1234567')):
            with self.subTest(cell=cell):
                self.assertEqual(B.money(cell, 'Amount', 'row 1'), D(want))


class Withheld(unittest.TestCase):
    def test_refuses_to_run_outside_the_suite(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / 'o.md'
            old = os.environ.pop(B.WITHHELD_ENV)
            try:
                err = io.StringIO()
                with contextlib.redirect_stderr(err):
                    rc = B.main(['--dir', d, '--out', str(out)])
            finally:
                os.environ[B.WITHHELD_ENV] = old
            self.assertEqual(rc, 2)
            self.assertIn('WITHHELD', err.getvalue())
            self.assertFalse(out.exists())


if __name__ == '__main__':
    unittest.main()


class RepairThree(unittest.TestCase):
    """Repair 3 (WQ-838 A): no free text is written. Conditions C1 to C9 of the acceptance file."""
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        self.act = [
            f' 12/03/2026,Traditional IRA,{ACCT_A},YOU SOLD CLOSING TRANSACTION PUT (KRE) (Cash), -KRE261218P60,PUT (KRE) DEC 18 26 $60,Cash,-1,1.30,0.65,0.03,,129.32,1129.32,12/04/2026',
            f' 12/02/2026,Traditional IRA,{ACCT_A},JOURNALED FROM {ACCT_B} (Cash),,NO DESCRIPTION,Cash,,,,,,500.00,1000.00,12/02/2026',
            f' 12/01/2026,Traditional IRA,{ACCT_A},EXPIRED PUT (QQQ) as of 11/28/2026, -QQQ261128P600,PUT (QQQ) NOV 28 26 $600,Cash,1,,,,,,500.00,',
        ]

    SECRET = '888777666'
    FORMS = ['888777666', '888,777,666', '888 777 666', '(888)777-666', '888.777.666', '8a8b8c7d7e7f6g6h6', 'X888777666',
             '8/88/7776 66', '88/87/7766 6', 'NOTE 888-777-666 END', '$888,777,666', '888777666%', 'REF#888777666',
             '88-87-77 66-6', '8 8 8 7 7 7 6 6 6', 'ref:888777666;x', "O'888777666", '888777666 (Cash)']

    def digits_of(self, text):
        return re.sub(r'\D', '', text)

    def test_c1_ordinary_output_has_no_free_text(self):                 # C1, C7
        text, bad, _ = B.build(positions(self.d), activity(self.d, self.act))
        self.assertEqual(bad, [])
        for words in ('Traditional IRA', 'SPDR GOLD', 'HELD IN MONEY MARKET', 'JOURNALED', 'CLOSING TRANSACTION',
                      'NO DESCRIPTION', 'History_for_Account', 'Dec-04-2026.csv', ACCT_A, ACCT_B, '55559999'):
            self.assertNotIn(words, text)
        self.assertIn('**Account total $8,566.30** = holdings $7,576.80 + cash $1,000.00 + pending −$10.50 (4 rows).', text)
        self.assertIn('| 3 | KRE | 2026-12-18 | P | 60 | 3 | $1.25 |', text)
        self.assertIn('| 1 | 2026-12-03 | •3456 | SOLD | KRE 2026-12-18 P 60 |', text)
        self.assertIn('| 2 | 2026-12-02 | •3456 | OTHER |  |', text)
        self.assertIn('| 3 | 2026-12-01 | •3456 | EXPIRED | QQQ 2026-11-28 P 600 |', text)
        self.assertIn('of which 1 have an action outside the known classes', text)
        self.assertIn('2 of 2 pairs tie', text)
        self.assertIn('sum of amounts +$629.32', text)
        row3 = [l for l in text.splitlines() if l.startswith('| 3 | 2026-12-01')][0]
        self.assertIn('| not given | $500.00 | not given |', row3)

    def test_c1_secret_in_any_text_cell_in_any_form_never_reaches_output_or_terminal(self):   # C1: B1, B2 of read 3
        for form in self.FORMS:
            q = '"' + form + '"'
            cases = {
                'account name': positions(self.d / 'a', good_rows(name=q)) if (self.d / 'a').mkdir(exist_ok=True) is None else None,
            }
            del cases
            variants = []
            rows = good_rows(name=q)
            variants.append(('account name', rows, self.act))
            rows = good_rows(); rows[1] = rows[1].replace('SPDR GOLD', q)
            variants.append(('description', rows, self.act))
            rows = good_rows(); rows[0] = rows[0].replace('HELD IN MONEY MARKET', '"HELD IN ' + form + '"')
            variants.append(('cash description', rows, self.act))
            rows = good_rows(); rows[3] = rows[3].replace('Pending activity,', 'Pending activity,' + q, 1)
            variants.append(('pending description', rows, self.act))
            for cell, old in (('activity account', 'Traditional IRA'), ('action', 'JOURNALED FROM ' + ACCT_B + ' (Cash)'),
                              ('activity description', 'NO DESCRIPTION')):
                act = list(self.act); act[1] = act[1].replace(old, q)
                variants.append((cell, good_rows(), act))
            for i, (cell, rows, act) in enumerate(variants):
                with self.subTest(form=form, cell=cell):
                    d = self.d / f'v{abs(hash((form, i)))}'
                    d.mkdir()
                    positions(d, rows); activity(d, act)
                    out = d / 'out.md'
                    rc, msg = run_main('--dir', str(d), '--out', str(out))
                    self.assertIn(rc, (0, 2))
                    written = out.read_text(encoding='utf-8') if out.exists() else ''
                    self.assertEqual(rc == 0, out.exists())
                    for seen in (written, msg):
                        self.assertNotIn(form, seen)
                        self.assertNotIn(self.SECRET, self.digits_of(seen))
                        self.assertNotIn('8887', self.digits_of(seen))

    def test_c1_file_names_and_unknown_column_names_are_never_printed(self):    # C1, C7 of the stop messages
        positions(self.d)
        activity(self.d, [])
        activity(self.d, [], name=f'History_for_Account_{ACCT_B}.csv')
        rc, msg = run_main('--dir', str(self.d), '--check')
        self.assertEqual(rc, 2)
        self.assertIn('2 candidates', msg)
        for s in (ACCT_A, ACCT_B, '9999', '3456', 'History_for'):
            self.assertNotIn(s, msg)
        with self.assertRaises(B.Stop) as cm:
            B.build(positions(self.d / 'x' if (self.d / 'x').mkdir() is None else None,
                              [r + 'x' for r in good_rows()], header=HEADER + ',Memo 888777666'))
        self.assertNotIn('888777666', str(cm.exception))
        self.assertNotIn('Memo', str(cm.exception))
        self.assertIn('1 column(s) the reader does not know', str(cm.exception))

    def test_c1_named_positions_file_with_the_number_runs_and_never_shows_it(self):
        p = positions(self.d, name=f'Portfolio_Positions_{ACCT_B}.csv')
        text, bad, _ = B.build(p)
        self.assertEqual(bad, [])
        self.assertNotIn('9999', text)
        self.assertIn('one `Portfolio_Positions_*.csv` file, 4 data rows', text)

    def test_c2_symbols_are_letters_only(self):                         # C2: B3 of read 3
        for sym in ('888777666', 'X888777', '88 87 77', '8.8.8.7', '88/87/77', 'GLD1', 'ABCDEFG', 'A.BCD', 'gld', 'G LD', '912828XY1'):
            with self.subTest(sym=sym):
                rows = good_rows(); rows[1] = rows[1].replace(',GLD,', f',{sym},')
                with self.assertRaises(B.Stop):
                    B.build(positions(self.d, rows))
        for sym in ('GLD', 'BRK.B', 'BF/B', 'RDS-A', 'FXAIX'):
            with self.subTest(ok=sym):
                rows = good_rows(); rows[1] = rows[1].replace(',GLD,', f',{sym},')
                text, bad, _ = B.build(positions(self.d, rows))
                self.assertIn(f'| 2 | {sym} |', text)

    def test_c2_option_strike_and_code_are_bounded(self):               # C2: B4 of read 3
        base = good_rows()
        for sym, desc in ((' -KRE261218P888777', 'KRE DEC 18 2026 $888777 PUT'),
                          (' -KRE261218P60.8887', 'KRE DEC 18 2026 $60.8887 PUT'),
                          (' -KRE261318P60', 'KRE DEC 18 2026 $60 PUT'),
                          (' -KRE261218P60', 'KRE DEC 18 2026 $60 PUT 888777666'),
                          (' -K.E261218P60', 'K.E DEC 18 2026 $60 PUT'),
                          (' -KRE261218X60', 'KRE DEC 18 2026 $60 PUT'),
                          (' -KRE261218P60', 'KRE DEC 18 2026 $61 PUT')):
            with self.subTest(sym=sym, desc=desc):
                rows = list(base)
                rows[2] = rows[2].replace(' -KRE261218P60', sym).replace('KRE DEC 18 2026 $60 PUT', desc)
                with self.assertRaises(B.Stop):
                    B.build(positions(self.d, rows))
        act = list(self.act); act[0] = act[0].replace('-KRE261218P60', '-KRE261218P8887776')
        with self.assertRaises(B.Stop):
            B.build(positions(self.d), activity(self.d, act))
        act = list(self.act); act[0] = act[0].replace(' -KRE261218P60', '88/87/77')
        with self.assertRaises(B.Stop):
            B.build(positions(self.d), activity(self.d, act))

    def test_c3_dates_must_be_real_and_are_written_iso(self):           # C3: B2 of read 3
        for bad_date in ('88/87/7766', '13/01/2026', '02/30/2026', '0/10/2026', '12/03/20266', '2026-12-03'):
            with self.subTest(run=bad_date):
                act = list(self.act); act[0] = act[0].replace(' 12/03/2026', bad_date, 1)
                with self.assertRaisesRegex(B.Stop, 'not a calendar date'):
                    B.build(positions(self.d), activity(self.d, act))
            with self.subTest(settle=bad_date):
                act = list(self.act); act[0] = act[0][:-len('12/04/2026')] + bad_date
                with self.assertRaisesRegex(B.Stop, 'not a calendar date'):
                    B.build(positions(self.d), activity(self.d, act))
        for clock in ('88:87 p.m ET', '4:15 p.m ET 888777666', '4.15 PM', 'x', '24:00 ET', '4:60 ET', '4:15:61 ET'):
            with self.subTest(clock=clock):
                foot = FOOT[:3] + [f'"Date downloaded Dec-04-2026 {clock}"']
                with self.assertRaises(B.Stop):
                    B.build(positions(self.d, foot=foot))
        with self.assertRaises(B.Stop):
            B.build(positions(self.d, foot=FOOT[:3] + ['"Date downloaded Feb-30-2026 4:15 p.m ET"']))
        text, _, _ = B.build(positions(self.d))
        self.assertIn('"Date downloaded Dec-04-2026 4:15 p.m. ET"', text)
        text, _, _ = B.build(positions(self.d, foot=FOOT[:3] + ['"Date downloaded Dec-04-2026 16:15:09"']))
        self.assertIn('Dec-04-2026 16:15:09 ET"', text)

    def test_c4_last_check_sees_the_files_own_number_through_letters(self):     # C4: B1 of read 3
        for form in ('7a7b7c1d2e3f4g5h6', '777x123y456', '| 777 | 1x2 | 3 | 456 |', 'Z5 5 5 5q9999'):
            with self.subTest(form=form):
                with self.assertRaisesRegex(B.Stop, 'privacy check'):
                    B.privacy_check('line one\n| a | ' + form + ' | b |\n', {ACCT_A, ACCT_B})
        B.privacy_check('| •3456 | 2026-12-04 | $7,201.80 |\n', {ACCT_A, ACCT_B})
        real = B.privacy_check
        try:
            B.privacy_check = lambda text, tokens: (_ for _ in ()).throw(B.Stop('privacy check: wired'))
            with self.assertRaisesRegex(B.Stop, 'wired'):
                B.build(positions(self.d))
        finally:
            B.privacy_check = real

    def test_c5_prices_are_never_rounded(self):                         # C5: B5 of read 3
        rows = good_rows()
        rows[1] = pos_row(ACCT_A, 'Traditional IRA', 'GLD', 'SPDR GOLD', '2000', '$0.0049', '$9.80', '-$0.20', '$10.00', '$0.005')
        text, bad, _ = B.build(positions(self.d, rows))
        self.assertEqual(bad, [])
        self.assertIn('| 2 | GLD |  |  |  | 2,000 | $0.0049 |', text)
        self.assertIn('| $0.005 | $10.00 |', text)
        rows[1] = pos_row(ACCT_A, 'Traditional IRA', 'GLD', 'SPDR GOLD', '10', '$12.3456', '$123.46', '+$23.46', '$100.00', '$10.00')
        text, bad, _ = B.build(positions(self.d, rows))
        self.assertIn('| $12.3456 |', text)
        self.assertNotIn('$12.35', text)
        self.assertEqual(B.fmt(B.Decimal('7')), '$7.00')
        self.assertEqual(B.fmt(B.Decimal('1234.5')), '$1,234.50')
        self.assertEqual(B.fmt(B.Decimal('-0.00010')), '−$0.00010')

    def test_c6_percent_is_bounded(self):                               # C6
        for pct in ('8887776.66%', '1.888777%', '88877%', '1,00%', '10%x', '%'):
            with self.subTest(pct=pct):
                rows = good_rows(); rows[1] = rows[1].replace('10.00%', '"' + pct + '"')
                with self.assertRaises(B.Stop):
                    B.build(positions(self.d, rows))
        rows = good_rows(); rows[1] = rows[1].replace('10.00%', '-9999.99%')
        self.assertIn('-9999.99%', B.build(positions(self.d, rows))[0])

    def test_c7_as_of_and_renamed_or_unknown_columns(self):             # C7, kept A1 and A3
        text, _, _ = B.build(positions(self.d))
        self.assertIn('# Fidelity broker files, downloaded 2026-12-04', text)
        with self.assertRaisesRegex(B.Stop, r"missing \['Quantity'\]"):
            B.build(positions(self.d, header=HEADER.replace('Quantity', 'Qty')))
        with self.assertRaisesRegex(B.Stop, '1 column'):
            B.build(positions(self.d), activity(self.d, [r + ',x' for r in self.act], header=ACT_HEADER + ',Memo'))

    def test_c7_balance_break_is_listed_with_an_iso_date(self):         # kept A8
        self.act[0] = self.act[0].replace('1129.32', '1130.00')
        text, bad, _ = B.build(positions(self.d), activity(self.d, self.act))
        self.assertEqual(bad, [])
        self.assertIn('1 of 2 pairs tie', text)
        self.assertIn('row 1 (2026-12-03): balance does not follow from the row below', text)

    def test_c8_two_accounts(self):                                     # C8, kept A6
        text, bad, _ = B.build(positions(self.d, good_rows() + good_rows(ACCT_B, 'Individual')))
        self.assertEqual(bad, [])
        self.assertIn('## ② Cells: account •3456', text)
        self.assertIn('## ② Cells: account •9999', text)
        self.assertIn('- **Accounts:** •3456 · •9999 (last four only; account names are not read).', text)
        with self.assertRaisesRegex(B.Stop, 'same last four'):
            B.build(positions(self.d, good_rows() + good_rows('X11113456', 'A different name')))

    def test_c9_action_classes_come_from_the_fixed_list(self):          # C9
        allowed = {cls for _, cls in B.ACTION_CLASSES} | {'OTHER'}
        for cell, want in (('YOU BOUGHT OPENING', 'BOUGHT'), ('you sold x', 'SOLD'), ('DIVIDEND RECEIVED', 'DIVIDEND'),
                           ('REINVESTMENT', 'REINVESTMENT'), ('INTEREST EARNED', 'INTEREST'), ('ASSIGNED PUT', 'ASSIGNED'),
                           ('ELECTRONIC FUNDS TRANSFER RECEIVED', 'TRANSFER'), ('888777666', 'OTHER'), ('', 'OTHER'),
                           ('BOUGHT 888777666', 'OTHER')):
            self.assertEqual(B.action_class(cell), want)
            self.assertIn(B.action_class(cell), allowed)

    def test_c2_option_code_alone_bounds_the_strike(self):              # C2: the symbol layer on its own
        for code in ('-KRE261218P888777', '-KRE261218P60.8887', '-KRE261318P60', '-KRE261218P', '-KRE2612188P60'):
            with self.subTest(code=code):
                with self.assertRaises(B.Stop):
                    B.option_parts(code, 'row')
        self.assertEqual(B.option_parts('-KRE261218P60.5', 'row')[3], '60.5')

    def test_c1_activity_account_cell_is_never_written(self):           # C1: a file with no Account Number column
        hdr = ACT_HEADER.replace(',Account Number', '')
        for form in self.FORMS:
            with self.subTest(form=form):
                rows = [' 12/02/2026,"' + form + '",DIVIDEND RECEIVED,GLD,x,Cash,,,,,,3.00,,']
                text, bad, _ = B.build(positions(self.d), activity(self.d, rows, header=hdr))
                self.assertIn('| 1 | 2026-12-02 | not given | DIVIDEND | GLD |', text)
                self.assertNotIn('8887', self.digits_of(text))


class RepairFour(unittest.TestCase):
    """Repair 4 (WQ-855 A): conditions D1 to D5 of the acceptance file."""
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)

    def act_row(self, acct, amount='3.00'):
        return f' 12/02/2026,x,{acct},DIVIDEND RECEIVED,GLD,x,Cash,,,,,,{amount},,'

    def test_d1_type_is_blank_cash_or_margin(self):
        for bad in ('QZXJ SOMEONE', 'Cash Margin', 'Qashx', 'Q', 'Shzres', 'Margin 1'):
            with self.subTest(bad=bad):
                rows = good_rows(); rows[1] = rows[1][:-len('Cash,')] + bad + ','
                with self.assertRaises(B.Stop) as cm:
                    B.build(positions(self.d, rows))
                self.assertNotIn(bad, str(cm.exception))
        rows = good_rows(); rows[1] = rows[1][:-len('Cash,')] + ' MARGIN ,'
        text, bad, _ = B.build(positions(self.d, rows))
        self.assertEqual(bad, [])
        row = [l for l in text.splitlines() if l.startswith('| 2 | GLD')][0]
        self.assertTrue(row.rstrip().endswith('| Margin |'), row)
        self.assertNotIn('MARGIN', text)

    def test_d2_account_cell_shape_in_both_files(self):
        for bad in ('SOMEONE LASTNAME', 'ABCD1234', '777-123-456', '123', 'Z5555999x', '1234567890123', 'Z 55559999', '７７７１２３４５６'):
            with self.subTest(pos=bad):
                with self.assertRaises(B.Stop) as cm:
                    B.build(positions(self.d, good_rows(bad)))
                self.assertNotIn(bad[-4:], str(cm.exception))
            with self.subTest(act=bad):
                with self.assertRaises(B.Stop) as cm:
                    B.build(positions(self.d), activity(self.d, [self.act_row(bad)]))
                self.assertNotIn(bad[-4:], str(cm.exception))
        for ok in ('1234', 'ABC123456789012', 'z55559999'):
            with self.subTest(ok=ok):
                text, _, _ = B.build(positions(self.d, good_rows(ok)))
                self.assertIn('## ② Cells: account •' + ok[-4:], text)

    def test_d3_shared_last_four_stops_wherever_it_sits(self):
        twin = 'Z99993456'                                   # same last four as ACCT_A
        with self.assertRaisesRegex(B.Stop, 'same last four'):                    # both in the activity file
            B.build(positions(self.d, good_rows(ACCT_B)), activity(self.d, [self.act_row(ACCT_A), self.act_row(twin)]))
        with self.assertRaisesRegex(B.Stop, 'same last four'):                    # one in each file
            B.build(positions(self.d), activity(self.d, [self.act_row(twin)]))
        with self.assertRaisesRegex(B.Stop, 'same last four'):                    # both in the positions file
            B.build(positions(self.d, good_rows() + good_rows(twin)))
        # overlap: the same number in both files is not a clash; a different last four is reported, not dropped
        text, bad, _ = B.build(positions(self.d), activity(self.d, [self.act_row(ACCT_A), self.act_row(ACCT_B)]))
        self.assertEqual(bad, [])
        self.assertIn('•9999', text)
        self.assertIn('account in the activity file and not in the positions file', text)
        # missing information: a blank activity account cell still reads "not given"
        text, _, _ = B.build(positions(self.d), activity(self.d, [self.act_row('')]))
        self.assertIn('| 1 | 2026-12-02 | not given | DIVIDEND | GLD |', text)

    def test_d4_two_download_lines_stop(self):
        foot = FOOT + ['"Date downloaded Dec-05-2026 9:00 a.m ET"']
        with self.assertRaisesRegex(B.Stop, 'more than one'):
            B.build(positions(self.d, foot=foot))

    def test_d5_clock_is_ascii_and_a_real_time(self):
        for clock in ('4:１５ p.m ET', '4:١٥:٥٩ p.m. ET', '23:59 p.m. ET', '13:00 a.m ET', '0:15 a.m ET', '24:00', '４:15 ET'):
            with self.subTest(clock=clock):
                with self.assertRaises(B.Stop):
                    B.build(positions(self.d, foot=FOOT[:3] + [f'"Date downloaded Dec-04-2026 {clock}"']))
        for clock, shown in (('12:00 a.m ET', '12:00 a.m. ET'), ('23:59', '23:59 ET'), ('0:05:09 ET', '0:05:09 ET'), ('1:05 PM', '1:05 p.m. ET')):
            with self.subTest(ok=clock):
                text, _, _ = B.build(positions(self.d, foot=FOOT[:3] + [f'"Date downloaded Dec-04-2026 {clock}"']))
                self.assertIn(f'Dec-04-2026 {shown}"', text)
