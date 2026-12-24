"""spawn_list coverage(): an old COVERED annotation in a row's history must not hide a due row.
Acceptance: ACCEPTANCE_spawn_list_covered_history_2026-12-23.md (condition numbers are in the test names).
Run:       .venv/bin/python -W error::ResourceWarning -m unittest PROME/tools/tests/test_spawn_list_covered_history.py
Footprint: .venv/bin/python PROME/tools/tests/test_spawn_list_covered_history.py --footprint DOCKET_FILE YYYY-MM-DD
           (read-only; prints the PENDING-class rows whose suppressed flag differs between the old and new predicate)
Every fixture is a frozen string; no test reads the live ledger."""
import datetime as dt, inspect, pathlib, re, sys, unittest

REAL = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REAL / "PROME" / "tools"))
import spawn_list as S  # noqa: E402

NOV17 = dt.date(2026, 11, 17)
TODAY = dt.date(2026, 12, 23)

# Frozen from `git show 98432ea2b2:PROME/DOCKET.tsv` line 554, state cell: the lead and every marker up to and past the
# annotation; "[...]" marks prose cut out.
L554 = ("PENDING — next weekly wake 2026-11-17 (+7d under this row). November 10 wake RESOLVED 2026-11-10 11:21 ET (prome-07): "
        "M-01, M-05 and M-04 numbers WITHDRAWN, no successor; [...] (NEXUS 5fbaf8fc83; packet PROME/inbox/processed/"
        "2026-11-10_from-NEXUS_due-rows-L575-L572-L554.md) · prior: PENDING · COVERED — next weekly wake 2026-11-10 (+7d under "
        "this row). November 3 wake RESOLVED-LATE on November 4: [...] Receipt PROME/reports/2026-11-04_NEXUS-catchup-consumed.md "
        "· Prior dated state: PENDING · COVERED: NEXUS holds its weekly wake at its next authorized session; no spawn under "
        "Will's 2026-11-03 instruction · prior: PENDING — RE-DATED 2026-10-27 → 2026-11-03 in place (recurring rule)")
# Frozen from PROME/DOCKET.tsv at 3552cb66c6: line 143 whole; lines 140 and 198 with prose cut at "[...]".
L143 = ("PENDING — next quarterly run; first run DONE 2026-11-07 10:0x ET prome-bf: RemoteTrigger list shows 4 live routines, "
        "all BRENT, all enabled, crons and model match AGENTS/BRENT/SCHEDULED_RUNS.md, each live prompt equals its saved "
        "after_*.txt apart from a final newline, no hardcoded thresholds, the only AGENTS/PROME/ mentions are prohibitions, no "
        "VULCAN routine armed. Last runs: Thu 11/5 and Fri 11/6 SUCCEEDED; Mon 11/2 and Wed 11/4 FAILED on usage limit, already "
        "recorded in the registry; Mon 11/9 09:45 ET is the first Monday test since · was: PENDING · COVERED: next PROME process "
        "session; not run 2026-11-03 under Will's boot/report-only scope")
_RESTORED = ("PENDING · ⛔ **STATE TOKEN RESTORED 2026-09-19 12:5x — PROME COINED AN UNREGISTERED TOKEN AND BURIED THREE ROWS "
             "WITH IT.** This morning PROME re-keyed these rows DATE→CONDITION and led the cell with `RE-KEYED`. "
             "**`scripts/docket_view.py:110` treats only PENDING · ★ · RE-DATED · SLID as live; everything else is TERMINAL — so "
             "`RE-KEYED` silently retired three live obligations.** [...] it caught three more the author believed were fine.** "
             "ORIGINAL CELL FOLLOWS VERBATIM: RE-KEYED DATE->CONDITION 2026-09-19 by PROME (registrar), EXECUTING THE OWNER'S OWN "
             "RECORDED DISPOSITION")
