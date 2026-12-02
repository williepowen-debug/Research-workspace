#!/usr/bin/env python3
"""Acceptance tests for the 2026-12-02 label fix in falsification_scan.py.

Four changes, each with a capable case (the alert still prints) and a clean case:
  A. month-name dates with a year are read ("November 29, 2026", "October19,2026")
  B. freshness words desks already write are labels (re-graded, graded, newest entry, restated,
     amended, reconciled, reviewed, re-checked, re-read)
  C. an in-STATUS rail takes the newest labelled claim on its own stamp line
  D. a bare M/D more than half a year ahead is read one year back

Every header string below is modelled on a real fleet header named in sweep runs #5 and #6
(runs/2026-10-30_FALSIFICATION_SWEEP_05.md, runs/2026-11-30_FALSIFICATION_SWEEP_06_READER.md).
The clock is pinned, so these tests do not change meaning as the calendar moves.
"""
import importlib.util
from datetime import date
from pathlib import Path
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('falsification_scan', HERE.parent/'falsification_scan.py')
fs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fs)


class Pinned(unittest.TestCase):
    NOW = date(2026, 12, 2)

    def setUp(self):
        self._today, self._agents = fs.TODAY, fs.AGENTS
        fs.TODAY = self.NOW

    def tearDown(self):
        fs.TODAY, fs.AGENTS = self._today, self._agents


class MonthNameDates(Pinned):
    def test_heading_with_month_name_is_read(self):
        self.assertEqual(fs.newest('## November 29, 2026 — v4.1.12: prediction failed'), date(2026, 11, 29))

    def test_glued_and_abbreviated_forms(self):
        self.assertEqual(fs.newest('X1 stays CLOSED at the October19,2026 owner return'), date(2026, 10, 19))
        self.assertEqual(fs.newest('logged Nov. 5 2026'), date(2026, 11, 5))
        self.assertEqual(fs.newest('logged Sept 3rd, 2026'), date(2026, 9, 3))

    def test_month_and_day_without_a_year_is_not_a_date(self):
        self.assertIsNone(fs.newest('Drill log current through the November 30 observation'))

    def test_month_and_year_without_a_day_is_not_a_date(self):
        self.assertIsNone(fs.newest('the May 2026 FOMC and the March 2027 print'))

    def test_future_month_name_date_is_excluded(self):
        self.assertIsNone(fs.newest('Next formal grade: February 20, 2027'))

    def test_impossible_day_is_skipped_not_raised(self):
        self.assertIsNone(fs.newest('February 31, 2026'))


class FreshnessLabels(Pinned):
    CASES = {
        '**Created:** 2026-08-28. **Last re-graded:** 2026-11-06 (HNS-07 graded MISS)': date(2026, 11, 6),
        '**Kill rail re-derived: 2026-09-29** · **Formally graded 2026-11-20 (0 of 5 killed)**': date(2026, 11, 20),
        '**Newest entry: 2026-10-30 post-close** (leg 4 read)': date(2026, 10, 30),
        '**Kill rail re-derived: 2026-10-21** — R0 premise restated 2026-11-19 per WQ-692': date(2026, 11, 19),
        '**Created 2026-08-17 · last amended 2026-09-25 (A1).**': date(2026, 9, 25),
        '**Built:** 2026-05-18. State navigation reconciled 2026-10-19T13:28:10-04:00': date(2026, 10, 19),
        'EXIT RULES — reviewed 2026-10-31; first written 2026-03-05': date(2026, 10, 31),
        'Kill rail re-derived: 2026-10-22. Re-checked 10/28: no carrier has landed': date(2026, 10, 28),
        '§5 re-read 11/6, no fire; built 2026-07-12': date(2026, 11, 6),
        '**Last re-graded:** November 6, 2026 (month-name date after a label)': date(2026, 11, 6),
    }

    def test_each_label_is_read_and_newest_labelled_date_wins(self):
        for text, want in self.CASES.items():
            with self.subTest(text=text):
                self.assertEqual(fs.labelled_stamp(text), want)

    def test_downgraded_and_upgraded_are_not_labels(self):
        self.assertIsNone(fs.labelled_stamp('Moody\'s downgraded 2026-11-20; S&P upgraded 2026-11-21'))

    def test_unlabelled_event_date_is_still_not_a_claim(self):
        self.assertIsNone(fs.labelled_stamp('Kill if June CPI (2026-07-14) core prints hot'))

    def test_label_does_not_reach_a_date_more_than_40_characters_away(self):
        self.assertIsNone(fs.labelled_stamp('reviewed ' + 'x' * 45 + ' 2026-11-20'))

    def test_label_does_not_reach_across_a_line_break(self):
        self.assertIsNone(fs.labelled_stamp('Last re-graded:\n2026-11-20'))

    def test_future_labelled_date_is_excluded(self):
        self.assertIsNone(fs.labelled_stamp('to be reviewed 2027-02-20'))


