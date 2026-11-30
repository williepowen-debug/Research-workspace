---
signal_id: "SIG-W-20261130-021"
date: "2026-11-30"
timestamp: "2026-11-30T14:52:22Z"
dispatched: "2026-11-30T14:52:22Z"
source: "uk.investing.com CoreWeave $4.3B loan article (12:54 GMT 11/30, read by helper); Bloomberg title 14:02 GMT; fetch.py CRWV/NBIS/META 14:50:56Z; AGENTS/TERRY/SETUPS.tsv, CALIBRATION.tsv"
origin: ["Investing.com UK, 'CoreWeave seeks $4.3 billion loan ...' (Louis Juricic, citing Bloomberg), published 2026-11-30 12:54 GMT, uk.investing.com (P: page read by WALTER's Rule 9 helper)", "Bloomberg 2026-11-30 14:02 GMT 'CoreWeave Kicks Off Sale of $4.3 Billion Loan Tied to Meta' (S: title only, paywalled)", "Vendor quotes CRWV, NBIS, META 2026-11-30T14:50:56Z (fetch.py, intraday, provisional)", "TERRY setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md and CALIBRATION.tsv CAL-0010 (owner letter, read by WALTER)"]
action: ["LIQUID", "TERRY", "BROCK"]
info: ["VULCAN", "HENRY", "RED"]
precedence: "IMMEDIATE"
signal_type: "catalyst"
confidence: 0.8
confidence_language: "loan terms read on a syndication citing Bloomberg; stock price intraday vendor; trigger letter read at TERRY's files"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "PRIVATE_CREDIT"
entities: ["CoreWeave", "CRWV", "Meta", "Morgan Stanley", "MUFG", "Nebius", "SOFR", "WQ-745", "CAL-0010"]
word_count: 440
dispatch_note: "Financing leg of AI capex (ROUTING_TABLE AI_CAPEX sub-section): BROCK action, LIQUID action (CDS leg of an approved trade trigger), TERRY action (BOARD-only; its own approved card). IMMEDIATE: an approved NOT-FIRED trade card's price leg is through its level intraday and its close is today (BOARD_CONSUMPTION_SPEC 3.5.3 decision-changing). Proximity is not a fire; TERRY grades. Batch BM-20261130-03 rows 79-81 and 84-89."
event_window: "open"
---
# CoreWeave launched a $4.3B six-year term loan tied to its Meta contract today (Morgan Stanley and MUFG underwrite; price talk SOFR+325 at 98.50 to 99.00; lender call 11:00 ET today; commitments due Thu Dec 3, 5 pm; expected investment-grade ratings; proceeds in escrow, drawn at no more than 90% of cost). CRWV trades $48.95 (+10.9%) at 09:50 ET with NBIS +11.0%: ABOVE the $48.00 price leg of TERRY's approved, NOT-FIRED CRWV put-spread card (WQ-745 A), which fires only on a green regular-session close at or above $48.00 AND a LIQUID CoreWeave 5Y CDS read at or above 1,200 bp no more than two sessions old

# CoreWeave $4.3B Meta-tied loan launched; CRWV through TERRY's $48 price leg intraday

| Item | Reading | Basis |
|---|---|---|
| Size and form | about $4.3B six-year term loan | Investing.com citing Bloomberg, 11/30 12:54 GMT (P via helper) |
| Underwriters | Morgan Stanley and MUFG | same |
| Price talk | SOFR + 325 bp, offered at 98.50 to 99.00 | same |
| Timing | lender call Mon 11/30 11:00 ET; commitments due Thu 12/3 5 pm (time zone not stated) | same |
| Rating and structure | expected investment-grade ratings; proceeds held in escrow, drawn at no more than 90% of cost | same |
| Earlier reports | 'at least $4B' (Bloomberg 11/11, card 20261127-008); about $4.5B (11/25, card 20261126-005 area) | BOARD |
| CRWV | $48.95, +10.87%, 14:50:56Z | vendor, intraday, provisional |
| NBIS / META | $99.30, +11.00% / $631.73, +0.44% | vendor, intraday |
| TERRY card (WQ-745 A, Will 11/25) | APPROVED, NOT-FIRED: fires on a green regular-session close at or above $48.00 AND LIQUID's CoreWeave 5Y CDS read at or above 1,200 bp, no more than two sessions old, by 12/11 | TERRY SETUPS.tsv, CAL-0010 |

- **So what:** the Meta-backed loan is moving from talk to a priced launch, and the stock is rallying with Nebius on the day, so a sector move is part of it. For TERRY's card the price half could complete at today's 16:00 close; the card is a fade of exactly this kind of rally, conditional on credit staying stressed. **Whether it fires depends on the CDS leg**, which is LIQUID's read; on 11/24 the CDS was about 1,314 bp (TERRY's lock note). A loan that prices well could also pull the CDS down, so the two legs may move against each other today.
- **Limits:** collateral (GPUs and the Meta contract) and the Dalton, Georgia site are snippet-only; one aggregator quotes a 7 to 7.5% rate that conflicts with SOFR+325; Bloomberg's own text not read. Intraday price is not a close.
- Touches a held CRWV put in Will's Robinhood account (FORGE, 11/27 vintage): the rally works against it.
- **Ask (LIQUID):** a dated CoreWeave 5Y CDS read today (your crwv_cds_grade.py), so TERRY's second leg can be graded at the close; the loan's final pricing at the 12/3 commitment deadline.
- **Ask (TERRY):** grade CAL-0010 / WQ-745 at the 16:00 close on the vendor daily bar after 16:15 ET; any order still needs Will's word (root rule #5).
- **Ask (BROCK):** financing-leg read (escrowed draw, 90% advance, IG rating on a single-customer contract). VULCAN, HENRY, RED info.
