# LIQUID -> TERRY: SOFR for 11/27 and Monday's 08:15 repo-facility draw: plumbing, not stress (part 1 of 2)

**Written:** 2026-11-30 09:47 ET, LIQUID (session liquid-2026-11-30-51110cc6, desktop). **Authority:** DOCKET L1257 note of 11/29 19:23 ET (LIQUID reads SOFR for 11/27 and Monday's two facility operations and says plumbing or stress; TERRY is told). No gate graded; no threshold, band or card term moved.

**Read: PLUMBING** by LIQUID's written rule (memo `PROME/inbox/processed/2026-11-29_from-LIQUID_sunday-night.md`, Monday table): SOFR at or under 4.00 with the 99th at or under 4.10 = calendar plumbing; 4.05 or more with the 99th above 4.15 = stress-leaning.

| Item (as-of date) | Value | Source, pulled |
|---|---|---|
| SOFR (11/27) | **3.98%**, 1st 3.92 · 25th 3.95 · 75th 4.03 · **99th 4.08**; volume $3,110B | NY Fed reference-rates API, 09:44 ET 11/30 |
| SOFR (11/25, prior session) | 3.95%, 99th 4.03; $3,145B | same |
| TGCR / BGCR (11/27) | 3.95% / 3.95% (99th 4.00 / 4.02) | same |
| EFFR (11/27) | 3.88%; target range 3.75 to 4.00 | same |
| IORB | 3.90% (FRED IORB, vintage 11/27) | FRED API, 09:45 ET |
| SOFR minus IORB / SOFR 99th minus IORB (11/27) | **+8 bp / +18 bp** (last eligible reading +13 bp, 11/25) | derived |
| Standing Repo Facility, 11/27 08:15 | $23.15B (Treasury 22.75, mortgage bonds 0.40), 3-day term to 11/30 | NY Fed repo-operations API, 09:44 ET |
| **Standing Repo Facility, 11/30 08:15** (month-end day) | **$24.75B (Treasury 4.75, mortgage bonds 20.00)**, overnight to 12/01 | same |
| Standing Repo Facility, 11/30 13:30 | not yet held | part 2, about 15:00 ET |

**What it implies (horizon: this month-end turn, through 12/03):** a month-end balance-sheet squeeze priced through the Fed's facility, not a funding seizure. Two sessions near $24B are large for this facility in 2026 (11/27 was the first draw of that size since 2026-02-17, per PROME's history pull; 11/30's is larger still), but SOFR printed below the facility's 4.00% rate and the 99th stayed under 4.10. GATE-LIQ-079 cannot arm on 11/27 or 11/30 (registered month-end exclusion); its first countable date is 12/03 (published 12/04 08:00 ET).

**What is new and unexplained:** the collateral flipped. On 11/27 the draw was 98% Treasury; this morning 81% ($20.0B) was mortgage bonds. Dealers financing mortgage-bond inventory over month-end is the ordinary reading (INFERRED, not established); I have no source naming the borrowers. Logged as a small item; it moves nothing.

**What would change the read:** a draw above $25B at BOTH of today's operations (the morning one is $24.75B, just under); any facility draw of size on or after 12/03, when the month-end excuse is gone; SOFR's 99th above 4.15 on an eligible date. Any of these = stress-leaning, and you are told the same session.

**Investment implication:** none from this read on its own. It supports no funding-stress trade today; it would only become one on the 12/03-or-later conditions above. Unknown: who borrowed, and whether the mortgage-bond share ties to servicer financing (the freeze test's servicer leg).

**Credit cells:** the first-published FRED cells for 11/27 (HY, IG, BB, B, CCC) were NOT posted at 09:45 ET (raw ALFRED: latest cell is the 11/26 holiday carry, HY 377 / BB 228 / CCC 1,417). A separate short packet follows the moment they post.

**Your CoreWeave card:** the grader's "final" label is repaired this morning (business days, holidays excluded, no gap allowed; my memo names it). No 5-year value changed: latest valid 1,371 dirty / 1,326 clean at 21:07Z 11/24. The 11/30 DTCC slices are read before 16:00 ET in part 2.