L140 = (_RESTORED + ", not overriding it: this row's state already said PUBLICATION-EVENT WAIT [...] so a past date made it read "
        "OVERDUE every boot while nothing was late and no desk could act. [...] nothing about the substance, the owner or the "
        "trigger has changed. PRIOR STATE, verbatim: PENDING — COVERED:BRENT publication-event wait; calendar spawn suppressed. "
        "PUBLICATION-EVENT WAIT; reconciled 2026-09-14 from BRENT's owner recommendation.")
L198 = (_RESTORED + ": the state already said ACCESS-BLOCKED publication wait, 'UNBLOCK only when PortWatch publishes the "
        "required August 31-September 1 rows. No calendar retry or next-boot re-query', [...] ⚠️ FLAGGED TO BRENT AND REVERSIBLE "
        "ON ITS WORD. PRIOR STATE, verbatim: PENDING — COVERED:BRENT access-blocked publication wait; calendar spawn suppressed. "
        "ACCESS-BLOCKED; reconciled 2026-09-14 from BRENT's owner recommendation.")

COV = "COVERED: BOND holds the standing carrier"
SELF = "COVERED: PROME spawns it at the next boot"
LAPSED = "COVERED: YURI holds the window until 2026-12-01"


def old_coverage(state_cell, notes_cell, today):
    """Private copy of coverage() as it stood at 3552cb66c6, for comparison only."""
    s = state_cell + " " + notes_cell
    m = S._COV_FORM.search(s)
    if not m:
        return (False, "NOT-AN-ANNOTATION", "") if re.search(r"covered", s, re.I) else (False, "", "")
    rest = s[m.start():]
    cut = re.search(r"\s·\s|\|", rest)
    clause = rest[:cut.start()] if cut else rest
    pre = s[max(0, m.start() - 12):m.start() + 8]
    if S._COV_NEG.search(pre) or S._COV_NEG.search(clause[:12]):
        return False, "NEGATED", clause
    if S._COV_SELF.search(S._COV_STAMP.sub(" ", clause)):
        return False, "SELF-SLATE", clause
    pd = S._promise_dates(clause, today)
    if pd and max(pd) < today:
        return False, f"LAPSED {max(pd).isoformat()}", clause
    return True, "COVERED", clause


def footprint(text, today):
    """(PENDING rows read, [(line, due, owner, direction, new reason, clause)], suppressed old, new, new via notes)."""
    n = old_n = new_n = notes_n = 0
    changes = []
    for ln, raw in enumerate(text.split("\n"), 1):
        c = raw.split("\t")
        if not raw or raw.startswith("#") or len(c) < 4 or S.state_kind(c[3]) != "PENDING":
            continue
        n += 1
        notes = c[5] if len(c) > 5 else ""
        old, new = old_coverage(c[3], notes, today), S.coverage(c[3], notes, today)
        old_n += old[0]
        new_n += new[0]
        notes_n += bool(new[0] and S._COV_FORM.search(c[3] + " " + notes).start() >= len(c[3]))
        if old[0] != new[0]:
            changes.append((ln, c[0], S.owner_token(c[2]), "UN-HIDDEN" if old[0] else "NEWLY HIDDEN", new[1], new[2][:80]))
    return n, changes, old_n, new_n, notes_n


class H1_defect(unittest.TestCase):
    def test_h1_nov17_miss_and_line_143_are_shown(self):
        for cell, day in ((L554, NOV17), (L143, TODAY)):
            self.assertTrue(old_coverage(cell, "", day)[0], "the fixture must reproduce the defect")
            self.assertEqual(S.coverage(cell, "", day)[:2], (False, "HISTORY"))


