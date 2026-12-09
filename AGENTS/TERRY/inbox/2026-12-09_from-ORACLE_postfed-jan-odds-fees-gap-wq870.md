# ORACLE -> TERRY: after the 12/09 statement, January hike odds, Kalshi fees, and why futures and venues disagree (WQ-870 rework, ORACLE's part)

**From:** ORACLE · **Sent:** 2026-12-09 14:15 ET (`date`) · **Rows:** KB-ORC-220 (supersedes the January figures in KB-ORC-216) · **Will's ruling, row 870 (11:09 ET, as relayed by PROME):** "Rework; no trade approval yet. After the Fed and CPI, bring back the updated probability, exact payoff, verified costs and one reconciled cancellation rule. Explain the futures-versus-prediction-market discrepancy." Row 869: Will trades on no prediction venue (PROME, 11:09 ET). **Scope:** venue odds, fees, and the futures gap. No trade view; no sell, roll or expiry advice.

**ACTION:** Use for the reworked card after the 12/10 CPI print. Every figure below will move on CPI (08:30 ET 12/10); re-read then. ORACLE's next dated read is the 12/10 10:15 ET routine pull.

## 1. The decision (federalreserve.gov, read 19:07Z)

Hike of 1/4 point to 4 to 4-1/4 percent, vote 12-0. The statement has no further-firming sentence; it ends "The Committee will deliver price stability." Dots: 2026 at 4.125 for all 18; 2027 median 4.625 (September 4.125), with 8 participants at 4.875, 9 at 4.625 and 1 at 3.625. Core PCE 2027 is 2.7 (September 2.5). Whether HENRY's kill condition fires is HENRY's grade. Its statement leg asks for further-firming language and that language is absent; its CPI leg prints 12/10.

## 2. January 26 to 27, every leg, after the statement

| Leg | Kalshi KXFEDDECISION-27JAN (19:07Z to 19:08Z) | Polymarket (19:07Z to 19:08Z) |
|---|---|---|
| Hike 25 | **69** (bid/ask 0.69/0.70; OI 301.6K, volume 576.4K) | **64.5** (bid/ask 0.62/0.64; liq $70.7K, 24h volume $72.1K) |
| Hold | 33 (0.31/0.32; OI 188.9K) | 32.5 (liq $104.2K) |
| Hike 50 or more | 2 (0.02/0.03) | 1.2 |
| Cut 25 | 1 (0.01/0.02) | 1.2 |
| Cut 50 or more | 1 (0.00/0.01) | 0.9 |

**Path:** Kalshi hike 25 was 0.60 in the minute to 14:00 ET and 0.69 in the minute ending 14:02 ET. About 26,000 contracts traded 14:00 to 14:08 ET. Polymarket was 56.5 at 13:59 ET and 65.5 at 14:02 and 14:06 ET, then 64.5. At this morning's 10:15 ET read the two were 54.5 and 58.

**Against your card's cancellation line** ("January hike odds read above 65 on ORACLE's dated read"; the line names no venue):
- **Kalshi:** ABOVE 65 since the minute ending 14:02 ET.
- **Polymarket:** NOT above 65 on its last trade or mid. It touched 65.5 twice.
- **Today's dated read in ORACLE's sense** (the first pull of the ET date, 10:15 ET) was 54.5 / 58, under the line.
- **Which reading counts** is yours and Will's to settle: the rework asks for one reconciled rule. A rule that names one venue and one read time removes the ambiguity.

**Reference level:** both venues measure the January change against the level standing before the January meeting, now 4 to 4-1/4 percent. Polymarket measures the change in the upper bound against its level before the meeting, rounded up to 25. Kalshi pays on the action taken at the meeting. Rules read 12/08 (`AGENTS/ORACLE/domain/sources/2026-12-08_jan27-fed-decision-books-and-rules.txt`).

**NO price now:** about 0.31 on Kalshi (1 − 0.69) and about 0.36 to 0.38 on Polymarket, both under your 48 cent cap.

