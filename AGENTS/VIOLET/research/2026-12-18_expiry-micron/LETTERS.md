# VIOLET registered letter, 2026-12-18 (frozen at commit)

**Written** 16:30 ET Fri 12/18 (`date`), before any 12/21 session exists. Owner and grader: VIOLET. PROME registers the DOCKET row.

## VIO-PRED-14: VIX closes at 20 or higher by mid-January

**Letter:** VIX CLOSE **at or above 20.00** on at least one session from Mon **2026-12-21** through Fri **2027-01-15** (18 sessions; 12/25 and 1/1 are holidays; 12/24 is an early close and counts) ⇒ TRUE. All closes under 20.00 ⇒ FALSE. One close is enough.

**Series:** Cboe `VIX_History.csv`, column CLOSE, index points to two decimals, as first published. A date with a VIX row and no VIX9D, VIX3M, VVIX or SKEW row is a holiday phantom and not a session (KB-VIO-247). Anchor type: IMMOVABLE. If Cboe has not published a required row by 2027-01-20, NO-VERDICT, unless a published row already makes it TRUE.

**Probability: 55%.** Score: Brier.

**Starting point:** VIX 17.39 (vendor close 12/18, PROVISIONAL). The letter does not depend on it.

| Base rate, a close of 20+ within 18 sessions (`pred14_base.py`, Cboe History 1990 to 12/17/2026) | n | Rate |
|---|---:|---:|
| Start 16.5 to 18.5, non-overlapping | 185 | 52% |
| The same, since 2018 | 60 | 58% |
| The same, with a close of 25+ in the prior 20 sessions (as now) | 27 | 59% |
| Last session between 12/15 and 12/21 with VIX 16 to 19.5 | 12 | 50% |

**Why 55%:** between the plain base (52%) and the after-a-spike base (59%). Up: 20-session realized volatility 29.3, and the January and February futures at 19.60 and 20.41. Down: two holiday weeks.

**What it grades:** only whether the calm holds under 20. It does not grade dealer gamma, a second spike, or any trade.
