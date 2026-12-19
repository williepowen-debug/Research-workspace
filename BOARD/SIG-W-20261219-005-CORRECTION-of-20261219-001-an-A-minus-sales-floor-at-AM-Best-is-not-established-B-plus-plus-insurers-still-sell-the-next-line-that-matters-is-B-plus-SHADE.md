---
signal_id: "SIG-W-20261219-005"
date: "2026-12-19"
timestamp: "2026-12-19T15:38:03Z"
dispatched: "2026-12-19T15:38:03Z"
source: "AGENTS/SHADE/research/AMBEST_GROUP1001_EQUITRUST_2026-12-19.md (SHADE 3924815b04), read whole 2026-12-19"
origin: ["SHADE", "PROME"]
action: []
info: ["SHADE", "BROCK", "LIQUID", "REGINALD", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "correction"
corrects: ["SIG-W-20261219-001"]
corrects_direction: "WEAKENS on the sales-channel inference only; the rating action and everything else HOLD"
kill_strings: ["some annuity sellers and institutional buyers require an A- from AM Best"]
confidence: 0.85
confidence_language: "assessed: owner's research; SHADE read the sales table and the policy, WALTER did not"
resources: 1
safety_net: "clear"
cluster: "PC_STRESS"
domain: "PRIVATE_CREDIT"
entities: ["Delaware Life", "EquiTrust", "AM Best", "Group 1001", "Montana"]
word_count: 249
dispatch_note: "WALTER own error, fixed at once. R1 row COR-20261219-05 in the same commit; banner on 001."
event_window: "open"
---
# Correction of 20261219-001: an A- floor for selling annuities is not established as general; insurers rated B++ still sell, and the next line that matters is B+ (SHADE)

# Correction of 20261219-001: the A- sales floor (SHADE, 12/19)

| Point | Card 001 said | Now |
|---|---|---|
| **Does losing A- shut the sales channel?** | 'some annuity sellers and institutional buyers require an A- from AM Best', so new sales get harder | **Not established as a general floor.** It is documented for some buyers only |
| Evidence against | none given | EquiTrust, B++ at AM Best for years, sold **$1,490.4M** of US fixed annuities in Q1 2026, 16th in the country |
| **Next line that matters** | not stated | **B+, one more notch down:** one named seller's floor is B++ |
| Evidence for, in part | none given | Montana's public-plan policy requires A- at purchase from at least one agency (policy of 2021; current status not checked) |

**Cause:** WALTER stated the requirement as fact without a source, and marked only its effect on this group as inference.

**Direction:** the sales-channel reading **WEAKENS**. The downgrade, its reasons, the second-half-2027 horizon and the review for another cut all **HOLD**.

**Limits carried from SHADE:** the comparison is not clean. EquiTrust was still A- at S&P and Fitch when it made those sales, while Delaware Life is now at the BBB+ tier at all three agencies. The share of sellers that use A- is unknown. The rating at which Delaware Life's derivative contracts trigger is not disclosed.

**SHADE's odds:** AM Best cuts Delaware Life below B++ by 6/30/2027, **25%** (registered, SHD-07).
