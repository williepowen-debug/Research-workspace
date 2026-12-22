# WILL_QUEUE 953: RULED A, the two grants Will already gave go into PROME's charter

**RULED A.** Will, in PROME's chat (laptop), prompt-hook clock 10:12 ET Tue 2026-12-22, verbatim, the whole message: "953 A and 954 B". Recorded 2026-12-22 10:13 ET (`date`) by PROME prome-fc5 (context fc50c11d, laptop). What he was shown: queue row 953 and its card (`PROME/proposals/wq953-app-options.md`), PROME recommending A, in the 12/21 and 12/22 boot reports and again at 10:11 ET 12/22. Option A below is the ruled text. The sections below are the proposal as it stood at his word, unedited; the execution receipts are in § Execution at the foot. Row 954 has its own record, `PROME/proposals/2026-12-22_wq954-RULED.md`.

## The proposal as ruled on

**Written:** 2026-12-21 14:10 ET (`date`) by PROME prome-4f8 (resumed context 08f03a5a, desktop). **Status at writing: PROPOSAL, not ruled** (ruled A on 12/22, see the head of this file). Nothing in `PROME/CLAUDE.md` was edited before Will's word. Origin: DAEDALUS's spine sweep 6, finding S1 (`PROME/inbox/processed/2026-12-21_from-DAEDALUS_prome-sweep-6-no-urgent-own-rule-5.md`; reader record `AGENTS/DAEDALUS/runs/2026-12-21_PROME_SWEEP_06_READER.md`), carried from its sweep 5. DOCKET line 1800.

## The question

Two standing grants of Will's are logged in `PROME/AUTONOMY.md` and are missing from `PROME/CLAUDE.md`, the file that is in PROME's context at every boot. `PROME/AUTONOMY.md` line 76 says a behaviour-changing grant is logged there and mirrored in the charter. One of the two is also contradicted by the charter's present wording.

| Grant | Will's word | Where it lives now | What the charter says |
|---|---|---|---|
| A dark desk is caught up without a further ask | 2026-11-27 17:59 ET, verbatim in `USER.md` § Desks do not stay dark | `USER.md` (read at every boot); `PROME/AUTONOMY.md` change log, row of 2026-11-27 (logged late, 12/03) | Dark-owner triage, branch 3: "neither → normal inbox." That sends the case he widened back to the inbox |
| WALTER is started at a weekday boot when no WALTER window is live | 2026-11-17 18:16 ET, "agreed" (WQ-709) | `PROME/AUTONOMY.md` change log, row of 2026-11-17; the auto-loaded memory row `feedback_start_walter_at_weekday_boot` | Nothing |

## Option A (PROME recommends): two sentences in the charter

No authority moves: both grants are already his and already in use. The charter would say what he said.

**Edit 1, in § Ask First, the Dark-owner triage paragraph.** Replace

> ③ neither → normal inbox.

with

> ③ neither → normal inbox, except an ACTIVE desk the gate shows dark a week or more with unread mail: PROME gives it ONE catch-up session without a further ask, memory permitting, and reports it the same day under "Done without asking" (Will 2026-11-27, `USER.md` § Desks do not stay dark). Never a retired or dormant seat; trades and spend keep their own rails; only inside a PROME session Will has started.

**Edit 2, in § Ask First, a new paragraph after the Aged ACTION paragraph.**

> **WALTER at a weekday boot (WQ-709, Will 2026-11-17):** on a weekday, when no WALTER window is live at PROME's boot, PROME starts one and names it in the boot report under "Done without asking". Only inside a PROME session Will has started; WQ-388 (no unattended WALTER sweep) is unchanged.

**Invariants a reader checks:** no tier, cap, class C1 to C13 or other grant changes; the two sentences say no more than his words and the two `PROME/AUTONOMY.md` change-log rows say (one session, a week or more, unread mail, memory permitting, same-day report; weekdays only, boot only, no live WALTER window); retired and dormant seats stay excluded (`PROME/AUTONOMY.md` line 43); WQ-388 stays as it is.

**How it would be done on his yes:** one blind read of this text against his words before any edit (the plan read), one edit of `PROME/CLAUDE.md`, one blind read of the result. The same pass adds the `PROME/AUTONOMY.md` change-log row for WQ-799 A (CREED's ordinary launch class, DAEDALUS's finding S7) and corrects the two change-log rows that say the charter carries no line. Size: `python3 PROME/tools/measure.py PROME/CLAUDE.md` before and after.

## Option B: leave the charter alone

`USER.md` stays the only boot carrier of the 11/27 grant and the memory row stays the carrier of WQ-709. PROME records his word and amends `PROME/AUTONOMY.md` line 76 to say that a grant's boot carrier may be `USER.md` or the memory index, named in its change-log row. ⚠️ Branch 3 of the charter would still read "normal inbox", which is the opposite of his 11/27 word for a desk dark a week with unread mail; B leaves that contradiction standing unless he also allows the one-clause fix of edit 1.

