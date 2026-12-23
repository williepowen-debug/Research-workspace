# Acceptance: the `ACTION <DESK>:` form in the fleet's one action test (`inbox_census.action_typed`)

**Written BEFORE any edit:** 2026-12-23 17:54 ET (`date`), PROME prome-ffc (context ffc895d1, laptop). **Authority:** the mail index is Will's approved build of 12/23 (`ACCEPTANCE_pmail_index_2026-12-23.md`); this is a repair inside it (class C11), asked for tonight by Will at 17:50 ET ("I want to work on these now"). DOCKET line 1855. Found by CATO (`AGENTS/CATO/runs/2026-12-23_1620_four-ideas-review.md`, PM-1).

**The defect, in its own terms.** The producers' ordinary request line is `ACTION <DESK>: <ask>` at the start of a line. `ACTION_FORMS` holds `**ACTION`, `ACTION:`, `## ACTION` and `## Requested action`, so a plain `ACTION PROME: …` line is not seen. Two real requests of 12/23 read as no action (CATO's two files). Consumers: `pmail.py --action` and the role word it prints; the owner-unconsumed boot line's aged-ACTION count (a candidate for a drain-only wake, never a wake by itself).

**Files the repair may change:** `PROME/tools/inbox_census.py` (the action test only), one new test file `PROME/tools/tests/test_action_forms.py`, and its report `PROME/tools/tests/REPORT_action_forms_2026-12-23.md`. Nothing else. `pmail.py` is not edited.

| # | Condition |
|---|---|
| L1 | A top-level packet whose first 4,000 bytes hold a line STARTING `ACTION <NAME>:` is ACTION for the inbox's desk when `<NAME>` is that desk and the rest of the line asks for something. Lists count when the desk is one of the names: `ACTION SAM, HAWK:`, `ACTION SAM and HAWK:`, `ACTION SAM / HAWK:`, `ACTION SAM, HAWK and VULCAN:` |
| L2 | The same line is NOT action for an inbox whose desk is not named, when every name on it is a known desk (a directory under `AGENTS/` that has an `inbox/`, or `PROME`). One packet copied to three inboxes is ACTION only where its line names the desk |
| L3 | Doubt counts. If no name on the line is a known desk (`ACTION REQUIRED:`, `ACTION OWED:`, `ACTION NEEDED BY FRIDAY:`), it is ACTION for the inbox's desk |
| L4 | The no-ask negatives stay negative in the new form: `ACTION PROME: none`, `ACTION BRENT: none owed`, `ACTION SAM: n/a`, `ACTION HAWK: no action`, `ACTION ZHAO: nothing.` |
| L5 | Nothing that reads ACTION today stops reading ACTION. The four existing forms (including `**ACTION <NAME>:**` whatever the name), Direct Messaging file names, lane files (`Role: ACTION`, front matter `action:`) and the delivery-log path behave exactly as before. The existing tests (`test_pmail.py`, `test_owner_unconsumed.py`, 28 tests) pass unchanged; none is edited, weakened or deleted |
| L6 | **A measured footprint, by a script that only reads the live tree** (kept as a function of the new test file or printed by a `--footprint` run; it writes nothing): the count of mail files whose label changes, by desk and by unfiled or filed; every UNFILED file that becomes ACTION, listed by path; proof that ZERO files go from ACTION to not-ACTION; and, per desk, the owner-unconsumed line's aged-ACTION count before and after. The numbers go in the report. PROME decides with them; the builder does not tune the rule to make them small |
| L7 | The form is matched only at the START of a line, as today. `> ACTION X:` (a quote), `- ACTION X:` (a bullet) and a mid-sentence "the ACTION PROME: line" are out of scope: each stays as it reads today and is listed in the report with a count on the live tree |
| L8 | Read-only as before: no command of either tool creates, changes or moves a file |

**Neighbours considered.** Ordinary: L1 · overlap: a file holding an existing form and the new form, and a list of names: L1, L5 · wrong owner: L2 · missing information: an unknown name (L3), and an empty rest (`ACTION PROME:` with the asks on the lines below: counts, as the existing forms do) · concurrent activity: N/A, the test is a pure function of one file's text and its inbox path; it holds no state and writes nothing (operation: `action_typed(text, desk, lane, name)`).

**Known asymmetry, declared, not to be fixed here:** `**ACTION PROME:**` in another desk's inbox still counts for that desk (L5 keeps today's behaviour), while the plain form obeys L2. Narrowing the bold form would un-count mail that counts today; that is a separate decision.

**Review:** a consequential repair (a shared contract, and an input to a boot line). ONE independent reader with counterexamples of its own before it is called fixed. reads: 0.

**State:** NOT IMPLEMENTED at the time of writing.
