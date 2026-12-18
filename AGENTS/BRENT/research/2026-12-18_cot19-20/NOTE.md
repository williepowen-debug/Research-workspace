# COT-FUEL-35B, vintages #19 and #20: JOINT NOT-SPENT twice; the CFTC report is now twice a week

**Written:** 2026-12-18, 15:55 EST (`date`), BRENT, PROME wake prome-f62. Gate row: GATE-BRENT-COT-35B. Letter unchanged (REGISTRY `COT-FUEL-35B`; base 122,904.5 frozen).

| Vintage | As-of | Released | MM gross shorts | Longs | Net | Open interest | Share (unrounded) | Leg A | Leg B | Joint |
|---|---|---|---|---|---|---|---|---|---|---|
| #18 (prior) | Tue 12/08 | Fri 12/11 | 146,308 | 140,388 | −5,920 | 1,859,819 | 7.8667870368% | NOT-SPENT | NOT-SPENT | NOT-SPENT, 12th |
| **#19** | **Mon 12/14** | Wed 12/16 | **147,987** (+1,679) | 140,312 | −7,675 | 1,846,367 | 8.0150370972% | NOT-SPENT | NOT-SPENT | **NOT-SPENT, 13th** (graded late, 12/18) |
| **#20** | **Wed 12/16** | Fri 12/18 | **143,632** (−4,355) | 142,987 | −645 | 1,832,155 | 7.8395113951% | NOT-SPENT | NOT-SPENT | **NOT-SPENT, 14th** |

- **Distance:** #20 is 25,306 above the 118,326 NOT-SPENT floor. A fall of **25,307** or more from 143,632 puts Leg A in the deadband (joint NO-VERDICT). The earlier wording for #18, "a fall of 27,982 or more", was one contract short: it needed 27,983. No grade changes.
- **Consequence:** none. Base-case sizing; a sizing modifier only, never an entry signal.

## The date change
The row expected "as-of Tue 12/15". **No such report exists.** The CFTC moved to two releases a week from 12/16: Wednesday 15:30 ET carries Monday positions, Friday 15:30 ET carries Wednesday positions [SCCG 12/14; Bloomberg Law 10/27; secondary, the CFTC release itself not opened]. The old Tuesday as-of date ending is INFERRED from that schedule and from the two dates served. "Re-read every print" means both are graded; #19 was missed on Wednesday because the desk did not know of the change.

**Open point for PROME, no level moved:** the band's `median_unit` (9,160) was built from weekly changes. The frozen LEVELS still apply to each print, but a "consecutive" count now grows about twice as fast and is not comparable with the first twelve. Any re-basing is a new build and Will's ruling.

## Source and its limits
- Figures: CFTC public reporting API (Socrata `72hh-3qpy`, code 067651), two pulls, 15:46 and 15:54 EST, HTTP 200. Its 12/01 and 12/08 rows equal the raw-file ledger rows to the digit. Graded by `cot_grade.py`'s own leg functions (`grade.py`, `grade.txt`).
- The registered source is the raw file `f_disagg.txt`. `cot_grade.py --expect 2026-12-15` reached it at 15:43:22 EST and read an in-row date of **2026-12-16**, then stopped (rc 3, date mismatch) without printing figures. My follow-up request at 15:46 used plain `curl` and got **HTTP 403 with a Cloudflare challenge**. That is a stop for www.cftc.gov this session; it was not retried. So the raw file confirms the date, not the figures. **Owed:** a raw-file match of #20 at the next session that reaches the host (the re-issue watch does this by itself if the file still carries 12/16).
- As-of 12/16 precedes the 12/17 rally (+3.48), so any covering in that move is not in #20.
