# 2026-12-08 after-close (D:L1501): which file is what

| File | Pulled (ET) | Graded? |
|---|---|---|
| grade_run1.txt | 16:13:48 | NO: before the 16:15 settle line |
| grade_run2.txt | 16:13:58 | NO: before 16:15 |
| grade_settled_run.txt | 16:14:53 | NO: before 16:15 (the name is wrong; kept as written) |
| grade_settled_A.txt | 16:15:33 | YES: REG-38 window 12/03 -> 12/08 -1.39% |
| grade_settled_B.txt | 16:18:01 | YES: closes identical to A (volume only changed) |
| partials_run.txt | 16:18:13 | day 12/07 -> 12/08 and the 12/04 -> 12/08 partial |
| nasdaq_witness.txt | 16:18:40 and 16:18:47 | second witness; the 4:00 PM close is in secondaryData |
| efts_run1.txt, efts_run2.txt, ctx_*.txt, obdc_lookup.txt | about 16:16 to 16:20 | BROCK ask, EDGAR full-text search and 10-Q context (KB ML-REG-377) |

Scripts: grade_settled.py (copied from ../2026-12-07_REG-38/, window 12/08 added), partials.py, efts_search.py, ctx.py.
