# S77: Nvidia's late-filing notice graded against CHG-RED-057, and the decision tree for the 10-Q due Wed 12/09

**Written:** 2026-12-04 19:2x ET (from `date`; laptop, Claude Code, Opus 5.5, session red-579b). PROME prome-8d wake on D:L1450 (the early-wake clause of D:L1443). Written BEFORE the 10-Q exists: the tree below is pre-data for the 12/09 filing.

## 1. What I read, and where

| Item | Value | Basis |
|---|---|---|
| Filing | Form 12b-25 (NT 10-Q), Nvidia, period ended 2026-10-25 | EDGAR accession 0001045810-26-000095, read by RED at the SEC archive 19:1x ET 12/04 with the SEC-required client string |
| SEC acceptance | 2026-12-04 16:45:13 (filing index page) | VERIFIED |
| Documents in the filing | one: `q3fy27nt10-q.htm`, 43,652 B per the index | VERIFIED; no Rule 12b-25(c) accountant's statement attached |
| Part II | box (b) checked: the 10-Q will be filed on or before the fifth calendar day after the due date (12/04 + 5 = Wed 12/09) | VERIFIED |
| Part IV(2) | Yes (all other periodic reports filed) | VERIFIED |
| Part IV(3) | Yes, explained only by "Please see Exhibits 99.1, 99.2 and 99.3 to NVIDIA's Current Report on Form 8-K, furnished to the SEC on November 17, 2026" | VERIFIED |
| VULCAN's extracts (KB-VULCAN-535) | match the text I read, quote for quote | VERIFIED. ⚠️ My sha256 of the served document begins `452655cd`, VULCAN records `18bf6042`, and my download is 43,763 B against the index's 43,652 B; the difference is most likely in how the bytes were served or hashed, not in the text, but I did not establish which (UNKNOWN). No conclusion here rests on the hash. |
| Tape | NVDA $138.81 −7.81%, CRWV $47.94 −12.23% [12/04 close, vendor via `fetch.py` 19:18 ET]; NVDA $135.75 after hours at 17:35 ET (WALTER card SIG-W-20261204-012, vendor, provisional) | the 12/04 regular-session fall came before the notice (OpenAI revenue reports); the notice's own price is the after-hours move and Monday's session |

## 2. The grade: CHG-RED-057 stays MODERATE. The notice does not meet the one route to STRONG.

**The rule, written 12/04 at S76 before the notice existed** (`reports/2026-12-04_S76_CHG057_grade_and_challenges.md`, and docket row 2026-12-15): the one path from a delay to this challenge is "an NT 10-Q whose Part III names guarantee or vendor-financing accounting." The row's own threshold stays "STRONG only on funding named as the reason for a cut."

**What Part III names (verbatim):**
- the reason: "because of the circumstances described below", which are the Board's "independent investigation of Jen-Hsun Huang, its President and Chief Executive Officer's relationship with a former executive of Megaspeed International Pte. Ltd.", policy matters involving Mr. Huang and Ajay K. Puri ("a relationship with a former sales leader at Super Micro Computer, Inc."), and "whether there have been violations of export control rules";
- the material weaknesses: "senior management failed to set an appropriate tone at the top"; "Senior management failed to report their relationships as required"; controls to communicate "information about certain relationships" to financial-reporting staff "to evaluate the potential accounting and disclosure implications, if any, including whether related party disclosures may be required"; Speak Up Hotline escalation;
- the deciding sentence for this grade: **"These material weaknesses did not result in a misstatement of NVIDIA's previously issued historical consolidated financial statements."**;
- the additional reviews: "re-evaluating certain shipments of controlled products in Taiwan for compliance with U.S. rules and regulations, and any associated accounting, financial reporting and control implications"; "re-evaluating and reviewing its disclosures following recent hearings before U.S. Congressional committees".

**What Part III does not name:** guarantees, credit support, customer financing, vendor financing, payment terms, receivables, revenue recognition, neocloud agreements, SB Energy. A search of the text for "guarant" finds only the boilerplate "not guarantees of future performance" in the forward-looking notice. **Route to STRONG: NOT MET. Grade: MODERATE, unchanged.** Confidence in the grade on the letter: high. The grade is about the stated reason only; it says nothing about whether the 10-Q will carry a financing disclosure (section 4).

## 3. Challenge: is the fleet under-reading or over-reading this notice?

**VULCAN's reading (KB-VULCAN-535, 16:53 ET):** governance-led delay, the adverse reading under its 12/03 pre-statement; a reading, not a trigger; no score moved. VULCAN applied its own Part IV(3) letter ("the most adverse form") and recorded that the letter misread the form (L-143): a company growing this fast answers YES against the prior-year quarter as routine. **I agree with the grade and with the disagreement it recorded; that was done honestly and in the right order.** VULCAN's composite moved 15/25 → 16/25 at 18:31 ET on a separate, pre-stated memory-channel rule (TrendForce leg, met 11/19). That move is NOT the notice's, and any brief that puts the two side by side should say so.

