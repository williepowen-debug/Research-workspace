# PLAN: rotation of PROME/SCRATCH.md (the NOW page) at the end-of-day closeout, 2026-12-02, context 89fc7ddf

**What this is.** The page is at its size limit. Nineteen lines move out VERBATIM to a new archive file, `PROME/archive/SCRATCH_ROTATED_2026-12-02.md` (§ Block 1 to § Block 19, old lines 3, 4, 5, 6, 7, 9, 14, 15, 16, 49, 50, 51, 52, 37, 33, 28, 8, 21, 53, in that order). Ten replacement lines go in: old lines 4 to 8 become one, old lines 14 to 16 become two, old lines 49 to 53 become one; old lines 3, 9, 21, 28, 33 and 37 are each replaced by one line. Nothing else on the page changes. The OLD lines are the page as it stands at commit b9ce7bcca3 (`git show b9ce7bcca3:PROME/SCRATCH.md`); read them there by line number. Written 2026-12-02 20:05 ET (`date`).

**Invariants a reader should test.** (1) Every instruction, limit, owed item, open ask, allowance count and read count in the nineteen OLD lines either survives in a NEW line, or is discharged by something the NEW text or the known changes below state, or is reachable through a pointer the NEW text gives (the archive block, the daily note `memory/2026-12-02.md`, or a named ledger row). (2) The NEW lines state nothing the OLD lines or the rest of the page contradict, other than the known changes below. (3) No NEW line tells a future session to do something already done, or presents a closed item as open. (4) The generated block between the WILLQ-VIEW markers and every unlisted line are untouched. (5) Two passages are carried byte-identical from OLD lines into NEW lines: from OLD line 16, 'Offered to Will and not opened' through 'no expiry reminders.'; from OLD line 52, 'Offered to Will, his word needed' through 'publishing either is a separate word.'. Two more passages are carried by pointer only, and the pointer's summary must not misstate them: OLD line 16 from 'Coming, not yet in' through 'nothing acted on.', and OLD line 52 from "LIQUID's brief answers RED's three points" through '(third read kept for the built tool).'. The encodes desks owe (OLD line 51) and OTTO's dated rows (OLD line 15) are carried by their DOCKET rows only. (6) NEW lines 28 and 33 are the OLD line minus its last sentence plus the stated addition.

**Known, intended changes of state between OLD and NEW (events after the old text was written, each in `memory/2026-12-02.md` or on the named row):** context `89fc7ddf` picked up at 17:42 ET and closes out now · WILL_QUEUE 819 was RULED A at 18:32 ET and executed by FALCON the same evening (D:L1406 RESOLVED) · SAM graded the 12/02 yen close at 19:02 ET (D:L1378) · on Will's 19:29 ET word every live desk window was asked to close out and answered with a receipt, so LIQUID's 12/02 credit read, the TERRY wake (D:L1373) and BRENT's Ghawar night-5 count (D:L1348) were NOT done and are carried to 12/03 · the TERRY brief was written to its inbox · the ORCH_LOG `resolves` links of 12/01 and 12/02 were repaired by 26 new link rows (one reader launch of 12/01 has no receipt row and stays pending) · the broker reconcile owed on OLD line 16 ran on 12/02 (the page's § Book says so) · WILL_QUEUE 793, 797 and 798, open on OLD line 16, were RULED A on 12/01 (OLD line 51) · OTTO's second charter edit, a warning on OLD line 51, was applied and read 3 of 3 (OLD line 15) · the 48th HEARTBEAT base was NOT done: Will chose the next boot (D:L1408), and HEARTBEAT carries a staleness note · DAEDALUS built QUBE as well as KREW and closed out · WALTER inserted CORAL's two flood-line rows and closed out · the messaging guide's size is D:L1407. Will's 11/17 hold on CORAL (OLD line 21) was lifted by him on 12/02 for the go-deeper items only; CORAL's two open questions on that line were answered 11/18 · LIQUID's `--since` tool read count went from 2 of 3 (OLD line 53) to 3 of 3 on 12/02. OLD line 16's list of desks due on 12/02 and OLD line 14's and 15's by-the-clock items are events of 12/02 now past; what remains of them is on the DOCKET rows the NEW text names.

