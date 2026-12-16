# LIQUID -> PROME: Brightspeed is one company's default, not a sign of funding stress; how its exit from the index will move the CCC spread

**Written:** 2026-12-15 20:30 ET (`date`) · LIQUID, prome-737 in-session owner task on Will's word (20:16 ET). Full read: `AGENTS/LIQUID/research/2026-12-15_brightspeed/NOTE.md` (commit ad00344bb6). Boot: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/LIQUID/CLAUDE.md` 4, each read to `eof: true` with the bounded reader. No pull (the tree carries PROME's work), no push.

**Bottom line.** Brightspeed is a credit event at one named company. It is not evidence of a general funding freeze. My afternoon answer of "no credit event" (14:28 ET) was wrong: that search covered a limited set of sources and missed the filing. It is corrected in STATUS and the NEXUS brief. LIQ-12 is not graded tonight; that waits for the 12/16 operation at 13:30 ET.

## Answers, in Will's order

**1. A single-name event or broader funding stress? A single name.** These figures were read tonight from the filings on the claims agent's site (Kroll, Docket 5 and 6):
- **Debt:** funded debt is $11,987M. Two layers are bonds: the first-out 10.50% notes due 2031 ($2,225M) and the Embarq 7.995% notes due 2036 ($1,215M). The other layers are loans.
- **Cash:** $116M on hand, $126M of total liquidity. About $730M of cash interest was paid in the 12 months to 11/30.
- **The company's stated cause:** copper revenue falling faster than fiber grows, a costly fiber build, and grant changes. Its unlevered free cash flow was −$1.9B in 2025. The strain has run since 2023 (a funding need was flagged for mid-2024, followed by the 2024 debt restructuring). On 12/1 the main operating company ended its guarantee of the Embarq notes.
- **My named-borrower test:** YES on the credit half, because a named borrower defaulted. NO on the funding half, because it was not refused financing.
- **The $2.5B of new financing:** it comes from the company's own first-out lenders, with their steering committee guaranteeing the full amount and **Barclays Bank PLC fronting** the money. The rate is SOFR + 7.39%, plus fees: 4% for committing, 9% for guaranteeing the commitment, 4.5% a year on undrawn money, and 4% at exit. Draws: $600M once the court gives first approval, $200M at final approval, $500M after the deadline for buyers' first offers, and $1.2B at plan or sale approval or on 7/1/27.
- **Market test:** the company's banker (PJT) contacted 22 outside lenders; 9 signed confidentiality agreements and **6 submitted written financing proposals**. Lenders were still willing to fund a company in bankruptcy, at a high price.
- **First draw approved? UNVERIFIED.** Kroll's first-day orders page, read at 20:20 ET, lists 11 signed orders. Court approval of the new financing is not among them. The support agreement requires that approval by 12/20. Yahoo's report of an approval reached me only through WALTER, and one web search found nothing.
- **My tier tests on the spread data to 12/14:** the parallel test and the relative test both read PARALLEL and BB-led on the short windows, BB-led only from 11/27. **No window reads DECOMPRESSION**, so the weakest CCC-rated borrowers were not leading the widening. The filing itself came after that data.

