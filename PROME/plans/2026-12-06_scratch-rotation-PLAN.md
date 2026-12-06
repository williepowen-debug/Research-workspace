# NOW-page rotation, 2026-12-06 (mid-session, laptop context e7058fbf): PLAN

Written 2026-12-06 00:09 ET (`date`) BEFORE any edit. Page as it stands: `git show b7cc36477c:PROME/SCRATCH.md` (it is unchanged in the working tree). Size by `python3 PROME/tools/measure.py PROME/SCRATCH.md`; the limit is root `CLAUDE.md` § Data Hygiene, Read-cap byte budget.

## Why
The page sits just under its read limit, so ordinary edits would breach it. This is a small rotation of RECORDS only. The fuller § Next rewrite stays owed at the actual closeout.

## What moves out, verbatim
Six whole lines, each a record of an EARLIER session, to `PROME/archive/SCRATCH_ROTATED_2026-12-06.md`, one block per line between markers, with the crc32 of the block's UTF-8 bytes without the trailing newline:

- old line 5 (835 B, crc32 e9b4fb76): begins `**Previous session (a record, not liveness):** working session prome-8d of Fri 12/04 · DESKTOP (host `DESKTOP-`
- old line 6 (650 B, crc32 f5bf5d9f): begins `**Previous session (a record, not liveness):** Claude Code context `c2692a8f-d315-4a63-a5fa-ade3bd3d270d` (ses`
- old line 7 (646 B, crc32 87c35f4e): begins `**Earlier contexts and sessions (records, not liveness):** this session's first three contexts `c5d56c93`, `74`
- old line 50 (1058 B, crc32 97e08f77): begins `- **OPEN, the laptop working session of the Fri 12/04 evening (context `579be1f8`): full boot 19:11 ET, report`
- old line 51 (1270 B, crc32 318fe44f): begins `- **CLOSED OUT, the desktop working session of Fri 12/04 (prome-8d; two contexts, `1dd4e1d3` and `0279db6f`): `
- old line 52 (1714 B, crc32 a2e0420e): begins `- **CLOSED OUT, the desktop working session of 12/03 (prome-58; four contexts, the last `c2692a8f`): full boot`

## What does NOT move
Every other line, including: line 3 (this session), line 4 (the laptop session of 12/04 that was never closed out), lines 13 to 30 (§ Next, every bullet, including the older checkpoint bullets 14 and 15 because bullet 14 says it governs where it differs from the bullets below it), § Waiting on, § Open with Will (generated block untouched), § Book, line 53 (read counts that do not reset), lines 54 to 58 (standing controls and carried conditions), § Standing words, § Links.

## What is written
1. Line 8 (`**Page last edited:**`) is replaced by a new line naming this rotation, the archive file and this plan. The old line 8 is itself moved to the archive as a seventh block.
2. One new line where old lines 5 to 7 stood: `**Earlier sessions (records, not liveness):** moved to archive/SCRATCH_ROTATED_2026-12-06.md § Block 1 to § Block 3.`
3. One new bullet at the top of § Next: the state at this writing (what is done tonight, what is next, carried limits), each item pointing at its DOCKET or WILL_QUEUE row, copying no ledger state beyond the row number and a few words.
4. One new bullet at the top of § This session for the laptop context: desks launched tonight (twelve, each with a receipt row, by `python3 PROME/tools/orch_closeout.py --date 2026-12-05`), readers launched, nothing surviving the context except the one read still running; and one pointer line where old lines 50 to 52 stood.

## Invariants a reader can check
- I1 Each moved line appears byte-for-byte in the archive file and its crc32 matches the figure above.
- I2 No line other than 5, 6, 7, 8, 50, 51, 52 is deleted or altered (the generated WILLQ block may be re-rendered by its tool only).
- I3 No moved line is the only home of a live obligation, limit, rule or count: each is a record of a session that is over. Candidates a reader should test: any 'owed', 'carried', 'must', 'never', 'do not', 'ceiling', 'of 3' or dated future item inside the six lines.
- I4 The new lines state nothing that is not on a DOCKET, WILL_QUEUE or ORCH_LOG row or in `memory/2026-12-05.md`.
- I5 After the edit the page is under the limit with room to spare, and the size is taken from the instrument.

## The six lines in full (for the plan read)

### old line 5

**Previous session (a record, not liveness):** working session prome-8d of Fri 12/04 · DESKTOP (host `DESKTOP-BC6EF81`) · Fable 5.2 (`claude-fable-5-2`) · two contexts, `1dd4e1d3` (full boot 09:51 ET) and `0279db6f` (resumed 13:06 ET). **Disposition: CLOSED OUT, written 2026-12-04 18:33 ET (`date`) on Will's word ("okay lets close out here and push to github", prompt clock 18:29 ET).** Evidence: the day's account `memory/2026-12-04.md`; the delivery commit and its push receipt (`git log origin/master`, subject "PROME: end-of-day closeout of the 12/04 session"); a receipt row for every desk PROME launched on 12/04 (`python3 PROME/tools/orch_closeout.py --date 2026-12-04`). A record, not liveness: the next boot establishes ownership itself. The line this replaces: `archive/SCRATCH_ROTATED_2026-12-04_evening.md` § Block 1.

### old line 6

**Previous session (a record, not liveness):** Claude Code context `c2692a8f-d315-4a63-a5fa-ade3bd3d270d` (session prome-58) · DESKTOP (host `DESKTOP-BC6EF81`) · Fable 5.2 (`claude-fable-5-2`); the fourth and last context of the working session that began with context `c5d56c93` (full boot 10:20 ET 12/03, reported PARTIAL; gate run directory `/tmp/prome-boot-c5d56c93`). **Disposition: CLOSED OUT, the end-of-day Standard closeout of the 12/03 working session, on Will's word at 00:40 ET 12/04 (verbatim "okay lets close out PROME"); this line written 2026-12-04 00:45 ET (`date`); the delivery receipt is the closeout commit and its push line.**

### old line 7

**Earlier contexts and sessions (records, not liveness):** this session's first three contexts `c5d56c93`, `7435e3e5` and `08fdf0a3`; the laptop session of the 12/02 evening to the 12/03 morning (prome-10; intra-day closeout 10:00 ET 12/03, its audit deferred to this closeout's); the desktop session of 12/02 (prome-99). Sessions before 12/02: `archive/SCRATCH_ROTATED_2026-12-02.md` § Block 1 to § Block 5 and § Block 17, and the files they name. The lines as they stood: `archive/SCRATCH_ROTATED_2026-12-04.md` § Block 1 to § Block 6. ⚠️ Carried, NOT verified: whether the laptop's windows are closed (it was awake at 10:16 ET 12/03).

