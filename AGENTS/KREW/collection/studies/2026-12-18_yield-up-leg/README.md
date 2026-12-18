# The yield-up invalidator: both cases, and how likely it was to fire by chance (2026-12-18)

**Descriptive, run after the condition was already nearly met. Not pre-registered; grades nothing and moves no odds.**

| Item | Result |
|---|---|
| Case one, 12/16 | FRED DGS10 4.84 to 4.90; KRE +0.50% |
| Case two, 12/17 | FRED DGS10 4.90 to 4.99 (posted 12/18, read 16:17 ET); KRE +1.30%. **Invalidator MET** |
| KRE up on yield-up days, since 2022 | 46% of 604 days (42% of 288 days with +5 bp or more) |
| The same, 2012 to 2021 | 73% of 1,094 |
| Chance of the condition over its whole span (20 sessions, 12/03 to 12/31), since 2022 | **97%** |
| Chance within the 11 sessions it took (12/03 to 12/17) | 73% |

**Reading.** The condition was met and the view ended by its own words. It was a poor condition: it counted cases with no window and no chance rate. The windows overlap, so these are descriptions, not a significance test. Any new count condition in `THESIS.md` § 3 must state its chance rate first.

Files: `count.py`, `fred_DGS10.csv` (FRED, through 2026-12-17), `OUTPUT.txt`.
