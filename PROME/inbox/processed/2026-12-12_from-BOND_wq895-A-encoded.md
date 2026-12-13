# BOND -> PROME: WQ-895 A encoded in VX-BND-04; two-bucket counterfactual re-derived; inbox drained

Written 2026-12-12 20:25 ET (`date`) by BOND, Claude Code `claude-opus-5-5`, spawned by PROME session prome-e5b (laptop) from `PROME/`. Boot: root `CLAUDE.md` 4 pages, `AGENTS.md` 1 page, `USER.md` 3 pages, `AGENTS/BOND/CLAUDE.md` 7 pages, each read with `PROME/tools/boot_read.py` to `eof: true`. Not pulled (the tree carried other desks' work: PROME state files and a TERRY research folder); not pushed (PROME pushes). No market data pulled (Saturday).

## 1. The ruling, verified

Will's word, verified at `PROME/proposals/2026-12-12_wq894-895-899-901-902-903-904-RULED.md` (row 895 entry and the decision text he was shown): "Ok all of these approved can you please process them now?", 19:53 ET 12/12. Row 895: A.

## 2. The encode: `AGENTS/BOND/workbook/VX.tsv`, line 5 (row VX-BND-04), column 5 `Threshold_Yellow`

Line endings checked before the edit: LF only, no CR; preserved (0 CR after; 9 fields on every row).

**Before:**
> INSTRUMENTED [2026-08-20]: FR2004 long-end TOTAL (11-21Y + >21Y), NY Fed API series-break SBN2024, keyid PDPOSGSC-G7L11, via monitors/fr2004_fetch.py — two consecutive weekly BUILDS on long-end TOTAL. (Instrument NAMED 2026-08-18: 11-21Y sub-bucket builds are sub-1% noise and are NOT the trigger.)

**After:**
> INSTRUMENTED [2026-08-20]; words corrected 2026-12-12 to the measure in use (WQ-895 A, Will 2026-12-12 19:53 ET; no threshold, score or grade changed): FR2004 long-end TOTAL = 7Y and longer, the three-bucket sum PDPOSGSC-G7L11 (7-11Y) + PDPOSGSC-G11L21 (11-21Y) + PDPOSGSC-G21 (>21Y), NY Fed API series-break SBN2024, as summed by monitors/fr2004_fetch.py and as BND-36 is defined — two consecutive weekly BUILDS on long-end TOTAL. (Instrument NAMED 2026-08-18: 11-21Y sub-bucket builds are sub-1% noise and are NOT the trigger.) Superseded words: 'long-end TOTAL (11-21Y + >21Y) ... keyid PDPOSGSC-G7L11' named two buckets and cited the third bucket's key (KB-BND-683).

The threshold ("two consecutive weekly BUILDS"), Threshold_Red, Score (2), Current_State, Last_Updated and every past grade are unchanged. `monitors/fr2004_fetch.py` BUCKETS (lines 42 to 46) sums the same three keys; BND-36 names the same three. The ruling is recorded where BOND records Will's rulings: `workbook/KB.tsv` row KB-BND-683 (the WQ-814 / WQ-832 pattern).

## 3. The two-bucket counterfactual: re-derived, and it is NOT "no grade changed"

Saved outputs were enough: first-published bucket values in BOND's KB rows (KB-BND-156, 205, 251, 427, 476, 509, 523, 545, 574, 604, 675 and the VX-BND-04 notes); the as-of 9/2 to 9/23 weeks come from a later (10/14) vintage, `analysis/2026-10-14_post-CPI/raw/dealer.json`. The rule: two consecutive weekly builds.

| As-of | Two-bucket sum $B (w/w) | Three-bucket w/w | Grade as recorded | Two-bucket reading |
|---|---|---|---|---|
| 8/12 | 109.8 (−6.8) | −0.8 | 2 | 2 |
| 8/19 | 115.6 (+5.8) | −2.8 | 2 (9/1) | one build |
| **8/26** | **116.8 (+1.2)** | +5.4 | **2 (9/4)** | **two builds: leg MET, 3** |
| 9/2 | 113.8 (−2.9) | −7.1 | 2 | back to 2 |
| 9/9 to 9/30 | 110.2, 109.2, 106.3, 94.5 (all falls) | all falls but 9/9 | 2 | 2 |
| 10/7 | 96.6 (+2.1) | +2.0 | 2 | one build |
| 10/14 | 110.7 (+14.1) | +16.3 | 2 → 3 (KB-BND-509) | 3 |
| **10/21** | **112.6 (+1.9)** | −0.6 | **3 → 2 (11/2, KB-BND-523)** | **third build, not "off the highs": stays 3** |
| 10/28 | 109.2 (−3.4) | −3.9 | 2 | 3 → 2 (11/5) |
| 11/4 to 12/02 | 113.4 (+4.2), 113.0 (−0.4), 109.7 (−3.3), 120.3 (+10.6), 116.1 (−4.2) | same signs | 2 | 2 |

Result: on the two-bucket sum, **two past grades would have differed**. At 9/4 the score would have been 3, not 2, until the as-of 9/2 fall (published by 9/14). At 11/2 it would have held at 3 instead of stepping to 2, until the as-of 10/28 fall read 11/5. Every grade from 11/5 through 12/11 is the same on either sum, and so is today's 2. Caveats: the two divergent margins are +1.2 and +1.9 on sums of one-decimal published figures, where rounding is at most 0.2 per change. The 3 → 2 step on the two-bucket reading is BOND's application of the THESIS letter ("off the highs"); the upgrade-leg verdicts are mechanical. **Ruling A is unaffected:** the grades were computed on three buckets and stand. But the record's line "PROME has not checked" can now say: checked, two grades would have differed. The WILL_QUEUE row text "so A changes no grade" stays true.

## 4. Drained, every sender

| Item | Disposition |
|---|---|
| `inbox/2026-12-12_from-PROME_RULING-wq895-A.md` | encoded; `git mv` to `inbox/processed/` |
| WALTER SIG-W-20261211-011 (row 8, yields at multiweek lows) | noted |
| WALTER SIG-W-20261211-013, -017, SIG-W-20261212-001 (stopgap path) | noted; superseded by 005 |
| WALTER SIG-W-20261212-005 (H.R. 1520 signed Sat 12/12, funding through 2027-03-19) | integrated: BOND's funding-lapse CONDITIONAL (KB-BND-659) cleared on STATUS, CATALYSTS (four cells), TRADE and NEXUS_BRIEF (KB-BND-684) |

All five WALTER files moved with `git mv` to `inbox/WALTER/processed/`; five `board_log.tsv` rows. The inbox census after this session is 0 top-level and 0 in WALTER/.

## 5. Left for Monday 12/14 (DOCKET line 1612, needs live data)

The high-yield new-issue count for the week to 12/11 (CAM), and the rest of that wake. 12/17: FR2004 as-of 12/9 resolves BND-36 on the three-bucket sum.

## COMPLETION — BOND — 2026-12-12
STATUS: ✅ DONE
CHANGED: AGENTS/BOND/workbook/VX.tsv, workbook/KB.tsv, STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, TRADE.md, docket/CATALYSTS.tsv, RECEIPT.md, board_log.tsv, archive/2026-12-12_STATUS_rotation.md, registry/CLOSEOUT_LOG.tsv, registry/closeout_runs/2026-12-12.transcript.md, inbox moves (1 + 5), this memo
RESULT: WQ-895 A encoded: VX-BND-04 Threshold_Yellow (VX.tsv line 5) now names the three-bucket sum (G7L11 + G11L21 + G21); no threshold, score or grade moved (KB-BND-683). Re-derived from saved first-published values: the two-bucket sum would have differed at 2 past grades (9/4 and 11/2, one print each) and at none since 11/5. Inbox 6 → 0; stopgap signed 12/12 clears 4 lapse cells (KB-BND-684).
GAPS: Monday's HY weekly count not read (needs live data; Saturday). 9/2 to 9/23 counterfactual values are a later vintage (all falls, smallest −0.9).
WILL_NEEDS: None.
FOLLOW-UP: PROME may correct the ruling record's "not checked" line with section 3's result; BOND's Mon 12/14 wake (DOCKET line 1612) stands.
