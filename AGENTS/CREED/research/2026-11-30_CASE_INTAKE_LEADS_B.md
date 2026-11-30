# Case intake 2026-11-30, helper B (verbatim copy of the research helper's file; CREED reviewed it, did not re-open every filing)

Feeds CASE-CREED-197..200 and the CASE-CREED-153 update. Raw downloads were in the session scratchpad and are not kept.

# Leads B: named distressed CRE loans (research helper for CREED)

Pulled 2026-11-30 (ET). Read-only. Tiers: PRIMARY-READ = an SEC filing I opened and parsed myself; SECONDARY = a news page I opened; SEARCH-SUMMARY = seen only in a search listing or search summary.
Downloads: `/tmp/claude-1000/-home-willi-Research-workspace-AGENTS-CREED/36ce31fc-3bc6-46b8-9b1b-fcae4feaf865/scratchpad/leadsB_dl/`

Sites that refused automated access (HTTP 403 on first try, not retried): therealdeal.com, crenews.com, chicagobusiness.com (Crain's). connectcre.com was skipped as instructed. chicagotribune.com is not reachable by the search tool. Anything from those outlets below is SEARCH-SUMMARY only.

SEC filings used (all PRIMARY-READ):
- F1 CGCMT 2015-GC33, 10-D filed 2026-11-25, Ex-99.1 (distribution 2026-11-13): https://www.sec.gov/Archives/edgar/data/1651588/000162829726001002/ex99_1.htm ; 10-D body: .../Form10DCCMT15GC33.htm
- F2 GSMS 2015-GC34, 10-D filed 2026-11-23 (distribution 2026-11-13): https://www.sec.gov/Archives/edgar/data/1652672/000185362026000271/gsms2015gc34_10d_112026.htm ; Ex-99.1 https://www.sec.gov/Archives/edgar/data/1652672/000185362026000271/gsms2015gc34.htm
- F3 CGCMT 2015-GC33, 424B5 prospectus supplement filed 2015-09-29: https://www.sec.gov/Archives/edgar/data/1651588/000153949715001550/n540_pros-x9.htm
- F4 WFCM 2016-C36, 10-D filed 2026-10-27, Ex-99.1 (October 2026 distribution): https://www.sec.gov/Archives/edgar/data/1686150/000188852426019312/wcm16c36_ex991-202610.htm
- F5 CGCMT 2016-P5, 10-D filed 2026-11-25, Ex-99.1 (distribution 2026-11-13): https://www.sec.gov/Archives/edgar/data/1684093/000162829726001008/ex99_1.htm
- F6 GSMS 2013-GC13, 10-D filed 2026-07-17, Ex-99.1 (July 2026 distribution; this is the latest 10-D on EDGAR for the deal): https://www.sec.gov/Archives/edgar/data/1578422/000185362026000168/gsms2013gc13.htm
- F7 GSMS 2013-GC13, FWP filed 2013-07-12: https://www.sec.gov/Archives/edgar/data/1578422/000153949713000619/n229x2_fwp.htm
- F8 MSBAM 2016-C31, 10-D filed 2026-10-28, Ex-99.1 (October 2026 distribution): https://www.sec.gov/Archives/edgar/data/1687031/000188852426019733/msc16c31_ex991-202610.htm
- F9 MSBAM 2016-C31, 10-K for FY2025, filed 2026-03-18: https://www.sec.gov/Archives/edgar/data/1687031/000188852426004197/msc16c31_10k-2025.htm
- F10 MSC 2016-UBS12, 10-D filed 2026-10-30, Ex-99.1 (October 2026 distribution): https://www.sec.gov/Archives/edgar/data/1689417/000188852426020184/msc16u12_ex991-202610.htm

---

## 5. Illinois Center, Chicago (PRIORITY)

**The sale outcome is UNKNOWN.** No article or filing I could open reports what happened at the 2026-11-12 sheriff's sale: whether it took place, was continued, who bid, or at what bid. Details:
- The November 2026 remittance (distribution date 2026-11-13, one day after the scheduled sale) still carries the loan as a non-performing matured balloon. Its foreclosure date and REO date fields are blank (F1). The GC34 REO status report for the same month lists REO loans 2, 10 and 47 but not Illinois Center (loan 1) (F2).
- That remittance was very likely cut before the sale. The determination date is usually about a week before distribution; I did not confirm the exact date. So it cannot be read as "no sale happened."
- **The December 2026 10-Ds (expected around 2026-12-22 to 12-28) are the first primary source likely to show it.**
- The Cook County Sheriff's upcoming-auctions page (https://foreclosure.ccsheriff.org/, read 2026-11-30) no longer lists case 2024CH10319. A search summary said the page earlier showed it for 11/12/2026 with no opening bid set. The listing's absence fits a sale that happened, and equally fits one that was cancelled or taken off the calendar. It is not evidence of an outcome (trap #7).
- A search summary put "Swiss Re gained control with a $21.5M credit bid" next to Illinois Center. The source was The Real Deal's year-end 2025 foreclosure roundup, written before this sale. That is almost certainly another property attributed to Illinois Center only because the two items sat side by side. **Do not use it.**

### Fields
| field | value | source / tier |
|---|---|---|
| Property | Illinois Center, two adjacent office buildings with ground-floor retail | F3 PRIMARY-READ |
| Address | **111 East Wacker Drive and 233 North Michigan Avenue**, Chicago, IL. **Correction to what we hold:** the second tower is 233 N Michigan, not 233 E Wacker. | F3 PRIMARY-READ (the property descriptions name "111 East Wacker" and "233 North Michigan Avenue"); Bisnow via Yahoo SECONDARY |
| Type | Office | F1, F3 |
| Size | 2,091,889 SF (prospectus). The 2015 historical occupancy figures use 2,026,835 SF. Press says "2.1M SF". | F3 PRIMARY-READ; Bisnow SECONDARY |
| Year built | "Various / Various" | F3 |
| Occupancy | 72.3% as of 2015-06-29 (origination). **33% as of year-end 2025** per servicer commentary. | F3 PRIMARY-READ; Bisnow/Yahoo 2026-10-19 SECONDARY |
| Tenant exit tied to distress | US Dept. of Health & Human Services vacated 170,000 SF in 2023 | SEARCH-SUMMARY (TRD) |
| Loan, original | $260,000,000 whole loan in three pari passu notes: A-1 $100M (controlling, CGCMT 2015-GC33) plus A-2/A-3 totalling $160M | F3 PRIMARY-READ |
| Loan, current | GC33 note $92,125,682.86 and GC34 note $92,125,682.86 (F1, F2 PRIMARY-READ). Third note: see open questions. | |
| Origination | 2015-08-04, by Citigroup Global Markets Realty Corp. (CGMRC); 4.495%; 10-year term, 5 years interest-only then 30-year amortization; acquisition financing for AmTrust's $376M purchase | F3 PRIMARY-READ |
| CMBS deals | CGCMT 2015-GC33 (note A-1), GSMS 2015-GC34 (loan 1). A 2015 FWP search also returned CGCMT 2015-GC35, not confirmed as holder of the third note. | F1, F2 PRIMARY-READ; F3 |
| Special servicer | LNR Partners, LLC (GC34 header). Press also names LNR. | F2 PRIMARY-READ |
| Maturity | 2025-08-06 | F1, F2 PRIMARY-READ |
| Paid through | 2024-05-06 | F1, F2 |
| Status, Nov 2026 remittance | Payment status 5 = Non Performing Matured Balloon. Workout strategy 7 (the GC33 legend says 7 = "REO"; this is the strategy code only, and the REO date is blank). DSCR 0.24 at YE2025 (GC34). | F1, F2 PRIMARY-READ |
| Latest status, dated | Foreclosure judgment entered (September 2026); sheriff's sale scheduled for 2026-11-12; **outcome unknown** as of 2026-11-30 | see events |

### Events
| event_date | event_type | detail | value | value_basis | reported date | source | tier |
|---|---|---|---|---|---|---|---|
| 2015-06-24 | appraisal | Value at origination | $390,000,000 | "as-is" (as-stabilized $470M as of 2017-07-01) | 2015-09-29 | F3 | PRIMARY-READ |
| 2015-08-04 | origination | CGMRC, $260M whole loan, 4.495% | $260,000,000 | original principal | 2015-09-29 | F3 | PRIMARY-READ |
| 2024-04-25 | special servicing transfer | Transfer date on the servicing table | — | — | 2026-11-13 dist. | F1 | PRIMARY-READ |
| 2024-05-06 | payment default (paid-through) | Last paid-through date | — | — | 2026-11-13 dist. | F1, F2 | PRIMARY-READ |
| 2024-08-06 | appraisal reduction (first) | ARA on the GC33 note | $23,376,150.28 | ARA, one note | 2026-11-13 dist. (history table) | F1 | PRIMARY-READ |
| 2024-11 | foreclosure filed | LNR files to foreclose; Cook County case 2024CH10319 | — | — | 2024-11-25 (TRD); case no. from sheriff listing via search | TRD URL https://therealdeal.com/chicago/2024/11/25/lnr-foreclosing-on-amtrusts-illinois-center-loan/ | SEARCH-SUMMARY |
| 2025-08-06 | maturity default | Scheduled maturity passed unpaid (status 5) | — | — | 2026-11-13 dist. | F1, F2 | PRIMARY-READ |
| 2026-03-17 | appraisal | Most recent value | **$66,500,000** | "Most Recent Value" in the servicer report; basis (as-is?) not stated | 2026-11-13 dist. | F2 | PRIMARY-READ |
| 2026-06-08 | appraisal reduction | ARA on each $92.1M note (GC33 and GC34) | $78,869,850.42 per note | ARA | 2026-11-13 dist. | F1, F2 | PRIMARY-READ |
| 2026-06 | debt figure | "CMBS debt balance stood at $285.7 million as of June" | $285.7M | **basis not stated.** It is well above the ≈$239.5M principal (open question 1), so it likely includes accrued interest and advances. That is my inference, not verified. | 2026-10-19 (TRD) | TRD 2026-10-19 | SEARCH-SUMMARY |
| 2026-09 (day not given) | foreclosure judgment | Associate Judge Edward Robles rules against AmTrust affiliate; AmTrust had declined to oppose summary judgment | — | — | 2026-10-19 | Bisnow (Ryan Wangman) via Yahoo: https://finance.yahoo.com/real-estate/articles/2-1m-sf-chicago-office-214513982.html | SECONDARY |
| 2026-10-19 | debt figure | Crain's: $239.48M mortgage | $239.48M | likely current principal (matches the ≈$239.5M derived below) | 2026-10-19/20 | Crain's via crenews | SEARCH-SUMMARY |
| 2026-11-12 | sheriff's sale (scheduled) | LNR expected to bid, i.e. a credit bid, and take title. Morningstar's David Putro expects the trust to take title and hold for "a few years" | **outcome UNKNOWN** | — | 2026-10-19 | Bisnow/Yahoo SECONDARY; TRD/Crain's SEARCH-SUMMARY | |
| 2026-11-13 | remittance | Still status 5 / strategy 7, REO date blank; not on the GC34 REO list | — | — | 2026-11-23/25 | F1, F2 | PRIMARY-READ |

Other figures (PRIMARY-READ): NOI $3,823,240 for FY2025 (GC33 10-D Item 6). GC34 10-D Item 6 gives NOI $9,484,170 for 2026-01-01 to 2026-06-30. The two disagree badly in scale; neither filing explains why. Underwritten NOI at origination was $23,547,248 (F3).

### Contradictions / open questions
1. **Debt figures, by basis:**
   - $260M = original whole-loan principal (F3).
   - $239.48M (Trepp email / Crain's) ≈ current principal. Check: the GC33 and GC34 notes are each $92,125,682.86, which is 92.126% of $100M. Applying the same ratio to $260M gives ≈ $239.5M. This assumes the third note amortized pro rata; I did not open that note's deal.
   - $285.7M (TRD, "as of June") has no basis stated. It is probably total exposure including interest and advances; not verified.
   - TRD's headline "$285M" and its body "$260M" are therefore different bases, not a conflict.
2. Sale outcome: open. Next primary checks: the December 2026 10-Ds for GC33 and GC34 (REO date, liquidation, or strategy change), and the Cook County Clerk of Circuit Court docket for 2024CH10319 (report of sale and the order approving it).
3. Which deal holds the third note (≈$55M current if it was $60M original) is unconfirmed; GC35 is a candidate.
4. The GC33 Citi report shows workout strategy 7 = "REO" before any REO date exists. This is the servicer's intended strategy, not a status.

---

## 4. Hyatt Regency Waikiki Beach Resort & Spa, Honolulu (PRIORITY)

**What happened:** the loan was not paid off at its fully extended October 2026 maturity, a maturity default, and it was sent to special servicing in October 2026. The hotel was in sale negotiations when it defaulted. Source: Commercial Observer 2026-10-16, citing a Morningstar Credit alert. No CMBS filing is on EDGAR: HONO 2021-LULU is a 144A deal. Nothing I found reports a resolution, sale, modification or receiver as of 2026-11-30.

### Fields
| field | value | source / tier |
|---|---|---|
| Property | Hyatt Regency Waikiki Beach Resort & Spa, 2424 Kalākaua Avenue, Honolulu, HI | CO 2026-10-16 SECONDARY |
| Type / size | Full-service hotel, **1,230 keys**, two towers, ~94,961 SF retail; opened 1976 | CO SECONDARY |
| Collateral | The borrower's **leasehold** interest. The hotel/retail sits on two ground leases and the convention space and garage on separate ones; all four expire 2087-12-21. Steiner family sold six fee parcels beneath the hotel to Montgomery Street Partners for $215.0M in August 2025. | DBRS 2026-06-12 SECONDARY |
| Performance | RevPAR $254 (TTM 2025-12-31), penetration 100%; retail 88.2% occupied (Dec 2025 rent roll). YE2025 NCF $16.7M excluding retail, or $25.2M including the servicer-estimated $8.5M retail. Underwritten revenue $36.7M against a peak of $25.9M in 2023 (CO; basis of "revenue" unclear) | DBRS SECONDARY; CO SECONDARY |
| Loan | **$302M current** (CO) / "$302.2M" (we hold). CO calls it the remainder of a "$450M" 2021 refinancing. DBRS: floating-rate, **interest-only**, 2-year initial term plus three 1-year extensions, all exercised. Implied balance from DBRS's LTV of 123.3% on a $245.2M value ≈ $302.3M (my arithmetic). | CO, DBRS SECONDARY |
| Origination | 2021 (JPMorgan securitized it per an ASR headline in search results; originator not confirmed by a page I opened); arranged by JLL per search | SEARCH-SUMMARY |
| CMBS deal | HONO 2021-LULU Mortgage Trust (single-asset, single-borrower) | CO, DBRS SECONDARY |
| Special servicer | **UNKNOWN** (CO does not name it) | — |
| Sponsor | Affiliate of Mirae Asset Global Investments (bought it from Blackstone in September 2016 for $780M per CO; other outlets say ~$800M) | CO SECONDARY; Star-Advertiser SEARCH-SUMMARY |
| Latest status | Special servicing after maturity default, October 2026; sale talks ongoing | CO 2026-10-16 |

### Events
| event_date | event_type | detail | value | value_basis | reported date | source | tier |
|---|---|---|---|---|---|---|---|
| 2021 | origination | Refinance; IO floating rate | "$450M" (CO); current $302M | CO's "$450M" basis unclear (see Q1) | 2026-10-16 | CO https://commercialobserver.com/2026/10/cmbs-loan-hyatt-regency-waikiki-beach-resort-special-servicing/ | SECONDARY |
| 2021 (issuance) | appraisal | Issuance appraised value | $771.0M | appraisal at issuance | 2026-06-12 | DBRS https://dbrs.morningstar.com/research/483079/morningstar-dbrs-downgrades-credit-ratings-on-four-classes-of-hono-2021-lulu-mortgage-trust | SECONDARY |
| 2025-02-03 | sale marketing | Bloomberg: Mirae seeking a sale, possibly as low as $650M | $650M | reported possible price; **not a sale price** | 2025-02 | Bloomberg Law (search) | SEARCH-SUMMARY |
| 2026-06-12 | rating action / value | DBRS downgrades D, E, F, X-EXT. Loan on watchlist (low DSCR; cash trap, debt yield <7%). DBRS value $245.2M (from $290.6M), LTV 123.3%. Borrower planned takeout financing. | $245.2M | rating-agency value, **not an appraisal** | 2026-06-12 | DBRS | SECONDARY |
| 2026-10 (day not given) | maturity default + SS transfer | Sponsor "failed to deliver its final maturity payment earlier this month"; sent to special servicing | $302M | current balance | 2026-10-16 | CO (Brian Pascus), citing a Morningstar Credit alert | SECONDARY |
| 2026-10-23 | sale talks | Mirae considering a sale at $650M (foreign media) | $650M | headline price, **not a sale** | 2026-10-23 | AK&M https://www.akm.ru/eng/news/south-korean-mirae-asset-global-intends-to-sell-the-hyatt-regency-waikiki-hotel-for-650-million/ | SEARCH-SUMMARY |

### Contradictions / open questions
1. CO says $302M is the "remaining debt" of a $450M 2021 refinancing. DBRS says the loan is interest-only, so it should not have amortized from $450M to $302M. Either $450M was the total stack (mortgage plus mezzanine, or a different figure), or principal was paid down. **Unresolved; do not label $450M as the original mortgage.**
2. Special servicer name: UNKNOWN. The exact maturity date (October 2026) and the transfer date: not stated.
3. A $650M sale against a $302M loan would repay it in full. This is a maturity/refi default, not yet a loss case, unless the sale price falls far. DBRS's $245.2M value says the opposite. **Treat the gap between the reported $650M talks and the DBRS value as the open question.** This is an observation, not a forecast.

---

## 1. Plaza America I & II, Reston VA

### Fields
| field | value | source / tier |
|---|---|---|
| Property | Plaza America Towers I & II, Reston, VA. **Street address UNKNOWN** (not in the documents I opened). | F4 (Reston VA, OF) PRIMARY-READ; name via search |
| Type | Office (F4 type OF; P5 codes its note "MU") | F4, F5 PRIMARY-READ |
| Size | UNKNOWN directly. F4: the vacating tenant is 61,000 SF = 12% of NRA, implying ≈508k SF (my derivation). | F4 |
| Occupancy | **50% as of 2026-07-31**, before the large tenant left | F4 PRIMARY-READ |
| Tenant exit | "Large tenant (61,000 SF, 12% NRA) has vacated, LXD 10/31/26" (F4, not named). Search summary names it as NVR, 11.7%. | F4 PRIMARY-READ; Connect CRE via search SEARCH-SUMMARY |
| Loan | **$125M = WFCM 2016-C36 note $65,000,000 + CGCMT 2016-P5 note $60,000,000**; interest-only; 4.19% (C36) / 4.19012% (P5) | F4, F5 PRIMARY-READ |
| Origination | 2016 (appraisal dated 2016-06-09); originator UNKNOWN | F4, F5 |
| CMBS deals | WFCM 2016-C36 (pros ID 3, loan 883100593); CGCMT 2016-P5 (OMCR 2A2, loan 30311648) | F4, F5 PRIMARY-READ |
| Special servicer | LNR Partners, LLC (both deal headers) | F4, F5 PRIMARY-READ |
| Trigger | "Transfer as of 9/29/25 due to **imminent default**" | F4 PRIMARY-READ |
| Latest status | Non-performing matured balloon (status 5); strategy 13 TBD (C36) / 98 Other (P5); **receivership motion pending** (as of the Oct 2026 report); borrower proposals rejected. Still status 5 / strategy 98 at P5's 2026-11-13 distribution. | F4, F5 PRIMARY-READ |

### Events
| event_date | event_type | detail | value | value_basis | reported date | source | tier |
|---|---|---|---|---|---|---|---|
| 2016-06-09 | appraisal | Only appraisal on the servicer report (no new one recorded) | $195,000,000 | origination appraisal | 2026-10 / 2026-11-13 dist. | F4, F5 | PRIMARY-READ |
| 2025-06-30 | DSCR | NOI $2,728,313.32; DSCR 1.0303 | — | servicer-reported | 2026-10 dist. | F4 | PRIMARY-READ |
| 2025-09-29 | special servicing transfer | Imminent default | — | — | 2026-10 dist. | F4, F5 | PRIMARY-READ |
| 2026-07-06 | paid-through | Paid through 07/06/26 | — | — | 2026-11-13 dist. | F4, F5 | PRIMARY-READ |
| 2026-07-31 | occupancy | 50% | — | — | 2026-10 dist. | F4 | PRIMARY-READ |
| 2026-08-06 | maturity default | Matured, not repaid (status 5) | $125,000,000 | current balance (both notes) | 2026-10 / 11 dist. | F4, F5 | PRIMARY-READ |
| 2026-10 (report month) | receivership | "Receivership motion is pending with court." Borrower proposals rejected; no other proposals made. | — | — | 2026-10-27 filing | F4 | PRIMARY-READ |
| 2026-10-31 | tenant exit | 61,000 SF (12% NRA) vacated at lease expiration | — | — | 2026-10-27 filing | F4 | PRIMARY-READ |

### Contradictions / open questions
- We hold "receivership likely." The October 2026 C36 report says a receivership **motion is pending with court**, which is further along. No appointment order was found.
- 11.7% (Morningstar via Connect CRE) vs 12% NRA (servicer): rounding, same tenant presumably. F4 does not name NVR.
- No updated appraisal is on the servicer reports; the $195M from 2016 is stale. No ARA found in the rows I read.

---

## 2. Plaza America III & IV, Reston VA

**Separate loan and separate CMBS deal from I & II:** GSMS 2013-GC13, not C36/P5. Confirmed.

### Fields
| field | value | source / tier |
|---|---|---|
| Property | Plaza America Towers III & IV, Reston, VA: two office buildings (13 and 7 stories), 469,071 SF, plus a 1,712-space garage; shares parking with Towers I & II and the Plaza America retail center | F7 PRIMARY-READ |
| Year built | 2002 | F7 |
| Occupancy | 94.6% as of 2013-06-04; current UNKNOWN | F7 |
| Loan | Original $100,000,000, 5.54355%, 30-year amortization; current **$76,676,043.40** (July 2026 report) | F7, F6 PRIMARY-READ |
| Origination | 2013-06-20, Goldman Sachs Mortgage Company; refinance | F7 |
| Original maturity | 2023-07-06 | F7 |
| CMBS deal | GSMS 2013-GC13 | F6, F7 |
| Special servicer | LNR Partners, LLC (deal header) | F6 PRIMARY-READ |
| Latest status | DPO "being documented" per servicer notes (Connect CRE, search summary, week of 2026-11-05). F6 (July 2026) shows it specially serviced and delinquent. | see events |

**Row-identification caveat:** in the GC13 report the loan is identified as ID 300630004 by its balance and its 5.544% coupon. The coupon matches F7's 5.54355%. The text export misaligns columns, so the paid-through date and ARA attached to 300630004 below are high-confidence but not cell-verified.

### Events
| event_date | event_type | detail | value | value_basis | reported date | source | tier |
|---|---|---|---|---|---|---|---|
| 2013-06-20 | origination | GSMC | $100,000,000 | original principal | 2013-07-12 | F7 | PRIMARY-READ |
| 2013 | appraisal | At origination | $167,000,000 | appraised value (F7) | 2013-07-12 | F7 | PRIMARY-READ |
| 2023-06-01 | appraisal | Most recent value on the July 2026 report (ID 300630004) | $80,000,000 | "Most Recent Value" | 2026-07-17 | F6 | PRIMARY-READ (alignment caveat) |
| 2023-07-06 | maturity | Original scheduled maturity. CoStar/Bisnow (search) report extension requests and two 1-year options. Not verified. | — | — | 2013 | F7; CoStar SEARCH-SUMMARY | |
| 2025-07 | special servicing transfer | "In special servicing since July 2025" | — | — | ~2026-11-05 | Connect CRE (search) | SEARCH-SUMMARY |
| 2025-09-06 | paid-through | Paid through 09/06/2025 | — | — | 2026-07-17 | F6 | PRIMARY-READ (alignment caveat) |
| 2025-11-06 | appraisal reduction | ARA | $19,635,818.24 | ARA | 2026-07-17 | F6 | PRIMARY-READ (alignment caveat) |
| 2026-07 | delinquency | $76,676,043.40 shown in a delinquency bucket (32.5% of the pool) | $76,676,043.40 | current balance | 2026-07-17 | F6 | PRIMARY-READ |
| ~2026-11 | discounted payoff | "DPO in documentation" per updated servicer notes; **no price** | — | — | week of 2026-11-05 | Connect CRE (search summary; site not opened) | SEARCH-SUMMARY |

### Contradictions / open questions
- We hold "$76.0M". The July 2026 report shows $76,676,043.40 (≈$76.7M). The $76.0M may be a rounding or a later balance.
- GC13 has filed no 10-D on EDGAR after July 2026, so the DPO cannot be confirmed from a primary source here. The DPO price is UNKNOWN.

---

## 3. Huntington Center, Columbus OH

City **confirmed Columbus, OH** (servicer reports, PRIMARY-READ). Street address UNKNOWN from the sources I opened.

### Fields
| field | value | source / tier |
|---|---|---|
| Property | Huntington Center, office, Columbus, OH | F8, F9, F10 PRIMARY-READ |
| Size / year built / occupancy | UNKNOWN (not in the reports read) | — |
| Loan | Three pari passu notes ("Huntington Center Mortgage Loan" plus two other pari passu loans, F9): **MSBAM 2016-C31 OMCR 1 $72,006,942.12** (current) + **MSC 2016-UBS12 OMCR 13 $18,001,735.36** + third note (likely MSC 2016-BNK2, ≈$18.0M; not opened). Sum ≈ $108.0M if the third note equals the UBS12 note, consistent with the "$108M" we hold. 3.53% coupon; amortizing. | F8, F10, F9 PRIMARY-READ |
| Origination | 2016 (appraisal 2016-08-22); originator UNKNOWN | F8 |
| Special servicer | **Rialto Capital Advisors, LLC** (lead note serviced under the C31 PSA). Primary servicer Trimont from 2025-03-01. | F9 PRIMARY-READ; F8 header shows Rialto |
| Trigger | Not stated in text beyond the transfer note. Timing (transfer 10/05, maturity 10/07) implies a maturity transfer. **That is my inference, not a stated trigger.** | F8 |
| Latest status | Transferred to special servicing 2026-10-05; matured 2026-10-07; paid through 2026-09-07 (Oct 2026 report) | F8 PRIMARY-READ |

### Events
| event_date | event_type | detail | value | value_basis | reported date | source | tier |
|---|---|---|---|---|---|---|---|
| 2016-08-22 | appraisal | Only appraisal on the report | $186,600,000 | origination appraisal | 2026-10-28 | F8 | PRIMARY-READ |
| 2026-06-30 | DSCR | NOI $5,445,805.48; DSCR 1.4383 | — | servicer-reported | 2026-10-28 | F8 | PRIMARY-READ |
| 2026-09-07 | paid-through | — | — | — | 2026-10-28 | F8 | PRIMARY-READ |
| 2026-10-05 | special servicing transfer | "Loan transferrred to SS on 10/05/2026" | $72,155,262.18 | C31 note actual balance | 2026-10-28 | F8 | PRIMARY-READ |
| 2026-10-07 | maturity | Scheduled maturity | — | — | 2026-10-28 | F8, F10 | PRIMARY-READ |

### Contradictions / open questions
- Payment status columns in F8 read "0 | 5"; the column mapping was not cell-verified. Whether it is now a non-performing matured balloon needs the November C31 10-D (not yet on EDGAR as of my check; the October one is the latest).
- In UBS12 (October), the Columbus note does not appear in the specially-serviced comments list. Its lead is serviced under C31, so this is expected and not a contradiction.
- No news coverage found. Total whole-loan original balance UNKNOWN.
