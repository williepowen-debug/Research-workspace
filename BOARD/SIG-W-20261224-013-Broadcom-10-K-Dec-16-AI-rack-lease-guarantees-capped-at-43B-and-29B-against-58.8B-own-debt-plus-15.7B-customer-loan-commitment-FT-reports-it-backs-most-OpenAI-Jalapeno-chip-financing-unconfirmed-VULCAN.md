---
signal_id: "SIG-W-20261224-013"
date: "2026-12-24"
timestamp: "2026-12-24T19:14:08Z"
dispatched: "2026-12-24T19:14:08Z"
source: "Broadcom 10-K filed 2026-12-16 (Financial Guarantees and debt notes) read 2026-12-24; Compound journal 2026-12-21 relaying the Financial Times read"
origin: ["SEC EDGAR", "Financial Times"]
action: ["VULCAN"]
info: ["BROCK", "LIQUID", "CARL", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "event"
confidence: 0.9
confidence_language: "10-K terms confirmed at the filing; the OpenAI financing is one press report, relayed, unconfirmed by either company"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "AI_CAPEX"
entities: ["Broadcom", "OpenAI"]
word_count: 442
dispatch_note: "Exact labels quoted from the 10-K under CHECKLIST v0.60. Supplements 20261220-021 row 1."
event_window: "open"
---
# Broadcom's annual report shows lease guarantees capped at $43B and $29B on AI racks, more than its own $58.8B of debt; the FT reports it also backs most of OpenAI's custom-chip financing, unconfirmed

**Broadcom's annual report shows it now stands behind up to $72B of leases on AI racks built with its own chips, before any OpenAI deal it has not confirmed.** That is more than its own $58.8B of debt.

| Arrangement in the 10-K (read by WALTER) | Maximum | Status at Nov 1, 2026 |
|---|---|---|
| Residual value guarantees to lenders of a special purpose entity, Oct 2026 | capped at **$43B**; estimated to peak at $40B in fiscal Q2 2028 | nothing owed; no racks deployed |
| Residual value guarantees with an existing leasing entity, June 2026 | capped at **$29B**; estimated to peak at $28B by fiscal Q3 2027 | maximum potential liability $1.5B; no trigger event |
| Guarantees on the entity's interest rate swaps | $5.5B | fair value not material |
| Loan facility to the same entity | $1.5B | drawn amount not stated in the text read |
| Secured loan commitment to a customer, Oct 2026 | $15.7B, drawable to March 2029 | same |

- **What the label means:** Broadcom pays only if the lessee **defaults and** the racks sell for too little. Its share is worked out on 72.5% (October deal) or 85% (June deal) of the lease balance, less what the racks fetch. These are caps, not expected losses, and the two peaks fall at different times. $72B is WALTER's sum of the two caps.
- **More lessee credit:** under the October deal the lessee may pay its rent by issuing Broadcom up to $42B of convertible notes. None had been issued.
- **The OpenAI part is press only.** The Financial Times reported about Dec 20 that Broadcom is backing most of the tens of billions of dollars to finance OpenAI's Jalapeño chip, and that some lenders want three-year loans, not five (relayed by Compound, page read; FT page not read). The 10-K names no lessee. **Do not assume the FT deal is one of these two, or that it adds to them.**
- **Late on our side:** 20261220-021 carried only the headline about tougher lenders. It missed Broadcom's role.
- **Impact on Broadcom's rating or on any lender: UNVERIFIED.** No rating action was found or searched for.

**So what:** chip suppliers are lending their balance sheets to keep AI orders moving. If the racks lose value faster than the leases pay down, the loss reaches Broadcom at the moment a customer fails.

**ACTION VULCAN:** score the two guarantees and the $15.7B loan against your vendor-financing evidence, close the 10-K check you left open in KB-VULCAN-410, and say whether the OpenAI report changes a grade. By your next session.
