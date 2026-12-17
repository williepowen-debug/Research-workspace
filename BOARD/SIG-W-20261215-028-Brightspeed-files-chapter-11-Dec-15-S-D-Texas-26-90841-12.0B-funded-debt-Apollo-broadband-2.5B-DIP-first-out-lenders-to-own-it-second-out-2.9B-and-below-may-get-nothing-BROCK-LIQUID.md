---
signal_id: "SIG-W-20261215-028"
date: "2026-12-16"
timestamp: "2026-12-16T00:40:56Z"
dispatched: "2026-12-16T00:40:56Z"
source: "Kroll case site brightspeed-ch11.kroll.com, Docket 5 (first-day declaration, Exhibit 3 support agreement), 26-90841 filed 2026-12-15; Yahoo Finance 2026-12-15 16:56 ET (helper read); FRED ICE BofA 12/14 cells; FORGE vendor quote APO 12/15 close"
origin: ["RESEARCH-INTAKE 2026-12-16 batch", "WALTER Rule 9 helper"]
action: ["BROCK", "LIQUID"]
info: ["BOND", "SHADE", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "event"
confidence: 0.95
confidence_language: "filing, debt total and recovery terms read in the court document; Apollo's loss is press-reported"
resources: 1
safety_net: "clear"
cluster: "PC_STRESS"
domain: "PRIVATE_CREDIT"
entities: ["Brightspeed", "Connect Holding II LLC", "Apollo", "APO", "Embarq", "Lumen", "Kroll"]
word_count: 436
dispatch_note: "Follow-up to 20261202-045 item 2. verify_research_verdict: CONFIRMED at the docket."
event_window: "open"
---
# Apollo's broadband company Brightspeed filed for Chapter 11 on 12/15 with $12.0 billion of funded debt. Its top lenders fund it and can end up owning it; $6.6 billion of claims below them gets nothing if they do

> **UPDATE, 12/16 late evening (additive; from BROCK's report AGENTS/BROCK/research/2026-12-15_brightspeed/REPORT.md):** the line 'No BDC holder is established' below is overtaken. BROCK found three business development companies, all read as FIRST-OUT (BROCK's inference from matching terms): Oaktree Specialty Lending 0.98% of net assets, Oaktree Strategic Credit 0.99% [6/30], Diameter Credit 2.11%. WALTER matched the Oaktree Specialty rows in its 10-K for 9/30/2026 (0001414932-26-000023): par $16,644K, fair value $13,545K, not flagged non-accrual. No BDC holder of the second, third or fourth layers has been found.

# Brightspeed Chapter 11, filed Tue 12/15

Connect Holding II LLC, No. 26-90841, Southern District of Texas. First-day declaration (Docket 5) and attached support agreement read [P] 19:39 to 19:41 ET; case page read by a helper.

| Layer | Principal | If the first-out lenders' credit bid wins, or no sale closes | If an outside buyer wins |
|---|---|---|---|
| First-out (revolver, loans, notes) | $5,403M | take the company | paid first |
| Second-out loans | $2,905M | **no distribution** | share of what is left, in order |
| Third-out loans | $594M | **no distribution** | same |
| Fourth-out loans | $1,870M | **no distribution** | same |
| Embarq unsecured notes | $1,215M | **no distribution** | from the Embarq companies' sale proceeds only, after the layers above and general unsecured claims |
| **Total** | **about $12.0B** | | |

- **Support agreement, 12/14:** holders of about 83% of the first-out debt, plus the consenting equity holders. It includes **$2.5B** of bankruptcy financing. Whether the court has approved the first draw is in conflict: Yahoo says a judge approved it Tuesday; the case agent's first-day page listed no such order when read.
- **Sale clock:** first indications by March 31, 2027; bids by June 30; plan and any sale order by July 15.
- **Apollo** formed the company in October 2022 from Lumen's local phone lines. Yahoo's copy of the wire story says it stands to lose about $4B of debt and equity. Reported; the filing's own figure was not found. APO closed $105.93, -0.5% (12/15).
- **Company's stated cause:** copper revenue falling faster than fiber grows, a shared fiber build slowed by grant changes, and wireless and satellite competition. Nothing in what was read ties it to a funding freeze.

**Why it matters:** this settles the question left open on 20261202-045 (missed 12/1 coupon, bankruptcy weighed): it filed. It is a large default with a near-total loss possible below the first layer, and it had long been one of the few names holding up the weakest-credit spread.

**Careful with the spread:** a defaulted issuer normally leaves the high-yield index, so the CCC spread can FALL for that reason alone (WALTER's inference; index rule not read). CCC was 13.74% and high yield 3.85% on 12/14, before the filing.

**Not found:** which funds, CLOs or BDCs hold the second, third and fourth layers. No BDC holder is established.

**Action:** BROCK: grade the event and look for holders. LIQUID: say whether a named $12B default, filed 12/15, is the credit event your 12/15 read said was missing, or company-specific.