class H2_current_kept(unittest.TestCase):
    def test_h2_four_outcomes_with_history_behind(self):
        for tail in ("", " · was: PENDING — registered", " · prior: PENDING · " + COV):
            for clause, want in ((COV, (True, "COVERED")), ("NOT " + COV, (False, "NEGATED")),
                                 (SELF, (False, "SELF-SLATE")), (LAPSED, (False, "LAPSED 2026-12-01"))):
                cell = "PENDING · read 1 consumed 12/20 16:24 ET · " + clause + tail
                self.assertEqual(S.coverage(cell, "", TODAY)[:2], want, cell)

    def test_h2_lines_140_and_198_stay_suppressed(self):
        for cell in (L140, L198):
            self.assertEqual(S.coverage(cell, "", TODAY)[:2], (True, "COVERED"))


class H3_both_present(unittest.TestCase):
    def test_h3_current_decides(self):
        for now, then, want in ((SELF, COV, (False, "SELF-SLATE")), (COV, SELF, (True, "COVERED")),
                                (LAPSED, COV, (False, "LAPSED 2026-12-01"))):
            for mark in ("was", "prior"):
                self.assertEqual(S.coverage(f"PENDING · {now} · {mark}: PENDING · {then}", "", TODAY)[:2], want)


class H5_only_unhides(unittest.TestCase):
    def test_h5_never_hides_what_was_shown(self):
        parts = (COV, SELF, LAPSED, "NOT " + COV, "read done", "")
        for a in parts:
            for b in parts:
                for notes in parts:
                    for mark in ("was: PENDING", "Prior: PENDING", "note"):
                        cell = f"PENDING · {a} · {mark} · {b}"
                        if S.coverage(cell, notes, TODAY)[0]:
                            self.assertTrue(old_coverage(cell, notes, TODAY)[0], (cell, notes))

    def test_h5_footprint_lists_the_change_and_its_direction(self):
        rows = [("2027-02-03", "x", "PROME", L143, "", ""), ("on-pub", "x", "BRENT", L140, "", ""),
                ("2026-12-23", "x", "BOND", "PENDING — open", "", COV), ("2026-12-23", "x", "BOND", "RESOLVED · was: PENDING · " + COV, "", "")]
        n, changes, old_n, new_n, notes_n = footprint("\n".join("\t".join(r) for r in rows), TODAY)
        self.assertEqual((n, old_n, new_n, notes_n), (3, 3, 2, 1))
        self.assertEqual([(c[0], c[3]) for c in changes], [(1, "UN-HIDDEN")])


class H6_four_literal_markers(unittest.TestCase):
    def test_h6_each_marker_any_case_optional_space(self):
        for word in ("was", "prior", "history", "superseded"):
            for mark in (word + ":", word.upper() + ":", word.capitalize() + " :"):
                for lead in ("· ", ""):
                    cell = f"PENDING — now open {lead}{mark} PENDING · {COV}"
                    self.assertEqual(S.coverage(cell, "", TODAY)[:2], (False, "HISTORY"), cell)

    def test_h6_measured_ledger_forms_added_by_prome(self):
        # PROME, after the build and before the read: the ledger also writes Earlier:, prior state:, prior cell:, earlier state:, prior status:
        for mark in ("Earlier", "earlier", "prior state", "Prior cell", "Earlier state", "prior status"):
            with self.subTest(mark=mark):
                self.assertEqual(S.coverage(f"PENDING — now open · {mark}: PENDING · {COV}", "", TODAY)[:2], (False, "HISTORY"))
        for mark in ("it stood", "dated state", "before that"):   # declared limit: not read
            with self.subTest(mark=mark):
                self.assertEqual(S.coverage(f"PENDING — now open · {mark}: PENDING · {COV}", "", TODAY)[:2], (True, "COVERED"))

    def test_h6_marker_inside_prose_is_shown(self):
        self.assertEqual(S.coverage(f"PENDING — the note says prior: none on file · {COV}", "", TODAY)[:2], (False, "HISTORY"))

    def test_h6_declared_limit_unfamiliar_marker_still_suppresses(self):
        self.assertEqual(S.coverage(f"PENDING — now open · formerly: PENDING · {COV}", "", TODAY)[:2], (True, "COVERED"))

    def test_h6_prior_state_verbatim_is_not_a_marker(self):
        self.assertEqual(S.coverage(f"PENDING — restored. PRIOR STATE, verbatim: PENDING — {COV}", "", TODAY)[:2], (True, "COVERED"))

    def test_h6_marker_word_without_colon_or_inside_a_word_is_not_a_marker(self):
        for prose in ("the read was late", "prior to the print", "prehistory: none"):
            self.assertEqual(S.coverage(f"PENDING — {prose} · {COV}", "", TODAY)[:2], (True, "COVERED"), prose)


