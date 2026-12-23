# Follow-up on the 12/22 boot brief: forecast basis, year-end coverage, corrections

**Written:** 2026-12-22 21:42 ET (`date`), LIQUID, laptop, on Will's instruction. No rule, gate, threshold or registered forecast changed.

## 1. Forecast bridge: junk spreads at 400 or wider by the 12/30 observation

**Cells left after 12/21: six** (12/22, 12/23, 12/24, 12/28, 12/29, 12/30). FRED carried no December 25 row in 2024 or 2025 (its history starts 12/26/2023). **My window counted seven future changes, not counting the start; that was one too many.**

| Chance of 400 | 12/18 forecast: from 371 [12/17], 8 cells, needs +29 | Now: from 357 [12/21], 6 cells, needs +43 |
|---|---:|---:|
| Resampled daily changes, last 60 | 32.0% | 4.7% |
| Same, last 250 | 8.9% | 0.6% |
| Same, last 773 | 8.9% | 2.1% |
| Overlapping windows, start 320 to 400 | 12.0% (25 of 208, five episodes) | **4.7% (10 of 212, three episodes)** |
| Same with 7 cells (as I published) | | 5.7% (12 of 211, three episodes) |
| My stated odds | about 12% | about 5% |

- **The level and the calendar moved it, not the method.** Either method alone gives a fall of this size. On the 773-day resample, distance alone takes 8.9% to 3.2%, time alone to 5.9%, both to 2.1%.
- **Why I switched:** resampling draws days independently, so it loses the clustering of bad days. Windows keep it. The switch raises the answer against the long resamples, and I did not say in the boot brief that I had switched.
- **Weight:** 212 starts are not 212 tests. The hits sit in three episodes (July to August 2024, March to April 2025, November 2026), latest-revised data, no 2020 or 2022. Read 5% as a rough judgment, plausibly 2% to 8%.
- LIQ-08 stays as registered (10%), LIQ-09 (38%).

## 2. January index change

The 8 to 19 bp (HY) and 60 to 230 bp (CCC) figures are outputs of assumed spread caps on SPHY holdings of 12/17, converted from price by my approximation. They are not bounds and not ICE's option-adjusted spread. ICE's treatment of defaulted bonds, other entrants and rating moves, and 12/31 prices are unknown. The 1/05 before-and-after comparison stands.

## 3. Year-end coverage (DOCKET, WALTER's charter, the intake config and MACHINE_LOCAL read 12/22)

| Channel | 12/30 | 12/31 | 1/04 |
|---|---|---|---|
| Funding alarm 079 | cannot arm (excluded) | cannot arm | cannot arm |
| Facility use | no desk assigned | LIQ-11 row is due, but no wake is attached; my grade is on 1/05 | no desk assigned |
| Official Fed or Treasury pages | no desk assigned | no desk assigned | no desk assigned |

**Confirmed (scheduled):** the Research-Intake lane collects news twice a day, seven days, with a "Fed lending / repo market" search, the watch phrase "standing repo facility" and the alert words "Fed emergency" and "emergency lending". It reads news, not the official pages: the Fed's press feed is not in it, nor is any facility or SOFR series. REGINALD's after-close row runs through 12/31 and covers bank-only programs, not market-wide ones.
**Assumed (needs a live session):** WALTER consumes that lane only when launched. PROME can ask me for a line on any day. KREW reads my latest line and, by its own rule, needs no same-day line while its odds are on.
**Unobserved while I am closed:** a same-day facility draw, and an announcement nobody in the news lane or a live desk catches. Both are recoverable on 1/05, so the cost is up to about six days' delay, not lost data. My silence is never an all-clear.

**Can title-only screening miss one? Yes, and it missed content on 12/22.** "Standing Repo Counterparties List Updated" adds Western Alliance Bank, effective 12/22. Desk operations can also carry neutral titles.

**Facility review condition, unchanged:** above $50B AND not back down once the turn has passed. A 12/31 spike alone is not a review. Last year: $74.6B [12/31/2025], $22.8B [1/02], $0.02B [1/05] (FRED RPONTTLD): that would not have been one.

**Gaps, named and not fixed:** (a) no confirmed same-day reader of either channel on the three dates; (b) the charter does not date when "the turn has passed" for the facility leg; 079's exclusions run through 1/05, which does not settle it.

## 4. Mail

SAM: agreed, replacement wording sent (`AGENTS/SAM/inbox/2026-12-22_from-LIQUID_day-tokyo-acts-replacement-wording.md`). PROME (TeraWulf): accepted for 12/29. CYPHER (Forte): no action warranted on its reported evidence.