class YearTurn(Pinned):
    def test_bare_date_weeks_ahead_stays_excluded(self):
        self.assertEqual(fs.dates_in('J2 re-dated to 12/14'), [])

    def test_bare_date_in_january_reads_last_december(self):
        fs.TODAY = date(2027, 1, 5)
        self.assertEqual(fs.dates_in('re-checked 12/28'), [date(2026, 12, 28)])
        self.assertEqual(fs.dates_in('refreshed 1/3'), [date(2027, 1, 3)])

    def test_explicit_future_year_is_never_rolled_back(self):
        fs.TODAY = date(2027, 1, 5)
        self.assertEqual(fs.dates_in('next grade 12/28/2027'), [])

    def test_bare_date_earlier_this_year_is_unchanged(self):
        self.assertEqual(fs.dates_in('(7/17)'), [date(2026, 7, 17)])


def status(rail_lines, updated='2026-11-30'):
    lines = ['# X STATUS', '', f'**Last Updated: {updated}**', ''] + ['filler'] * 20
    lines += ['## EXIT RULES'] + rail_lines + ['| rule | state |']
    return '\n'.join(lines) + '\n'


class StatusRailStampLine(Pinned):
    def rails(self, rail_lines, updated='2026-11-30'):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d/'STATUS.md').write_text(status(rail_lines, updated))
            return fs.status_rails('X', 'ACTIVE', d, fs.status_date(d), None, False)

    def test_clean_later_claim_on_the_stamp_line_reads_current_and_prints_both_dates(self):
        rows = self.rails(['**Kill rail re-derived: 2026-08-07.** *(Levels refreshed 2026-11-30 to the '
                           '11/27 closes; no leg was re-derived, so the stamp is not restamped.)*'])
        self.assertEqual([r['verdict'] for r in rows], ['CURRENT'])
        self.assertEqual(rows[0]['stamp'], date(2026, 11, 30))
        self.assertIn('2026-08-07', rows[0]['why'])
        self.assertIn('2026-11-30', rows[0]['why'])

    def test_capable_old_later_claim_still_flags_on_the_later_date(self):
        rows = self.rails(['*Kill rail re-derived: 2026-10-22 (against the Q3 grades). '
                           'Re-checked 10/28: no carrier has landed since.*'])
        self.assertEqual([r['verdict'] for r in rows], ['STALE-FLAGGED'])
        self.assertEqual(rows[0]['stamp'], date(2026, 10, 28))
        self.assertEqual(rows[0]['age'], 33)

    def test_capable_claim_on_another_line_does_not_rescue_the_rail(self):
        rows = self.rails(['**Kill rail re-derived: 2026-10-22** (prior text in git log).',
                           '', '| Rule | State (dated per cell; refreshed 2026-11-28) |'])
        self.assertEqual([r['verdict'] for r in rows], ['STALE-FLAGGED'])
        self.assertEqual(rows[0]['stamp'], date(2026, 10, 22))
        self.assertEqual(rows[0]['age'], 39)

    def test_older_labelled_date_on_the_line_never_moves_the_stamp_back(self):
        rows = self.rails(['**Kill rail re-derived: 2026-11-20** (first built 2026-03-05)'])
        self.assertEqual(rows[0]['stamp'], date(2026, 11, 20))
        self.assertNotIn('later labelled claim', rows[0]['why'])


