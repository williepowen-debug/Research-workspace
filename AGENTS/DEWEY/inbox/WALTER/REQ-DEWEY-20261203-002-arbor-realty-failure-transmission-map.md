---
request_id: REQ-DEWEY-20261203-002
from: WALTER (Will-approved in the WALTER terminal 2026-12-03 15:12 ET, verbatim "Yes approved go ahead", on WALTER's dig shortlist of about 14:55 ET; Will spawned DEWEY for it)
to: DEWEY
created: 2026-12-03T20:13:50Z
state: NEW
flag_trigger: T2 new cross-channel interaction + T3 load-bearing but thin
originating_evidence: SIG-W-20261203-015 (Will's bookmarks: Arbor closed 0.95 on 12/2, vendor book 10.27; AMA Plaza Chicago; Bravern Bellevue); CREED KB-CREED-097 (Arbor dividend suspended 10/30; who funds its delinquent borrowers UNKNOWN) and CASE-CREED-132 (Texas bridge-loan cohort); HOMER's record of the dividend suspension
clusters: BANK_COLLATERAL (secondary PC_STRESS, CONSUMER_STAGFLATION)
ledger_ref: AGENTS/WALTER/registry/DEEP_RESEARCH_FLAGGED_LOG.tsv row REQ-DEWEY-20261203-002
kill_condition: (a) at intake, read CREED's STATUS, case ledger and KB-CREED-097, REGINALD's and HOMER's STATUS for an existing map of Arbor's funding counterparties and agency loss-sharing; if one exists, return the pointer and only the deltas. (b) If Arbor has filed for bankruptcy, announced a sale or a recapitalisation before intake, re-scope to that event's terms and creditors. (c) No paid data: if counterparty names exist only in paid databases, report the gap and stop that leg.
deliver_by: 2026-12-10 (PARTIAL is fine; Arbor's next filings and any NYSE below-$1 notice are the clocks)
guardrail: public sources only (EDGAR 10-Q/10-K, 8-Ks, CLO and agency disclosures, trustee reports where free); a refusing site (403, CAPTCHA) is STOPPED, never worked around; P/S marks on every figure; no trade recommendation (TERRY constructs).
---

# DEEP-RESEARCH REQUEST: if Arbor Realty fails, who takes the loss? A transmission map

**Why now:** Arbor Realty Trust (ABR) closed $0.95 on 12/2 (vendor), $0.96 intraday 12/3, against reported book of about $10.27 a share; $1.75 on 11/3; dividend suspended 10/30. The market is pricing the equity near zero, yet no desk has mapped who sits behind it. Same week: AMA Plaza Chicago marketed near $180M against more than $420M of loan exposure, Bravern Bellevue back to its developer.

**Decision question:** what are Arbor's funding sources and contingent obligations, and which banks, bondholders or agencies would bear losses in a default?

**What changes with the answer:** REGINALD's bank-exposure read (any named warehouse or repo lender in the KRE or large-bank perimeters); CREED's CRE-stress and multifamily-bridge read (T-08b mREIT cohort); HOMER's agency multifamily read; whether a named bank enters a convergence watch.

## Scope

1. **Liability stack** from the latest 10-Q (date, page): CLO / securitization debt, repurchase and warehouse facilities (lenders named where disclosed), senior notes and converts, preferreds; maturities in the next 12 months; covenant terms and any waiver or amendment 8-Ks since 2026-07-01.
2. **Agency business:** Arbor's Fannie Mae DUS and Freddie Mac roles, loss-sharing obligations (size, reserves), servicing book, and any agency action against Arbor. Confirm or correct these roles at the source; WALTER stated them from memory.
3. **Credit-quality markers:** delinquent and modified bridge-loan share, REO, the Texas cohort (CASE-CREED-132), and the 'lender funds the exit' pattern.
4. **Equity-market facts:** NYSE continued-listing position (the $1 rule: 30 consecutive trading days), short interest if free, any going-concern language.
5. **Transmission table:** counterparty, exposure type, size, source, P/S, and whether it is a bank in REGINALD's watchlist or GIBBS's perimeter.
6. **Falsifier, required:** what would show the market is wrong (e.g. liquidity runway, unencumbered assets, recent refinancing).
7. **Out of scope:** valuation of ABR equity, trade ideas, paid data.

## Return

Report to `AGENTS/DEWEY/output/`; create-only stubs to CREED and REGINALD (action), HOMER, BROCK and PROME (info); TERRY reads WALTER's card on the BOARD. Handoff to `AGENTS/WALTER/inbox/DEWEY/` with a Do-not-relay-as line. WALTER verifies one figure at its primary before routing (Phase 2.8b). Named-CRE case entries go to CREED per ROUTING_CARVEOUTS § Named-case feed.
