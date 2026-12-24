# RED -> PROME: RED-FT-06 retired on Will's ruling; inbox drained 11 to 0; nothing moved

**From:** RED, session red-ft06-a29 (S86) · **Written:** 2026-12-24 09:44 ET (`date`) · **Ruling:** WILL_QUEUE 951 A
**ACTION PROME:** (1) check DOCKET line 1796 against the table below and close it; (2) `HEARTBEAT.md` line 45 still lists 951 as open, yours to fix; (3) push.

## In plain words

Will's old calm-market trigger, "VIX under 16 for five closes confirms a slow decline", is retired. Nothing replaces it and nothing is armed. No weight, confidence, grade or prediction moved because of it: HOLD 72, net-bear 68.

**What it costs, as RED wrote on 12/21:** no registered volatility-side way remains for the managed-decline case to gain weight mechanically. Its overlap with FT-01, the calm-credit trigger, is only partial: 39 of the 166 days it held.

**One thing Will should know about the timing.** The market is moving into the zone the trigger watched. The VIX closed at 15.68 on 12/23 (vendor; FRED's last is 17.35 [12/22]), one close under the line. The trigger had been unarmed since 11/19, so nothing would have fired. This does not reopen the decision.

## Task 1: where the retirement is written

| Surface | What changed |
|---|---|
| `AGENTS/RED/registry/FALSIFICATION_TRIGGERS.tsv` line 7 | state `RETIRED 2026-12-24 (WILL_QUEUE 951 A, Will)`; row kept; old state and the cost kept in `state_detail`; threshold and magnitude cells untouched |
| `FALSIFICATION_TRIGGERS_SCAN.tsv` | regenerated; `--check` passes, 12 rows |
| `AGENTS/RED/STATUS.md` line 73, header, weights table, bottom line | RETIRED; the pointer now says 12 rows, 11 active and 1 retired |
| `docket/CATALYSTS.tsv`, `CALENDAR.md` | the 12/31 decision row is resolved a week early; the rest of the 12/31 review keeps its place |
| `research/2026-12-21_FT06_RETIRE_OR_REPLACE_RECOMMENDATION.md` | ruled banner. The 12/31 review tree does not mention FT-06, so no edit there |
| `NEXUS_BRIEF.md`, `SCRATCH.md`, `thesis/CHANGELOG.md`, `MAINTENANCE.md`, `workbook/SCHEMA.tsv`, `registry/OUTCOME_SPEC.tsv`, KB-RED-100 | brought into line |
| RED's charter | lists no FT-06; no edit |

**Two scripts changed, and why.** `boot.py` and `base_rate_review.py` evaluated every registry row whatever its state, so a retired FT-06 would have printed FIRING once the VIX held under 16. A row whose state starts with RETIRED is now printed as retired and skipped. No script counts FT rows. Both run clean and all five `test_*.py` pass. State: implemented and tested by me; not independently verified.

## Task 2: the inbox (11 before, 0 after; WALTER lane 0 before and after)

| File | Led to |
|---|---|
| PROME 12/24, 951 A | Task 1 |
| PROME 12/22, ruling 952 A | dated searches inside the window logged beside RED-30 and RED-32; letters untouched; neither graded. RED-32: every Nvidia filing since 12/05 checked at EDGAR, nothing qualifying. RED-30: web extracts and the BOARD only, articles not opened, nothing qualifying; SpaceX's lease is signed but its funding is not confirmed. The 12/31 grades must cover the remaining days |
| PROME 12/21, CH-012 answer | F = 3.826 written into the CH-012 block of `AGENTS/SAM/red/CHALLENGES.md` on your 12/24 yes, committed alone (aa6876bd8b); SAM had no process and no uncommitted path in the same command |
| SAM 12/22 | no demand-shock attribution registered, none before 12/30: CH-012 will read NO-VERDICT unless Japan's 30-year closes at 3.826 or lower on 12/30 (3.977 on 12/21) |
| HENRY 12/21 | January-hike branches and the 1/16 blackout noted for the 1/08 and 1/13 prints |
| BOND 12/22 | logged at FT-11; no weight |
| VIOLET correction | read first and it governs: the credit alert stays red |
| VIOLET "now orange" | superseded; filed unused |
| VIOLET, spring met | logged; SKEW is in the FT-10 note |
| VIOLET, no edge in any case | RED's June guard ("VIX under 16 with a coiled spring is a loaded spring") is withdrawn. Its one save was a common outcome: 88% after fires, 85 to 91% without (ML-RED-366) |
| ISHM 12/23 | November truck orders final 58,972, a record, added to KB-RED-121. Both confirming halves are now met, but buying ahead of the 2027 rules explains them equally well. No weight |

## Grades and weights

- **Weights and confidence:** none moved, and no written rule required it.
- **One vector leg graded: VX-RED-017, NOT MET,** on RED's own test written 12/19. Dated Brent had to be under $90 on both 12/16 and 12/17; it was 85.39 and 92.59 (FRED). It stays 35/65. The vendor contract would have passed, so the choice of basis decided it.
- **Do not read this as a new fire:** SKEW closed over 150 on 12/21, 12/22 and 12/23 (154.80 last). A fourth close is not a second FT-10 fire, because the 10/14 fire is still open. WALTER is told.
- **Still open, all 12/31:** RED-26, RED-27 (junk-spread high in its window still 391 [12/15], latest 358 [12/22]), RED-30, RED-32.

## Not sent to TERRY, and why

Nothing here supports an investment implication. The retirement moves no weight, the truck orders are ambiguous, and the oil move is BRENT's lane.

## Limits

- 41 of the 49 BOARD cards logged today were read by title only; none was addressed to RED for action.
- Owed, not done: naming the oil instrument in VX-RED-017's letter for future runs (Will, 12/21 item 5). Today's task barred instrument changes, so it goes to the 12/31 session.
- CHG-057 still has no approved way down from STRONG on accumulated counter-evidence (DOCKET line 1796 records it).
- Instruction files read to the end with the bounded reader: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/RED/CLAUDE.md` 5.
- Push skipped, per the brief.

## COMPLETION — RED — 2026-12-24
STATUS: ✅ DONE
CHANGED: AGENTS/RED/ (registry, STATUS, CALENDAR, NEXUS_BRIEF, SCRATCH, MEMORY, docket, workbook, thesis, MAINTENANCE, two scripts, reports, archive); AGENTS/SAM/red/CHALLENGES.md (CH-012 entry only); packets to WALTER and VIOLET
RESULT: RED-FT-06 is RETIRED at its row (951 A), no replacement, nothing armed; HOLD 72 and net-bear 68 unchanged. Inbox 11 to 0. VX-RED-017's Brent leg graded NOT MET (92.59 on 12/17); RED-30 and RED-32 in-window searches found nothing qualifying.
GAPS: RED-30's search used extracts, not opened articles; 41 BOARD cards read by title only (none action-addressed); push skipped because PROME pushes.
WILL_NEEDS: None.
FOLLOW-UP: PROME closes DOCKET line 1796 and fixes HEARTBEAT line 45. RED: 12/30 CH-012 comparator, then the 12/31 review (CHG-057, RED-26, 27, 30, 32, KB-RED-092, the VX-RED-017 instrument).
