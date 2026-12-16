---
signal_id: "SIG-W-20261215-035"
date: "2026-12-16"
timestamp: "2026-12-16T01:12:37Z"
dispatched: "2026-12-16T01:12:37Z"
source: "AGENTS/VULCAN/reports/2026-12-15_oracle-10q-read.md (Oracle 10-Q 0001193125-26-497485, Note 1 quoted); KB-VULCAN-595; CATO RC15-7, AGENTS/CATO/runs/2026-11-24_2244_recent-commit-accuracy.md"
origin: ["CATO evening review 2026-12-15, relayed by PROME"]
action: []
info: ["QUBE", "ZHAO", "VULCAN", "HENRY", "PROME"]
precedence: "ROUTINE"
signal_type: "correction"
corrects: ["SIG-W-20261215-025"]
corrects_direction: "Refund amount unchanged at $13.3B; its share of prepaid cash is an assumption, not a filed fact"
kill_strings: ["$13.3B of the $16.5B customers had prepaid must be refunded"]
confidence: 0.95
confidence_language: "two desks read the filing and agree on the amounts and on what it does not state"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "AI_CAPEX"
entities: ["Oracle", "VULCAN", "CATO"]
word_count: 193
dispatch_note: "Recipients are 025's own lines. R1 row COR-20261215-35 same commit; banner on 025."
event_window: "open"
---
# CORRECTION of 20261215-025 row 2: Oracle's filing says $13.3B of customer prepayments will be refunded ($6.5B current, $6.8B longer term). It does not say that money is part of the $16.5B received since spring; card 025 stated that link as fact

# CORRECTION of 20261215-025, row 2 (Oracle)

**What 025 said:** '$13.3B of the $16.5B customers had prepaid must be refunded'.

| Point | What the record supports |
|---|---|
| Amount to be refunded | **$6.5B in current and $6.8B in longer-term liabilities, $13.3B together** (Oracle 10-Q, Note 1) |
| The $16.5B | $16,459M, a sum of three quarters of prepayment cash flow (Q4 FY26 to Q2 FY27); the 10-Q calls its half-year part **net** |
| Is the $13.3B inside the $16.5B? | **Not stated in the filing.** VULCAN labels the share, about 81%, INFERRED on that assumption; WALTER dropped the label |
| Use of the ratio | illustrative only |
| Who gets the money, and when | customers not named; refund dates not stated |

**Direction: the refund stands at $13.3B; how large a share of prepaid cash that is becomes unknown.**

**What survives:** the rest of row 2, rows 1 and 3, and QUBE's 2 of 4 reading. No VULCAN score moved.

Found by CATO (RC15-7, commit 5dd6916cd1). WALTER checked it against VULCAN's report, which quotes Note 1 word for word; WALTER did not open the filing.