## Earlier rulings checked

His 11/27 and 11/17 words (above). His two charter rulings since (the 12/04 trim; WQ-876 B on 12/09) did not touch either grant. Nothing found that declines a charter line for them.

## Execution

Written 2026-12-22 10:18 ET (`date`) by PROME prome-fc5 (context fc50c11d, laptop). Sizes and checksums: `python3 PROME/tools/measure.py PROME/CLAUDE.md PROME/AUTONOMY.md`; the edit itself: `git log -p -- PROME/CLAUDE.md`.

reads: 2 of 2 (two-read class: a plan read and a result read; the outer ceiling is three; no third read was earned, because the one fix after the result read is a statement of history in a log row and changes no rule's meaning).

| Step | What was done | Basis |
|---|---|---|
| Plan read | One independent reader (general-purpose, Opus), before any edit: 1 wrong, 13 weak, 24 confirmed. Its answer to "does Option A as drafted move any authority": YES, by narrowing, in one word of Edit 1; nothing widens; Edit 2 moves none | `PROME/proposals/2026-12-22_wq953-PLAN-READ-LEDGER.md` |
| The one wrong, fixed before the edit | "an ACTIVE desk" in Edit 1. Neither Will's 11/27 words nor the 11/27 log row says ACTIVE. In `PROME/ROSTER.md` ACTIVE is a table that leaves out the nine TIER-2 desks, and the charter's next paragraph uses "ACTIVE owner" for an owner that has committed recently. Read literally it would have sent a dark TIER-2 desk back to the normal inbox, though the grant covers it (PROME used it on GIBBS, a TIER-2 desk, on 12/22). Replaced with the reader's wording: "a desk on the ACTIVE or TIER-2 table of `PROME/ROSTER.md`". The rest of Edit 1 and all of Edit 2 are as drafted above | PROME checked the two table headings at `PROME/ROSTER.md` (`grep -n '^## ' PROME/ROSTER.md`) and the GIBBS catch-up at `PROME/state/ORCH_LOG.tsv` |
| ⚠️ What this means for the ruling | The text installed differs from the text Will ruled on by those words. It matches the card he was shown ("a desk dark a week or more with unread mail", "Retired and dormant seats stay excluded") and his 11/27 word. Told to Will in chat the same hour |
| The edit | ONE edit of `PROME/CLAUDE.md`: branch 3 of Dark-owner triage lengthened; one new paragraph, "WALTER at a weekday boot", after the Aged ACTION paragraph. No other sentence of the charter changed. `scripts/read_cap_check.py --agent PROME` rc 0 | `git log -p -- PROME/CLAUDE.md` |
| `PROME/AUTONOMY.md`, same pass | The 11/17 and 11/27 change-log rows no longer say the charter carries no line (each now names the 12/22 mirror). Two rows appended: 2026-12-01, WQ-799 A (CREED's ordinary launch class, logged late; DAEDALUS finding S7), and 2026-12-22, this mirror | `git log -p -- PROME/AUTONOMY.md` |
| Result read | One independent reader (general-purpose, Opus), on the uncommitted diff of both files: 1 wrong, 13 weak, 24 confirmed. Its two answers: the diff is limited to what is claimed, YES; the edit changes, adds or removes a rule or moves authority, NO. It found by full-history search that `PROME/CLAUDE.md` never named CREED | `PROME/proposals/2026-12-22_wq953-RESULT-READ-LEDGER.md` |
| The one wrong, fixed after the result read: UNREVIEWED | In the reworded 11/17 row of `PROME/AUTONOMY.md` PROME had written that the memory index row was "the only carrier at boot" until 12/22. False: `PROME/SCRATCH.md`, read whole at every boot, also carried the grant (PROME checked the line at HEAD and in the 11/24 version). Replaced with the reader's wording: "before that date the charter carried no line for it; the auto-loaded memory index row ... carried it at boot and stays." A statement of history, not a rule. No reader has seen this fix | `git log -p -- PROME/AUTONOMY.md` |
| No further edit of the charter | The result read forced none. `PROME/CLAUDE.md` was edited once | `git log --oneline -- PROME/CLAUDE.md` |

### Declared residue (2026-12-22): the plan read's thirteen weak flags, none fixed

Review budget: after a read, only a wrong is fixed. Each of these is listed, not repaired.

1. **"The gate shows" also requires the MAIL to be a week old.** The gate's line lists desks dark seven days or more that hold inbox items seven days old or more. A desk dark eight days with two-day-old mail is not on that line. Inherited from `USER.md` and the log row, not made by this edit.
2. **Will's words and PROME's reading are credited together.** `USER.md` marks the week, the mail and the memory test as "PROME's wording"; the charter clause credits the whole to "Will 2026-11-27" and points at that section.
3. **Edit 2 leaves out "Will can withdraw it by saying so".** True of any grant; it is in the log row.
4. **"ONE catch-up session"**: the sources say "a catch-up session"; the card he ruled on says "one". Per desk, not a fleet cap. It does not say whether a desk dark again later earns another.
5. **Placement inside branch 3.** The exception can be read as not reaching a desk triaged under branch 1 or 2 (branch 2 is a proposal for the full session). The reader suggested ending branch 3 at "normal inbox." and opening a new sentence with "Under any branch". Not done: it is a weak flag, and it would move further from the text Will ruled on.
6. **Boundary with Aged ACTION (WQ-206).** A dark desk with an aged action packet is drain-only; other unread mail earns a catch-up session. Both launch without asking; no winner is stated for a desk with both kinds, and "catch-up" is not defined against "drain-only".
7. **"WQ-184 remains the one wake mechanism"** now sits directly above a paragraph that adds a wake with no row. C8 and C9 already do the same.
8. **The Tier 3 line's list** of acts that report the same day (C6 wakes, a C8 session, a C9 commission) reads as closed and names neither new act. Each new sentence states its own reporting time. Not widened: Will ruled on two sentences.
9. **The one-undo guard.** The "Done without asking" paragraph speaks of thirteen kinds and a guard for all thirteen. The two new acts report under the same heading and are not C1 to C13. The log rows do not attach the guard; the charter now neither attaches nor denies it. PROME's reading, not Will's words: heading shared, guard not attached.
10. **The boot gate's own advice contradicts the 11/27 grant**, before and after this edit: `PROME/tools/prome_gate.py`, the dark-owner backlog line, says "a backlog fact, never a launch authorization ... else Will's word". Outside this edit; registered as DOCKET line 1824 (dated 2026-12-29).
11. **The proposal's invariant tested only "no more than his words"**, not "no less". The defect was on the "less" side.
12. **Holidays.** Edit 2 and the 11/17 log row say "on a weekday". The memory file `memory/auto/feedback_start_walter_at_weekday_boot.md` adds, in PROME's own words: "Weekends and holidays: no launch unless Will asks". The two carriers differ on a weekday holiday (Fri 2026-12-25, Fri 2027-01-01). Until Will says otherwise PROME keeps the narrower practice: no launch on a market holiday unless he asks. Told to Will in chat.
13. **The split of counterexample 2** (a desk with unread mail plus a new-direction item facing a live position): survives only if triage is per item. Same root as item 5.

### Declared residue (2026-12-22): the result read's weak flags not already listed above, none fixed

Eight of its thirteen weak flags repeat items 1, 3, 6, 7, 8, 9, 10 and 12 above. The five new ones:

14. **DAEDALUS is outside branch 3.** It is a SPECIAL seat that `PROME/ROSTER.md` calls spawnable by PROME or Will, and it sits on neither the ACTIVE nor the TIER-2 table. The reader did not count this as a narrowing: the gate stopped naming SPECIAL seats on 11/23, four days before the grant, so the grant's working text ("a desk the gate shows") never reached it. Will's own words carry no such limit. DAEDALUS stays launchable by its ROSTER row and by due rows.
15. **"The ACTIVE table"** is, in ROSTER, a section holding five tables. ROSTER's own notes and `PROME/tools/inbox_census.py` use the same phrase.
16. **`PROME/AUTONOMY.md` line 43** still says "an active desk", lower case, the word the charter text was corrected away from. Read with its own gloss (retired and dormant seats excluded) the two agree. Use the charter's phrase when that line is next edited.
17. **The charter's header stamp** still reads "Updated: 2026-12-09". Not edited: the result read may force one further edit of a canon file for a wrong only. The header also points at `git log -p -- PROME/CLAUDE.md`, which is current.
18. **The appended 2026-12-01 row (WQ-799)** leaves out the caveat its ruling record keeps attached: PROME did not find the original 6/27 reason for CREED's rule. The row links the record.

### States (2026-12-22, written 2026-12-22 10:22 ET)

IMPLEMENTED: the two charter sentences (one edit); the autonomy log's two reworded clauses and two appended rows. TESTED: `scripts/read_cap_check.py --agent PROME` rc 0; PROME's own before-and-after comparison. INDEPENDENTLY VERIFIED: the plan (before the edit) and the result, one read each; the result reader confirmed the diff is limited to what is claimed and that no rule changed. NOT independently verified: the one-clause fix to the 11/17 log row made after the result read. STILL UNRESOLVED: residue items 1 to 18; DOCKET line 1824 (the gate's advice line).
