# TRADE IDEA — CRWV Feb-19-2027 40/30 put spread — follow-through on the 11/24 AI-financing view (WQ-898 C)
**Date:** 2026-12-11 (written 17:0x EST, from `date`; session terry-5b-898)
**Setup ID:** `IDEA-CRWV-FOLLOW-DEC11`
**Thesis owner:** LIQUID (AI-infrastructure financing stress; CoreWeave 5Y read 1,192 clean / 1,243 dirty [12/10], packet 12/11 11:23 ET). VULCAN owns CoreWeave and AI capex. TERRY owns only the construction. Same structure as the lapsed `IDEA-CRWV-AIFIN-NOV24` (`setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md`), which this card follows; that card's terms are not revived.
**Terry verdict:** CONDITIONAL — NOT FIRED.
**Recommendation (RISK_SCORING.md § 1b):** **WAIT** for three things, each named: (1) Will's own 12/04 entry condition for this view (WQ-831 C: a source that CoreWeave's roughly $4B loan priced, was allocated or was filed), unmet on TERRY's record; (2) CoreWeave's next earnings date read from IR or an 8-K (the Catalyst gate, which may not be answered "unproven"); (3) a green CRWV session with the broker debit at or under $3.25 (Will's cap on the 11/24 card). Not a PASS; price agreeing is not the reason for anything.
- **Cause:** Known: CRWV $40.75 [12/11 close, −7.24%], −25.4% from $54.62 [12/03]; LIQUID's AI-financing refusals (UST Global pulled, ING's data-centre loan short of bids, Oracle loan piece mid-80s, 11/16–11/20). Not known: today's driver (TERRY names none in figures tonight; construction rule #23 applies to any add on that basis). Whose view: LIQUID (about 45% that a neocloud or data-centre borrower restructures or misses a financing deadline within 1 to 3 months, 11/24, unscored) and Will (his own CRWV 44.5P dated 12/11).
- **Why it deserves consideration + gradeable claim:** the 11/24 view is being proven right on price (part 2 below). Claim: CRWV closes at or under $36.75 (break-even at the cap) on Fri 2027-02-19. TERRY's odds, subjective: about 40% (lognormal, zero drift: 39% at 60% volatility, 49% at the implied 100%; the market prices moves of this size as routine, so the spread is not cheap insurance).
- **Cost:** Feb-19-2027 40P 6.60/6.70, 30P 2.56/2.74 (vendor screen 16:57 EST 12/11, after the close; screening marks, finding 5b): mid $4.00, worst cross $4.14, width $10, implied 100% to 110%. At the $3.25 cap: max loss $325, max gain $675, break-even $36.75. Black-Scholes at the screen's volatilities puts the spread at $3.23 with CRWV about $44 (+8%) on Monday.
- **How it can lose:** the loan prices at or inside launch terms (the 11/24 card's own cancel, WQ-786 A); CDS stays under 1,200 (LIQUID 12/10: 1,192 clean); a relief rally runs past $48 and holds; implied volatility collapses from about 100%; time decay over 46 sessions.
- **Held on the same bet:** Will's Robinhood CRWV 44.5P dated 12/11 (cost $250.00 DERIVED, 12/10 capture, FORGE D-114) expired at today's close; at $40.75 it closed $3.75 in the money (intrinsic $375). Whether it was sold, exercised or assigned is not shown and is not inferred (USER.md). No other CRWV line on record. With this piece at the cap: $325 at risk on the shared bet, plus whatever the expired line became (unknown). Same-family exposure: the approved `IDEA-HYG-FOLLOW-NOV05` (fill UNKNOWN).
**Data freshness:** CRWV close 12/11 (Yahoo, `fetch.py` 16:57 EST); chain vendor screen 16:57 EST. Re-price on the broker chain in the session of any order.

## WQ-898 C test
| Part | Holds? | Evidence |
|---|---|---|
| Dated earlier view | ✅ | TERRY card `IDEA-CRWV-AIFIN-NOV24` (11/24, approved NOT-FIRED 11/25, WQ-745 A); LIQUID's read 11/24; Will's own CRWV 44.5P (first shown 12/10). |
| Price moved its way | ✅ | Will's 44.5P in profit at the close ($375 intrinsic vs $250 cost). The 11/24 card's structure at its $3.25 cap would show about +$70 on paper (card § 8v) but never qualified for entry, so there is no paper row. LIQUID has not raised its odds. |

## Terms
- **Structure:** CRWV Feb-19-2027 40/30 put debit spread ×1. Limit ≤ $3.25 (deliberately under the after-close mid $4.00, Will's own cap for this view).
- **Entry:** a green CRWV session, Mon 12/14 through Thu 12/31; all three WAIT items met; broker debit ≤ $3.25. Root rule #6: 12/11 was red (−7.24%); no break test is offered.
- **Do not trade if:** the loan prices at or inside SOFR+325 and 98.50 (WQ-786 A); LIQUID's latest 5Y under 1,000; the earnings date falls before 2/19 and Will has not accepted holding through it (construction rule #18 (c)); debit above $3.25.
- **Exits:** harvest: sell when the broker bid is $6.00 or more. Refuter: a CRWV close at or above $50.00, sell at the bid next session. Time stop: sell by Fri 2027-02-12 15:00 ET.
- **Sizing:** ×1 only. N_eff = 1 (the 11/24 card, Will's put and LIQUID's read share one antecedent: the AI-financing squeeze). $325 is under the $500 default. **X1 is CLOSED** (`PROME/STATUS.md` § Restrictions): approval is Will's X1 choice for this card only.
- **Trigger forecast (8b):** event: a session 12/14–12/31 that is green for CRWV, with a source that the loan priced, was allocated or was filed, CoreWeave's earnings date read, and the 40/30 spread offered at or under $3.25; deadline 2026-12-31 16:00 ET; basis: `chain_fetch.py CRWV 2027-02-19 --legs 40,30 --no-cache` plus the named source; **probability 0.15, subjective** (the loan source has not appeared in 17 days of looking; the $3.25 cap needs about +8%).
- **Paper book:** a row on its first eligible day, `notes` carrying `policy=unfired-ACT` and `policy=follow-through` (earlier view: `IDEA-CRWV-AIFIN-NOV24`, 11/24).

## Decision
- [ ] APPROVE NOT-FIRED ×1, limit ≤ $3.25, on the terms above
- [ ] REJECT
- [ ] REWORK

**APPROVAL REQUIRED — Will must approve/reject before execution.**
