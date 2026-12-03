---
request_id: REQ-DEWEY-20261203-001
from: WALTER (Will-approved in the WALTER terminal 2026-12-03 15:12 ET, verbatim "Yes approved go ahead", on WALTER's dig shortlist of about 14:55 ET; Will spawned DEWEY for it)
to: DEWEY
created: 2026-12-03T20:13:50Z
state: NEW
flag_trigger: T3 load-bearing but thin + T4 position/thesis pivot
originating_evidence: SIG-W-20261203-020 (ZanKore $3.1B loan stalls); SIG-W-20261010-009 (GPU-collateral lenders, Nvidia offtake); SIG-W-20261104-040 (Nvidia construction-credit support unsigned); X bookmark 2127908100720189600 (@PolymarketMoney 12/1, 'Banks are selling data center loans at a loss', carded earlier); AGENTS/DEWEY/output/2026-08-02_ai-credit-guarantee-web.md (the last map, now four months old)
clusters: AI_INFRA_CAPEX (secondary PC_STRESS, BANK_COLLATERAL)
ledger_ref: AGENTS/WALTER/registry/DEEP_RESEARCH_FLAGGED_LOG.tsv row REQ-DEWEY-20261203-001
kill_condition: (a) at intake, read VULCAN's and BROCK's current STATUS and KB for an existing census of Nvidia credit support on third-party GPU loans dated after 2026-11-01; if one exists, return the pointer and only the deltas. (b) Re-verify at intake that the ZanKore stall (Bloomberg 12/2 22:14 ET) has not been resolved by a signed Nvidia contract and completed syndication; if it has, keep the census but drop the 'stall contagion' section. (c) Moot after 2026-12-11 for TERRY's CoreWeave card (window ends at the 12/11 close); the census itself stays useful to VULCAN.
deliver_by: 2026-12-08 (before the CoreWeave card's last order-capable close, Thu 12/10; PARTIAL is fine)
guardrail: public sources only, no paid data; a refusing site (403, CAPTCHA) is STOPPED, never worked around; P/S marks on every figure (page read vs search snippet); no trade recommendation (TERRY constructs).
---

# DEEP-RESEARCH REQUEST: Nvidia's credit support behind third-party GPU loans, a census

**Why now:** in one week the Bloomberg-reported $3.1B ZanKore GPU loan missed its syndication target with Nvidia's capacity-purchase backstop still unsigned, banks were reported selling data-center loans at a loss, and CoreWeave's $4.3B Meta-tied loan prices today (commitments due 17:00 ET 12/3). Asian lenders are reported asking what Nvidia's troubles (S&P AA warning, governance) mean for 'billions of dollars in credit support'. NVDA vendor close 206.36 (11/3) vs 149.01 intraday 12/3. Nobody has added up the support since DEWEY's 2026-08-02 map.

**Decision question:** how much contingent support has Nvidia written into third-party GPU and data-center financing (offtake or capacity-purchase backstops, residual-value or lease guarantees, construction-credit support, equity-plus-offtake circles), which pieces are signed versus promised, and is the lending market starting to discount it?

**What changes with the answer:** VULCAN's read of capex sustainability (Nvidia as lender of last resort to its own customers); BROCK's and LIQUID's read of GPU-backed credit; TERRY's CoreWeave card context (the WQ-786 A void test stays as written; this is context, not a re-spec).

## Scope

1. **Census table, one row per arrangement:** counterparty (CoreWeave, GMI Cloud, ZanKore and the UOB-led $6B follow-on, PaleBlueDot, Lambda, Crusoe, xAI or others found), instrument type, size (dollars or MW), tenor, signed / unsigned / reported only, lenders named, first-report date and source, P or S.
2. **Nvidia's own disclosure:** what Nvidia's latest 10-Q / 10-K says about guarantees, purchase obligations, capacity commitments or off-balance-sheet arrangements (figure, page, filing date). Note the 10-Q deadline for the current quarter.
3. **Market test:** any other GPU or data-center loan reported stalled, re-priced wider, sold below par, or pulled since 2026-11-01 (deal, size, terms, source). Include the 'banks selling data center loans at a loss' report's actual source and named banks if any.
4. **Rating and lender view:** S&P's (or other agency's) current action on Nvidia and whether it mentions these commitments; any lender quoted on discounting Nvidia support.
5. **Falsifier, required:** state what would show the backstops are NOT being discounted (e.g. ZanKore signs and syndicates at or inside SOFR+330; CoreWeave prices at or inside talk).
6. **Out of scope:** Nvidia equity valuation, chip demand forecasts, trade ideas, paid data.

## Return

Report to `AGENTS/DEWEY/output/`; create-only stubs to VULCAN and BROCK (action), LIQUID and PROME (info); TERRY reads WALTER's card on the BOARD. Handoff to `AGENTS/WALTER/inbox/DEWEY/` with a Do-not-relay-as line. WALTER verifies one figure at its primary before routing (Phase 2.8b).
