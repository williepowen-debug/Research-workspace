"""Tests for PROME/tools/broker_file_reader.py — acceptance: ACCEPTANCE_broker_file_reader_2026-12-04.md.

Throwaway directories only; every account number here is synthetic. Run from the repo root:
  .venv/bin/python -W error::ResourceWarning -m unittest PROME/tools/tests/test_broker_file_reader.py
"""
import contextlib
import io
import os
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

    def test_ordinary_cells_totals_and_mask(self):                      # A1, A2, A4
        text, bad, _ = B.build(positions(self.d))
        self.assertEqual(bad, [])
        self.assertIn('•3456 Traditional IRA', text)
        self.assertIn('**Account total $8,566.30** = holdings $7,576.80 + cash $1,000.00 + pending −$10.50 (4 rows).', text)
        self.assertIn('| 3 | -KRE261218P60 | KRE DEC 18 2026 $60 PUT | 2026-12-18 | 3 | $1.25 |', text)
        self.assertIn('2 of 2 exact', text)
        self.assertNotIn(ACCT_A, text)

    def test_as_of_is_the_files_own_line(self):                         # A1
        text, _, pos = B.build(positions(self.d))
        self.assertEqual(pos['stamp'][0].isoformat(), '2026-12-04')
        self.assertIn('"Date downloaded Dec-04-2026 4:15 p.m ET"', text)

    def test_missing_date_downloaded_stops(self):                       # A3
        with self.assertRaisesRegex(B.Stop, 'as-of is unknown'):
            B.build(positions(self.d, foot=['', '"Disclaimer."']))

    def test_renamed_column_stops_and_names_it(self):                   # A3
        with self.assertRaisesRegex(B.Stop, r"missing \['Current Value'\].*new \['Market Value'\]"):
            B.build(positions(self.d, header=HEADER.replace('Current Value', 'Market Value')))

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

    def test_two_accounts_two_sections(self):                           # A6
        rows = good_rows() + good_rows(ACCT_B, 'Individual')
        text, bad, _ = B.build(positions(self.d, rows=rows))
        self.assertEqual(bad, [])
        self.assertEqual(text.count('**Account total $8,566.30**'), 2)
        self.assertIn('•9999 Individual', text)
        self.assertNotIn(ACCT_B, text)
        self.assertNotIn('55559999', text)

    def test_two_accounts_same_last_four_and_name_stop(self):           # A6
        rows = good_rows() + good_rows('888883456', 'Traditional IRA')
        with self.assertRaisesRegex(B.Stop, 'share the last four'):
            B.build(positions(self.d, rows=rows))


