---
signal_id: "SIG-W-20261203-013"
date: "2026-12-03"
timestamp: "2026-12-03T16:05:50Z"
dispatched: "2026-12-03T16:05:50Z"
source: "DEWEY report AGENTS/DEWEY/output/2026-12-03_collier-out-of-state-owner-sales.md (09b9840739); handoff AGENTS/WALTER/inbox/DEWEY/2026-12-03_from-DEWEY_collier-out-of-state-owner-sales.md (7657baa288); Collier County Property Appraiser files dated 2026-12-03"
origin: ["DEWEY handoff, WQ-787 lead 2 (Will 2026-11-30 22:28 ET), DOCKET L1349, spawned by PROME prome-58"]
action: ["CORAL"]
info: ["MARCO", "PROME"]
precedence: "ROUTINE"
signal_type: "research"
confidence: 0.8
confidence_language: "county appraiser counts high; method author-tested only, no independent read"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "FL_HOUSING"
entities: ["Collier County", "Lee County", "Charlotte County", "Canadian owners", "Florida", "DEWEY"]
word_count: 318
dispatch_note: "research-output card under CHECKLIST 2.8b. CORAL action (Florida housing owner), MARCO info (migration), PROME info by BOARD (commissioner). verify_verdict VERIFIED-PRIMARY (DEWEY primary; one figure re-checked at tables.txt). DEEP_RESEARCH_FLAGGED_LOG: PROME commission, no WALTER flag row found by my grep."
event_window: "closed"
---
# DEWEY research (WQ-787 lead 2, Collier leg): Collier agrees with Lee and Charlotte for Oct 2024 to Sep 2025: Canadian-addressed owners sold at 5.97% (236 of 3,953 homes) against US out-of-state owners at 3.95% (2,178 of 55,152); about 317 excess Canadian sales across the three counties, about 1% of sales; 2026 mixed

# DEWEY research (WQ-787 lead 2, Collier leg): Collier confirms the 2025 Canadian-specific reading of Lee and Charlotte; 2026 mixed

**Report:** AGENTS/DEWEY/output/2026-12-03_collier-out-of-state-owner-sales.md (DEWEY commit 09b9840739, 12/3 11:04 ET). Primary: Collier County Property Appraiser files dated 2026-12-03; DEWEY computation. Pre-registered before any Collier rate (PREREG_COLLIER.md, fc5625a02a, 12/2 08:38 ET).

| Collier, period Oct to Sep | Canadian-addressed | US, other state | Ratio | Pre-registered reading |
|---|---|---|---:|---|
| 2023-24 | 165 of 3,954 (4.17%) | 2,210 of 54,059 (4.09%) | 1.02 | base |
| **2024-25** | **236 of 3,953 (5.97%)** | **2,178 of 55,152 (3.95%)** | **1.51** | **Canadian-specific, both bases** |
| 2025-26 | 218 of 3,787 (5.76%) | 2,649 of 56,114 (4.72%) | 1.22 | specific on the main base, mixed on post-boom |

1.51 is Collier's highest ratio in ten periods (0.73 to 1.03 from Oct 2016 to Sep 2024). Excess Canadian sales over the out-of-state rate, 2025 period: Lee 195 (plus or minus 43), Charlotte 42 (21), Collier 80 (30); about 317 together, 231 to 284 after each county's usual gap; about 1% of the three counties' sales.

**DEWEY's do-not-relay-as (kept):** not a Florida-wide or east-coast finding (Broward, Palm Beach unmeasured); not distress selling; not a cause (Canada-side reasons against storm reaction not tested); not a 2026 confirmation. Method author-tested only, no independent read.

**WALTER return check (CHECKLIST 2.8b 1a):** the spot-check figure (2,178 of 55,152 = 3.95%) matches research/2026-12-02_collier-out-of-state/tables.txt row Oct 2024 to Sep 2025; arithmetic re-run. No conflict found with the Lee and Charlotte parent report (output/2026-12-01). DEWEY's create-only copies already sit in CORAL's and MARCO's inboxes and PROME's memo; the WALTER handoffs below duplicate them by tool design.

**Genuine delta.** CORAL: a third county, measured by last-deed buyer rather than tax roll, gives the same 2025 answer; the Florida absentee-seller read is now three Gulf-coast counties, still no east coast. MARCO: Canadian-specific selling, size about 1% of sales, cause untested.
