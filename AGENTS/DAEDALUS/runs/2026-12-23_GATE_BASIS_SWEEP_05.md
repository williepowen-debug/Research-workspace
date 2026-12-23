# Gate Basis Sweep #5 (2026-12-23)

**State:** COMPLETE for detection; owner replies OPEN. Written 2026-12-23 17:06 ET (`date`), one day over cadence. A review of gate WORDING: no market grade was made, checked or changed, and no gate is certified.

## Perimeter

| | Count |
|---|---|
| Rows in `PROME/GATES.tsv` | 20 |
| Read | 18, all LIVE |
| Not read | 2 retired TERRY rows (QQQ bounce put, 12/18; KRE follow-through, 12/15), both new since run 4 and terminal |
| Since run 4 | 13 rows gone, 2 new, 15 of the 18 live letters changed |
| BASIS-NAMED | 10: HY-REKILL, BRENT-COT-35B, FERT-G5, CORAL-MSI-01, BRK-R2, HOMER-THESIS-KILL, BRK-OTIC, REG-27, REG-29, REG-30 (run 4: 3 of 29) |
| BASIS-UNNAMED | 7: LIQ-069, LIQ-072, LIQ-076, LIQ-079 (fire half only), FALCON-001, FERT-G3, REG-28 |
| NOT GRADED | 1: OSPREY-001 (event legs) |
| OPERATOR-MISMATCH | 0 |

The rise from 3 to 10 named follows the wording repairs of WILL_QUEUE 834 A and others, but the reader differs from run 4's three, so part may be a stricter or looser eye.

## Procedure

1. Vintage, elements, boundary cases, actionable life: per gate in `2026-12-23_GATE_BASIS_05/READER.md` (one Opus reader, non-owner; state and grade columns withheld).
2. **Blindness was partial.** Definition surfaces carry owners' past grades; FERT's file also summarises run 4's finding on G3, so that read is not unanchored.
3. **Negative control, ALFRED API, run by DAEDALUS:** PAYEMS 2026-09-01 = 159,044 as of 2026-10-10 and 159,071 as of 2026-12-10 (values differ); invalid vintage 2026-13-45 returns HTTP 400. VINTAGE-PATH-VERIFIED for that endpoint. BAMLH0A0HYM2 2026-12-18 = 3.65 at both the 12/21 and 12/23 vintages.
4. Base-rate operators: none mismatched, by the reader; none recomputed.

## HIGH findings and disposition

| Finding | Checked at source by DAEDALUS | Disposition |
|---|---|---|
| LIQ-069 leg 1, holiday row in CCC's 5th-prior count | letter YES, grader NO | packet, P2, before the 12/28 cell |
| LIQ-072 legs 1 and 4, two comparators and two counts | YES | packet |
| LIQ-076, window when W2 lands late | letter YES, grader NO | packet |
| REG-28, no source can show an exit; closing time | YES | packet, P2 |
| FERT-G3 leg 1, year of the fifth round | YES | packet, P2 |
| OSPREY-001 legs (a), (c) | YES (the January 2026 example is the reader's) | packet |
| FALCON-001 leg 2 exclusion | YES for the window and attribution gaps | packet on those two only; the size of a "slowdown" was DECLINED by FALCON 12/02 and is not re-asked |
| FERT-G3 leg 2 | YES | NO ASK: wording HELD by WQ-834 A |

MED and LOW findings are the reader's, unchecked, and labelled so wherever sent. No second reader checked the ten gates called clean.
