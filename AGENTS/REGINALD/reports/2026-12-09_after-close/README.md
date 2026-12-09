# 2026-12-09 after-close (D:L1501, FOMC hike day): which file is what

| File | Pulled (ET) | Graded? |
|---|---|---|
| grade_settled_A.txt | 16:15:34 | YES: REG-38 window 12/04 -> 12/09 -0.55%, not TRUE |
| grade_settled_B.txt | 16:18:05 | YES: closes identical to A (volume only changed) |

Script: grade_settled.py (copied from ../2026-12-08_after-close/, window 12/09 added, plus a time guard that refuses to run before 16:15 ET; tested 15:56:47 ET, refused, rc 2). The Nasdaq witness (secondaryData, 4:00 PM close) is printed at the end of each file. Daily basket returns since 12/01 (from these files): 12/02 +0.40%, 12/03 -0.97%, 12/04 -0.36%, 12/07 -0.39%, 12/08 -0.66%, 12/09 +0.50%.
