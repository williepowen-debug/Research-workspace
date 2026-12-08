# Oracle's obligations map, before the Monday 12/14 print

**Written:** 2026-12-08, from 17:01 ET (`date`); stamp of this file's first write 17:06:59 ET. **Desk:** VULCAN, third session of the day, PROME prome-92 launch on Will's words ("okay so Oracle like I mentioned earlier. Lets go deeper on this." and, 16:59 ET, "I want to keep investigating these thread s now"). DOCKET line 1544; results row DOCKET line 1075. **KB:** KB-VULCAN-556 to -560. **Changes nothing:** no score, band, gate, threshold, grade or prediction letter moved; the Monday table below is a reading aid only.

**Basis:** every figure below was read today at Oracle's own SEC filings (EDGAR, CIK 0001341439, fetched through `scripts/sec_contact.py`, paced) unless labelled otherwise. Accessions: FY26 10-K 0001193125-26-277521 (filed 6/22/2026); Q1 FY27 10-Q 0001193125-26-389274 (filed 9/11/2026); Q3 FY26 10-Q 0001193125-26-101045; Q2 FY26 10-Q 0001193125-25-315925; Q1 FY26 10-Q 0001193125-25-200095; FY25 10-K 0000950170-25-087926; Q3 FY25 10-Q 0000950170-25-037143; Q1 FY27 results 8-K exhibit 99.1 0001193125-26-387905; Investor Day 8-K exhibit 99.1 0001193125-26-435853; November offerings: FWP 0001193125-26-443918, 424B2 0001193125-26-445846, 8-K 0001193125-26-447507; 8-Ks 0001193125-26-265848 (6/10), -389753 (9/14), -470351 (11/20); proxy DEF 14A 0001193125-26-402816. XBRL company facts for the cash-flow series. ORCL $97.18, +2.51% on the day [fetch.py, 12/08 close, read 17:05 ET].

---

## Plain words first

**What Oracle owes, to whom, when.**
1. **Bondholders and banks: about $135B.** Total debt was $125.3B at 8/31/2026; Oracle sold $10B more of bonds on 11/4 at coupons of 7.00% to 8.65%, against 4.55% to 6.85% on the $25B it sold in February. About $13B to $18B falls due in the next two years (my arithmetic from the 5/31 maturity table, shown below), including the $5.1B term loan due 8/16/2027 that Oracle may extend by two years at its own option. The $10B bank credit line was undrawn at 5/31; the 8/31 10-Q does not say (it has no borrowings note).
2. **Landlords: $44B already on the balance sheet, $288B more signed but not started.** Leases that have started: $34.6B operating plus $9.2B finance lease liabilities at 8/31. Leases signed but not yet started: $288B at 8/31, for 15 to 19 years, starting between fiscal Q2 2027 (Sept to Nov 2026) and fiscal 2029. **Once all are running, that is roughly $15B to $19B a year of extra rent** ($288B over 19 years and over 15 years; my arithmetic, which assumes $288B is the total of payments), against about $4.5B a year paid on started leases now (Q1 FY27: $950M operating plus $186M finance, times four).
3. **Suppliers: $34.2B** of purchase commitments at 8/31 (chips, parts and power), up from $13.3B at 5/31.
4. **One landlord's lenders: a guarantee whose fate is unknown.** Oracle guaranteed up to $2.2B (February 10-Q), then up to $3.3B (10-K, Note 9), of one landlord's borrowing that "matures in September 2026". The August 10-Q drops the sentence and says nothing about any guarantee or lessor. No 8-K since June, the November bond prospectus or the September proxy mentions it. **What happened (repaid, refinanced, extended, replaced) is NOT established.** One unexplained coincidence: $2.6B of restricted cash appeared at 8/31 ("immaterial" at 5/31), purpose not stated. It could be collateral for that loan or for something else entirely; nothing in the filing links them.

