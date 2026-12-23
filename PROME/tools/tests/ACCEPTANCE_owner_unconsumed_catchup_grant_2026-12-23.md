# Acceptance: the boot backlog line cites the 11/27 catch-up grant and shows a dark desk whose mail is recent (DOCKET line 1824)

**Authority:** DOCKET line 1824 (registered 2026-12-22, found by the plan reader of WILL_QUEUE 953); Will's standing word of 2026-11-27 17:59 ET (`USER.md` § Desks do not stay dark) as written in `PROME/CLAUDE.md` § Dark-owner triage, branch 3. No authority moves: the charter already states the grant; this repair makes the gate's line agree with it. Conditions written 2026-12-23 13:15 ET (`date`), before the edit, by PROME prome-ebe (context 9a64adaf).

**The defect, in its own terms.** (1) The advice printed beside the line says an untyped backlog needs "Will's word"; since 11/27 a desk on the ACTIVE or TIER-2 table, dark a week or more with unread mail, gets ONE catch-up session without a further ask. (2) The line names a dark desk only when its mail is ALSO seven days old or more. Neither Will's words nor the charter states a mail-age test, so a desk dark a week or more holding only recent mail is invisible to the gate the grant is keyed on. Settled, not declared: such a desk is shown.

| # | Condition | Result |
|---|---|---|
| A1 | The advice no longer says "else Will's word". For other unread mail at an ACTIVE or TIER-2 desk dark seven days or more it states the grant with its limits: ONE catch-up session, no further ask, memory permitting, reported the same day under "Done without asking", only inside a PROME session Will started, never a retired or dormant seat; it names `PROME/CLAUDE.md` § Dark-owner triage as the rule's home | TESTED and read: advice text in `prome_gate.check_owner_unconsumed`; the reader captured it from the real gate function |
| A2 | The line still launches nothing by itself: the advice names the same-minute Desk-spawn preflight before any launch, and keeps the WQ-206 class (an ACTION item seven days old or more, drain CANDIDATE) and the WQ-221 class (a wait row) | TESTED and read: same text |
| A3 | An ACTIVE or TIER-2 desk dark seven days or more whose unread mail is ALL under seven days old is named on the line, in its own labelled segment, and the gate line does not read as passing | TESTED: `test_l1824_a3_…` (ALPHA dark 30d with 2-day and 6-day mail, DELTA dark exactly 7d); the reader ran the real gate function, which did not pass |
| A4 | A desk with mail seven days old or more reads exactly as before: same hit list, same order, same text; a desk in that list is not named a second time in the new segment | TESTED: `test_l1824_a4_…`; the other 14 tests pass with ONE fixture changed (`test_a15`, see below); old and new code print byte-identical lines on the live tree 2026-12-23 (ZHAO only) |
| A5 | A desk that is live (a self-commit inside seven days) is never named, whatever its mail | TESTED: `test_l1824_a5_a6_…` (dark 6d) and the unchanged `test_a9` |
| A6 | A SPECIAL or DORMANT desk holding only recent mail is not named and does not fail the line (the grant excludes those seats); its aged-mail count in the tail is unchanged | TESTED: `test_l1824_a5_a6_…` (SLEEPY, MANUAL, and OLDONE off the perimeter) |
| A7 | Missing information fails visible, never clean: an ACTIVE or TIER-2 desk holding only recent mail whose liveness cannot be read is listed as liveness UNKNOWN | TESTED: `test_l1824_a7_…` (no self-commit found, and a git error) |
| A8 | An item excluded by its own due date, a scaffold file, and an undated file are treated as before; none of them makes a desk "recent mail" | TESTED: `test_l1824_a8_…` |

**Neighbours considered:** ordinary (A4, A5) · overlap: one desk holding both aged and recent mail (A4, named once) · wrong owner: special and dormant seats (A6); a directory off the roster stays outside, unchanged · missing information (A7, A8) · concurrent activity N/A: the check reads files and git history and writes nothing; a desk that commits during the read is read as it stood at the git call.

**The one changed fixture.** `test_a15_clean_line_and_overflow` built a desk dark 30 days holding a 2-day-old item and expected a clean line. That is exactly the case A3 now names, so its desk is made live (dark 3 days); the clean-line assertion itself is unchanged.

**State:** IMPLEMENTED · TESTED · INDEPENDENTLY VERIFIED WITH NAMED RESIDUE (2026-12-23 13:19 ET, `date`). reads: 1.

## Independent read (Opus, read-only, ended about 13:19 ET 2026-12-23)
Ledger, copied whole: `PROME/reports/2026-12-23_owner-unconsumed-catchup/LEDGER_read1.md`. 0 wrong, 8 weak; A1 to A8 each VERIFIED by the reader's own runs. It ran the author's suite (20 tests, OK), 13 fixtures of its own (lane sub-directories, delivery-log date against file-name date, both seven-day boundaries, mixed undated, recent and due-excluded files, future dates, special, dormant and off-roster desks), the old code against the new on two fixtures and the live tree (byte-identical), and the real gate function with its recorder captured (recent-only did not pass, clean passed, live did not pass). It made six deliberate breaks in `inbox_census.py`; the author's suite caught five.

**Residue, NOT fixed (no edit after the read):**
1. The uncaught break: no test covers a special or dormant desk holding BOTH undated and recent mail, so removing the roster check at `if fresh and roster[desk] == ""` passes the suite. The code is right; the test is missing.
2. A desk holding both undated and recent mail is named twice: in the new segment and in the tail's undated list.
3. Each segment has its own cap of 8, so up to 16 desks can print; `render_owner_unconsumed`'s docstring still says "at most `shown` desks named".
4. The advice omits the charter's "trades and spend keep their own rails". The charter governs; the advice names its paragraph.
5. "Any other unread mail" does not carve out a Will RULING packet at a dark owner, which the charter puts in the WQ-206 drain class at any age. The line does not type RULING packets; PROME classifies at the charter.
6. An ACTION item under seven days old prints as plain recent mail, with no ACTION label.
7. WALTER's TERRY falsifier (`AGENTS/WALTER/design/BOARD_CONSUMPTION_SPEC.md` line 235, `ROUTING_CARVEOUTS.md` line 101) fires when this line names TERRY for an `action:` item unconsumed over 72 hours. TERRY can now also be named in the "mail under 7d only" segment for mail of any kind. The falsifier's own words still require the action item; WALTER is told.
8. `ACCEPTANCE_owner_unconsumed_boot_line_2026-11-16.md` condition A14 (the words "never an authorization") and the clean-line case of its A15 are SUPERSEDED by this file: the advice now says "this line itself launches nothing", and a dark desk holding only recent mail is no longer a clean line. That file is not edited.
9. The gate's pass expression is copied by hand into the test file's `gate_passes` helper; the suite never executes `check_owner_unconsumed`. The reader found the two expressions equal.