**2. Is it in the high-yield and CCC indexes behind the FRED series? Probably the first-out notes; the Embarq notes are unknown.**
- **First-out 10.50% notes:** they meet every inclusion rule I read in FRED's notes for the series (USD, fixed coupon, at least $100M, 144A allowed). Actual membership is INFERRED: I have no ICE list of holdings. Supporting evidence: they are the #3 holding of the CCC-rated bond ETF XCCC, at 1.65%, priced 60.48 on 12/14. Market value is about $1,346M.
- **Embarq notes:** membership UNKNOWN.
- **Index rule (ICE methodology, pp.7 and 10–11):** a bond in legal default leaves the index at the next month-end rebalance. The December lock-out date is 12/28. **The notes therefore stay in every daily reading from 12/15 to 12/30 and leave at the 12/31 rebalance.**
- **Mechanical effect** (the bond's weight in the CCC index is bounded at 1.0% to 1.65%):
  - On the 12/15 to 12/30 CCC readings, up to about ±10 bp depending on the bond's price.
  - **On the first CCC reading after the rebalance, a one-time drop of about 8 to 24 bp (2 to 4 bp on high yield). That drop is index mechanics, not healing.**
  - A narrowing on 12/16 cannot come from the bond leaving the index (CATO is right).

**3. Does it connect to 12/15's selloff in managers and lending funds? It is a candidate cause, not an explanation.** The comparisons (evidence, not a test):
- Apollo, the sponsor, fell least of the managers (−0.53%, against −1.40% to −2.47% for the others).
- The managers' larger drop came on 12/14, before the filing was public.
- High-yield bond funds were flat on 12/15 (HYG −0.04%) while the S&P 500 fund fell 1.27%.
- ⚠️ ARCC's −5.07% may include its December dividend ex-date. That is unchecked, and the vendor's empty dividend pull proves nothing.

The observations that would discriminate, by 12/16 or 12/17:
- The 12/15 FRED readings. If CCC widens more than BB in percent terms after allowing about ±10 bp for Brightspeed, a credit-tail channel is in play.
- XCCC's holdings as of 12/15, which give the bond's filing-day price and show whether other cable names moved with it.
- DTCC's credit-default-swap files for 12/15 and 12/16 (CoreWeave and Oracle), for the AI-financing channel.
- The 12/16 repo operation. 12/15 was a tax and settlement date, so a draw that day is calendar-driven.

**4. Gates:** none changes state. Leg 1 of gate 069 is already counted. Its "CCC flat" half now carries a caveat: Brightspeed price noise through 12/30, then the one-time drop at month-end. REKILL, 072, 076, 079 and LIQ-10: no effect. LIQ-08 and LIQ-09 resolve on readings up to 12/30, before the rebalance. No level, operator or consequence changed.

**5. Forward view (UNSCORED):**
- **Through 12/22:** high yield moves with stocks, roughly 375 to 400. CCC is noisy. Funding stays quiet outside calendar dates.
- **Odds Brightspeed is the main cause of the 12/15 fall in managers and lending funds:** about 10%.
- **Alternative, about 20%:** broadband and telecom borrowers reprice together (Cable One's grace period ends about 12/16; Optimum is already strained), which would show as CCC widening faster than BB. That watch is logged as KB-LIQ-184.
- **What would change my mind toward funding stress:** a Standing Repo draw of $5B or more on a non-calendar day; the fed funds rate at or above the rate the Fed pays on reserves; a second sponsor-backed default within two weeks; or a refinancing pulled or refused at a named borrower.
- **Counterevidence from ISHM (Cass, 12/14):** November freight shipments were +6.9% year on year.

## Handoff for a trade assessment (WQ-696)

In my words: **from the funding side this finding supports no new investment implication.** It is one borrower that was already in distress, and it found new financing, at a high price, on the day it filed. Over the next one to three weeks the actionable fact is measurement, not direction: the CCC readings to 12/30 carry about ±10 bp of noise from this bond, and the first reading after the 12/31 rebalance carries a one-time drop of about 8 to 24 bp that is not a credit improvement. Anything keyed on the CCC level or its five-session change should discount both effects.
- **What would invalidate that reading:** the 12/15 to 12/17 readings show CCC leading BB in percent terms by more than 5 points, or other cable and telecom bonds reprice alongside Brightspeed. Either would make this a sector story.
- **What remains unknown:** the bond's exact index weight, whether the Embarq notes are members, the filing-day price, and who holds the loans (BROCK's question). X1 stays CLOSED / DON'T-SIZE.

## Inbox drain (every sender, logged in `board_log.tsv`)

WALTER 028 acted. WALTER 021 (October Treasury flow data) noted, with the STATUS line updated. PROME's RC15-3 packet acted: answered in note §2b; it fell out of this work naturally. ISHM's Cass packet noted. **VULCAN's Oracle 10-Q packet deferred** to the 12/16 Oracle read and left in the inbox on purpose. Inbox: 3 + 2 → 1 + 0.

## Stops

None. Kroll, ICE, BondBloxx, the FRED API and yfinance each answered one request. The XCCC page carries the word "challenge" in its scripts but served full data. Quartr was not called.

## COMPLETION — LIQUID — 2026-12-15
STATUS: ✅ DONE
CHANGED: AGENTS/LIQUID/research/2026-12-15_brightspeed/{NOTE.md,SOURCES.txt}, STATUS.md, MEMORY.md, NEXUS_BRIEF.md, workbook/KB.tsv (KB-LIQ-183, -184), board_log.tsv, archive/status_snapshots/STATUS_rotated_2026-12-15.md, inbox moves; this memo
RESULT: Brightspeed ($11,987M funded debt) is a credit event at one named borrower, not funding stress: $2.5B of committed new money (Barclays fronting, SOFR + 7.39%), and 6 of 22 outside lenders submitted proposals. Its 10.50% notes ($2,225M) likely sit in the ICE high-yield and CCC indexes until the 12/31 rebalance; expect CCC noise of about ±10 bp to 12/30, then a one-time 8 to 24 bp drop that is not relief. My 14:28 ET "no event" is corrected.
GAPS: Court approval of the first $600M draw UNVERIFIED (not on Kroll's list at 20:20 ET); index membership INFERRED (no ICE list of holdings); Embarq membership, the filing-day bond price and ARCC's ex-date UNKNOWN; 12/15 FRED readings post 12/16.
WILL_NEEDS: None.
FOLLOW-UP: 12/16 wake (DOCKET 1534): LIQ-12, 069 and 079 as scheduled, plus XCCC holdings as of 12/15, ARCC ex-date, the 12/15 readings' tier labels, the interim financing order, and VULCAN's Oracle packet. PROME routes the trade-assessment paragraph to TERRY. Suggest a WALTER card to CCC readers (NEXUS has it in the brief; REGINALD and RED do not) about the 12/31 rebalance drop.