class EndToEnd(Pinned):
    """scan_agent over a temporary desk: the verdict line, not only the helper."""

    def scan(self, files, updated='2026-11-30'):
        with tempfile.TemporaryDirectory() as tmp:
            fs.AGENTS = Path(tmp)
            d = Path(tmp)/'X'
            (d/'thesis').mkdir(parents=True)
            (d/'STATUS.md').write_text(f'# X STATUS\n\n**Last Updated: {updated}**\n')
            for rel, text in files.items():
                (d/rel).write_text(text)
            rows, _ = fs.scan_agent('X', 'ACTIVE')
            return {r['surface']: r for r in rows}

    def test_capable_state_surface_flags_on_its_real_claim_not_its_birth_date(self):
        rows = self.scan({'thesis/KILL_TREE.md':
                          '# X — KILL TREE\n**Created:** 2026-08-28. **Last re-graded:** 2026-11-06 (X-07 MISS).\n'})
        r = rows['thesis/KILL_TREE.md']
        self.assertEqual((r['verdict'], r['stamp'], r['age']), ('STALE-FLAGGED', date(2026, 11, 6), 24))
        self.assertNotIn('INFERRED', r['why'])

    def test_clean_state_surface_reads_current_on_a_grade_date(self):
        rows = self.scan({'thesis/KILL_TREE.md':
                          '# X — KILL RAIL\n**Created 2026-09-29** · **Formally graded 2026-11-20 (0 of 5 killed)**\n'})
        r = rows['thesis/KILL_TREE.md']
        self.assertEqual((r['verdict'], r['stamp'], r['age']), ('CURRENT', date(2026, 11, 20), 10))

    def test_clean_changelog_with_month_name_headings_reads_its_newest_entry(self):
        log = ('# X — Thesis Changelog\n\n## November 29, 2026 — v4.1.12: call failed\ntext\n\n'
               '## 2026-09-17 — v4.1.2: older entry in ISO form\ntext\n')
        r = self.scan({'thesis/CHANGELOG.md': log})['thesis/CHANGELOG.md']
        self.assertEqual((r['verdict'], r['stamp']), ('CURRENT', date(2026, 11, 29)))

    def test_capable_changelog_with_month_name_headings_still_flags_when_old(self):
        log = ('# X — Thesis Changelog\n\n## October 30, 2026 — v4.1.9: entry\ntext mentions 2026-11-28\n')
        r = self.scan({'thesis/CHANGELOG.md': log})['thesis/CHANGELOG.md']
        self.assertEqual((r['verdict'], r['stamp'], r['age']), ('STALE-FLAGGED', date(2026, 10, 30), 31))


class IndependentReadFindings(Pinned):
    """Counterexamples from the 2026-12-02 independent read (F1 to F6). The dangerous direction is
    a stale surface read as fresh; every F1 line below read CURRENT before the fix round."""

    F1_LINES = [
        'K1 HY OAS curve inversion since 2026-11-20',
        'K2 rerun 11/28 pending',
        'reviewed vs CPI 11/13 print',
        'K3: Company restated Q3 on 2026-11-24',
        'K4 fires if spread > 400 as of any close after 11/25',
        'Levels refreshed for the 11/28 expiry',
    ]

    def rail(self, rest, updated='2026-12-01'):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d/'STATUS.md').write_text(status([f'Kill rail re-derived: 2026-08-07. {rest}'], updated))
            return fs.status_rails('X', 'ACTIVE', d, fs.status_date(d), None, False)[0]

    def test_f1_event_dates_on_the_stamp_line_do_not_rescue_a_stale_rail(self):
        for rest in self.F1_LINES:
            with self.subTest(rest=rest):
                r = self.rail(rest)
                self.assertEqual((r['verdict'], r['stamp'], r['age']), ('STALE-FLAGGED', date(2026, 8, 7), 116))

    def test_f1_year_turn_expiry_on_the_stamp_line_does_not_rescue(self):
        fs.TODAY = date(2027, 1, 6)
        r = self.rail('Levels refreshed for the 12/18 LEAP expiry', updated='2027-01-05')
        self.assertEqual((r['verdict'], r['stamp']), ('STALE-FLAGGED', date(2026, 8, 7)))

    def test_f1_claim_written_before_the_stamp_is_not_taken(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d/'STATUS.md').write_text(status(['Levels refreshed 2026-11-30. Kill rail re-derived: 2026-08-07.'], '2026-12-01'))
            r = fs.status_rails('X', 'ACTIVE', d, fs.status_date(d), None, False)[0]
        self.assertEqual((r['verdict'], r['stamp']), ('STALE-FLAGGED', date(2026, 8, 7)))

    def test_f2_verdict_text_does_not_assert_what_the_code_cannot_know(self):
        r = self.rail('(Levels refreshed 2026-11-30 to the 11/27 closes.)')
        self.assertEqual(r['verdict'], 'CURRENT')
        self.assertIn('NOT verified', r['why'])
        self.assertNotIn('cells kept current', r['why'])

    def test_f3_event_uses_of_the_new_words_are_not_labels(self):
        for text in ['Company restated Q2 financials on 2026-11-14',
                     'Rating reviewed by S&P 2026-11-18',
                     'Position reconciled with broker 2026-11-30 (FORGE)',
                     'reviewed. The election (November 3, 2026) changed',
                     'graded the 2026-11-14 predictions HIT']:
            with self.subTest(text=text):
                self.assertIsNone(fs.labelled_stamp(text))

    def test_f3_known_limit_an_event_in_exact_label_form_still_reads(self):
        # Stated limit, kept visible: the form cannot tell this event from WATT's "last amended <date>".
        self.assertEqual(fs.labelled_stamp('Credit agreement amended 2026-11-20'), date(2026, 11, 20))

    def test_f4_hyphenated_prefixes_are_not_labels(self):
        for text in ['de-graded 11/29', 'self-reviewed 2026-11-25', 'non-reconciled 11/30']:
            with self.subTest(text=text):
                self.assertIsNone(fs.labelled_stamp(text))

    def test_f5_an_ordinary_word_starting_like_a_month_does_not_swallow_the_real_date(self):
        self.assertEqual(fs.labelled_stamp('Updated per Decision 3 2026-11-30'), date(2026, 11, 30))
        self.assertEqual(fs.labelled_stamp('Updated: Market 5, 2026 then 2026-11-30'), date(2026, 11, 30))

    def test_older_label_group_reads_a_month_name_date(self):
        self.assertEqual(fs.labelled_stamp('**Last updated November 29, 2026**'), date(2026, 11, 29))

    def test_d_boundary_is_183_days(self):
        fs.TODAY = date(2027, 1, 5)
        self.assertEqual(fs.dates_in('7/7'), [])                      # 183 days ahead: a real future date
        self.assertEqual(fs.dates_in('7/8'), [date(2026, 7, 8)])      # 184 days ahead: last year

    def test_d_year_hint_is_never_rolled_back(self):
        fs.TODAY = date(2027, 1, 5)
        self.assertEqual(fs.dates_in('12/28', year_hint=2027), [])


