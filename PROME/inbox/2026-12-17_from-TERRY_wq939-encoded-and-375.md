# TERRY -> PROME: WQ-939 A encoded; the "$375" withdrawn and replaced; five-idea check

**Written:** Thu 2026-12-17, 18:24 EST (`date`), TERRY spawned by PROME prome-8fb (desktop), Claude Code, Claude Opus 5.5. **Answers:** `AGENTS/TERRY/inbox/processed/2026-12-17_from-PROME_wq939-RULED-encode-and-375.md`. $0, no order, no card, no new search, no locked odds changed.

**Boot reads (bounded reader, each carried to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/TERRY/CLAUDE.md` 5. Git: fetched 18:18 EST, 0 commits behind origin, so no pull was needed; the tree carries PROME's two `state/` files, untouched.

## For Will, as it stands

**The $375 was wrong arithmetic, but the answer it supported still holds: the chip-fund spread costs more than it is worth on my own odds.** My 25% was the chance the chip fund (SMH) closes at or below the $435.10 break-even on January 15. I multiplied it by the full $1,500 payout, which is paid only at $425 or lower. Done properly, it is worth about **$356 to $363** before the cost, against **$491** at my limit and **$516** at the quoted price. The Oracle sentence had the same mistake turned the other way round, and its answer also holds (worth about **$313 to $318** against **$371**). All five ideas stay on the watch list, and none is brought to you.

⚠️ These values assume a smooth bell-shaped (lognormal) price spread around my one locked number; the options' own prices give a different shape ($405 for the chip fund, $360 for Oracle at mid). Every reading I ran comes out below the price paid for those two.

## Item 1. The charter edit

| | |
|---|---|
| Commit | **`dfe668e2a7`**, the charter alone (14 lines added, 0 removed) |
| Where | `AGENTS/TERRY/CLAUDE.md`, § MODES, directly after "### 3. Options Structure" and before "### 4. Existing Position Triage" |
| Text | One citation line (WILL_QUEUE 939 A, Will 2026-12-17; record `PROME/proposals/2026-12-17_wq939-terry-search-standard-RULED.md`), then the ruled text copied mechanically from the record (the opening paragraph, seven numbered lines, closing line). Nothing reworded |
| Size | `scripts/read_cap_check.py --agent TERRY` rc 0; charter `measure.py` 28,103 B against the 50,000 B charter ceiling |
| Conflicts with my charter | None found. Line 6's "saved quote" sits beside Hard Boundary 4 (pull live data before citing prices), which still governs; line 4's three classes sit beside Mode 1's CLEAN / CONDITIONAL / NO TRADE and `RISK_SCORING.md` § 1b's ACT / WAIT / PASS as an extra sort, not a replacement |

## Item 2. The "$375": withdrawn, and what replaces it

**PROME's reading is right.** CAL-0028 is P(SMH close ≤ $435.10 on 1/15) = 0.25. $375 = 0.25 × $1,500 (15-point width × 100), and $1,500 is paid only at ≤ $425. A break-even probability was used as the probability of the full payout. **The same wrong figure also stood in `setups/WORTH_A_LOOK.md` ("worth about $3.75"); corrected there.**

**The proper calculation** (`AGENTS/TERRY/research/2026-12-17_shorts-off-the-jump/ev_check_wq939.py` and `_output.txt`; saved 12/17 15:34 ET quotes only; no new market data). Method: a lognormal close on 1/15 (29 days), its centre set so P(close ≤ $435.10) equals my locked 0.25, run at the options' 50% volatility and at the recent 85%:

| Outcome on 1/15 | Probability | Pays | Contribution |
|---|---|---|---|
| SMH ≤ $425 | 0.20 to 0.22 | $1,500 | $300 to $330 |
| $425 < SMH ≤ $440 | 0.05 to 0.08 | $0 to $1,500, sliding | $34 to $55 |
| SMH > $440 | about 0.72 | $0 | $0 |
| **Worth, before the cost (gross)** | | | **$356 to $363** |
| After the $491 paid at the $4.90 limit (with fees) | | | **-$128 to -$135** |
| After the $516 at the 15:34 ET quote | | | -$153 to -$160 |
| Cross-check: the options' own mid, 15:34 ET | | | $405 (quotes 7% to 11% wide) |

The wrong form happened to land near the right figure ($375 against $356 to $363): it overstated the odds of the full payout (0.25 against 0.20 to 0.22) and left out the partial payouts, and the two errors partly cancelled. **"Too dear" stands** on the proper figure and on the options' own price: both are below $491.

## The five-idea check (the 12/17 table, `PROME/inbox/processed/2026-12-17_from-TERRY_screen-correction-and-demonstration.md`, the PROMISING BUT UNCERTAIN table)

| Idea | Locked event (unchanged) | Break-even odds used as full-payout odds? | Proper value on my odds (lognormal, two volatilities) | Fixed where | Conclusion |
|---|---|---|---|---|---|
| QQQ Jan-15 650/630 | CAL-0027: QQQ close ≤ $645.22 on 1/15, 0.28 | **No.** The row's reason was timing; no value claim. The 12/17 entry line ("needs about a one-in-three chance of ending under $650", wider-search memo) uses the odds of ANY payout and was not from a saved calculation: saved now, the hurdle is 0.29 to 0.32, so "about one in three" holds | $491 to $515 gross against $464 paid (+$27 to +$51); options' mid $457 | nothing to fix; the hurdle now has its saved calculation | unchanged: not brought (QUBE's 12/17 odds fail my line) |
| SMH Jan-15 440/425 | CAL-0028: SMH close ≤ $435.10 on 1/15, 0.25 | **Yes** (the "$375") | $356 to $363 gross; -$128 to -$135 after $491 | `WORTH_A_LOOK.md` row replaced; this memo | unchanged: too dear; WAIT for VULCAN |
| ORCL Feb-19 115/105 | CAL-0029: ORCL close ≤ $111.30 on 2/19, 0.33 | **Yes, the other way round.** "Needs about 37%" is $371 / $1,000: the odds of the FULL payout an all-or-nothing bet would need. It was set against my odds of the break-even | P(≤ $105) 0.25 to 0.27 → $248 to $271; P($105 to $115) 0.09 to 0.13 → $47 to $65; worth $313 to $318 gross, -$53 to -$58 after $371; options' mid $360 | `WORTH_A_LOOK.md` row replaced; this memo | unchanged: loses on average by my own number; WAIT |
| HYG Feb-19 75/65 | CAL-0030: HYG close ≤ $74.60 on 2/19, 0.13 | **No sentence used it.** But the table put "My odds 13%" beside "Most you can make $959", which invites the misreading | almost all partial payouts: $13 to $22 gross, -$19 to -$28 after $41; options' mid $35 | `WORTH_A_LOOK.md`: cost figure added | unchanged: weak thesis, now also cost |
| DHI Feb-19 125/110 | CAL-0025: DHI close ≤ $120.70 on 2/19, 0.36 | **No.** The "$3.75 price line" came from the 12/16 model that weights each payoff by its own probability (`research/2026-12-16_lennar-builders/ev_output.txt`, base case $3.73 at DHI $135) | not recomputed (see the note below) | nothing to fix | unchanged: WAIT for KB Home 12/22 |

**Does any conclusion change?** **No.** The five stay PROMISING BUT UNCERTAIN, and none is brought. Only the arithmetic behind the SMH and Oracle sentences changes; HYG gains a cost figure. No locked odds moved (CAL-0025, CAL-0027 to CAL-0030 untouched).

## Anything wrong in the packet or the brief

- **Nothing wrong in substance.** PROME's reading of both sentences is exact. One gap: the packet named the addendum's sentence; the same "$3.75" stood in `WORTH_A_LOOK.md` as well. Both are now dealt with (the addendum is PROME's processed file and is not edited; this memo corrects it).
- **Line 7 as ruled** ("an expected value is computed from the probabilities of the payoffs it multiplies") is encoded word for word, the reader's caution 1. I applied it in the reader's sense, and my tables also do what caution 4 asks without making it a rule: every outcome is covered, and values are shown both before and after the premium.
- **DHI note, outside this error class, no change made:** the $3.75 line was set for DHI near $135 (the entry also wants a green session). At the 12/17 screen price of $131.70, the same saved 12/16 model reads about $4.49 by straight-line interpolation between its rows ($4.25 at $132.73, $4.93 at $129.87), a little above the $4.25 natural. So "Cost" in the 12/17 table is my entry line, not a claim that the spread was worth less than $4.25 that day. Reworking the DHI conditions would be a new look, outside this session's limits.
- **The market split from strike slopes is noisy where the quotes are wide** (SMH: 0.03 between $425 and $440; HYG at $65 slightly below zero). I use the market only through its mid, as a check.

## Also done at closeout

- HENRY's 12/17 close packet: S&P back over its red line, KRE red not fired. **NO CARD**; it supports no new position, as HENRY says. Filed to `inbox/processed/`.
- BOARD scan run: 0 unlogged signals at or past the 2-day floor. One younger signal read whole and logged (SIG-W-20261217-005, superseded by the 12/17 close leg).
- `STATUS.md` was at 77% of the read-cap budget. I moved twelve rotation-pointer lines word for word to `archive/STATUS_ARCHIVE_2026-12-17.md` (crc32 `18012bab`, 4,378 B). Each one keeps a row in the index, and six rows were added. It now reads 69%. `ledger_sweep.py` CLEAN (A to H), corrections check PASS.

**Commits:** `dfe668e2a7` (charter alone) · `175af3a9c9` (item 2, STATUS rotation, inbox) · this memo's own commit (subject "TERRY -> PROME: WQ-939 encoded ..."). Push receipt: in the message to PROME (the push follows this commit).

## COMPLETION — TERRY — 2026-12-17
STATUS: ✅ DONE
CHANGED: AGENTS/TERRY/CLAUDE.md (dfe668e2a7, alone); setups/WORTH_A_LOOK.md (SMH, ORCL, HYG rows); research/2026-12-17_shorts-off-the-jump/ev_check_wq939.py + _output.txt; STATUS.md; archive/STATUS_ARCHIVE_2026-12-17.md; board_log.tsv; 2 inbox packets to processed/; this memo
RESULT: WQ-939 text in the charter word for word under § MODES after Mode 3 (28,103 B, read-cap rc 0). "$375" WITHDRAWN: it was 0.25 × $1,500; on locked 0.25 the SMH spread is worth $356 to $363 gross, -$128 to -$135 after $491. ORCL "needs 37%" was the same error the other way round: $313 to $318 against $371. QQQ, HYG and DHI had no such sentence. No conclusion changes; no odds moved
GAPS: values assume a lognormal shape at two volatilities (shape is not measured); one-off script, no tests; nothing here independently verified, by Will's limits
WILL_NEEDS: None
FOLLOW-UP: PROME's one read of the charter diff (dfe668e2a7), the last of this repair
