# NOW-page rotation, second leg — PLAN (2026-12-08, context d963e778, desktop)

Written 2026-12-08 12:01 ET (clock read in the same command). Subject: `PROME/SCRATCH.md` at HEAD. Row: DOCKET line 1510. reads: 0 at writing; one plan read, one result read (`PROME/CLAUDE.md` § Review budget). Sizes and crc figures below are `PROME/tools/measure.py` output on each line's bytes with its newline (crc32-no-final-nl).

## What moves out, verbatim
Ten whole lines go to a new file `PROME/archive/SCRATCH_ROTATED_2026-12-08.md`, each between BEGIN/END markers. Nothing inside a moved line is edited. Bytes moved by the table: 13773.

| Block | Old line | Bytes | crc32-no-final-nl | First words | Why it can leave |
|---|---|---|---|---|---|
| 1 | 4 | 919 | 1839192253 | **Previous session (a record, not liveness):** context `cca483 | session header, laptop 12/07 evening, CLOSED OUT; record only; account in memory/2026-12-07.md § Laptop evening |
| 2 | 5 | 922 | 163863986 | **Previous session (a record, not liveness):** context `36de66 | session header, desktop 12/07, CLOSED OUT; record only; account in memory/2026-12-07.md |
| 3 | 6 | 498 | 3436144428 | **Previous session (a record, not liveness):** context `d43b79 | session header, laptop 12/06, CLOSED OUT (Light); record only; account in memory/2026-12-06.md |
| 4 | 7 | 958 | 3619337778 | **Previous session (a record, not liveness; NOT closed out):** | session header, laptop 12/04 evening, never closed out; its account was written from the record on 12/05 (memory/2026-12-04.md, the section headed "PROME, laptop (evening session ..."); three closed-out sessions have followed it |
| 5 | 16 | 1176 | 3861464071 | - **STATE AT 2026-12-04 19:31 ET (`date`), laptop context `579 | STATE bullet of 12/04 19:31 ET; see the disposition table |
| 6 | 17 | 3821 | 3542246469 | - **NEXT, written 2026-12-04 18:33 ET (`date`) at the end-of-d | NEXT bullet of 12/04 18:33 ET; see the disposition table |
| 7 | 18 | 2100 | 4252454644 | - **Carried from the 12/02 closeout; not re-verified then or a | carried-from-12/02 bullet; see the disposition table |
| 8 | 52 | 605 | 354812679 | - **CLOSED OUT, the laptop session of the Mon 12/07 evening (c | § This session entry, laptop 12/07 evening, CLOSED OUT; counts closed |
| 9 | 53 | 1059 | 2548076407 | - **OPEN, the laptop working session of the Fri 12/04 evening  | § This session entry, laptop 12/04 evening; its allowances were per-boot and that boot is over; three of its six read counts are marked closed in the line; the three that are not are restated in the residue bullet (disposition 22) |
| 10 | 54 | 1715 | 2732605966 | - **CLOSED OUT, the desktop working session of 12/03 (prome-58 | § This session entry, desktop 12/03, CLOSED OUT; holds read limits on three 12/03 files and two tool repairs, restated in the new residue line |

## Disposition of every item in lines 16, 17, 18, 53 and 54 that might have no ledger row
Checked 2026-12-08 at `PROME/DOCKET.tsv`, `PROME/WILL_QUEUE.md`, `USER.md`, `PROME/STATUS.md` and `PROME/GIT_COORDINATION.md`.

| # | Item (line) | Disposition | Basis |
|---|---|---|---|
| 1 | WILL_QUEUE 831, 832, 839, 841 "open with Will" (16, 17) | HISTORY | none of the four is in WILL_QUEUE § OPEN today (the generated view on the page lists 860, 858, 728, 695 only) |
| 2 | Four wakes due 12/04: HENRY, TERRY Part 2, REGINALD, RED (16, 17) | HISTORY | line 16 itself records them done; later sessions woke all four again on later rows |
| 3 | C9 used 0 of 2; no WALTER window that Friday; KREW and QUBE live (16) | HISTORY | per-boot facts of a boot that is over |
| 4 | Shared-index caution: read `git diff --cached --name-only` before each commit and `git show --stat HEAD` after (16) | COVERED BY AN EXISTING CONTROL | every PROME commit goes through `PROME/tools/commit_check.py`, which writes the intended paths and verifies the commit holds exactly those (its "intent ↔ commit" line); the page's § This session "Standing controls" line, which stays, requires that command |
| 5 | Launch letters carry the prediction-registration two-file line (17) | ROWED, RESOLVED | DOCKET line 930; the line is in today's common brief `PROME/reports/2026-12-08_tuesday-due-rows/BRIEF.md` |
| 6 | CoreWeave loan, no scheduled looks (17) | ROWED | DOCKET line 1434, PENDING on its event |
| 7 | Nvidia 10-Q by 12/09; ZHAO and VIOLET hold information packets (17) | ROWED | DOCKET line 322; the page's first § Next bullet names it |
| 8 | KREW Q30, QUBE, BRENT's Ghawar nights (17, item 5) | ROWED | DOCKET lines 1453, 1435, 1446, as the line says |
| 9 | Levels page builder falls back a day without refusing, STILL UNRESOLVED (17, item 6) | ROWED | DOCKET line 1502 (today's rebuild row) carries the fall-back caution; lines 1449 and 1451 (the two price-tool rows) are RESOLVED |
| 10 | Owed by desks: ZHAO's READS declaration; MIDAS's weekly rail before 12/11; LIQUID's answer; HOMER's Arbor packets; KREW's year-end calls (17, item 7) | ROWED OR THE DESK'S OWN | ZHAO: DOCKET line 1196 item 10. LIQUID: line 1307 RESOLVED. KREW: lines 1438 to 1440. MIDAS's rail is MIDAS's own cadence duty, not a PROME obligation. HOMER is in session today (ORCH_LOG 12/08) with its whole inbox to drain. |
| 11 | Offers to Will not opened (17: REGINALD on Customers Bancorp's crypto-client deposits; DEWEY to confirm the Baron, Verner and Xiong paper; PACER fees for CORAL's nine filings. 18: the Florida Department of Revenue request; the paid StatCan table; a re-run of the H-2A test after 12/30; "do 3"; a search of history for the Fidelity account number; DEWEY's 2010-tract re-match, the outside report's three call-report screens, the Merchants lead and his optional Indiana business search; Old Glory Bank is not registered) | WITHDRAWN WITH A STATED EXPIRY | these are PROME's own offers; each stood four days or more unanswered. They stay readable in the archive block; the residue line says Will re-opens any one by naming it. Will was told in chat on 12/08 that the offers leave the page at this rotation. No offer is an obligation and none has a row. |
| 12 | KREW's daily-options charter line waits for Will's word in KREW's window (17) | THE DESK'S OWN | said and carried in KREW's window; PROME holds no action on it |
| 13 | Branch `backup/oracle-routine-2026-12-03-desktop`, ask-first to delete (17) | KEPT IN THE RESIDUE LINE | no row; told to Will in the 12/08 housekeeping sweep with the other leftover branches |
| 14 | Conduct lists of 12/02 and 12/03, and the pointers to the lists of 12/01, 11/30 and 11/26 (17, 18) | KEPT IN THE RESIDUE LINE, as pointers | PROME's own working reminders; no manual holds them yet; giving them a manual home is not attempted in this leg |
| 15 | Three notes of 12/01: BRENT's optional drafts not yet seen; three items told to Will that are his to raise; TERRY's report that Will asked it to help orchestrate (18) | EXPIRED, pointer kept | seven days with no arrival and no word; the pointer to `archive/SCRATCH_ROTATED_2026-12-02.md` § Block 9 stays in the residue line |
| 16 | PROME's own registered rows of the 11/30 closeout (18) | ROWED | the line itself says DOCKET carries each |
| 17 | Standing: river gauges on a weekend session; the laptop's lid setting (18) | MOVED VERBATIM TO `PROME/STATUS.md` § Restrictions | a standing instruction belongs in STATUS (the page's own header line says so); neither is in STATUS, USER.md or MACHINE_LOCAL.md today |
| 18 | Standing: never ask Will when the closeout is; no expiry reminders (18) | ALREADY HOMED | `USER.md` § Checkpoints before closeouts and § No expiry nagging |
| 19 | 12/03 entry: three evening files each corrected twice or more with no independent read; the levels-page builds of 12/03 and the `iso_head` repair with no independent read (54) | KEPT IN THE RESIDUE LINE | a live read limit with no row |
| 20 | 12/03 entry: branch pointers into `archive/SCRATCH_ROTATED_2026-12-04.md` § Block 14 for older carried counts (54) | KEPT IN THE RESIDUE LINE, as a pointer | same archive pointer, restated |
| 21 | 12/03 and 12/04 entries: per-boot allowances, the 12/03 audit, the read counts each line marks closed (53, 54) | HISTORY | per-boot counts of boots that are over; the 12/03 session's audit rows are in ORCH_LOG dated 2026-12-04 |
| 22 | 12/04 laptop entry, read counts NOT marked closed: `boot_read --section` 2 reads; orch_log L1410 1 read; fetch rounding L1451 1 read (53) | KEPT IN THE RESIDUE LINE | a count that does not reset and has no row |
| 23 | 12/04 laptop entry: "Owed at the actual closeout: the daily-note account, the closeout runner's checks, ARGUS if the tier calls for it", and its SKIPPED line (53) | PARTLY HISTORY, ONE FACT KEPT IN THE RESIDUE LINE | the daily-note account was written from the record on 12/05 (`memory/2026-12-04.md`, the laptop section, headed NEVER CLOSED OUT); the closeout runner's checks did not run for that session; whether a later audit's scope covered its commits is not established here, and the residue line says so |

## What is written in
| Where | Text |
|---|---|
| line 8, appended | ` The four session lines of 12/04 evening to 12/07 as they stood: `archive/SCRATCH_ROTATED_2026-12-08.md` § Block 1 to § Block 4.` |
| line 9, replaced | `**Page last edited:** <stamp from date>, the second rotation leg by context `d963e778` (DOCKET line 1510): ten lines moved out verbatim to `archive/SCRATCH_ROTATED_2026-12-08.md`, one residue bullet written in. Size and what is owed: `scripts/read_cap_check.py --agent PROME`.` |
| in place of lines 16 to 18, one bullet | `- **Residue of the 12/02 to 12/04 bullets, written <stamp from date> at the second rotation leg; the bullets as they stood: `archive/SCRATCH_ROTATED_2026-12-08.md` § Block 5 to § Block 7.** Everything else in them is on its DOCKET row or is history (`plans/2026-12-08_scratch-rotation-PLAN.md`, the disposition table). **Offers withdrawn:** the offers to Will listed in § Block 6 and § Block 7 (the Florida tax-roll request, the paid StatCan table, PACER fees, DEWEY's optional searches and the rest) left the page unanswered on 12/08; he re-opens any one by naming it. **Ask-first, no row:** the leftover branches and working copies told to Will in the 12/08 sweep, `backup/oracle-routine-2026-12-03-desktop` among them. **Conduct, still binding (PROME's own):** never type a clock into a ledger row · a receipt row names its launch row's key in a LIST under `resolves`, and `tools/orch_closeout.py` is run after the append to see the link · before assigning a desk a piece, check what it already delivered · a commit's path list is typed, never built from `git status` · one update to Will per change of state, not per look (PROME's reading of Will's 17:05 ET word of 12/03) · the older lists: `archive/SCRATCH_ROTATED_2026-12-02.md` § Block 9, `archive/SCRATCH_ROTATED_2026-12-01.md` § Block 6, `archive/SCRATCH_ROTATED_2026-11-30b.md` § Block 5, `archive/SCRATCH_ROTATED_2026-11-27.md` § Block 5 item (9). **Read limits that do not reset:** `reports/2026-12-03_evening-synthesis.md` and the two `NOTE.md` files under `reports/2026-12-03_media-search/` and `reports/2026-12-03_funding-stress-and-kre/` were each corrected twice or more with no independent read, so a further correction to any of them needs one; the levels-page builds of 12/03 and the `iso_head` repair in `PROME/tools/levels_page.py` had no independent read; from the 12/04 laptop evening session, counts not marked closed: `boot_read --section` 2 reads; orch_log L1410 1 read; fetch rounding L1451 1 read; that session was never closed out (account: `memory/2026-12-04.md`), its closeout checks did not run, and whether a later audit's scope covered its commits is not established; older carried counts: `archive/SCRATCH_ROTATED_2026-12-04.md` § Block 14, from 'Reads that do not reset'.` |
| § This session, in place of lines 52 to 54, one line | `- **Earlier § This session entries (12/03 desktop, 12/04 laptop evening, 12/07 laptop evening) as they stood:** `archive/SCRATCH_ROTATED_2026-12-08.md` § Block 8 to § Block 10. Their per-boot allowances ended with their boots; the read limits that carry are in the residue bullet under § Next.` |
| `PROME/STATUS.md` § Restrictions, a new group after **Process and git** | `**Standing instructions moved from the NOW page 2026-12-08 (Will's words as PROME recorded them there; history `PROME/archive/SCRATCH_ROTATED_2026-12-08.md` § Block 7)**` then two bullets, verbatim from line 18: `- gauges: PROME reads Sanford, DeLand and Astor itself on a weekend session; AEOLUS wakes only at Sanford 9.5 ft or a warning naming an apartment or condo building; CORAL wakes on a weekend only if water ENTERS a named building` and `- do NOT change the laptop's lid setting without his word` |

## Not touched in this leg, on purpose
Lines 19 to 24 and 27 to 31 (blocks C to K, items 0 and 5 to 8) hold standing holds and rulings in Will's words (do-not-start lists, CORAL's hold, the WALTER boot lines, his 11/16 limit). Several of their row pointers now name RESOLVED rows; trimming them is a third leg if the page is still over the 70 percent stop after this one.

## Invariants a reader can check
1. Every moved line appears byte-for-byte in the archive file; no other line of the page is deleted.
2. No obligation, limit, caution or standing instruction that exists only in a moved line is lost: each has a disposition in the table above, and each KEPT or MOVED item appears in the written-in text.
3. Every DOCKET line number named in the disposition table carries what the table says it carries (a RESOLVED row is called RESOLVED; a PENDING row PENDING).
4. The two STATUS bullets are word-for-word the text of line 18.
5. The new text states no market figure, no ruling and no approval that the page or the ledgers did not already carry. Withdrawing PROME's own unanswered offers is not a ruling of Will's and is not worded as one.
6. After the edit `python3 scripts/read_cap_check.py --agent PROME` shows the page under 70 percent of the 32,550 B budget, or the plan's third-leg note applies and the row stays open.

## Plan read and declared residue (2026-12-08 12:04 ET, clock read in the same command)
reads: 1 (the plan read, a Sonnet cold reader; ledger in the session scratchpad, score 40 of 51 with 10 flags and 1 blocking). Blocking 1, fixed in this file before any edit of the page: the plan said every read count in line 53 was marked closed; three are not, and line 53's owed-at-closeout items had no disposition (dispositions 22 and 23, the Block 9 row, the section heading and the residue text now carry them). One flag was fixed with it because it changed an instruction's wording: the receipt-row conduct line is now word for word as the page has it ("in a LIST", "to see the link").

Flags declared and NOT fixed:
- Block 4's "three closed-out sessions have followed it": a reader counts four (12/05, 12/06, 12/07 desktop, 12/07 laptop). The count is loose; the point (later sessions closed out) stands.
- Disposition 11: "Will was told in chat on 12/08" has no artifact a reader can check; and "Old Glory Bank is not registered" is a fact sitting in the offer list, as it does in line 18.
- Disposition 15: the pointer to `archive/SCRATCH_ROTATED_2026-12-02.md` § Block 9 survives in the residue only as one of the older conduct lists; nothing there says the three 12/01 notes also live in that block.
- Disposition 17: `PROME/MACHINE_LOCAL.md` does name the laptop's lid setting (a checklist for Will's hands, and "Lid action NOT changed"); the instruction not to change it without his word is not there.
- "line 9, replaced" drops line 9's pointer `git show a6670c551d:PROME/SCRATCH.md` for the first § Next bullet as it stood; that bullet is still on the page.
- "Not touched": block G is old line 25, outside both ranges named; it is not touched either. Line numbers in this plan are pre-edit.