**Who pays Oracle.** Contracted backlog $664B at 8/31, 13% of it due as revenue in the next 12 months. No customer is named; OpenAI appears zero times in the 10-K and 10-Q (KB-401). Customers prepaid $11.4B in Q1 FY27 alone, against $4.6B in all of fiscal 2026, and Oracle's own results table ties $11.363B of it to capital spending. Without those prepayments Q1 free cash flow would have been about −$16.8B instead of −$5.4B.

**The squeeze in one sentence.** On 10/28 Oracle promised to raise no more than $20B from markets through fiscal 2030; on 11/2 it raised the whole $20B ($10B stock at $116 a share, $10B bonds), so from here the build has to be paid by customers' prepayments, vendors' credit and customers' own hardware, or Oracle breaks its word, or it slows the build. **Monday shows which.**

**What Monday tells us (table § 6):** the size of the next prepayment, whether net cash for capex falls, whether the capex plan for FY27 holds, whether any new money-raising appears, and, in the 10-Q days later, whether the $288B grew and whether a guarantee or new restricted cash shows up.

---

## 1. The $3.3B guarantee

| Filing (period end) | Sentence, verbatim | Where |
|---|---|---|
| Q3 FY26 10-Q (2/28/2026) | "These additional lease commitments include a lease for which we have guaranteed up to $ 2.2 billion of the lessor ' s borrowing, which matures in September 2026 ." | Leases note (lease commitments paragraph) |
| FY26 10-K (5/31/2026) | "These additional lease commitments include a lease for which we have guaranteed up to $ 3.3 billion of the lessor's borrowing, which matures in September 2026 ." | **Note 9, Leases, Other Commitments and Certain Contingencies** |
| Q1 FY27 10-Q (8/31/2026) | absent: the $288B paragraph ends at "or in the maturities table above." No "guarantee", "lessor" or "landlord" anywhere in the 10-Q text | Note 6, Leases and Other Commitments |
| Q2 FY26 10-Q (11/30/2025) and earlier | absent (first appears 2/28/2026) | |

**Searched for "guarantee", "lessor", "landlord" (and "guaranteed up to", "residual value"):** Q1 FY27 10-Q; 8-Ks of 6/10, 9/10 (exhibit 99.1), 9/14, 10/28 (exhibit 99.1), 11/04, 11/20; FWP 11/02; 424B2 11/04; DEF 14A 9/25. **Zero hits on the lease guarantee in each** (the proxy's only "guarantee" hits are Mr. Ellison's pledging of shares). The 10-K's other "Guarantees" heading covers IP and service-level indemnities only. **Not read:** 8-K exhibits other than the two 99.1 releases; the 11/04 notes officers' certificate.

| Question | Answer | Token |
|---|---|---|
| Which landlord and site | Not named in any filing read. DEWEY's EDGAR full-text search for "Abilene", "New Mexico", "Shackelford", "Wisconsin" in Oracle filings returned zero (D:L1541 memo) | SEARCH-NOT-FOUND |
| Repaid, refinanced, extended or replaced | Not stated. The sentence's removal is consistent with any of: repaid, refinanced without Oracle, guarantee released, or judged immaterial; the filing does not say which | UNKNOWN |
| Grew before it vanished | Yes: $2.2B (2/28) → $3.3B (5/31), same September 2026 maturity: the guaranteed borrowing was being drawn up | VERIFIED |
| New guarantee or support | No new guarantee sentence. New items: $2.6B restricted cash at 8/31 (purpose not stated); purchase commitments $13.3B → $34.2B; "customer-provided hardware" and "vendor financing" named at Investor Day 10/28 | VERIFIED (items); link to the guarantee INFERRED-NOT |
| Letters of credit | Not mentioned in the 10-K or 10-Q text | SEARCH-NOT-FOUND |

Already on this desk's record and consistent with today's read: the 9/11 10-Q's silence was first logged 9/25 (KB-168; "absence is not resolution"); and Oracle invoked force majeure on Project Jupiter (New Mexico, Blue Owl landlord) on 9/24 to delay lease payments if the site misses its 2028 target, not to exit (Bloomberg via KB-167, relay). Neither filing links Jupiter to the guaranteed lease.

---

## 2. The leases

**Signed but not started (off balance sheet), by quarter, from where the figure first appears in text:**

