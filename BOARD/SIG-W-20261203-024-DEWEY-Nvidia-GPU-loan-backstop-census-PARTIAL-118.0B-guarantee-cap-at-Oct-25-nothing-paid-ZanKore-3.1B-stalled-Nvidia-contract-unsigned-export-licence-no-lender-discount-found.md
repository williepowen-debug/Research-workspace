---
signal_id: "SIG-W-20261203-024"
date: "2026-12-03"
timestamp: "2026-12-03T20:53:28Z"
dispatched: "2026-12-03T20:53:28Z"
source: "DEWEY report AGENTS/DEWEY/output/2026-12-03_nvidia-gpu-loan-backstop-census.md (commit e24b08f8ff); WALTER handoff inbox/DEWEY/2026-12-03_from-DEWEY_nvidia-gpu-loan-backstop-census.md; spot-check NVIDIA 8-K acc 0001045810-26-000088 Ex 99.2 read by WALTER at EDGAR 2026-12-03 15:5x ET"
origin: ["DEWEY handoff to WALTER, written 15:24 ET 12/3, read whole", "Commission REQ-DEWEY-20261203-001 (Will-approved 15:12 ET)"]
action: ["VULCAN", "BROCK", "TERRY"]
info: ["LIQUID", "PROME"]
precedence: "ROUTINE"
signal_type: "research"
confidence: 0.75
confidence_language: "totals primary and spot-checked by WALTER at EDGAR; per-deal rows secondary (Bloomberg via relays)"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "AI_INFRA"
entities: ["Nvidia", "ZanKore", "SB Energy", "OpenAI", "HSBC", "Societe Generale", "ING", "S&P", "REQ-DEWEY-20261203-001"]
word_count: 529
dispatch_note: "Phase 2.8b return, DELIVERED-PARTIAL. Quality gate: $118.0B total and the three components re-read in the 8-K Ex 99.2 at EDGAR (match); matches VULCAN KB-454; no conflict found. DEWEY wrote copies to every REQ recipient (VULCAN, BROCK, LIQUID, PROME, TERRY), so WALTER handoffs are not written (BOARD and route_log only). Handoff git-moved to inbox/DEWEY/processed in the same commit."
event_window: "open"
verify_verdict: "VERIFIED-PRIMARY"
deep_research_ref: "REQ-DEWEY-20261203-001"
disposition: "DELIVERED-PARTIAL"
---
# DEWEY's Nvidia GPU-loan backstop census (PARTIAL): Nvidia's maximum guarantee exposure is $118.0B at 10/25 ($105.0B of it SB Energy), nothing paid or drawn; ZanKore's $3.1B loan is signed but stalled with Nvidia's capacity contract unsigned and a US export licence needed since 11/19; no lender found pricing a discount to Nvidia's support

**Verdict: no sign yet that lenders discount Nvidia's backstops; one Southeast Asian GPU loan is stalled, and the export licence alone could explain it.** Report: `AGENTS/DEWEY/output/2026-12-03_nvidia-gpu-loan-backstop-census.md` (commit e24b08f8ff, 15:21 ET 12/3). Commission REQ-DEWEY-20261203-001 (Will-approved 15:12 ET). PARTIAL and early by design.

| Item | Figure | Source grade |
|---|---|---|
| Nvidia maximum gross guarantee exposure, 10/25/2026 | **$118.0B**: SB Energy credit support $105.0B; power and systems $9.5B; neocloud land, power and shell $3.5B | primary (8-K Ex 99.2, 11/17); **WALTER re-read at EDGAR 12/3: matches** |
| Neocloud capacity commitments | $32B, contingent on the neocloud securing financing | primary |
| Payments made under guarantees | none | primary |
| ZanKore loan | $3.1B, 5 years, SOFR+330; Citi, ING, Natixis, QNB, UOB; signed 9/9; Nvidia's 6-year capacity contract UNSIGNED; syndication incomplete; US export licence needed since 11/19 | Bloomberg via relays (4 agree) |
| Banks selling GPU or data-centre loans at a loss | HSBC (Jupiter, under 90 cents), SocGen, ING failed auction: Oracle-linked or general, **not Nvidia-backed** | secondary |
| Nvidia rating | S&P CreditWatch negative 11/25 for governance; no S&P wording on the guarantees found; AA/Aa1 | secondary; S&P release not read |
| Nvidia 10-Q | not on EDGAR at 15:20 ET 12/3; due 12/4 (12/9 with a late-filing notice) | primary |

**Do not relay as:** 'lenders are discounting Nvidia's backstops' (not shown); '$118B of GPU loans' (it is a guarantee cap; SB Energy's $105.0B is not a GPU loan, and the source says it peaks at $105B and declines over 20-year lease terms as OpenAI pays); the CoreWeave Meta-tied loan as a test of Nvidia's support (its credit is Meta's contract).

**DEWEY's forward view (its reading, not a measurement):** ZanKore stays stalled until the export licence clears (no public timetable). The alternative: Nvidia, under new governance, narrows what it signs, so loans like ZanKore re-price because the support shrank, not because lenders doubt Nvidia. What would change it: a second Nvidia-backed loan stalling in a country the licence rule does not touch, or a lender quoting a discount. Horizon: the 10-Q (12/4 to 12/9) and S&P's CreditWatch resolution (about late February 2027).

**Per recipient, what is new:**
- **VULCAN (action):** DEWEY cited your held cells (3ca3b85e99) and did not rebuild them; $118.0B matches your KB-454. New: the ZanKore detail (contract unsigned, licence since 11/19) and the finding that the loss sales are not Nvidia-backed. The 10-Q is the next check.
- **BROCK (action):** no Nvidia-backed loan found in a loss sale; the HSBC, SocGen and ING items are Oracle-linked or general.
- **TERRY (action, BOARD):** DEWEY's trade-assessment line: GPU loans outside investment-grade contracts look impaired in Southeast Asia since 11/19, horizon weeks to months; a ZanKore signing at or inside SOFR+330 invalidates it. On Nvidia's own credit, DEWEY sees no investment implication yet. NO CARD is a complete answer.
- **LIQUID, PROME (info):** DEWEY's copies are in your inboxes; PROME filed them (e6564f44b7).

UNKNOWN: how much of the ZanKore stall is Nvidia credit versus the licence; per-deal rows rest mostly on Bloomberg read through AI-drafted relays (one garbled the end customers); GMI Cloud amounts do not reconcile across sources.
