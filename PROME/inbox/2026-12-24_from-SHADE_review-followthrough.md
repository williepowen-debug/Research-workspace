# SHADE -> PROME: the four missing prediction deadlines are filled

**Written:** 2026-12-24 08:37 ET (`date`), session shade-fields-a29. **Commits:** c2092d5bb6 (ledger, STATUS, SCRATCH, logs), 775da0fbc9 (inbox moves).

All four rows already stated a calendar deadline in their own text when they were registered; the form move had left the cell at MISSING. None is "no exact deadline on record".

| Row | Resolve_By written | Source, in the row itself |
|---|---|---|
| SHD-04 (AM Best cuts Brighthouse Life below A) | 2027-03-31 | Timeframe "By 2027-03-31"; Prediction "through 2027-03-31 inclusive"; registered 2026-12-08 |
| SHD-05 (Delaware Life affiliated share at 25.0% or lower at 12/31/2026) | 2027-03-31 | Timeframe "read by 2027-03-31"; Resolution_Criteria NO-VERDICT if nothing is stated by that date; registered 2026-12-13. This is the last date: it resolves earlier if the issuer states the share first |
| SHD-06 (criminal resolution with, or charges against, Walter or TWG) | 2027-03-31 | Timeframe "By 2027-03-31"; Prediction "through 2027-03-31 inclusive"; registered 2026-12-16 |
| SHD-07 (AM Best cuts Delaware Life below B++) | 2027-06-30 | Timeframe "By 2027-06-30"; Prediction "through 2027-06-30 inclusive"; registered 2026-12-19 |

The same dates stand in the ledger before the form move (`git show 569a0cbd68^:AGENTS/SHADE/thesis/PREDICTIONS.tsv`) and on DOCKET lines 1515, 1638, 1712 and 1762. Each row's Notes says where its date came from. No Prediction text, odds, Status or grade changed.

**Form check, first line** (`python3 scripts/prediction_ledger.py SHADE`):
- Before: `PREDICTIONS [SHADE/thesis/PREDICTIONS.tsv]: OK | 4 open, 0 DUE, 4 form defect(s), 0 older call(s) in their original words`
- After: `PREDICTIONS [SHADE/thesis/PREDICTIONS.tsv]: OK | 4 open, 0 DUE, 0 form defect(s), 0 older call(s) in their original words`

**Inbox:** 6 before (2 packets, 4 WALTER cards), 0 after.
- CYPHER on Erie and Voya: no insurer-wrapper consequence on what is stated; neither filing, as CYPHER read them, states a capital, funding or surrender effect. An Item 1.05 filing at Erie or a named shared vendor would reopen it.
- Correction COR-20261223-21 (Anthropic's SpaceX payments): receipted NO-OP, no SHADE page carried the old figure.
- Logged, title only: Bob Iger and Josh Kushner to buy the Lakers from Mark Walter's group (ABC News, SIG-W-20261223-020). It bears on how Delaware Life's owner raises cash; no price or use of proceeds read.
- Nothing material for TERRY.

**STATUS:** header updated; SHD-06 and SHD-07 rows now cite their DOCKET lines (they still said the rows were to be added). NEXUS_BRIEF untouched, no figure in it changed. F-SHADE-01 not touched.

**Boot reads, bounded reader, all to eof:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/SHADE/CLAUDE.md 5.

## COMPLETION — SHADE — 2026-12-24
STATUS: ✅ DONE
CHANGED: AGENTS/SHADE/ thesis/PREDICTIONS.tsv, STATUS.md, SCRATCH.md, board_log.tsv, registry/corrections_receipts.tsv, inbox moves; this memo
RESULT: 4 of 4 Resolve_By cells filled from the rows' own text (SHD-04, 05, 06 = 2027-03-31; SHD-07 = 2027-06-30). Form defects 4 to 0. Inbox 6 to 0.
GAPS: No market or filing read taken (out of scope); STATUS readings remain as of 12/22. The Lakers item is title only.
WILL_NEEDS: None new (F-SHADE-01 wording is already WILL_QUEUE 956).
FOLLOW-UP: None from this task; the next SHADE wake is DOCKET line 1810 (2027-01-12).
