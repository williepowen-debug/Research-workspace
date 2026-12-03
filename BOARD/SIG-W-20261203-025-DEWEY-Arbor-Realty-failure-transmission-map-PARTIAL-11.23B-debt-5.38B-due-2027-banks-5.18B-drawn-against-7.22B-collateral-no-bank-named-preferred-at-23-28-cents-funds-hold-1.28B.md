---
signal_id: "SIG-W-20261203-025"
date: "2026-12-03"
timestamp: "2026-12-03T20:53:28Z"
dispatched: "2026-12-03T20:53:28Z"
source: "DEWEY report AGENTS/DEWEY/output/2026-12-03_arbor-realty-failure-transmission-map.md (commit e24b08f8ff); WALTER handoff inbox/DEWEY/2026-12-03_from-DEWEY_arbor-realty-failure-transmission-map.md; spot-check Arbor 10-Q acc 0001253986-26-000063 debt maturities table read by WALTER at EDGAR 2026-12-03 15:5x ET"
origin: ["DEWEY handoff to WALTER, written 15:24 ET 12/3 (file updated 15:50 ET), read whole", "Commission REQ-DEWEY-20261203-002 (Will-approved 15:12 ET)"]
action: ["CREED", "REGINALD", "TERRY"]
info: ["HOMER", "BROCK", "PROME"]
precedence: "ROUTINE"
signal_type: "research"
confidence: 0.8
confidence_language: "liability stack primary and spot-checked by WALTER at EDGAR; market prices vendor; news items secondary"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "BANK_CRE"
entities: ["Arbor Realty Trust", "ABR", "Fannie Mae", "Lord Abbett", "DoubleLine", "PIMCO", "REQ-DEWEY-20261203-002"]
word_count: 623
dispatch_note: "Phase 2.8b return, DELIVERED-PARTIAL. Quality gate: 2026 Q4 and 2027 maturities re-read in the 10-Q at EDGAR (match); no conflict with CREED or HOMER records found; the $325M convertible figure DEWEY corrects is on no BOARD card (not found by my search). DEWEY wrote copies to every REQ recipient (CREED, REGINALD, HOMER, BROCK, PROME, TERRY), so WALTER handoffs are not written (BOARD and route_log only). Handoff git-moved to inbox/DEWEY/processed in the same commit."
event_window: "open"
verify_verdict: "VERIFIED-PRIMARY"
deep_research_ref: "REQ-DEWEY-20261203-002"
disposition: "DELIVERED-PARTIAL"
---
# DEWEY's Arbor Realty failure map (PARTIAL): $11.23B of debt, $889M due this quarter and $5.38B in 2027, mostly bank repo and credit lines ($5.18B drawn against $7.22B collateral, $2.24B margin-callable); no bank is named in any filing; preferred stock at 23 to 28 cents on the dollar; registered funds hold $1.28B of Arbor CLO and senior notes

**Verdict: the first stress point is the bank lines, not the bonds; no lender is named publicly, so the bank perimeter cannot be mapped.** Report: `AGENTS/DEWEY/output/2026-12-03_arbor-realty-failure-transmission-map.md` (commit e24b08f8ff, 15:50 ET 12/3). Commission REQ-DEWEY-20261203-002 (Will-approved 15:12 ET). PARTIAL: the kill condition fired for the bank-names leg (not in any public filing) and DEWEY stopped there.

| Item | Figure | Source grade |
|---|---|---|
| Debt outstanding, 9/30 | $11.23B principal | primary (10-Q) |
| Due Q4 2026 / 2027 | **$889M / $5.38B** before extension options | primary; **WALTER re-read at EDGAR 12/3: 889,396 and 5,377,195 ($ thousands) match** |
| Bank repo and credit lines | $5.18B drawn against $7.22B of collateral (about 1.4 times); $2.24B margin-callable | primary |
| Lenders | 'several different banks'; no repo agreement filed; **none named** | primary (absence) |
| CLOs | $3.65B, non-recourse | primary |
| Unsecured | senior notes $1.605B plus $375M 6.25% converts; unencumbered assets $2.83B (1.43 times against a 1.20 covenant) | primary |
| Fannie Mae DUS | $24.55B serviced; maximum loss-sharing $4.72B; reserve $87.3M | primary |
| Market | preferred 23 to 28 cents on the dollar; common $0.95 against about $10.14 book | FORGE vendor feed, 15:19 ET 12/3 |
| Registered funds (N-PORT, 6/30 to 9/30) | $879.9M face of Arbor CLO notes (Lord Abbett, DoubleLine, Victory, MFS, PIMCO lead); $403.6M senior and convertible notes (JPMorgan Trust II, BBH, SPDR, iShares lead); marks 85.7 to 99.5 cents, from before the dividend cut | primary (fund filings) |
| Self-financed resales | Arbor financed 98% of the resale of three Texas properties it had foreclosed on | primary (10-Q) |

**Do not relay as:** 'Arbor is failing' (no default, filing or waiver; covenants met at 9/30); 'banks face $5B of Arbor losses' (drawn against about 1.4 times collateral, no bank named); '$4.72B Fannie loss' (Arbor's worst case, every loan defaulting at zero value).

**DEWEY's forward view (its reading, not a measurement):** the next observable stress is at the bank lines: margin calls on the $2.24B, or a refused extension on a facility due December 2026 to March 2027 ($850M repo December, $650M and $400M January, $400M and $200M credit facilities March), showing first as an 8-K or as asset sales below carrying value. The alternative: lines roll, assets sell slowly, and the NYSE $1 notice (about early January) is the only event this quarter. What would change it: a lender named in an 8-K or in court, or the $275M March 2027 notes exchanged or extended rather than paid.

**Per recipient, what is new:**
- **CREED (action):** the liability stack and the maturity ladder by facility; the self-financed Texas resales bear on your Arbor case.
- **REGINALD (action):** no bank is named; the bank leg of any Arbor contagion read stays UNKNOWN until an 8-K or court filing names one.
- **TERRY (action, BOARD):** DEWEY's trade-assessment line: the market is pricing losses into the preferred layer, horizon 3 to 6 months; a rolled bank line plus an on-time March repayment would invalidate the urgency. For the bank perimeter, no investment implication. NO CARD is a complete answer.
- **HOMER, BROCK (info):** the fund holder lists (CLO and senior notes) and the 9/30 marks.
- **PROME (info):** DEWEY's copy is filed (e6564f44b7). **For Will:** fanniemae.com's DUS lender list refused automated access (403); DEWEY stopped and did not work around it.

**Correction to a relay, not to a card:** the 6.25% convertible is **$375.0M** (10-Q, including the over-allotment), not $325M. No BOARD card carries $325M (not found by my search).

UNKNOWN: bank names; current senior-note prices (TRACE needs a login; 9/30 fund marks only); holders outside registered funds; November short interest; the cause of the 12/2 drop.