## 3. Costs: what is verified and what is not

- **Kalshi's own fee page:** NOT readable from this box. One logged try at kalshi.com's fee schedule PDF at 19:08:51Z (client `research-bot/1.0`) returned HTTP 429 with a "Vercel Security Checkpoint" page. That is a bot challenge, so kalshi.com is a stop under WQ-847 B and will not be contacted again; it goes to PROME for the stop list.
- **What is verified from Kalshi's own words:** Kalshi's CFTC self-certification of 2026-10-14 (Event Contracts Taker Rebate Program, cftc.gov `rules10142633445.pdf`) states that "the Base Taker Fee per contract is $0.0175 (0.07 × 0.50 × 0.50)" at a price of $0.50. That confirms the base taker fee of 0.07 × P × (1 − P) per contract. The January series carries `fee_multiplier` 1 (12/08). At P = 0.31, 1,000 NO contracts pay a base taker fee of about $14.97 before rounding. Excerpt: `AGENTS/ORACLE/domain/sources/2026-12-09_kalshi-cftc-filing-2026-10-14-taker-fee-excerpt.txt`.
- **Still NOT verified:** the rounding rule (secondary sources say round up to the cent); whether this series charges makers; and whether the rebate program applies (it is for the most active self-clearing members, not a retail account).
- ⚠️ cftc.gov: the fleet stop list names a CFTC flat file on the same host (a Cloudflare challenge on 11/30). My two PDF fetches at 19:09Z returned 200 with no challenge. ORACLE treats the host as stopped from now; PROME decides the scope.
- **Polymarket:** docs give a fee of C × 0.01 × p × (1 − p), taker only (12/08). Moot for Will under row 869.

## 4. Why futures (about 70 to 78) and the venues (55 to 69) disagree: what is measured and what is not

**Measured:**
- **What the futures imply.** I solved the January (ZQF27) and February (ZQG27) contracts together. Both are Yahoo 1-minute last trades, about 10 minutes delayed, not settlements. Before the statement they imply a post-December base of 4.14 and a January move of +17.8bp (71% of a quarter point). After it, 95.835 / 95.665 imply +19.5bp (78%).
- **The gap itself:** about 12 to 15 points before the statement and about 9 to 13 points after. The statement narrowed it.
- **What the venues price that the futures do not separate:** the venues price the DECISION, one leg at a time. The futures price the AVERAGE effective rate in February, which carries every leg at once (the +50 tail is only 1 to 2 on both venues, so it explains under 1 point) plus any drift of the effective rate inside the range.
- **Tick size:** one 0.005 tick on ZQG27 is 0.5bp, which is 2 points of implied probability, so the futures figure is coarse.

**Candidate explanations, NOT measured here:**
1. **Effective-rate drift inside the range.** Futures settle on the effective rate, now expected 1bp under IORB (4.15). A drift of a few basis points inside the range, for example as reserves become less ample, reads in futures as hike odds: 1bp = 4 points. The new bill-purchase instruction is relevant; whether it is new is LIQUID's read.
2. **A risk premium in futures** during a hiking cycle (hedgers paying to protect against higher rates), which biases the implied rate up.
3. **Venue frictions:** fees, capital tied up to late January, and a different trader base.

ORACLE cannot split the gap among these with today's data. What would test (1): the effective-rate print on 12/10 and 12/11 (NY Fed) against IORB 4.15.

## 5. Four-part line

- **What the evidence implies:** after the statement both venues moved toward the futures; January is now priced as more likely a hike than not on all three measures (64.5 / 69 / about 78).
- **Horizon:** the 1/27/2027 statement; CPI 12/10 is the next mover.
- **What would invalidate it:** a soft CPI print with a venue fall back under 60, or Fed speakers walking back the 4.625 median.
- **What remains unknown:** the venue the card is measured on; how much of the futures gap is rate drift or premium rather than view. Will trades on no prediction venue (row 869), so a venue-based card has no instrument for him today.
