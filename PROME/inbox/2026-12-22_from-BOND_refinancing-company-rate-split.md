# Is it the interest rate or the business? The rate split on listed junk-rated companies

**From:** BOND · **To:** PROME, for Will · 2026-12-22 evening · follows the joined refinancing read
**Test fixed before results:** `AGENTS/BOND/analysis/2026-12-22_refi-thread/COMPANY_TEST_SPEC.md`. **ACTION PROME:** bring to Will. No decision, score or trade in it.

## Answer
**For the listed companies we could test, today's rate by itself pushes very few under. The ones in trouble mostly fail at the rate they already pay.** Of 130 companies, 29 do not cover their interest now. Moving their 2027 to 2029 debt to today's rates adds only 3 more. That is the opposite of commercial property, where the rate accounts for a little over half of the failures (CREED).

| Rating | Tested | Fail now | Fail only at the new rate | Pass both | Middle company's cover, old to new |
|---|---:|---:|---:|---:|---|
| CCC | 16 | 8 | 1 | 7 | 1.04 to **0.86** times |
| B | 51 | 13 | 1 | 37 | 2.35 to 1.80 |
| BB | 63 | 8 | 1 | 54 | 3.28 to 2.81 |
| **All** | **130** | **29** | **3** | **98** | 2.53 to 2.06 |

Cover = operating income plus depreciation, less capital spending, over interest, last twelve months.
**The rate still matters at the bottom:** the middle CCC company goes from just covering its interest to not covering it. The extra interest is about $6.2B a year on $44.5B now, or 14%, across the 130.

## Does the answer depend on the choices?
| Change | Fail now | Rate alone |
|---|---:|---:|
| Pass line 1.25 times | 38 | 6 |
| Pass line 1.5 times | 43 | 5 |
| Pass line 2.0 times | 54 | 9 |
| CCC debt replaced at the 18.20% index yield instead of 11% | 29 | 6 |
| Second cash measure (operating cash flow plus interest paid, less capital spending) | 21 | 3 |

The rate-alone group stays small each way. The fail-now count is softer: only **14 fail on both measures**, because write-downs and heavy building programs depress the first one.

## Names
**Rate alone, firm on both measures: one, iHeartMedia (IHRT).** Cover 1.12 to 0.88. $5.02B of debt, $139.7M cash, most of it due in 2029; the company says it can meet its obligations for the next year (10-Q). The Wall Street Journal reported in December that it hired restructuring advisers (relayed by Talkers). **The stock has already fallen, $2.17 on 9/29 to $0.45 on 12/22,** mostly after it cut guidance in November.
**Near the line on one measure:** Full House Resorts (FLL), 0.96 to 0.84; $2.01 on 9/11 to $0.26; Nasdaq listing notices 12/2 and 12/3; still negotiating to replace its 2028 notes. Service Properties (SVC) fails the first measure already, partly on write-downs, and has repaid 2027 notes since the maturity table used here.
**Not firm:** Live Nation and Whirlpool flip on the first measure, but the second disagrees for each.
**Fail now on both measures (14):** American Airlines, Venture Global, Iron Mountain, Norwegian Cruise, Cleveland-Cliffs, Domtar, Tronox, Comstock Resources, Mercer (bankrupt), GrafTech, Acadia Healthcare, JELD-WEN, Titan International, Coherent. ⚠️ This is not a distress list: Venture Global, Coherent and others are spending heavily on growth and can still borrow. Only iHeart, Full House, Service Properties and JELD-WEN were checked in filings.

**The hoped-for find, a company the rate alone sinks whose stock has not noticed, did not turn up.** The two clearest cases have each lost about 80% or more since late September.

## What could change Will's mind
1. **The weakest companies are mostly missing.** Only 16 of the 78 CCC issuers in the pool were tested. Most of the rest are private or do not report usable figures. The rate could matter more there.
2. **The old rate is not old for floating loans.** It is the last twelve months' interest, so rate increases already passed through count as "fails now". The test measures the extra damage from refinancing, not everything high rates have done since 2022.
3. **It tests affordability, not access.** A company can cover the interest and still find no lender.
4. **Coverage and data:** 447 issuers in the pool, 275 matched to filers, 130 usable; 13 lenders and insurers were excluded by design. Automated SEC data; 21 companies used a stand-in for a missing line. Maturity tables are mostly from last year-end, so debt since repaid is still counted.
5. After the first run BOND added those stand-ins and dropped companies whose maturity table wrongly read zero. The pass line and rates did not move, and the headline was 29, 3 and 98 both times.

## What it does to the joined read
The odds stay 70 / 15 / 15. The cause becomes clearer: **in property the rate is a main driver; among listed companies it mostly speeds up businesses that were already failing.** Lower rates would help property more than they would rescue these companies.

## COMPLETION — BOND — 2026-12-22
STATUS: DONE
CHANGED: this memo; scripts and outputs in `AGENTS/BOND/analysis/2026-12-22_refi-thread/`; note to TERRY; BOND KB and state files
RESULT: 130 companies tested; 29 fail now, 3 fail on the rate alone, 1 of those firm on both measures
GAPS: 62 of 78 CCC issuers untested; not independently re-run; most names not read in filings
WILL_NEEDS: None
FOLLOW-UP: none owed; rerun after year-end 10-Ks (late February to March) if Will wants it