| Period end | Not-yet-started | Expected start | Terms | Source |
|---|---|---|---|---|
| 2/28/2025 | $48.4B | FY25 to FY27 | 10 to 15 yrs | 10-Q 0000950170-25-037143 |
| 5/31/2025 | $43.4B | FY26 to FY28 | 10 to 16 yrs | FY25 10-K |
| 8/31/2025 | $99.8B (+$6.6B signed after quarter end) | Q2 FY26 to FY28 | 10 to 16 yrs | 10-Q |
| 11/30/2025 | $248B ("data centers and cloud capacity arrangements") | Q3 FY26 to FY28 | 15 to 19 yrs | 10-Q |
| 2/28/2026 | $261B (incl. the $2.2B-guaranteed lease) | Q4 FY26 to FY28 | 15 to 19 yrs | 10-Q |
| 5/31/2026 | $260B (incl. the $3.3B-guaranteed lease) | Q1 FY27 to FY29 | 15 to 19 yrs | 10-K Note 9 |
| 8/31/2026 | **$288B** | Q2 FY27 to FY29 | 15 to 19 yrs | 10-Q Note 6 |

The FY24 10-K (6/2024) names the category in its contractual-obligations list without a figure in the text I searched; the series in text starts 2/28/2025.

**Started leases (on balance sheet), $ millions:**

| | 2/28/25 | 5/31/25 | 8/31/25 | 11/30/25 | 2/28/26 | 5/31/26 | 8/31/26 |
|---|---|---|---|---|---|---|---|
| Operating lease liability | 12,000 | 13,450 | 16,290 | 18,679 | 21,310 | 30,190 | 34,621 |
| Finance lease liability | 900 | 2,934 | 4,017 | 4,976 | 6,250 | 7,701 | 9,185 |

**Maturity table at 8/31/2026 ($M, operating / finance):** rest of FY27 3,219 / 620 · FY28 4,135 / 852 · FY29 4,097 / 923 · FY30 4,109 / 947 · FY31 4,089 / 971 · FY32 4,030 / 996 · after 24,371 / 9,886 · total payments 48,050 / 15,195 · less imputed interest (13,429) / (6,010) · liability 34,621 / 9,185.

**Q1 FY27 lease cost:** operating lease expense $1,101M (a year earlier $575M); finance lease expense $275M ($107M). Cash paid: operating $950M, finance $186M. New right-of-use assets in the quarter: $4,903M operating, $1,539M finance.

**What the $288B adds once running (my arithmetic):**

| Step | Figure |
|---|---|
| $288B ÷ 19 years | $15.2B a year |
| $288B ÷ 17 years (mid) | $16.9B a year |
| $288B ÷ 15 years | $19.2B a year |
| Started leases now, cash per year (Q1 × 4: (950 + 186) × 4) | $4.5B |
| Ratio, new rent to current rent | about 3.3× to 4.2× |
| New rent vs Oracle's FY27 revenue outlook of at least $90B (Investor Day 10/28) | about 17% to 21% |
| New rent vs Oracle's FY29 free-cash-flow target of $30B+ | about half to two-thirds |

⚠️ Caveats on the arithmetic: (a) it assumes the $288B is total undiscounted payments, which is how the started-lease table is built, but the note does not say so for the not-started figure; (b) rents usually escalate, so early years run below the average; (c) starts are spread over FY27 to FY29, so the full run-rate arrives about FY29 to FY30; (d) once started, these leases move onto the balance sheet as liabilities (discounted) and Oracle's net-debt definition at Investor Day counts lease liabilities (footnote 1 of the 10/28 release).

---

## 3. Oracle's own debt and cash

**Debt, $M:**

