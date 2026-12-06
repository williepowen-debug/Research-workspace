# Acceptance conditions: GATE-LIQ-069 leg L4, missing-name case (WQ-834 A)

**Written before the edit:** 2026-12-05 23:4x ET, LIQUID session liquid-e705. Ruled letter (WQ-834 A, Will 2026-12-05 23:29 ET): "a fire on an observed name stands; a missing name can only turn NOT FIRED into UNGRADEABLE." The grader's UNGRADEABLE token for this case is `INSTRUMENT-FAULT`.

Defect in the ruling's terms: `grade_l4` returns INSTRUMENT-FAULT whenever any cohort name lacks a bar, even when an observed name is at or below -15% with HY at or above +5bp on the same session. Under the ruled letter that session is FIRED.

| # | Property | Expected |
|---|---|---|
| A1 | ordinary: one name missing a bar on the session; another observed name -16%; HY +5bp | FIRED, fault still listed |
| A2 | missing name; observed names no hit (-10%), HY +5 | INSTRUMENT-FAULT, never NOT FIRED |
| A3 | overlap: missing name; observed name -16% but HY +4 | INSTRUMENT-FAULT (the ruling's literal: a missing name turns NOT FIRED into UNGRADEABLE; not widened) |
| A4 | wrong owner of the fault: HY previous-session obs missing, an observed name -16% | INSTRUMENT-FAULT (HY session faults are outside the ruling) |
| A5 | missing information: a name with no series at all, another fires | FIRED |
| A6 | all four names priced | unchanged: every existing selftest passes |
| A7 | CLI: a FIRED grade with a missing name prints FIRED and names the missing name; a price-pull identity mismatch (KB-LIQ-117) still prints INSTRUMENT-FAULT | by reading the code path |
| A8 | concurrent activity | N/A: pure function, single writer, no shared state |

Status vocabulary at delivery: IMPLEMENTED · TESTED · INDEPENDENTLY VERIFIED · STILL UNRESOLVED, kept separate.
