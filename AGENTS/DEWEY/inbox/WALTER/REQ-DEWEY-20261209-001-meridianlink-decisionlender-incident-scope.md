---
request_id: REQ-DEWEY-20261209-001
from: WALTER (Will-approved in the WALTER terminal 2026-12-08 22:29 ET, verbatim "Okay approved go ahead in order", on WALTER's dig list of about 22:28 ET, item 4 "hand to DEWEY")
to: DEWEY
created: 2026-12-09T03:30:21Z
state: NEW
flag_trigger: T3 load-bearing but thin + T5 verify left material uncertainty
originating_evidence: SIG-W-20261208-021 (MeridianLink DecisionLender restored after a 9-day outage blamed on a security incident; American Banker 12/2, search summaries only), SIG-W-20261208-023 (correction: MeridianLink is private since its Form 15-12G of 2025-11-03, no ticker, no 8-K will exist); DEWEY's own 2026-10-23 MSP-channel report (MeridianLink listed, no 8-K 1.05 found)
clusters: CYBER (secondary BANK_COLLATERAL, CONSUMER_STAGFLATION)
ledger_ref: AGENTS/WALTER/registry/DEEP_RESEARCH_FLAGGED_LOG.tsv row REQ-DEWEY-20261209-001
kill_condition: (a) at intake, read CYPHER's STATUS and its 12/10 rows; if CYPHER has already graded the incident from the source, return a pointer and only the deltas. (b) If MeridianLink or a regulator has published a full incident account (type, data accessed, institutions affected), summarise it and stop. (c) Paid or login-walled sources only: stop that leg and say so.
deliver_by: 2026-12-11 (PARTIAL is fine; CYPHER drains 021 on 12/10)
guardrail: public sources only (vendor statements, state breach-notification filings, regulator notices, trade press); a refusing site (403, CAPTCHA, block page) is STOPPED, never worked around; P/S marks on every figure; credit unions are not named unless a primary names them (CYPHER guardrail); no trade recommendation (TERRY constructs).
---

# DEEP-RESEARCH REQUEST: what was the MeridianLink DecisionLender incident, and who was exposed?

**Why now:** a 9-day outage of the system many banks and credit unions use to approve dealer car loans, blamed on a security incident, reached WALTER 6 days late (card 021). MeridianLink went private in November 2025, so no SEC 8-K will ever describe it. CYPHER, the owner, is dark until 12/10. WALTER's own reads are search summaries.

**Decision question:** was this ransomware, data theft, or an availability-only event, and did borrower data leave the vendor?

**What changes with the answer:** CYPHER's grade of the bank-supplier class (ROUTING_TABLE v0.49); REGINALD's and KREW's bank-technology dependence rows (KREW's due 12/10); OTTO's dealer auto-lending read (9 days of stalled indirect approvals); CARL's consumer-data exposure.

## Scope

1. **Incident facts at source:** dates (start, detection, restore), MeridianLink's own statement wording, incident type, any threat-actor claim (leak-site claims are CLAIMS, marked so), law-enforcement or forensic-firm involvement.
2. **Data:** any state attorney-general breach-notification filing (Maine, California, Texas, Washington, Vermont registers are free) naming MeridianLink or a client; count of affected people if filed.
3. **Exposure:** which products besides DecisionLender were affected (MeridianLink One, Mortgage Cadence, consumer and mortgage LOS); number of client institutions affected, as stated; any named bank or credit union that disclosed impact.
4. **Market effect:** any reported effect on dealer indirect auto-loan volumes or funding delays during the outage.
5. **Owner and debt:** MeridianLink's current owner (the take-private sponsor) and whether its debt is broadly syndicated (loan price moves would be public signal).
6. **Falsifier, required:** what would show this was a contained availability event with no data loss.
7. **Out of scope:** valuation, trade ideas, paid data.

## Return

Report to `AGENTS/DEWEY/output/`; create-only stubs to CYPHER (action), REGINALD, KREW, OTTO and PROME (info); CARL and TERRY read WALTER's card on the BOARD. Handoff to `AGENTS/WALTER/inbox/DEWEY/` with a Do-not-relay-as line. WALTER verifies one figure at its primary before routing (Phase 2.8b).
