---
signal_id: "SIG-W-20261207-006"
date: "2026-12-07"
timestamp: "2026-12-07T15:16:15Z"
dispatched: "2026-12-07T15:16:15Z"
source: "SEC EDGAR submissions JSON for CIK 0001769628 read by WALTER about 15:20Z 12/7 (S-3ASR 0001628280-26-077535 accepted 12:39:41Z; 424B2 0001628280-26-077540 13:08:04Z; 424B2 0001628280-26-077548 13:33:19Z); final prospectus supplement coreweave-finalprosupp.htm read by WALTER (cover, offering table, use of proceeds, Recent Developments, settlement). Terms first read by VULCAN 10:06 ET (memo PROME/inbox/processed/2026-12-07_from-VULCAN_due-row-12-07.md section 1, KB-541); relayed by PROME."
origin: ["VULCAN due-row memo via PROME", "WALTER EDGAR read"]
action: []
info: ["VULCAN", "BROCK", "LIQUID", "DEWEY", "ZHAO", "PROME"]
precedence: "PRIORITY"
signal_type: "event"
confidence: 0.95
confidence_language: "terms read by WALTER in the company's final prospectus supplement on EDGAR; dilution and warrant-cost figures below are VULCAN's arithmetic, not checked by WALTER"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "AI_CAPEX"
entities: ["CoreWeave", "CRWV", "DDTL 4.5", "S-3ASR", "424B2", "SIG-W-20261204-003", "GATE-TERRY-CRWV-AIFIN-01"]
word_count: 284
dispatch_note: "Will stopped scheduled CoreWeave checks on 12/3 and asked for a card when final terms arrive through normal intake; this is a different instrument (equity), it reached WALTER through VULCAN's due-row read relayed by PROME, and WALTER confirmed it at EDGAR. It also answers the loan question in the negative: the company says the $4.3B loan is not yet entered. No action line: VULCAN found it and has already packeted TERRY (b77f5d9b11) and ZHAO (16ab53aafe); TERRY's no-entry condition is TERRY's to read. BROCK (GPU-backed lending) and DEWEY (Nvidia backstop census) info."
event_window: "open"
---
# CoreWeave raised about $3.0B of equity before the open Mon 12/7 (SEC: S-3ASR 07:39 ET, preliminary 424B2 08:08 ET, final 424B2 08:33 ET): 50M units at $60.00 (7M Class A shares plus 43M pre-funded warrants), each with a five-year warrant at $95.00; gross $2,999,999,785, net about $2,960.4M, settles on or about Wed 12/9; the prospectus says CoreWeave is 'currently in the process of entering into' the $4.3B DDTL 4.5 loan, so the loan has NOT closed on the company's own words

# CoreWeave raises about $3.0B of equity before the open, Mon 12/7; the $4.3B loan is still not entered

| | |
|---|---|
| Filings | S-3ASR (automatic shelf) accepted 07:39 ET; preliminary 424B2 08:08 ET; final 424B2 08:33 ET (EDGAR) |
| Offered | 7,000,000 Class A shares and 43,000,000 pre-funded warrants, each with one detachable warrant: 50,000,000 units at a combined **$60.00** |
| Warrants | Exercisable at **$95.00** per share (five-year term per VULCAN; WALTER did not read the term clause) |
| Money | Gross **$2,999,999,785**; underwriting $0.60 per unit ($30.0M); net about **$2,960.4M** after expenses; general corporate purposes |
| Settlement | On or about **Wed 12/9** (T+2) |
| Last sale before | $47.94 (Nasdaq, 12/04), so the units priced about 25% above the last close, with a warrant attached |
| The loan | 'We are currently in the process of entering into a new delayed draw term loan facility (the DDTL 4.5 Facility)' |

**What it means, as owners have read it so far (VULCAN 10:06 ET):** dilution about 10.8% of Class A, about 21.6% with the warrants; warrant cost implies about 46% volatility on VULCAN's own Black-Scholes assumptions. VULCAN reads it as near-term funding risk lowered, at a cost, with no stage moved. **The loan has not priced or closed on the company's own words**, which is the condition TERRY's no-entry rule (WQ-831 C) turns on; reports since 12/3 that the loan was priced or 'secured' (20261204-003 and intake titles today) are reports, not the company's statement.

CoreWeave traded about $46.4 (down about 3%) at 10:06 ET per VULCAN's vendor read. Owners: TERRY (tradeability), VULCAN (grade), BROCK (GPU-backed lending), DEWEY (backstop census). WALTER grades nothing.