class Privacy(unittest.TestCase):
    def test_guard_fires_on_token_and_on_separated_digits(self):        # A4: falsify the guard itself
        with self.assertRaises(B.Stop):
            B.privacy_check(f'text {ACCT_B} text', {ACCT_B})
        with self.assertRaises(B.Stop):
            B.privacy_check('qty 5 777-123-456 more', {ACCT_A})
        B.privacy_check('account •3456, value $7,201.80, expiry 2026-12-18', {ACCT_A})

    def test_scrub_free_text_keeps_option_codes(self):                  # A4 neighbour
        s = B.free_text(f'TRANSFERRED FROM X12-345678 AND ({ACCT_A}) -KRE261218P60 12/18/2026 $1,234,567.00', set(), 'Action', 'row 1')
        self.assertEqual(s, 'TRANSFERRED FROM …5678 AND (…3456) -KRE261218P60 12/18/2026 $1,234,567.00')

    def test_file_name_is_masked(self):                                 # A4
        self.assertEqual(B.mask_name(f'History_for_Account_{ACCT_B}.csv'), 'History_for_Account_…9999.csv')

    def test_known_token_inside_a_longer_word_is_cut(self):             # A4: the shape rule alone would miss it
        s = B.free_text(f'TRANSFER REF:{ACCT_A}/CASH', {ACCT_A}, 'Action', 'row 1')
        self.assertEqual(s, 'TRANSFER REF:…3456/CASH')
        self.assertEqual(B.scrub_known(f'{ACCT_B}-KRE261218P60', {ACCT_B}), '…9999-KRE261218P60')

    def test_positions_file_named_with_the_number_is_masked_in_output(self):   # A4
        with tempfile.TemporaryDirectory() as d:
            text, _, _ = B.build(positions(d, name=f'Portfolio_Positions_{ACCT_A}_Dec-04-2026.csv'))
        self.assertIn('`Portfolio_Positions_…3456_Dec-04-2026.csv`', text)
        self.assertNotIn(ACCT_A, text)

    def test_last_line_of_defence_is_wired_into_build(self):            # A4: a masking bug must stop the run, not leak
        real = B.mask_name
        B.mask_name = lambda name: name
        self.addCleanup(setattr, B, 'mask_name', real)
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(B.Stop, 'privacy check'):
                B.build(positions(d, name=f'Portfolio_Positions_{ACCT_A}_Dec-04-2026.csv'))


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

    def test_ordinary_activity_masked_and_walked(self):                 # A4, A8
        text, bad, _ = B.build(positions(self.d), activity(self.d, self.rows))
        self.assertEqual(bad, [])
        self.assertIn('`History_for_Account_…3456.csv`, 3 rows.', text)
        self.assertIn('JOURNALED FROM …9999 (Cash)', text)
        self.assertIn('activity rows 3, of which 1 give no amount', text)
        self.assertIn('sum of amounts +$629.32', text)
        self.assertIn('2 of 2 pairs tie', text)
        self.assertIn('| -KRE261218P60 |', text)
        for secret in (ACCT_A, ACCT_B, '55559999'):
            self.assertNotIn(secret, text)

    def test_blank_amount_is_not_zero(self):                            # A8
        text, _, _ = B.build(positions(self.d), activity(self.d, self.rows))
        row3 = [l for l in text.splitlines() if l.startswith('| 3 | 12/01/2026')][0]
        self.assertIn('| not given | $500.00 | not given |', row3)

    def test_balance_break_is_listed(self):                             # A8
        self.rows[0] = self.rows[0].replace('1129.32', '1130.00')
        text, bad, _ = B.build(positions(self.d), activity(self.d, self.rows))
        self.assertEqual(bad, [])
        self.assertIn('1 of 2 pairs tie', text)
        self.assertIn('row 1 (12/03/2026): balance does not follow from the row below', text)

    def test_unknown_activity_header_stops(self):                       # A8
        with self.assertRaisesRegex(B.Stop, r"new \['Memo'\]"):
            B.build(positions(self.d), activity(self.d, [r + ',x' for r in self.rows], header=ACT_HEADER + ',Memo'))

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

    def test_two_activity_candidates_never_print_the_number(self):      # A4 + A7 overlap
        positions(self.d)
        activity(self.d, [])
        activity(self.d, [], name=f'History_for_Account_{ACCT_B}.csv')
        rc, msg = run_main('--dir', str(self.d), '--check')
        self.assertEqual(rc, 2)
        self.assertIn('History_for_Account_…9999.csv', msg)
        self.assertNotIn(ACCT_A, msg)
        self.assertNotIn(ACCT_B, msg)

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

    def test_b2_own_number_in_any_separator_form_stops(self):
        for form in ('777,123,456', '777  123  456', '777 123 456', '(777)123-456', '777.123.456', '77 71 23 45 6'):
            with self.subTest(form=form), tempfile.TemporaryDirectory() as d:
                rows = good_rows()
                rows[1] = rows[1].replace('SPDR GOLD', '"ACCT ' + form + '"')
                with self.assertRaisesRegex(B.Stop, 'privacy check|long number|plain ASCII'):
                    B.build(positions(d, rows=rows))
                with self.assertRaisesRegex(B.Stop, 'privacy check'):       # the last check alone, same form
                    B.privacy_check(f'| 2 | GLD | ACCT {form} | 18 |', {ACCT_A})

    def test_b2_own_number_split_by_tabs_stops_as_a_control_character(self):
        rows = good_rows()
        rows[1] = rows[1].replace('SPDR GOLD', 'ACCT 777\t123\t456')
        with self.assertRaisesRegex(B.Stop, 'control character'):
            B.build(positions(self.d, rows=rows))

    def test_b2_own_number_in_activity_text_with_commas_stops(self):
        rows = [f' 12/03/2026,Traditional IRA,{ACCT_A},"FEE FOR 777,123,456",AAPL,APPLE INC,Cash,,,,,,3.00,,']
        with self.assertRaisesRegex(B.Stop, 'long number'):
            B.build(positions(self.d), activity(self.d, rows))

    def test_b3_unknown_number_in_positions_text_cells_is_cut_or_stops(self):
        other = '888777666'
        rows = good_rows()
        rows[1] = rows[1].replace('SPDR GOLD', f'SPDR GOLD {other}')
        text, _, _ = B.build(positions(self.d, rows=rows))
        self.assertIn('SPDR GOLD …7666', text)
        self.assertNotIn(other, text)
        for column, value, why in (('Type', other, 'cell "Type" is not in the known shape'),
                                   ('Percent Of Account', other, 'cell "Percent Of Account" is not a percentage'),
                                   ('Total Gain/Loss Percent', other, 'cell "Total Gain/Loss Percent" is not a percentage')):
            with self.subTest(column=column), tempfile.TemporaryDirectory() as d:
                cols = list(B.POS_LAYOUTS[0])
                c = good_rows()[1].split(',')
                c[cols.index(column)] = value
                rows = good_rows()
                rows[1] = ','.join(c)
                with self.assertRaisesRegex(B.Stop, why):
                    B.build(positions(d, rows=rows))

    def test_b3_unknown_number_in_account_name_is_cut(self):
        text, _, _ = B.build(positions(self.d, rows=good_rows(ACCT_A, 'IRA 888777666')))
        self.assertIn('•3456 IRA …7666', text)
        self.assertNotIn('888777666', text)

    def test_b3_number_in_the_as_of_line_stops(self):
        with self.assertRaisesRegex(B.Stop, 'known shape'):
            B.build(positions(self.d, foot=['', '"Date downloaded Dec-04-2026 4:15 p.m ET 888777666"']))

    def test_b3_account_shaped_symbol_never_reaches_the_terminal(self):
        rows = good_rows()
        rows[1] = rows[1].replace(',GLD,', ',888777666,').replace('$7201.80', '$7201.81')
        positions(self.d, rows=rows)
        rc, msg = run_main('--dir', str(self.d), '--no-activity', '--check')
        self.assertEqual(rc, 2)
        self.assertIn('long run of digits', msg)
        self.assertNotIn('888777666', msg)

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

    def test_b3_iso_date_in_free_text_is_not_mangled(self):
        self.assertEqual(B.free_text('EXPIRED as of 2026-11-28 ref Z12-345678-1', set(), 'Action', 'row 1'),
                         'EXPIRED as of 2026-11-28 ref …6781')
        self.assertEqual(B.free_text('AS OF 12-18-2026 AND 12/18/26', set(), 'Action', 'row 1'), 'AS OF 12-18-2026 AND 12/18/26')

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

    def test_m1_two_names_for_one_account_stop(self):
        rows = good_rows()
        rows[2] = rows[2].replace('Traditional IRA', 'Roth IRA')
        with self.assertRaisesRegex(B.Stop, 'two account names'):
            B.build(positions(self.d, rows=rows))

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

    def test_r1_pipe_in_a_text_cell_stops(self):
        for text in ('NOTE 777|123|456 END', 'NOTE 777 | 123 | 456', 'A | B', 'TICK `X`'):
            with self.subTest(text=text), tempfile.TemporaryDirectory() as d:
                with self.assertRaisesRegex(B.Stop, 'outside the plain set'):
                    B.build(positions(d, rows=self.desc(text)))
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(B.Stop, 'outside the plain set'):
                B.build(positions(d, rows=good_rows(ACCT_B, 'Roth Z5555|9999')))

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

    def test_r3_ordinary_text_is_left_alone(self):
        for text in ('ISHARES 20+ YEAR TREASURY BOND ETF', 'AT&T INC COM', "MCDONALD'S CORP", 'PUT (KRE) DEC 18 26 $60 (100 SHS)',
                     'TRANSFER OF $12,500.00 ON 12/18/2026', 'S&P 500 INDEX 3X', 'CLASS A: 1,000 SHARES', 'FUND 2045',
                     'JAN 15 2027 $145 CALL', 'FEE $1,234,567.89 (Cash)'):
            with self.subTest(text=text):
                self.assertEqual(B.free_text(text, {ACCT_A}, 'Description', 'row 1'), text)

    def test_r3_long_numbers_that_are_not_accounts_stop_and_are_not_cut(self):
        self.assertEqual(B.free_text('CALL 1-800-555-0199', set(), 'Description', 'row 1'), 'CALL …0199')   # a lone word: cut, visibly
        for text in ('CALL 1 800 555 0199', 'FUND 2025-2026 2027', 'CUSIP 03783 3100 12', 'TOTAL 1,234,567', '$12345678'):
            with self.subTest(text=text):
                with self.assertRaisesRegex(B.Stop, 'long number'):
                    B.free_text(text, set(), 'Description', 'row 1')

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