## OLD line 3 (the Session line): moves verbatim to the archive, § Block 1; read it on the page

### NEW line in its place

**Session:** Claude Code context `89fc7ddf-23d1-4c72-9f6d-b30382c0b59d` (session name prome-99) · DESKTOP (host `DESKTOP-BC6EF81`) · Fable 5.2 (`claude-fable-5-2`); the fifth and last context of the working session that began with context `f3a3f5cb` (full boot 09:48 ET 12/02, reported PARTIAL; gate run directory `/tmp/prome-boot-f3a3f5cb`). **Disposition: CLOSED OUT 2026-12-02, the end-of-day Standard closeout Will called at 19:35 ET (verbatim "Okay PROME lets close out"); this line written 2026-12-02 20:05 ET (`date`); the delivery receipt is the closeout commit and its push line.**

## OLD line 4 (the laptop session line): moves verbatim to the archive, § Block 2; read it on the page

### NEW line in its place

**Earlier contexts of 12/02 and 12/01 (records, not liveness):** the four desktop contexts of 12/02 before this one (restart checkpoints 11:27, 13:23, 15:18 and 17:32 ET, each on Will's word); the laptop's overnight context `2f739602` (intra-day Standard closeout 08:41 ET, its audit deferred to tonight's); the laptop contexts of the 12/01 evening; the desktop's end-of-day closeout of 12/01. Sessions before 12/01: `archive/SCRATCH_ROTATED_2026-12-01.md` § Block 10 to § Block 12 and the files they name. The lines as they stood: `archive/SCRATCH_ROTATED_2026-12-02.md` § Block 1 to § Block 5 and § Block 17.

## OLD line 5 (the earlier laptop contexts line): moves verbatim to the archive, § Block 3; read it on the page

*(no line in its place: folded into the NEW line above)*

## OLD line 6 (the previous session line): moves verbatim to the archive, § Block 4; read it on the page

*(no line in its place: folded into the NEW line above)*

## OLD line 7 (the earlier contexts of 12/01 line): moves verbatim to the archive, § Block 5; read it on the page

*(no line in its place: folded into the NEW line above)*

## OLD line 9 (the Page last edited line): moves verbatim to the archive, § Block 6; read it on the page

### NEW line in its place

**Page last edited:** 2026-12-02 20:05 ET (`date`), the end-of-day closeout rotation by context `89fc7ddf`: nineteen lines moved out verbatim to `archive/SCRATCH_ROTATED_2026-12-02.md` (§ Block 1 to § Block 19); ten lines written in their place. Plan and both reads: `plans/2026-12-02_scratch-rotation-PLAN.md`. Size and what is owed: `scripts/read_cap_check.py --agent PROME`.

## OLD line 14 (§ Next, the 17:32 ET pick-up point): moves verbatim to the archive, § Block 7; read it on the page

### NEW line in its place

- **NEXT, written 2026-12-02 20:05 ET (`date`) at the end-of-day closeout, context `89fc7ddf` (desktop).** **Thursday 12/03: a FULL boot; start WALTER if no window is live (Will 11/17).** Three things moved to 12/03 when Will had the desks close out at 19:29 ET, in this order: (1) LIQUID FIRST, before the open if the boot allows: the 12/02 credit trade file and CoreWeave leg (b) for TERRY's card (D:L1373; leg (a) was met at the 12/02 close); its packet goes to TERRY; (2) then ONE TERRY wake: its brief is already in its inbox (`AGENTS/TERRY/inbox/2026-12-02_from-PROME_wake-brief-next-session.md`: seven items, three of them reads Will approved at 18:32 ET 12/02); a fire is a card for Will, never an order; (3) BRENT for the Ghawar night-5 count, then FALCON's grade (D:L1348). Then the desks whose rows are due, each ROW read before its brief ([Calendar](state/CALENDAR.md)); WALTER's list of cards nobody read overnight is at the top of its `LAST_COMPLETION`. **PROME's own for 12/03:** the 48th HEARTBEAT base (D:L1408; item 7 below) · spine audit 22 (D:L1409). **Dated rows are in the Calendar and are not restated here; the ones this evening created or moved:** D:L1373 and D:L1348 (carried from 12/02), D:L1374 (TERRY's wake after the CoreWeave loan prices, after 17:00 ET 12/03), D:L1400 to D:L1404 (the five go-deeper programs), D:L1405 (OSP-14), D:L1407 (the messaging guide's size), D:L1408; the gate-wording batch goes to Will as ONE decision (D:L1371, 12/04). **Asked in each desk's next brief:** a READS declaration from ORACLE, TERRY (already in its brief), ZHAO and MIDAS (D:L1196 item 10); item 9 of that row is decided at the next memory-index flow pass. **Offered 12/02 and not opened:** court-record (PACER) fees for CORAL's nine bankruptcy filings, ask-first; PROME recommended not paying now. **Conduct, added 12/02 (the day's misses, `memory/2026-12-02.md`):** never type a clock into a ledger row · a receipt row names its launch row's key in a LIST under `resolves`, and `tools/orch_closeout.py` is run after the append to see the link · before assigning a desk a piece, check what it already delivered.

## OLD line 15 (§ Next, the 00:04 ET pick-up point): moves verbatim to the archive, § Block 8; read it on the page

### NEW line in its place

- **Carried, open as far as this closeout knows; none re-verified tonight.** Three notes of 12/01 (BRENT's three optional drafts, not yet seen in `PROME/inbox/`; three items told to Will that are his to raise; TERRY's report that Will asked it at 15:30 ET 12/01 to help orchestrate, on which no word came to PROME): `archive/SCRATCH_ROTATED_2026-12-02.md` § Block 9, from 'Coming, not yet in'. **Carried from the 11/30 closeout bullet.** PROME's own registered rows listed there are carried by DOCKET, each on its date in the Calendar (the list as it stood: `archive/SCRATCH_ROTATED_2026-12-01.md` § Block 6). Verbatim from it: **Offered to Will and not opened (each needs his word):** a Florida Department of Revenue request for the prior tax roll, for Broward and Palm Beach (an external send) · the paid StatCan table · a re-run of the H-2A test after 12/30 · CARRIED from before: "do 3" (a sample of the smaller fixes) · a search of history for the Fidelity account number · DEWEY's 2010-tract re-match, the outside report's three call-report screens, the Merchants lead, his optional Indiana business search · Old Glory Bank is not registered. **Standing:** gauges: PROME reads Sanford, DeLand and Astor itself on a weekend session; AEOLUS wakes only at Sanford 9.5 ft or a warning naming an apartment or condo building; CORAL wakes on a weekend only if water ENTERS a named building · do NOT change the laptop's lid setting without his word · never ask Will when the closeout is; no expiry reminders. **Conduct:** the list of 12/02 (above), of 12/01 (`archive/SCRATCH_ROTATED_2026-12-02.md` § Block 9, the passage that begins 'Conduct, added 12/01'), of 11/30 (`archive/SCRATCH_ROTATED_2026-12-01.md` § Block 6, its last passage), of the 11/30 morning (`archive/SCRATCH_ROTATED_2026-11-30b.md` § Block 5) and of 11/26 (`archive/SCRATCH_ROTATED_2026-11-27.md` § Block 5, item (9)) stay binding. The three bullets this one and the one above replace: `archive/SCRATCH_ROTATED_2026-12-02.md` § Block 7 to § Block 9.

## OLD line 16 (§ Next, the 12/01 closeout bullet): moves verbatim to the archive, § Block 9; read it on the page

*(no line in its place: folded into the NEW line above)*

## OLD line 28 (§ Next item 7, HEARTBEAT): moves verbatim to the archive, § Block 16; read it on the page

### NEW line in its place

7. **HEARTBEAT is the 47th base** (11/30 evening, installed 18:10 ET): plan read and result read done, no edit after the result read; record, both reader ledgers and the declared residue: `plans/2026-11-30_heartbeat-47th-rebase-PLAN.md` § Reads. For the next base: its card line says TERRY answers 12/01 (TERRY answered the same evening, WILL_QUEUE 786) and uses "wait" without saying whose advice it was (TERRY's); its Florida line understates how much went unmeasured (DEWEY measured 12,872 of 48,107 homes); RED's point on the 2025 precedents rests on search summaries. It goes stale at Tuesday's 08:00 ET SOFR and the first-published 11/30 credit cell. **The 48th base is owed at the next boot (D:L1408): Will chose that over a rewrite at the 12/02 closeout; the 47th carries Amendment 2, a staleness note.** Also for it: the 47th has no OTTO line at all, so carry OTTO's state from its STATUS. The line as it stood before this addition: `archive/SCRATCH_ROTATED_2026-12-02.md` § Block 16.

## OLD line 33 (§ Waiting on, DAEDALUS): moves verbatim to the archive, § Block 15; read it on the page

### NEW line in its place

- **DAEDALUS** (Codex on most days; reach it by inbox packet): Production Review #10 is complete (11/18); PROME's items from it are D:L1196, and D:L490 is RESOLVED. Still owed by it: the script side of pin-check rows 12 and 13 (D:L1189; its STATUS defers them to its next session). Its WQ-717 items are delivered (D:L1193: one leg left, its own). On 12/02, as Will's window `daedalus-20`, it built KREW (WILL_QUEUE 813 A) and QUBE (WILL_QUEUE 815; 816 A), delivered Production Review 11 (PROME's items from it: D:L1196) and closed out 19:31 ET. The line as it stood: `archive/SCRATCH_ROTATED_2026-12-02.md` § Block 15.

## OLD line 37 (§ Waiting on, WALTER): moves verbatim to the archive, § Block 14; read it on the page

### NEW line in its place

- **WALTER:** Will's window `walter-b7` closed out by 19:38 ET 12/02 (its own Tier 2 closeout). Weekday boot with no WALTER window live: PROME starts one (Will 11/17). Its misroute packet is D:L1333. Do not ask WALTER to edit its own instruction file or to write in the collection repository: it declined both, correctly. The line as it stood: `archive/SCRATCH_ROTATED_2026-12-02.md` § Block 14.

## OLD line 49 (§ This session, first bullet): moves verbatim to the archive, § Block 10; read it on the page

### NEW line in its place

- **CLOSED OUT, the desktop working session of 12/02 (prome-99; five contexts, the last `89fc7ddf`): full boot 09:48 ET, reported PARTIAL; four restart checkpoints; end-of-day Standard closeout on Will's word 19:35 ET.** **Rulings of 12/02:** 805 A, 806 A, 807 A (the laptop, overnight); 809 D (C2), 810 A, 811 A, 812 A, 813 A, 814 A, 815 (C2), 816 A, 817, 818 A, 819 A; 808 open, on hold. **Nothing of PROME's is in flight:** PROME's five assigned windows and six of Will's seven others answered the closeout ask with a receipt; ZHAO had closed out at 17:34 ET (`memory/2026-12-02.md`); no timer survives this session. **Allowances:** C9 used 0 of 2. **Audit:** the day's audited closeout (WQ-485). ARGUS runs after this page freezes: a 12/02 ARGUS row in ORCH_LOG means it ran; none means it is owed at the next closeout. **Reads that do not reset:** tonight's rotation of this page, plan read 1 and result read 1 (`plans/2026-12-02_scratch-rotation-PLAN.md`) · LIQUID's `gate069_legs.py --since` 3 of 3, the ceiling (ACCEPT WITH RESIDUE) · the route-map edits for WQ-810, 811, 813 and 815, 2 of 3 each · OTTO's break rule 2 of 3 · DEWEY's loan-level report 1 · DEWEY's backtest 1 of 3 (counts reproduced; DEWEY's seven fixes UNREVIEWED) · from 11/30: the United Fidelity write-up, two fixes after its one read UNREVIEWED; the rebuilt flood synthesis, fixes after its one read unreviewed. **Owed from the 11/30 checkpoint:** The Information article body, if Will pastes it, goes to WALTER. **Offered to Will, his word needed (carried from the night of 11/30):** finish the two public DRAFTS in `AGENTS/DEWEY/output/` (fix one line, an independent read of the Florida piece, the Collier run, a how-it-was-done note) and say who the reader is; publishing either is a separate word. **Carried from the night of 11/30, not re-verified at the 12/01 or the 12/02 closeout:** five items (LIQUID's brief and RED's three points; REGINALD and the backtest; DAEDALUS's falsification asks on six briefs; DEWEY's Collier run; OSPREY's redesign build): `archive/SCRATCH_ROTATED_2026-12-02.md` § Block 13, from "LIQUID's brief answers". **Process changes 12/02:** 1 (documentation, an earlier context); none this evening. The five bullets this replaces: `archive/SCRATCH_ROTATED_2026-12-02.md` § Block 10 to § Block 13 and § Block 19.

## OLD line 50 (§ This session, second bullet): moves verbatim to the archive, § Block 11; read it on the page

*(no line in its place: folded into the NEW line above)*

## OLD line 51 (§ This session, third bullet): moves verbatim to the archive, § Block 12; read it on the page

*(no line in its place: folded into the NEW line above)*

## OLD line 52 (§ This session, fourth bullet): moves verbatim to the archive, § Block 13; read it on the page

*(no line in its place: folded into the NEW line above)*

## OLD line 53 (§ This session, the earlier-on-11/30 pointer bullet): moves verbatim to the archive, § Block 19; read it on the page

*(no line in its place: folded into the NEW line above)*

## OLD line 8 (the sessions before 12/01 pointer line): moves verbatim to the archive, § Block 17; read it on the page

*(no line in its place: folded into the NEW line above)*

## OLD line 21 (§ Next J, CORAL): moves verbatim to the archive, § Block 18; read it on the page

### NEW line in its place

- **J. CORAL:** Will's 11/17 hold (no new assignment; hold to its dated rows) stands, except for the go-deeper items he directed on 12/02 (D:L1404; PROME's packet to CORAL says so). A material answer goes to TERRY. **CORAL's launch briefs carry CATO's four tests** (cause not isolated; permission is not funding; dated horizon; search limits kept). Its flood rows: D:L784 (12/04) and D:L1244 (12/05). The line as it stood: `archive/SCRATCH_ROTATED_2026-12-02.md` § Block 18.

## Reads

**Read 1, the PLAN read (WQ-178), 2026-12-02 20:05 ET (`date`):** coldreader, Sonnet, read-only; about 40 items checked; ledger in the session scratchpad (not kept), its findings are all listed here. **Verdict: 1 ❌, 10 ⚠️.** Clean: both byte-identical passages, both pointer summaries apart from the flattening below, invariant (6), every block number, every D:L number checked, the TERRY brief, the older archive files, no contradiction with the unlisted lines.

**❌ fixed before the edit (1):** the day's ARGUS audit was placed nowhere and the spine audit was conditional on a stamp already past its week. NEW line 49 now carries an Audit sentence pointing at ARGUS's RUN-LOG row; NEW line 14 names spine audit 22 unconditionally (D:L1409).

**One-word fixes made (3):** "nine" replacement lines is ten (plan header and NEW line 9) · WALTER "closed out 19:38 ET" is "by 19:38 ET" (its own record says 19:34 ET, its commit 19:37 ET; 19:38 ET is when its message reached PROME) · "815 and 816 A" is "815; 816 A" (row 815 was ruled YES with the name QUBE, not by letter).

**Declared residue (the remaining ⚠️, NOT fixed, each as the reader stated it):**
- The plan cites `memory/2026-12-02.md` for events after 19:08 ET; the note's closeout section was appended after this read, before the freeze. The one reader launch of 12/01 with no receipt row is named there and on D:L1410, not on the page.
- OTTO's rows D:L1365 (dated 12/04) and D:L1367 are named in no NEW line; the reader did not find them in `state/CALENDAR.md`. RED's CHG-RED-059 colour decision (by 12/16) is reachable only through the archive block. "OTTO's charter and boot repair, 3 of 3" is not in the NEW read list (both episodes are at their ceiling and closed).
- The encodes desks owe are carried by their DOCKET rows only: D:L1363 (MARCO, WILL_QUEUE 800) is PENDING and unnamed on the page; so is CREED's (D:L1358).
- NEW line 49's pointer summary flattens two states: "OSPREY's redesign build" is listed as carried, but D:L1320 is RESOLVED with the build done 12/01 and only its third read kept; DEWEY's Collier run now has its own row, D:L1349 (12/03). The summary says "not re-verified"; read the rows, not the summary.
- NEW line 14 offers court-record fees for CORAL's "nine bankruptcy filings"; the unlisted § This session line also names PACER for the Cable One order. They are two separate offers; the reader could not source "nine" (it is CORAL's count in its 12/02 lender-scoping memo, `PROME/inbox/processed/`).
- The reader could not check: D:L1406's final state in the working tree, the daily note after 19:08 ET, whether ARGUS runs tonight.

**Budget:** plan read 1 of 1 spent. The result read follows the edit. Nothing in the residue changes a decision or an instruction that has no DOCKET row behind it.

**Read 2, the RESULT read (WQ-178), 2026-12-02 20:07 ET (`date`):** coldreader, Sonnet, read-only; about 70 items checked. **Verdict: 1 ❌, 4 ⚠️.** Passed by the reader's own commands: all 19 archive blocks byte-identical (`cmp`) to their old lines; the page diff is exactly the plan's hunks (19 lines out, 10 in, no other line differs); the 10 new lines match the plan's printed lines; spine audit 22 is unconditional and D:L1409 is the row the page says; every D:L number and path resolves; the rulings list, the five and seven window receipts, the carry-overs, the 26 link rows and the read counts agree with the daily note; `measure.py` 22,713 B at the read.

**❌ fixed after the read (1), and this fix is UNREVIEWED:** the Audit sentence of NEW line 49 pointed at a 12/02 ARGUS row that did not exist when the page was read (the audit runs after the freeze). It now reads: "**Audit:** the day's audited closeout (WQ-485). ARGUS runs after this page freezes: a 12/02 ARGUS row in ORCH_LOG means it ran; none means it is owed at the next closeout." The same sentence was changed in this plan's printed NEW line 49. The daily note's closeout section gained one Audit line saying the same. This is the one further edit a result read allows; no read follows it.

**Declared residue from read 2 (NOT fixed):** "no timer survives this session" on NEW line 49 is supported only by the tool record of this session (two timers and three one-shots cancelled at 19:30 ET), not by the note's closeout section · "three of them reads Will approved at 18:32 ET" on NEW line 14: the brief's rows say "Will approved the ask" without the time; the time is in the note · older archives head their blocks "## Block N", the pointers say "§ Block N" · OTTO's 12/08 row, the TERRY 797 and 798 encodes, MARCO's 800 and CREED's 792 are on no new line and are reached through § Block 8 and § Block 12 and their DOCKET rows (read 1's residue, seen again).

**Budget:** plan read 1 and result read 1 spent; the episode is closed. State: IMPLEMENTED and TESTED (the byte checks above); INDEPENDENTLY VERIFIED for everything except the Audit sentence.

**After both reads, 2026-12-02 20:18 ET (`date`): one sentence of NEW line 49 changed on the day's audit (ARGUS) ❌, and this printed plan line with it.** The page said all seven of Will's other windows "answered the closeout ask with a receipt". ZHAO's answer at 19:31 ET was that it had ALREADY CLOSED OUT (its last commits 17:34 ET); that is a different closeout state (WQ-249) and the commit PROME had named for it is a memo, not a closeout. The sentence now reads: "PROME's five assigned windows and six of Will's seven others answered the closeout ask with a receipt; ZHAO had closed out at 17:34 ET". Neither rotation reader saw this sentence in its final form; ARGUS's short re-check of the changed portion covers it, and its result is in `memory/2026-12-02.md`.
