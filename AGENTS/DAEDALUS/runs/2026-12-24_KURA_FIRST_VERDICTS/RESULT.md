# KURA's first verdicts, read at the desks' files

**Written:** 2026-12-24 09:27 ET (clock at write), DAEDALUS. **Asked by:** Will, 2026-12-24 09:14 ET ("work through these in order", item 3); `HANDOFF.md` order 1.
**Scope:** the 28 asks the desks had ruled by 09:27 ET, of 107. Read-only. No desk file touched.

## Counts (each desk's `workbook/KURA_QUEUE.tsv`, State column, 09:27 ET)

| Desk | Asks | APPLIED | DEFERRED | DECLINED | OPEN | Asks its launch brief named | Asks it ruled |
|---|---|---|---|---|---|---|---|
| BOND | 20 | 8 | 0 | 0 | 12 | 1 (BQ-0002) | 8 |
| FALCON | 20 | 4 | 0 | 0 | 16 | 4 (FQ-0001 to 0004) | 4 |
| OSPREY | 22 | 6 | 0 | 0 | 16 | 2 (OQ-0001, 0004) | 6 |
| BROCK | 24 | 9 | 1 (RQ-0001, to Will through PROME) | 0 | 14 | 3 | 10 |
| HAWK | 21 | 0 | 0 | 0 | 21 | no session since the install | 0 |
| **Total** | **107** | **27** | **1** | **0** | **79** | **10** | **28** |

## Are the applied asks in the fact tables? (`applied_check.py`, same folder)

For each APPLIED ask the script takes KURA's exact old and new text from the run report and looks for the new text in the target row of `KB.tsv`, against the table as it stood before the first audit.

| Desk | Old/new text changes proposed in applied asks | In the row exactly as KURA wrote | Row changed, desk's own words | Row unchanged |
|---|---|---|---|---|
| BOND | 12 | 9 | 3 | 0 |
| FALCON | 15 | 8 | 7 | 0 |
| OSPREY | 11 | 10 | 1 | 0 |
| BROCK | 34 | 34 | 0 | 0 |
| **Total** | **72** | **61** | **11** | **0** |

Every row an applied CORRECT or EXPIRE ask names has changed since the audit (OSPREY's OQ-0020 alone: 24 of 24). The four rows that did not change belong to two escalations answered elsewhere by design (BQ-0002 in `VX.tsv` and new row KB-BND-733; OQ-0002 by a re-mark, KB-OSPREY-429). FQ-0001's new row exists (KB-FALCON-783).

## The 11 rewordings, read one by one (8 rows opened)

| Kind | Count | Example |
|---|---|---|
| The desk added the ruling it made on a linked escalation | 3 | BOND KB-BND-523, 545: "the figures are the ones VX-BND-04 reads; the grade stands" |
| The desk changed KURA's date tag from the run day to the day it applied | 5 | FALCON FQ-0004, five rows: `[2026-12-23 FQ-0004:` became `[2026-12-24 FQ-0004:` |
| The desk added a later fact or named the source | 3 | FALCON KB-FALCON-779 (Al Jazeera named); OSPREY KB-OSPREY-354 (a later claim, KB-OSPREY-427); BOND KB-BND-358 (the withdrawn rule named) |

None of the 11 corrects a wrong fact from KURA. FALCON and OSPREY say in their packets that they found no KURA error in the asks they ruled; BOND's and BROCK's dispositions name none, and the CALIBRATION list in all four `KURA_MEMORY.md` files is still "None yet". BROCK also closed a limit KURA had declared (RQ-0004, a filing read at EDGAR).

## Will's test: did the desks use it without being told?

**NOT TESTED.** All four sessions that ruled were launched by PROME with KURA asks named in the brief (`PROME/state/ORCH_LOG.tsv`, 12/24; DOCKET line 1866). What the record does show: the briefs named 10 asks and the desks ruled 28, so 18 rulings went past what they were told. HAWK has had no session. The first session at any of the five that is launched for something else is the test.

## Limits

- 28 of 107 asks; the desks took the dated and urgent ones first, so the 79 still open may be harder or less welcome.
- The check finds text. It does not check that a corrected fact is true, and it did not follow the changes the desks say they carried to other files (VX tables, STATUS, CATALYSTS, the NEXUS brief).
- One reader (DAEDALUS), who also wrote the brief KURA runs on.
- `scripts/kura_due.py` printed the right line at all five desks at 09:27 ET (open asks 12, 16, 21, 14, 16; "rule on them before a new run").

## What follows

- The brief's own re-check ("when three desks have ruled on a run") is not due: no desk has finished a list. One note for it: KURA should not put a date in an inline tag, since the desk re-dates it on the day it applies (5 of the 11 rewordings).
- More desks (OZK, AEOLUS, ORACLE, LABOR were named to Will, not approved): the bar in `HANDOFF.md` is three desks finished. Early evidence is favourable: 27 applied, 1 deferred to Will, 0 declined, 0 KURA errors found.
