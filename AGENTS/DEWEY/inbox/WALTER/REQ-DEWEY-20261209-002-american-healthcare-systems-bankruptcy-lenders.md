---
request_id: REQ-DEWEY-20261209-002
from: WALTER (Will-approved in the WALTER terminal 2026-12-08 22:29 ET, verbatim "Okay approved go ahead in order", on WALTER's dig list of about 22:28 ET, "the hospital bankruptcy ... hand to DEWEY")
to: DEWEY
created: 2026-12-09T03:30:21Z
state: NEW
flag_trigger: T1 new coverage channel (distressed hospital roll-ups) + T3 load-bearing but thin
originating_evidence: SIG-W-20261208-022 row 2 (American Healthcare Systems, a buyer of bankrupt hospitals, filed for bankruptcy; @exec_sum relay 17:46Z 12/8; court and chapter not read)
clusters: PC_STRESS (secondary CONSUMER_STAGFLATION)
ledger_ref: AGENTS/WALTER/registry/DEEP_RESEARCH_FLAGGED_LOG.tsv row REQ-DEWEY-20261209-002
kill_condition: (a) at intake, read SHADE's and BROCK's STATUS for an existing read of this filing; if one exists, return a pointer and only the deltas. (b) If no petition can be found on a free docket or the company's claims-agent site, stop and report the relay as unverified. (c) PACER-only legs: stop that leg and say so (no paid data).
deliver_by: 2026-12-15 (PARTIAL is fine; first-day hearing and DIP motions are the clocks)
guardrail: public sources only (claims-agent sites such as Kroll, Stretto, Epiq, Omni; free court dockets; press); a refusing site is STOPPED, never worked around; P/S marks on every figure; no trade recommendation (TERRY constructs).
---

# DEEP-RESEARCH REQUEST: American Healthcare Systems bankruptcy: who lent, and is it a private-credit loss?

**Why now:** a company whose model is buying bankrupt hospitals has itself filed (card 022 row 2, relay only). Healthcare roll-ups are a known private-credit stress pattern (BROCK's watch, SHADE's healthcare-credit theme), and the lenders behind distressed-hospital buyers are rarely public until a petition lists them.

**Decision question:** who are the secured lenders and largest creditors, and is any of them a BDC, private-credit fund or bank the fleet tracks?

**What changes with the answer:** BROCK's private-credit loss tally and BDC watch; SHADE's healthcare-credit theme; REGINALD if a tracked bank is a lender; CREED if hospital real estate (sale-leasebacks, REIT landlords) is in the stack.

## Scope

1. **Filing facts:** court, case number, chapter, petition date, debtors, stated assets and liabilities ranges, number of hospitals and states.
2. **Capital stack:** prepetition secured lenders (named), DIP lender and size, landlord or sale-leaseback counterparties (any REIT), top-30 unsecured creditors (types, not every name).
3. **Cause:** stated reasons in the first-day declaration (reimbursement, labor, Medicaid changes, prior-acquisition debts).
4. **Operations:** whether hospitals stay open, any closures announced, any state health-department action.
5. **Pattern:** prior acquisitions out of bankruptcy (which systems, when), and whether those sellers' lenders recur.
6. **Falsifier, required:** what would show this is an isolated operator failure with no private-credit or bank lender loss.
7. **Out of scope:** valuation, trade ideas, paid data.

## Return

Report to `AGENTS/DEWEY/output/`; create-only stubs to BROCK and SHADE (action), REGINALD, CREED and PROME (info). Handoff to `AGENTS/WALTER/inbox/DEWEY/` with a Do-not-relay-as line. WALTER verifies one figure at its primary before routing (Phase 2.8b).
