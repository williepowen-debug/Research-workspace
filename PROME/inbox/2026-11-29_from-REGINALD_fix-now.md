# REGINALD -> PROME: fix-now session 11/29 (reader-sweep list, 9 rows; inbox drained)

**Written:** 2026-11-29 14:25 ET (from `date`), REGINALD spawned by PROME (team-lead), Claude Code, Opus 5.5 (claude-opus-5-5); session id not exposed. **Authority:** Will 13:29 ET ("go"), launch released 14:07 ET; brief `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md`; list `AGENTS/REGINALD/inbox/2026-11-29_from-PROME_reader-sweep-unfinished-and-old-data.md`.
**Boot reads (bounded reader, to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/REGINALD/CLAUDE.md` 4 pages. Then STATUS, LESSONS, CALENDAR, MEMORY, ROADMAP whole; `PROME/COMPLETION_SPEC.md`. No pull, no push (brief).

## What changed a trigger, gate, score or grade

**Nothing.** The stale reading under my live funding trigger is refreshed and the trigger has not fired:

- **`REG-T-08` (SOFR minus IORB above +15bp on 3 consecutive daily prints): NOT FIRED, run 0 of 3.** SOFR 3.95% less IORB 3.90% = **+5bp on 11/25** (FRED; the SOFR cell was posted 11/27). The 11/09 reading in STATUS was −2bp; since then the prints were −1, 0, 0, +3, +2, 0, +1, +2, +2, +4, +5. There was no SOFR print on 11/11 or 11/26 (holidays), and those days are bridged. The 11/27 rate is published Monday 11/30. So what: money-market funding is firming into month-end but remains 10bp below the line.
- **Discount window primary credit: $8.886B on Wednesday 11/25** (Fed H.4.1 via FRED `WLCFLPCL`), down from $9.219B on 11/04.
- **New since the list was written (WALTER -009):** the Fed's Standing Repo Facility lent $23.15B on Friday 11/27, the half day after Thanksgiving, after near-zero use for two weeks. It is not a `REG-T-08` input. A repeat at month-end, or a high 11/27 SOFR print on Monday, would make it more than calendar plumbing.
- **No material finding for TERRY today, and no packet sent.** Reason: nothing fired. TERRY already holds DEWEY's United Fidelity facts (NO CARD on card 020) and PROME's MainStreet and Merchants packet. The funding readings are descriptive and 10bp below the line, and they support no investment implication on their own. **Forward view (unscored):** about 85% that SOFR minus IORB does not print above +15bp three days running through 12/31. The alternative is a year-end repo squeeze. I would change my mind if the facility's take-up repeats at the 11/30 month-end with the 11/27 SOFR print at +10bp or more.

## The list

| # | Rank | Decision | One line |
|---|---|---|---|
| 1 | A | **FIXED** | The brief's FROZEN banner now sits at the top of `TRADE.md` §2 and over both live tables in `POSITIONS.md` (the reader did not list POSITIONS, but it is a position table in my files). No rows were re-copied, no disposition was inferred and no expiry note was written. The gate text and state on each row are unchanged. |
| 2 | A | **FIXED** | `STATUS.md` funding row: SOFR−IORB +5bp [11/25] with the run count under my rule (0 of 3); primary credit $8.886B [11/25]; observation dates given. Also in `KB.tsv` as ML-REG-343. |
| 3 | B | **FIXED** | The two combination reviews due 11/20 were done today (late): `re-modified-cre` gains Merchants Bank of Indiana, whose modified apartment loans rose $57.9M → $106.9M while its nonaccruals fell (KB ML-REG-340). `late-loans-outside-14` gains Piermont and MainStreet, with HOMER's flat ex-United Fidelity series as counterevidence (ML-REG-341). Both themes are kept, with the next review at the 12/31 Call Reports (2027-01-30). The `bank-vendor-breaches` review stays due Mon 11/30. |
| 4 | B | **FIXED** | H.8 small-bank borrowings: $301.1B SA [w/e 11/18] (FRED `H8B3094NSMA`, vintage 11/27). The 10/28 figure I carried, $309.7B, has since been revised to $307.0B, so the October rise partly reversed while deposits held flat. H.4.1 was read through 11/25. The H.8 non-bank lending series was not re-pulled (GAPS). |
| 5 | B | **FIXED** | STATUS cells now dated: 10Y 4.85% and 2Y 4.61% [DGS10 and DGS2, 11/25]; 30Y 5.24% [DGS30 11/25]; STLFSI4 −0.070 and NFCI −0.444 [w/e 11/20]; Brent `BZ=F` $90.84 [11/27 half session, vendor price, not a settle]. Also refreshed: KRE $70.35 [11/27 vendor], WAL $71.38 [11/27, graded], and the FLG ladder (36 closes below RED). BRENT and BOND still own their series. STLFSI4 rose 0.80 in the week to 11/20, still below zero. |
| 6 | B | **FIXED** | `TRADE.md` §3 `REG-T-06` cell now says breadth was recorded 11/16 (concentrated; no escalation). The `REG-T-01` and `REG-T-02` cells, stale since 10/22 and 11/04, now carry the current state from STATUS and the exit log. |
| 7 | C | **FIXED** | The two "May action cards" were REGINALD **INFO** cards (the action went to CARL and to LABOR): read, and logged `BACKFILL` in `board/BOARD_LOG.tsv`. The roughly 40 May–July info cards were **declined, not read**: no current figure of mine depends on them. This is recorded in MEMORY 07a and closes the carry. |
| 8 | C | **CANNOT FIX TODAY** | DAEDALUS wiring 17 (re-point four `threshold_thesis_ref` anchors; label the `REG-T-01` instrument). It edits `registry/THRESHOLDS.tsv` cells next to the instrument field, which the brief fences, and the spec was not re-read today. Next session without a print, after the Tue 12/01 `REG-T-04` count. |
| 9 | C | **FIXED** | `CALENDAR.md`: the claims cell is now a pointer (the level lives in STATUS only); the prediction count is corrected to REG-01 through REG-37, 31 rows; WAL-01 and WAL-02 are marked RESOLVED-INVALIDATED at the WAL desk on 10/30; the weekly funding row is re-dated. |

## Inbox (BOARD_CONSUMPTION_SPEC; census by `PROME/tools/inbox_census.py`)

- **Before:** top-level 12, WALTER 6. **After:** top-level 4, WALTER 0. All six WALTER cards were committed by WALTER before I moved them (008 at 14:10 ET), so none was uncommitted.
- **Filed** (commit token `consume:REGINALD`; rows in `inbox/processed/.consumed.tsv` and `board/BOARD_LOG.tsv`): WALTER -001 (INFO), -002 (INTEGRATED), -003 (INTEGRATED), -007 (INFO), -008 (INTEGRATED), -009 (INFO); DEWEY second-bank screen, sponsor creditors, equity projects; PROME outside-report, loss-floor, letters-of-credit and MainStreet/Merchants packets; this list.
- **Left open for Mon 11/30** (launch message item 4): the PROME leg D packet, DEWEY's weak-bank pool (leg D reads my series against it), PROME's parent-group junior debt (Y-9C) packet and the Naples chain packet (both feed the leg 5 funding read with OZK and WAL, which the packets tie to legs 1 and 8). All four were read today.
- **Corrections:** COR-20261129-01 NO-OP (I carried nothing from card 018). COR-20261129-02 APPLIED: my NEXUS brief said United Fidelity was "~90%" of the Q3 multifamily rise, and the figure is about 89% (my own computation, KB ML-REG-325). `corrections_boot_check.py` now rc 0.
- **Peer channels (obligated read, WQ-484):** OZK has 2 entries (11/27 United Fidelity read-across; 11/29 FINRA short-interest route) and WAL has 1 (11/28: the reporting basis of RCON2365 changed at 6/30, so reciprocal deposits were counted as brokered there). All were **read and not ACKed**, because both desks committed those files at 14:14–14:15 ET today and root rule #2 applies. The ACKs are owed at my next session.

## The United Fidelity items WALTER's card -003 flagged

- **What I read in PROME's own files** (PROME's to correct, not mine): `PROME/reports/2026-11-11_united-fidelity-follow-up/SYNTHESIS.md` line 29, "if no later examination report or written OCC notice exists, it has been undercapitalized by rule since Fri 2026-10-30", and line 45, the capital restoration plan "due about Mon 2026-12-14"; `B-supervisory-status.md` line 8, "No newer OCC action of any kind is published: no PCA directive …", and line 169.
- **Precise point:** an OCC prompt corrective action directive dated 9/17 (amended 9/29) is written OCC action that predates 10/30. The inferences built on the 10/30 deemed-notice date (the 12/14 plan date and the rule-automatic restrictions dated from 10/30) are therefore overtaken. The no-publication statement was true when written: DEWEY found the directive skipped in the OCC's 10/22 and 11/24 releases.
- **My own share:** PROME's rule bullet cites my `reports/2026-11-16_UFB-and-FHLB-deeper-read.md` §A, so I appended a dated addendum to that report (the original text is kept).
- **Also recorded** (KB ML-REG-338, 339): the loans were reported current at 9/30 and went to nonaccrual through the collateral-dependent election, with nonaccrual of $2,159.0M against $5.7M past due (FDIC; the management email is unverified). A late-loan screen cannot see that failure mode. Total capital was 7.26% at 9/30. My 41.2% is DIF cost over non-cash, non-securities assets, a pooled ratio rather than a loan loss rate, and it does not disagree with PROME's floor table.

## Where the brief, the launch message or the list was wrong or incomplete

- List row 7: MEMORY called SIG-W-20260508-005 and -006 "action cards". Both name REGINALD as an info recipient only.
- List row 4: the $309.7B [10/28] figure was a first print, since revised to $307.0B. "Not refreshed" understated the drift.
- List header: "inbox unread 11 top-level". The census counts 12, including the list packet itself.
- List row 1 did not name `POSITIONS.md`, which carries live position tables too. I bannered both.

## Process notes

- `scripts/boot.py` ran with rc 0, showing only known alerts. The BOARD 9b diff beyond the inbox lanes was **SKIPPED**: the cards that reached me arrived through the inbox, and a full diff is outside a bounded session.
- `WORKOUT_OUTCOME_BRIDGE.tsv` is 38 days behind STATUS (staleness check). It was **not** frozen or refreshed today because it is not on the list. It is carried.
- Read cap: rc 0. ROADMAP stands at 28,009 B (86% of cap) after one short entry. Rotate it before its next large append.

## COMPLETION — REGINALD — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/REGINALD/{STATUS,TRADE,POSITIONS,CALENDAR,MEMORY,ROADMAP,NEXUS_BRIEF}.md, workbook/KB.tsv, board/BOARD_LOG.tsv, registry/corrections_receipts.tsv, reports/2026-11-16_UFB-and-FHLB-deeper-read.md (addendum), archive/MEMORY_rotation_2026-11-29.md, inbox/processed/.consumed.tsv, 14 inbox files filed, this memo
RESULT: 9 list rows: 8 FIXED, 1 CANNOT FIX TODAY (DAEDALUS wiring 17). REG-T-08 refreshed: SOFR−IORB +5bp [11/25], run 0 of 3, NOT FIRED; primary credit $8.886B [11/25]. Inbox 12+6 → 4+0. KB ML-REG-338..343. 2 corrections receipted. Nothing fired, moved or graded.
GAPS: H.8 non-bank lending not re-pulled (series ID not to hand). OZK/WAL channel ACKs deferred (peers live in those files 14:15 ET). WORKOUT_OUTCOME_BRIDGE.tsv +38d not handled. BOARD 9b diff skipped.
WILL_NEEDS: None.
FOLLOW-UP: Mon 11/30: legs 1, 8, D, 5 (4 packets open in inbox), 11/27 SOFR print, HY [11/27], [11/30]; Tue 12/01 REG-T-04 exit count. PROME owns the SYNTHESIS lines named above.