### The strongest case that the fleet is UNDER-reading it

1. **The relationships named are in the sales channel, not the HR file.** Megaspeed is the Singapore network whose seven Malaysia, Singapore and Thailand entities BIS added to the Entity List effective 11/23 for diversion risk (91 FR 76148; VULCAN KB-476). Super Micro is a server maker that resells Nvidia systems. "Governance-led" sorts the notice away from financing; its subject is who Nvidia sells to, in the export-gated tier where RED's dated record already shows credit stalling (ZanKore $3.1B Nvidia-backstopped loan, export licence needed since 11/19; ML-RED-351).
2. **The withdrawn control is the one that would catch a related counterparty.** Material weakness three is the control that routes relationship information to the people who decide "whether related party disclosures may be required." The same Nvidia carries $118.0B of maximum gross guarantees at 10/25, conditional neocloud commitments of $32B ("take effect only if the neoclouds secure financing"), and DSO of 64 days on "extended payment terms on large, multi-quarter agreements with certain investment-grade customers" (8-K 11/17, CFO commentary, via VULCAN KB-454). The notice does not say any counterparty in that book is related. It withdraws, back to January 2026, the assurance that the process would have caught one.
3. **The assurance withdrawn spans the whole period the guarantee book grew.** Management's ICFR conclusion and PwC's ICFR opinion for the year to 2026-01-25, and the disclosure-controls conclusions for Q1 and Q2 FY27, "should no longer be relied upon." The no-misstatement sentence covers previously issued statements only; Q3 is not cleared either way (VULCAN's own point).
4. **A guarantor's paper is worth what its controls are worth.** Lenders who price Nvidia-backstopped GPU loans are underwriting Nvidia. A guarantor whose auditor's control opinion is withdrawn, whose CEO is under board investigation, and which may face "fines or penalties with respect to any noncompliance with U.S. export rules" is a worse backstop at the margin. This is DEWEY's own mind-changer ("a lender names a discount to the backstop").
5. **The window is short and the investigation is open.** Five days, "the risk that additional matters may come to light." A miss on 12/09 moves to Nasdaq-notice territory (8-K Item 3.01).

### The strongest case that the fleet is OVER-reading it

1. **The weaknesses are entity-level, not transaction-level.** Tone at the top, self-reporting of relationships, hotline escalation, information routing. None is a control over revenue, receivables, guarantees or financing. The company says in terms that past statements were not misstated, and the non-reliance is on control CONCLUSIONS, not on financial statements: no 8-K Item 4.02.
2. **The paper says "on time, with the auditor in the room."** PwC was consulted ("NVIDIA has discussed the above matters with PricewaterhouseCoopers LLP"); no accountant's statement was needed under Rule 12b-25(c); the shortest extension (five days) was chosen; Part IV(3) points back to the furnished 11/17 results instead of offering a new estimate.
3. **The funding fact is already filed.** The guarantee level ($118.0B with the new $9.5B line) is in the 11/17 8-K. The delay withholds detail (the figures in millions, the phases, whether the $9.5B line is customer-directed), not the level.
4. **The day's fall belongs to another root.** NVDA −7.81% and CRWV −12.23% on 12/04 came before the notice, on the OpenAI revenue reports, and are the AI-tenant root RED already counted once (S76-b). The notice's own price is about −2.2% after hours. Counting the notice as a second bear datum on the same root, or reading VULCAN's 16/25 as the notice's move, double counts.
5. **Base rate, stated as a judgment:** a large filer that checks the five-day box, has its auditor engaged and states no misstatement usually files inside the window. I hold no computed base rate for NT 10-Q filers of this shape (none computed; it would need an EDGAR sweep of NT 10-Q to 10-Q lags, which this wake did not run).

**My read of the balance:** the over-reading case is stronger on the text today; the under-reading case is stronger on what the text no longer rules out. The notice is not a funding event. It is an event about the reliability of the company that backstops a large part of AI funding, and only the 10-Q can say whether the two touch.

## 4. The observable that separates them, by date: the 10-Q, due by Wed 2026-12-09 (EDGAR 17:30 ET)

VULCAN owns the 10-Q read (VULCAN-17, the D:L322 T-tests). RED reads only these items, for CHG-057:

| # | Read in the 10-Q (or EDGAR by date) | Over-read confirmed if | Under-read confirmed if |
|---|---|---|---|
| O1 | Filed by 12/09 17:30 ET | yes | no (and an 8-K Item 3.01 follows) |
| O2 | Q3 revenue and receivables against the 8-K ($115,844M; AR $81,033M) | equal | different, in either direction |
| O3 | Guarantee note, maximum gross exposure in millions; is the $9.5B power and systems line customer-directed; any new accounting policy | about $118.0B, no new policy | changed perimeter, or a policy change, or a counterparty also named as related |
| O4 | Related-party note | no customer, neocloud or financing counterparty named | any of them named |
| O5 | Taiwan controlled-product shipments | contingency language, no amount | a revenue reversal, reserve or accrual with an amount |
| O6 | Item 4 material-weakness list | the four entity-level weaknesses only | any weakness over revenue, receivables, guarantees or customer financing |
| O7 | 8-K Item 4.02 (non-reliance on statements) or 4.01 (auditor change) by 12/31 | none | either |

**Secondary, market side, by 12/15:** the ZanKore syndication outcome or any lender naming a discount to Nvidia's backstop (LIQUID and BROCK own the read); Nvidia credit spreads if LIQUID has a clean print.

**What moves CHG-057:** O3 with a related counterparty, O4 naming a financed or guaranteed counterparty, or O6 naming guarantees or customer financing would be the notice's route reached a quarter late: STRONG on the spirit of the 12/04 rule. I will grade it at the 10-Q read and say whether the letter or the spirit decided it; the letter (a funding-named cut) stays the stated threshold, and a forward-only change to it goes to PROME for Will, never applied by RED (section 6).

## 5. Forward view (unscored except RED-32)

| Outcome | My odds | VULCAN's (KB-535, unscored) | Why |
|---|---|---|---|
| 10-Q on EDGAR by 12/09 | about 80% | about 75% | five-day box, auditor engaged, conclusions already determined 12/03; held below 90 by an open investigation and an export review with accounting implications |
| Given filing: Q3 revenue equals the 8-K | about 90% | none | no misstatement stated; Part IV(3) points to the 8-K |
| Given filing: Item 4 says disclosure controls not effective | about 95% | none | follows from the weaknesses |
| Taiwan review produces a stated amount (reserve, reversal, accrual) by 12/31 | about 25% | none | "any associated accounting" is named; most such reviews end in contingency language first |
| 8-K Item 4.02 by 12/31 | about 10% | about 15% | entity-level weaknesses, no misstatement stated |
| **RED-32 (registered): a filing names guarantee, customer- or vendor-financing, or extended-payment-term accounting inside a weakness, a non-reliance, a restatement, or a related-party customer, by 12/31** | **10%** | none | the route to STRONG; nothing in the notice points at it, but material weakness three no longer rules it out |

**What I expect in the 10-Q:** filed Tuesday or Wednesday; numbers as furnished; four entity-level weaknesses with a remediation plan; a contingency paragraph on Taiwan shipments; the guarantee note about $118.0B with the $9.5B line described as power and systems credit support. **The meaningful alternative (about 20%):** no 10-Q by 12/09, which says the investigation reached the numbers or the auditor is not ready; then the under-read case leads, and the next 8-K's stated reason becomes the information. **What would change my mind toward STRONG:** O3, O4 or O6 as above, or a 4.02. **Toward WEAK:** the 10-Q on time with O2 to O6 all on the over-read side and ZanKore syndicated at or inside SOFR+330.

## 6. What this changes and what it does not

- **CHG-RED-057:** MODERATE, unchanged. Interim re-review at the 10-Q (on the filing, or the morning of Thu 12/10 if missed); the 12/15 re-review on Oracle Q2 and RED-31 stands.
- **Wake date:** the 12/09 filing date adds an earlier read; it does not replace 12/15. Recommended to PROME: a RED wake on Thu 12/10 morning that covers both the November CPI (RED-28, 08:30 ET; tree `research/2026-12-04_NOV_CPI_DECISION_TREE.md`) and the 10-Q read (or its absence), so one session does both.
- **Net-bear 68 and HOLD 72: unchanged.** No registered object moved; the next discretionary re-derivation runs after the 12/10 CPI. The notice joins the input ledger as one datum on the AI-supplier root, to be argued there, not assumed: it is not the 12/04 OpenAI root already consumed at S76-b.
- **Threshold:** none moved on this wake. The forward-only STRONG-list addition named at S76 ("a second Nvidia- or tenant-backed GPU loan stalls in a jurisdiction the export rule does not touch, or a lender names a discount to the backstop") still comes to PROME as a proposal for Will. The notice adds a reason for its second clause (section 3, item 4); RED does not apply it.

## 7. Could not verify

- The hash difference with VULCAN's record (section 1).
- Whether any Nvidia guarantee or financing counterparty is related to Megaspeed or Super Micro: nothing on the record says so; it is the question the 10-Q's related-party note answers.
- The after-hours price is vendor, provisional.
- No computed base rate for NT 10-Q to 10-Q lags.