class H7_contract(unittest.TestCase):
    def test_h7_signature_and_shapes(self):
        self.assertEqual(str(inspect.signature(S.covered)).split(" ->")[0].replace("'", ""), "(state_cell: str, notes_cell: str, today=None)")
        self.assertIs(S.covered("PENDING · was: PENDING · " + COV, "", TODAY), False)
        got = S.coverage(L143, "", TODAY)
        self.assertEqual(len(got), 3)
        self.assertTrue(got[2].startswith("COVERED: next PROME process session"))

    def test_h7_consumers_show_the_row(self):
        text = "\t".join(("2026-11-17", "weekly wake", "NEXUS", L554, "", ""))
        self.assertEqual(S.covered_rows(text, NOV17, 0), [])
        rec = S.open_records(text, NOV17)[0]
        self.assertEqual(tuple(rec), S.OPEN_FIELDS)
        self.assertIs(rec["spawn_suppressed"], False)

        class Live:
            def last_self_commit(self, owner):
                return ("2026-11-10", "sha", "subject")
        orig = S.classify
        S.classify = lambda *a: (0, "DARK", "stub")
        try:
            rows = S.collect(text, "", NOV17, 0, Live())
        finally:
            S.classify = orig
        self.assertEqual([r.key for r in rows], ["D:L1"])


class H8_notes_unchanged(unittest.TestCase):
    def test_h8_notes_annotation_reads_as_before(self):
        for state in ("PENDING — open", "PENDING — open · was: PENDING — registered"):
            for notes in (COV, SELF, LAPSED, "NOT " + COV, "registered. Prior: " + COV):
                self.assertEqual(S.coverage(state, notes, TODAY), old_coverage(state, notes, TODAY), (state, notes))

    def test_h8_history_annotation_does_not_fall_through_to_notes(self):
        # as before, a notes annotation is not consulted when the state cell holds one; falling through could newly hide a row
        self.assertEqual(S.coverage("PENDING — open · was: PENDING · " + COV, COV, TODAY)[:2], (False, "HISTORY"))


class Neighbours(unittest.TestCase):
    def test_ordinary_and_marker_word_after_the_annotation(self):
        for cell in ("PENDING · " + COV, "PENDING · COVERED: owner read registered; the earlier read was: late"):
            self.assertEqual(S.coverage(cell, "", TODAY)[:2], (True, "COVERED"))

    def test_missing_information(self):
        for cell in ("was: PENDING · " + COV, "Prior: " + COV, "· prior: " + COV, "PENDING · was:", "was:", "prior", ""):
            self.assertFalse(S.coverage(cell, "", TODAY)[0], cell)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--footprint"]:
        path, day = sys.argv[2], dt.date.fromisoformat(sys.argv[3])
        n, changes, old_n, new_n, notes_n = footprint(pathlib.Path(path).read_text(encoding="utf-8"), day)
        print(f"footprint {pathlib.Path(path).name} as of {day}: {n} PENDING-class rows; suppressed old {old_n}, new {new_n}; "
              f"changed {len(changes)}; suppressed through a notes-cell annotation {notes_n}")
        for ln, due, owner, way, reason, clause in changes:
            print(f"  L{ln} | {due} | {owner} | {way} | {reason} | {clause}")
        sys.exit(0)
    unittest.main()
