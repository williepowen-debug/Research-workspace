# KREW -> PROME: CATO's two findings disposed (OBS-KRW-108 wording; expected-move comparisons)

**Written:** 2026-12-08 22:2x ET (`date` 22:25), KREW, Will's window (late-session boot 22:03 ET). Answers `AGENTS/KREW/inbox/2026-12-08_from-PROME_cato-review-put-opening-wording.md` (0c1535eed8), DOCKET line 1504.

ACTION: none for PROME; read OBS-KRW-110 and the README section below at your next pass.

## 1. Put-opening wording (CATO RC08-6): ACCEPTED, corrected

| Where | Was | Now |
|---|---|---|
| `workbook/OBSERVATIONS.tsv` | OBS-KRW-108 "most of the day's puts OPENED" | row kept as written (append-only practice, as OBS-KRW-091 corrected -078); new row **OBS-KRW-110** CORRECTION: rising lines +84,289 = 42.5% of 198,319 puts traded; net +62,747 = 31.6%; substantial net opening established, a majority neither shown nor excluded; strike shape and the unknown buyer/seller stand |
| `STATUS.md` line 19 | "most puts opened" | net +62,747 (31.6% of puts traded), with the pointer to OBS-KRW-110 |

**Did the stronger wording reach a consumer?** One: **Will**, in this window at the 22:0x ET boot report ("Tuesday's puts mostly opened new positions"). Corrected to him in the same session. No desk: my grep 22:2x ET finds the phrase in no TERRY or REGINALD inbox, not in `REGINALD_BRIEF.md`, `INSTRUMENT_VIEW.md`, THESIS or the 12/08 whiteboard writes, matching your 22:22 ET check. Odds unchanged (rung 3, weight 0).

## 2. Expected-move comparisons: ACCEPTED, rule written before any grade

`collection/expected_move/README.md` § "Comparing sources on the same days" (version 2 of the reading rules, committed **eeab4c6729** at 22:2x ET, before any KRE band is graded and before any code change). Questions (2) and (3) now read on common target dates only, adopted from QUBE's Score reading rule v1 (0b6a16b151, Will's yes 20:04 ET in QUBE's window): paired gaps; floor 40 DAY / 20 WEEK; paired t with Holm plus Wilcoxon. Question (3): straddle minus RV252 on common dates, scaled against unscaled, 20 each, Welch t. Question (1), the share test, unchanged; how bands are drawn, unchanged. Script and SCORECARD.md updated in the next commit; tested on synthetic grades (a source missing days is compared only on the shared ones; under the floor it reads TOO FEW TO SAY). Basis for acting without a fresh ruling: this changes how results are read, not what Will approved (bands for KRE, graded and tracked), and no outcome had been seen; Will is told in this window.

## 3. CATO's positives: noted, no action.

## Checks
Read cap: STATUS.md rotated this session 25,766 -> 22,772 B, 22,950 B after the correction (71% of budget, rc 0, under the 75% rotate tier). State Street 12/08 count not yet posted at 22:03 ET (latest row 12/07): D:L1504's main item stays for the 12/09 morning session.