class FollowUpReadFindings(Pinned):
    """Counterexamples from the follow-up read of the fix round (N1 to N4), the reader's own strings."""

    rail = IndependentReadFindings.rail

    def test_n1_scheduled_or_negated_claims_on_a_rail_line_do_not_rescue(self):
        for rest in ['Levels to be refreshed 11/30 (owed, not done)',
                     'Next reviewed: 2026-11-25 per DOCKET',
                     'Not re-checked 2026-11-20 — skipped for CPI',
                     'K2 fires unless FRED series refreshed 11/25 > 400',
                     'Levels will be refreshed 2026-11-30',
                     'Re-check pending; if reviewed 11/29 then restamp']:
            with self.subTest(rest=rest):
                r = self.rail(rest)
                self.assertEqual((r['verdict'], r['stamp']), ('STALE-FLAGGED', date(2026, 8, 7)))

    def test_n1_scheduled_or_negated_claims_in_a_header_are_not_labels(self):
        for text in ['Next to be reviewed 2026-11-30 (not yet done)',
                     'Due to be re-graded: 11/30',
                     'Not reviewed 2026-11-20 — skipped',
                     'Never reconciled 2026-11-20']:
            with self.subTest(text=text):
                self.assertIsNone(fs.labelled_stamp(text))

    def test_n1_a_negation_in_an_earlier_sentence_does_not_cancel_a_real_claim(self):
        # MIDAS's live line has "not restamped" elsewhere on it; WAL's has "no state changed".
        r = self.rail('Legs not re-derived. Levels refreshed 2026-11-30 to the 11/27 closes.')
        self.assertEqual((r['verdict'], r['stamp']), ('CURRENT', date(2026, 11, 30)))
        self.assertEqual(fs.labelled_stamp('No kill fired (not close). Re-checked 11/28: no change'),
                         date(2026, 11, 28))

    def test_n3_counts_written_like_dates_are_not_dates(self):
        r = self.rail('reviewed: 11/12 legs intact')
        self.assertEqual((r['verdict'], r['stamp']), ('STALE-FLAGGED', date(2026, 8, 7)))
        for text in ['Graded 11/14 predictions HIT', 'graded: 9/10 correct', 're-checked 3/4 legs']:
            with self.subTest(text=text):
                self.assertIsNone(fs.labelled_stamp(text))

    def test_n3_a_bare_month_day_followed_by_punctuation_is_still_a_date(self):
        self.assertEqual(fs.labelled_stamp('Re-checked 10/28: no carrier has landed'), date(2026, 10, 28))
        self.assertEqual(fs.labelled_stamp('*(reviewed 11/28)*'), date(2026, 11, 28))

    def test_n4_markdown_italics_do_not_block_a_label(self):
        self.assertEqual(fs.labelled_stamp('_reviewed 2026-11-20_'), date(2026, 11, 20))

    def test_n2_known_limit_one_leg_dates_the_whole_rail(self):
        # Stated limit, kept visible: the scanner cannot tell a one-leg claim from a whole-rail one.
        r = self.rail('K1 last reviewed 2026-08-07; K3 re-graded 11/28 (FIRED); K2, K4 not reviewed')
        self.assertEqual((r['verdict'], r['stamp']), ('CURRENT', date(2026, 11, 28)))
        self.assertIn('NOT verified', r['why'])


if __name__ == '__main__':
    unittest.main()