| Item | Figure | Source |
|---|---|---|
| Total notes and other borrowings, principal, 5/31/2026 | 130,105 (carrying 129,541) | 10-K Note 6 |
| of which term loan (SOFR + 1.35%, due 8/16/2027, extendable 2 yrs at Oracle's option) | 5,137 | 10-K Note 6 |
| of which commercial paper (program raised to $10B on 3/6/2026) | 1,468 | 10-K Note 6 |
| Total debt, carrying, 8/31/2026 (current 7,625 + non-current 117,712) | 125,337 (senior notes 119,961; other borrowings 5,376) | 10-Q balance sheet; 424B2 capitalization |
| As adjusted for the 11/4 notes | 135,288 | 424B2 capitalization |
| Q1 FY27 repayments (MD&A: $3.1B scheduled debt + $1.1B commercial paper) | 4,202 | 10-Q |
| Principal maturities at 5/31: FY27 (Jun 2026 to May 2027) 7,210 · FY28 10,145 · FY29 5,500 · FY30 7,250 · FY31 9,750 · after 90,250 | | 10-K Note 6 |
| **Next 24 months from 12/2026 (my arithmetic):** rest of FY27 ≤ about 3.0B (7,210 − 4,202, before any Sept to Nov repayments) + FY28 10,145 + part of FY29 (≤ 5,500) | **about $13B to $18B** | INFERRED |

**The $10B revolver (3/6/2026, Bank of America agent, EX-10.17 to 0001193125-26-101045):** five years to 3/6/2031; SOFR + 87.5 to 150bp by rating; one financial covenant, Consolidated EBITDA to Consolidated Net Interest Expense **not less than 3.0 to 1.0** at each quarter end; **undrawn at 5/31/2026** (10-K: "we did not have any outstanding borrowings"); Oracle "in compliance with all debt-related covenants at May 31, 2026". The 8/31 10-Q carries no borrowings note: drawn status at 8/31 not stated (SEARCH-NOT-FOUND). Lender group: DEWEY's census (D:L1536), not restated.

**Vendor financing** ("short-term financing related to capital expenditures", financing cash flow): FY26 net inflow $3,345M (Q1 1,958 · Q2 −760 · Q3 1,469 · Q4 678, per Oracle's 9/10 release table sign convention reversed); Q1 FY27 net **repayment** $830M.

**Notes issued in calendar 2026:**

| Date | Size | Tranches (coupon, maturity) | Pricing |
|---|---|---|---|
| Feb 2026 | **$25.0B** | 4.55% 2029 $3.0B · 4.95% 2031 $3.5B · 5.35% 2033 $3.0B · 5.70% 2036 $5.0B · 6.55% 2046 $2.25B · 6.70% 2056 $5.0B · 6.85% 2066 $2.75B · floating SOFR + 1.11% 2029 $0.5B | 10-K Note 6 (effective rates 4.74% to 6.89%) |
| 11/4/2026 | **$10.0B** | 7.000% 2029 $2.0B · 7.450% 2031 $1.75B · 7.850% 2033 $2.25B · 8.000% 2037 $2.5B · 8.650% 2046 $1.5B | Treasury + 240, 275, 305, 310, 335bp; yields 7.062% to 8.667% (FWP 11/02) |
| same-tenor coupon step, Feb → Nov | 2029 +2.45pt · 2031 +2.50pt · 2033 +2.50pt · 2046 +2.10pt | | my arithmetic (coupons, not spreads) |

**Equity raised in calendar 2026:** 6.50% mandatory convertible preferred, 2/5/2026 (carrying $4,954M at 8/31); ATM $20B fully used in Q1 FY27 (141M shares, $19.9B net); 86,206,897 common shares 11/4/2026 for $10B (= $116.00 a share, my arithmetic; ORCL $97.18 at the 12/08 close, 16% below).

**Cash:** cash, equivalents and marketable securities $37,077M at 8/31 ($31,894M at 5/31); **restricted cash $2.6B at 8/31, in prepaid expenses and other current assets, "immaterial" at 5/31, purpose not stated.**

**Cash flow, six quarters, $M (GAAP; free cash flow = operating cash flow − capital expenditures, Oracle's definition):**

| Quarter (period end) | Operating cash flow | Capex | Free cash flow | Customer prepayments for capex (Oracle table) | Oracle's "net cash outlay for capex" |
|---|---|---|---|---|---|
| Q4 FY25 (5/31/25) | 6,157 | 9,080 | −2,923 | — | n/a |
| Q1 FY26 (8/31/25) | 8,140 | 8,502 | −362 | 0 | 6,544 |
| Q2 FY26 (11/30/25) | 2,066 | 12,033 | −9,967 | 0 | 12,793 |
| Q3 FY26 (2/28/26) | 7,151 | 18,635 | −11,484 | 0 | 17,166 |
| Q4 FY26 (5/31/26) | 14,620 | 16,493 | −1,873 | 4,592 | 11,223 |
| Q1 FY27 (8/31/26) | 23,103 | 28,499 | **−5,396** | **11,363** | **17,966** |

Quarterly figures are differences of XBRL year-to-date values (my arithmetic); Q1 FY27 checks to the 10-Q's own table. Q1 FY27 free cash flow without the prepayments: about −$16.8B (my arithmetic, −5,396 − 11,4xx). Unpaid capex (accrued, not yet paid): $6,247M at 8/31 ($5,279M at 5/31).

**Capex plan as management last gave it:** 10-Q (filed 9/11/2026): "We expect our capital expenditures in fiscal 2027 to be higher than fiscal 2026" (FY26 = $55.7B). Investor Day release (10/28/2026): "a period of peak capex in FY27-FY28", stepping down in FY29; no dollar figure in the release. A FY27 gross capex figure of $90B to $95B is on this desk's record only as a relay (KB-402), not read at a primary today.

---

## 4. Who pays Oracle

| Period end | Backlog (RPO) | Source |
|---|---|---|
| 2/28/2025 | $130.2B | XBRL |
| 5/31/2025 | $137.8B | XBRL |
| 8/31/2025 | $455.3B | XBRL |
| 11/30/2025 | $523.3B | XBRL |
| 2/28/2026 | $552.6B | XBRL |
| 5/31/2026 | $638.0B | XBRL |
| 8/31/2026 | **$664.0B**: 13% in 12 months, 37% months 13 to 36, 34% months 37 to 60, rest later; "more than $30 billion of additional AI cloud contracts in Q1" (9/10 release) | 10-Q, release |

**Concentration:** the 10-K says "No single customer accounted for 10% or more of our total revenues in fiscal 2026, 2025 or 2024": revenue, not backlog. **No backlog share by customer is stated anywhere read.** Risk factor: "In certain OCI offerings, we are more concentrated among a number of large customers"; "some of our customers may be highly leveraged". OpenAI and Stargate: zero mentions in the 10-K and 10-Q (KB-401).

**Prepayment and customer-funded equipment wording since the 10-K:**

| When | What changed | Source |
|---|---|---|
| 10-K (FY26) | Prepayments with a significant financing component: $4.6B for the whole year; risk factor names "receipt of prepayments under some of our committed contracts" as a credit-risk tool | 10-K |
| 9/10 release | New non-GAAP table: "Customer Prepayments with Significant Financing Component **for Capital Expenditures**": $4,592M Q4 FY26, $11,363M Q1 FY27; defines "net cash outlay for capital expenditures" | 8-K ex. 99.1 |
| 10-Q (8/31) | $11.4B received in Q1, "No prepayments ... during the first quarter of fiscal 2026"; interest on them "immaterial"; discount rate "generally consistent with our incremental borrowing rate" | 10-Q Note 1 |
| 10/28 Investor Day | "Vendor financing, **customer-provided hardware** and customer prepayments are expected to reduce upfront cash requirements through the transition to positive free cash flow." The phrase "customer-provided hardware" appears in neither the 10-K nor the 10-Q text | 8-K ex. 99.1 |

---

## 5. The results date

Oracle's investor page (investor.oracle.com/home/default.aspx), one fetch at 17:05:22 ET 12/08 with the plain client name: **HTTP 403 with a bot challenge page ("Just a moment... Enable JavaScript and cookies to continue")**. Under the blocked-sites rule a challenge is a stop: **investor.oracle.com is now unusable by automation, permanently; not retried.** The date stays on the reprint basis, labelled: Monday 12/14/2026 after the close, call 4:00 pm CT (5:00 pm ET), per Oracle's 12/07 release read via reprints (KB-555). No 8-K yet at EDGAR (submissions read 17:0x ET 12/08; latest Oracle 8-K 11/20).

---

## 6. The Monday table (reading aid only; changes no gate, threshold, grade or letter)

| Item | What the print (12/14) or the 10-Q after it must show | Benign reading | Stressed reading |
|---|---|---|---|
| Guarantee ($3.3B, Sept 2026) | 10-Q leases note; any guarantee, lessor, restricted-cash or letter-of-credit text | Silent again, restricted cash explained as unrelated or released | A new or larger guarantee, a guarantee called or paid, restricted cash rising or tied to a lease |
| Leases not yet started ($288B) | 10-Q figure and start window | Flat or modestly up, start window unchanged, some starts moving onto the balance sheet (liabilities up, not-started down) | Big jump again with no matching backlog rise; or a drop explained by cancellations or a lease handed to someone else (Abilene precedent) |
| Debt and cash | Release cash flow, balance sheet; any new raise | No capital-markets raise beyond the 11/4 $20B; vendor financing small; revolver undrawn; cash ≥ about $37B after the $20B | Revolver or commercial-paper draws, a new bond, convert, preferred or ATM (breaks the 10/28 pledge), vendor financing climbing back up |
| Capex and free cash | Q2 capex, Oracle's own "net cash outlay" line, FY27 plan | Plan held at the Investor Day shape (peak FY27 to FY28); net cash outlay falling as prepayments and vendor credit carry more | Plan cut or deferred with funding or a customer's ability to pay named (RED's O1 route); or capex held with net outlay rising and no new funding source |
| Who pays (prepayments, backlog) | Q2 prepayments vs $11.4B; backlog vs $664B; any customer named | Prepayments of several billion again; backlog flat or up; payer still unnamed or named investment-grade | Prepayments collapse while capex holds (the tenant stops funding the build); backlog down with a named cancellation; a named customer's payment delay |
| Results date | 8-K at EDGAR on 12/14 | Prints as announced | Delay or a late filing notice |

---

## 7. Forward view (unscored)

- **"Oracle lowers its plan" stays at about 0.40 (unscored, KB-553/554), not moved.** Evidence both ways today: the pledge leaves almost no market money for the build, which pushes toward slowing; but Oracle's own 9/10 table shows it is already shifting the load to customers ($11.4B in one quarter), and management chose a two-year peak (10/28) only six weeks ago. My working model: Monday more likely shows the plan held and leaned harder on prepayments than a cut.
- **Prepayments at Monday's print at least $5B again:** about 0.6 (unscored). Alternative: they fall below $2B, which with capex held is the stressed row above.
- **Any new capital-markets raise disclosed or launched by 12/31 (beyond refinancing):** about 0.15 (unscored). It would break the 10/28 pledge in its first quarter.
- **The Q2 10-Q discloses a new or replacement lessor guarantee:** about 0.25 (unscored).
- Horizon: 12/14 print, 10-Q about 12/15 to 12/18 (ESTIMATED), FY27 year-end 5/31/2027. **What would change my mind toward a cut:** Oracle naming cost of capital or a customer's ability to pay, a sharp prepayment fall, or a lease or campus handed to another tenant.

Neighbour reads cited, not regraded: LIQUID 12/08 (`research/2026-12-08_is-credit-calm/NOTE.md`): Oracle fallen-angel trigger L5 "no new agency action seen"; ORCL $96.65 intraday. RED's CHG-057 tree (12/08) owns its own grade. BROCK and GIBBS own the lender side.

## Sources read (bounds every "not found")

The 17 EDGAR documents listed under Basis; XBRL company facts (CIK 0001341439) and submissions; DEWEY's 12/08 Oracle site map § 2 and key finding; RED's 12/08 tree § I to II; LIQUID's 12/08 note rows on Oracle; this desk's KB-323, -401, -402, -555. Not read: Oracle's call transcripts, Investor Day slides, 8-K exhibits other than the two 99.1 releases, the 11/04 officers' certificate, any rating-agency text.
