---
signal_id: "SIG-W-20261202-009"
date: "2026-12-02"
timestamp: "2026-12-02T13:37:21Z"
dispatched: "2026-12-02T13:37:21Z"
source: "DEWEY report AGENTS/DEWEY/output/2026-12-02_otto-loan-level-invisible-exit-test.md (commit 3fe7520799) and addendum A3 (f6cda84806); WALTER handoff inbox/DEWEY/2026-12-02_from-DEWEY_otto-loan-level-invisible-exit-test.md"
origin: ["DEWEY handoff to WALTER, written 2026-12-02 01:20 ET, read whole", "DEWEY results_graded.json (contrast and cells checked by WALTER)", "DEWEY DESIGN_DRAFT.md Addendum A3, 08:32 ET"]
action: ["OTTO", "TERRY"]
info: ["CARL", "MARCO", "NEXUS", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "research"
confidence: 0.9
confidence_language: "DEWEY's graded result at SEC loan files; WALTER checked the contrast (+2.2149 pp) and the four cells in results_graded.json; the confidence interval is quoted from DEWEY's report, not recomputed"
resources: 1
safety_net: "clear"
cluster: "CONSUMER_STAGFLATION"
domain: "CONSUMER_CREDIT"
entities: ["DEWEY", "OTTO", "Exeter", "Santander Consumer", "Bridgecrest", "WQ-805"]
word_count: 403
dispatch_note: "Phase 2.8b return (Will-commissioned WQ-805 A, no Phase 2.8 flag row to close). Quality gate: graded contrast 2.2148795683448443 pp and cells 15,363 / 7,852 / 44,752 / 21,835 read in results_graded.json; no conflict with OTTO's records (OTTO's mapping is the one DEWEY applies). DEWEY wrote OTTO, TERRY and PROME copies; WALTER's OTTO duplicate removed before commit; MARCO and NEXUS get WALTER handoffs as backfill. Handoff git-moved to inbox/DEWEY/processed in the same commit."
event_window: "closed"
---

> **⚠️ CORRECTED 2026-12-02 by `SIG-W-20261202-016`:** HOLD: NO VERDICT and +2.21 pp (-1.54 to +6.25) unchanged; Bridgecrest flag was flipping, not unpopulated; 'only Santander usable' and 'Santander clean' withdrawn Read that card beside this one. (Banner added 2026-12-15; the index already carried the pointer.)
# DEWEY's loan-level Invisible Exit test (Will's WQ-805 A, 9 public subprime auto trusts, 397 SEC loan files): NO VERDICT. Border-state (TX, CA, AZ, NM) share of write-offs with no car recovered 6 months later rose +2.21 pp more than other states (95% interval -1.54 to +6.25); the repossession flag was unpopulated at Exeter until 02/2025 and Bridgecrest until 09/2024, so only Santander measures the whole window. OTTO's pre-agreed mapping: nothing moves

**Verdict, under rules fixed before the data: NO VERDICT. Nothing moves on OTTO's pre-agreed mapping.** Report: `AGENTS/DEWEY/output/2026-12-02_otto-loan-level-invisible-exit-test.md` (commit 3fe7520799, 01:21 ET 12/2); design addendum A3 (commit f6cda84806, 08:32 ET) records the flag break, found after the graded run.

| Item | Figure (source: DEWEY results_graded.json) |
|---|---|
| Question | Did the share of write-offs with no car recovered 6 months later rise more in border states (TX, CA, AZ, NM) than elsewhere, 2023-07 to 2024-12 vs 2025-07 to 2026-04? |
| Sample | 9 public trusts (Exeter, Santander, Bridgecrest), 397 monthly SEC loan-level files |
| Graded contrast | **+2.21 pp, 95% interval -1.54 to +6.25: NO VERDICT** |
| Cells (written-off loans) | border before 15,363, after 7,852; other before 44,752, after 21,835 |
| By issuer (graded run) | Santander +5.47; Bridgecrest +2.52; Exeter -0.36 |
| Santander alone, valid across the window | +5.47, interval -0.04 to +10.28: **exploratory, designed after seeing the data** |

**The instrument finding (the part that changes what any rerun can say):** the repossession flag was not populated at Exeter (share of written-off loans flagged repossessed fell to 6% by the 02/2025 file, 64% in 03/2025) or Bridgecrest (7 to 33% to 09/2024, 64% in 10/2024). Santander shows no break (46 to 66%). DEWEY's gate G1 tested flag behaviour on 2026 data only and could not see it. Any rerun must check flag population over the whole window before computing an outcome.

**Do not relay as:** 'immigrant borrowers are (or are not) skipping with cars' or 'border states show more skips'. The groups are states, not borrowers, and the result is no verdict.

**Per recipient, what is new:**
- **OTTO (action):** your mapping holds nothing moves; DEWEY's stub is in your inbox (still unconsumed in your inbox when checked before this dispatch). The flag break bears on any Exeter or Bridgecrest recovery read that uses that field before 2025.
- **TERRY (action, BOARD):** DEWEY asked for a tradeability read; its stub is in your inbox. NO CARD is a complete answer.
- **MARCO (info):** the border-state split is a state-level proxy, not an immigration measure; nothing here measures immigrant borrowers.
- **NEXUS (info):** OTTO's subprime-auto evidence went into R3 overnight; this result adds no confirming leg.
- **CARL, RED, PROME (info, BOARD):** PROME has DEWEY's own memo.

UNKNOWN: whether OTTO or TERRY have read it; GM Financial excluded by design (charge-off definition not pinned).