## Result read and declared residue (2026-12-08 12:12 ET (`date`))
reads: 2 (the result read, a Sonnet cold reader; score 16 of 22, 5 flags, 1 blocking). All six expected claims held: the ten lines are byte-exact in the archive, no other line was deleted, the written-in text matches this plan, every KEPT item is on the page, the two STATUS bullets are word for word, nothing new was stated. Blocking 1, outside the rotation and fixed after the read: the first § Next bullet (untouched by this plan) still said row 860 was open and SEC calls were held; Will ruled it at 12:04 ET and the bullet now says so and names row 861. That fix was made after the final read and is NOT independently verified; it states a ledger fact (`PROME/WILL_QUEUE.md` rows 860 and 861). DOCKET line 1510 is RESOLVED in the same commit.

Flags declared and NOT fixed:
- The residue bullet says everything else "is on its DOCKET row or is history"; by the disposition table some items went elsewhere: the gauge and lid instructions to `PROME/STATUS.md` § Restrictions, two to `USER.md`, one to an existing control.
- "the leftover branches and working copies told to Will in the 12/08 sweep" cites no file; the sweep was a chat report. The list: `git branch --list 'backup/*' 'checkpoint/*' 'review/*'` and `git worktree list`.
- "Offers withdrawn ... left the page unanswered": it was PROME that withdrew its own offers, not Will who declined them.
- The dropped pointer `git show a6670c551d:PROME/SCRATCH.md` (declared at the plan read).