### old line 50

- **OPEN, the laptop working session of the Fri 12/04 evening (context `579be1f8`): full boot 19:11 ET, reported PARTIAL; restart checkpoint 2026-12-04 21:14 ET.** Desks launched by PROME this session, each with a receipt row: ISHM, VIOLET, DAEDALUS (`python3 PROME/tools/orch_closeout.py --date 2026-12-04`); their in-session agents had already ended when PROME went to stop them (TaskStop found no task for VIOLET or DAEDALUS at the checkpoint). No worker, timer or background job survives this context. **Allowances and counts that carry:** C6 wakes ISHM and VIOLET; C9 used 0 of 2; C13 once (the messaging guide); two-correction stop NOT tripped on any file. **Read counts:** HEARTBEAT 49th 2 reads, closed; root Blocked-sites edit 2 reads, closed; charter trim 1 read, closed; `boot_read --section` 2 reads; orch_log L1410 1 read; fetch rounding L1451 1 read. **SKIPPED this session, told to Will:** no WALTER window (Friday evening). **Owed at the actual closeout:** the daily-note account, the closeout runner's checks, ARGUS if the tier calls for it.

### old line 51

- **CLOSED OUT, the desktop working session of Fri 12/04 (prome-8d; two contexts, `1dd4e1d3` and `0279db6f`): full boot 09:51 ET, reported PARTIAL; restart checkpoints at 11:53 and 16:01 ET; closed out on Will's word at 18:29 ET. Account: `memory/2026-12-04.md`.** Desks: every 12/04 launch has a receipt row (`python3 PROME/tools/orch_closeout.py --date 2026-12-04`); `terry-8d` was stopped at the 11:53 ET checkpoint on its own answer and its Part 2 window was never launched (D:L1431). **What does not reset with the session:** the broker-file reader is WITHHELD at 3 of 3 reads and refuses to run (a fourth read is Will's word, WQ-838; D:L1194, 12/11); its refusal text was written after the final read (unreviewed, refuse-only) · the price tool's roll check had 1 independent read (accept with residue; D:L1359 RESOLVED) and nothing in it was edited afterwards; two live looks are appended to its acceptance file · the WILL_QUEUE roll-off (2 reads) and the BOOT step 8 sentence (2 reads) are done. **Session rules that ended with it:** C9 commissions are per boot (0 of 2 used on 12/04) · the two-correction stop tripped on `broker_file_reader.py` and is a session rule. The working line this replaces: `archive/SCRATCH_ROTATED_2026-12-04_evening.md` § Block 5.

### old line 52

- **CLOSED OUT, the desktop working session of 12/03 (prome-58; four contexts, the last `c2692a8f`): full boot 10:20 ET, reported PARTIAL; four restart checkpoints (11:42, 13:16, 15:12 and 21:12 ET); end-of-day Standard closeout on Will's word 00:40 ET 12/04.** Account and rulings: `memory/2026-12-03.md`. **Nothing of PROME's is in flight:** every in-session desk ended with a receipt held (ORCH_LOG rows dated 2026-12-03); Will's seven windows were his to close; no timer survives this session. **Allowances:** C9 used 2 of 2 (REGINALD, WILL_QUEUE 824; ORACLE, WILL_QUEUE 830); a new boot starts a new count. **Audit (WQ-485):** ARGUS runs after this page freezes; an ARGUS row in ORCH_LOG dated 2026-12-04 means it ran, none means it is owed at the next closeout. **Reads that do not reset:** tonight's rotation of this page (`plans/2026-12-04_scratch-rotation-PLAN.md`) · WQ-822 canon 2 of 3, closed · HEARTBEAT 48th 2 of 3, closed · the levels-page builds of 12/03 and the `iso_head` repair in `PROME/tools/levels_page.py`: no independent read · three evening files, each corrected twice or more with no independent read (`reports/2026-12-03_evening-synthesis.md` and the two `NOTE.md` files under `reports/2026-12-03_media-search/` and `reports/2026-12-03_funding-stress-and-kre/`): a further correction to any of them needs one · the counts carried from 12/02 and 11/30, the item owed if Will pastes The Information article, the offer on DEWEY's two public drafts and the five items carried from the night of 11/30: `archive/SCRATCH_ROTATED_2026-12-04.md` § Block 14, from 'Reads that do not reset'. The three bullets this replaces: `archive/SCRATCH_ROTATED_2026-12-04.md` § Block 12 to § Block 14.

### old line 8

**Page last edited:** 2026-12-04 18:35 ET (`date`), the end-of-day closeout rotation by context `0279db6f`: five lines moved out verbatim to `archive/SCRATCH_ROTATED_2026-12-04_evening.md` (§ Block 1 to § Block 5); four lines written in their place. Plan and reads: `plans/2026-12-04_scratch-rotation-evening-PLAN.md`. Size and what is owed: `scripts/read_cap_check.py --agent PROME`.

## Disposition, 2026-12-06 00:11 ET (`date`): WITHDRAWN before any edit. `PROME/SCRATCH.md` was not touched.
The plan read (ledger `PROME/plans/2026-12-06_scratch-rotation-PLAN-read1.md`) returned 5 ❌ and 3 ⚠️, and it is right: invariant I3 is false for five of the six lines. Lines 50, 51 and 52 hold "does not reset" items and limits that stand nowhere else on the page (more of them than the reader listed: PROME re-read lines 51 and 52 after the read), line 7 holds an unverified carry, and line 4, which stays, points at line 5 by position. Only line 6 is a pure record, and moving it alone frees too little to be worth an episode.
**For the closeout rotation, which stays owed:** lines 50 to 52 cannot be moved verbatim and replaced by a pointer. Each "does not reset" item in them needs its own disposition first: discharged with evidence, moved to a DOCKET row, or re-homed on a line that stays. Line 4's "below" must be re-pointed in the same edit as line 5. Line 51's broker-reader sentence is stale (read 4 and WQ-855 happened; current state is D:L1482). Line 23 names "§ Next, first bullet" by position.
Until then the page has about 280 B of room: nothing is added to it by hand; the generated WILL_QUEUE block is the only writer.

## Revised plan, executed at the closeout, 2026-12-06 10:50 ET (`date`)
The plan read's ❌ are met by NOT moving the lines it objected to. Moved verbatim to `PROME/archive/SCRATCH_ROTATED_2026-12-06.md`, four blocks with crc32: old line 3 (this session's header, replaced by its CLOSED OUT form), old line 6 (the closed-out 12/03 session record, a pure record by the read), old line 8 (the page-edit stamp, replaced), old line 13 (the 12/05 desktop restart checkpoint, replaced by the closeout's NEXT bullet in the same first position, so line 23's "§ Next, first bullet" still points at the day's due desks). Line 13's two live items are carried in the new bullet: the HEARTBEAT and READS.tsv read limit in full, and "owed at closeout: this page's rotation" as D:L1494. Its C9 count and "boot reported PARTIAL" are per-boot records and are in the daily note. Lines 4, 5, 7, 14 to 30 and 50 to 58 are untouched. Old lines 5, 7, 50, 51 and 52 stay for the full rotation (D:L1494).
Declared residue (the read's ⚠️): W1's stale "owed" line is gone with line 13; W2 the new lines carry row numbers and no counts; W3 pointers inside the archived lines now sit two hops away.
A result read follows the edit (the second and last read of this episode).

## Result read (`PROME/plans/2026-12-06_scratch-rotation-PLAN-read2.md`): 3 ❌, 6 ⚠️; mechanics clean (four crc32 match, diff limited to the planned lines)
Fixed, ❌ only, plus ⚠️4 because it would misdirect the next boot: (1) WALTER's wait now cites D:L1467 for the cut-over; (2) the new bullet says where the audit and "Done without asking" are; (3) the "Earlier contexts" line names the 12/03 session; (⚠️4) FALCON's D:L1470 dropped from the to-do, it was RESOLVED 12/05. ⚠️6 corrected on D:L1494 (a pointer). These fixes are after the final read: UNREVIEWED.
Declared residue: ⚠️5 older lines still call the 12/04 laptop session OPEN (records; D:L1494's rotation) · ⚠️7 "23:2x" · ⚠️8 "encoded and verified" is qualified only by its pointer to D:L1493 · ⚠️9 the C9 count is in the daily note.

reads: 2
