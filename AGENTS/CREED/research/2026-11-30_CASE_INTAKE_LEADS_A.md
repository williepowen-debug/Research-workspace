# Case intake 2026-11-30, helper A (verbatim copy of the research helper's file; CREED reviewed it, did not re-open every filing)

Feeds CASE-CREED-192..196. Raw downloads were in the session scratchpad and are not kept.

# CREED leads A: five named distressed CRE loans (research helper, read-only)

Compiled 2026-11-30 (ET). Tiers: **PRIMARY-READ** = SEC filing opened and parsed by this helper; **SECONDARY** = news page opened; **SEARCH-SUMMARY** = seen only in a search-result summary (the summary was model-written, not the page).
Raw SEC downloads: `/tmp/claude-1000/-home-willi-Research-workspace-AGENTS-CREED/36ce31fc-3bc6-46b8-9b1b-fcae4feaf865/scratchpad/sec_dl/` (htm + parsed txt).
Blocked (HTTP 403, not retried, no workaround): connectcre.com, therealdeal.com. Their content below is SEARCH-SUMMARY only.
CREFC codes used in the SEC statements: payment status 4 = performing matured balloon, 5 = non-performing matured balloon, A = in grace period. Workout strategy 1 = modification, 8 = resolved, 13 = TBD. Mod code 4 = "blank (formerly combination)", 8 = other.

---

## 1. Martin Selig nine-building Seattle office portfolio ("Selig Office Portfolio")

### Fields
| field | value | source / tier |
|---|---|---|
| property name | Selig Office Portfolio: nine office buildings, Seattle WA. The 1000 Second Avenue, 2901 Third Avenue, 3101 Western Avenue, 300 Elliott Avenue West, 3131 Elliott Avenue, 2615 Fourth Avenue, 190 Queen Anne Avenue North, 200 First Avenue West and 18 West Mercer Street buildings | CGCMT 2015-GC31 424B5 (2015-07-08), PRIMARY-READ |
| type | office (5 Class A, 4 Class B) | same |
| size | 1,631,457 SF total. The largest building is 1000 Second Avenue at 447,792 SF | same |
| year built | 1971 to 1986 (varies by building) | same |
| occupancy | 92.4% as of 2015-02-23 (at issuance). **No current occupancy in any SEC filing read.** A search summary attributes 67% as of Sep 2024 to Morningstar Credit; that page was not opened | 424B5 PRIMARY-READ; 67% SEARCH-SUMMARY (connectcre) |
| tenants at issuance | Holland America 11.0% GLA, Washington State Ferries 5.3%, Emeritus 4.7%, Cell Therapeutics 4.0%, Cisco 4.1%. No source read names a tenant exit as the trigger | 424B5 PRIMARY-READ |
| borrower / sponsor | Selig Holdings Company L.L.C. Guarantors are Selig Family Holdings, LLC and Martin Selig | 424B5 PRIMARY-READ |
| original loan | $345,000,000 loan combination, originated by Goldman Sachs Mortgage Company on 2015-03-19. It is interest-only at 3.9085%, with a 120-month term to April 2025 | 424B5 PRIMARY-READ |
| additional note | $34,100,000 pari passu note issued to Goldman Sachs Bank USA, dated 2020-12-29. $345.0M + $34.1M = **$379.1M**, which matches the figure we hold | GSMS 2015-GC30 10-D filed 2026-11-23, PRIMARY-READ |
| notes / deals | A-1 $125M, controlling, in **CGCMT 2015-GC29**. A-2 $123M in **GSMS 2015-GC30**. A-3 $72M in **CGCMT 2015-GC31**. A-4 $25M was held by GSMC in 2015 for a future deal; EFTS indexes the GSMS 2015-GC32 424B5 for "Selig Office Portfolio", but that file was not opened. The $34.1M note is in **Benchmark 2021-B23** (OMCR 18A5) | GC31 424B5, GC30 10-D, B23 10-D: PRIMARY-READ. GC32 placement: EFTS index hit only |
| current balance | Unchanged at $125M (GC29), $72M (GC31) and $34.1M (B23) as of the Nov 2026 / Oct 2026 statements, so the whole loan is still $379.1M (interest-only) | 10-Ds, PRIMARY-READ |
| servicing | Serviced under the GC29 PSA. GC29 statement dated 2026-11-13 lists Midland Loan Services as both master and special servicer | GC29 EX-99.1, PRIMARY-READ |
| trigger | GC31/GC29 statements give SS transfer date 2024-11-24 and the original maturity was 2025-04-06. A search summary says the transfer was for "imminent monetary default". No filing read states the reason | SEARCH-SUMMARY for the reason |
| latest status | **Modified, maturity extended to 2028-04-06** per the controlling trust: GC29 11/13/2026 statement shows mod date 2026-01-05, mod code 4, payment status A (in grace), workout strategy 1, paid through 2026-10-06, still with an SS transfer date and no return date. **The trusts disagree:** GC31's 11/13/2026 statement still shows maturity 2025-04-06 and status 5 (non-performing matured balloon). B23's 10/19/2026 statement shows maturity 2025-04-04 and status 4 (performing matured balloon). All three show interest paid through 2026-10-06 | GC29 / GC31 / B23 EX-99.1, PRIMARY-READ |

### Events
| event_date | event_type | detail | value | value_basis | reported date | source | tier |
|---|---|---|---|---|---|---|---|
| 2015-03-02 | appraisal | aggregate as-is value (as-stabilized $553.4M) | $544,500,000 | as-is appraisal at origination | 2015-07-08 | CGCMT 2015-GC31 424B5 | PRIMARY-READ |
| 2015-03-19 | origination | GSMC, 4 pari passu notes | $345,000,000 | original whole-loan balance | 2015-07-08 | GC31 424B5 | PRIMARY-READ |
| 2020-12-29 | additional debt | pari passu note to Goldman Sachs Bank USA | $34,100,000 | note principal | 2026-11-23 (and earlier 10-Ds) | GSMS 2015-GC30 10-D | PRIMARY-READ |
| 2024-11-24 | SS transfer | special servicing transfer date | — | — | 2026-11-25 filing (11/13/26 dist.) | GC29 and GC31 10-D EX-99.1 | PRIMARY-READ |
| 2025-04-06 | maturity | original scheduled maturity (B23 lists 04/04/2025) | $379.1M whole loan | balance | 2026-11-25 | GC31 10-D | PRIMARY-READ |
| 2025-10-06 | appraisal reduction | B23 note ARA (superseded 9/2026) | $5,487,918.74 | ARA on the $34.1M note | 2026-10-30 (history table) | Benchmark 2021-B23 10-D | PRIMARY-READ |
| 2026-01-05 | modification | mod code 4. Adjusted maturity shown as 2028-04-06. Terms (rate, paydown, cash management) are **not** in the statement | — | — | 2026-11-25 (11/13/26 dist.) | CGCMT 2015-GC29 10-D EX-99.1 | PRIMARY-READ |
| 2026-07-24 | appraisal | most recent value | $340,900,000 | servicer-reported valuation, whole portfolio (GC29 and GC31 both show it) | 2026-11-25 | GC29 / GC31 10-D | PRIMARY-READ |
| 2026-09-08 | appraisal reduction | ARA on the GC31 A-3 note ($72M) | $11,979,077.92 | ARA, note-level | 2026-11-25 | GC31 10-D | PRIMARY-READ |
| 2026-09-08 | appraisal reduction | ARA on the B23 note ($34.1M) | $5,673,424.40 | ARA, note-level | 2026-10-30 | B23 10-D | PRIMARY-READ |
| 2026-01-01 to 2026-06-30 | NOI | GC29 reports $20,655,056.86. **GC31 reports $10,327,528.45 for the same period.** Preceding fiscal year NOI $24.58M in both | see detail | most recent NOI, servicer-reported | 2026-11-25 | GC29 / GC31 10-D | PRIMARY-READ |
| 2025-01-01 to 2025-09-30 | NOI | significant-obligor NOI | $25,027,290 | unaudited NOI, 9 months | 2026-11-25 | GC29 10-D Item 6 | PRIMARY-READ |

### Contradictions / open questions
- What we hold says "modified to extend (terms paywalled)". **Confirmed in part.** The controlling trust (GC29) shows a modification dated 2026-01-05 with maturity 2028-04-06. GC31 and B23 still print the old 2025 maturity and a matured-balloon status. Treat the extension as primary-sourced from GC29 only. The modification terms remain UNKNOWN.
- Value $340.9M (7/24/2026) is above the $379.1M debt less ARAs implies. An ARA formula includes advances and costs, so do not back out an LTV from it without the PSA math.
- GC29 and GC31 report a twofold different NOI for the same 1H26 period. Possibly a note-share or annualization basis difference; it was not resolved.
- Search summaries mention a June 2025 receivership of "nine office assets" and a ~$500M modification for 12 Selig buildings (ConnectCRE, blocked). It was not verified which loan these refer to; the separate $239M CWCapital loan may account for them.

---

## 2. 101 Hudson Street, Jersey City NJ

### Fields
| field | value | source / tier |
|---|---|---|
| property | 101 Hudson Street, Jersey City, NJ. CBD office | WFCM 2016-C36 FWP term sheet (2016-10-12), PRIMARY-READ |
| size / built | 1,341,649 SF, built 1992, renovated 2015 (CO says 1.4M SF, 42 stories, developed by LCOR) | FWP PRIMARY-READ; CO SECONDARY |
| occupancy | 98.3% as of 2016-09-21 (at issuance). **64% "in recent months" per Morningstar** (CO, 2026-11-19). It fell to 70% after National Union Fire Insurance left in 2018 (CO) | FWP PRIMARY-READ; CO SECONDARY |
| tenants | Merrill Lynch is the largest tenant at nearly 30% of the office space, and CO says its "lease expires in five months" (about April 2026 counted from 11/19/2026; CO gives no exact date). CO does **not** name a tenant exit as the trigger | CO SECONDARY |
| loan | **$250,000,000** whole loan, 5 pari passu notes, co-originated 2016-09-30 by Wells Fargo, Bank of America and Barclays. 3.117%, interest-only, maturity **2016-10-11 + 10y = 2026-10-11**. Borrower in 2016: 101 Hudson Realty L.L.C. (sponsor Mack-Cali) | FWP PRIMARY-READ |
| current balance | Interest-only, so $250M. The WFCM 2016-C36 A-2 note is still $67,500,000 on the 10/19/2026 statement | C36 10-D EX-99.1, PRIMARY-READ |
| deals | **WFCM 2016-C36** (A-2 $67.5M, confirmed). Servicing is under the **MSC 2016-BNK2** PSA (C36 8-K, 2026-09-02). EFTS full-text also returns WFCM 2016-LC25, MSC 2016-UBS12 and CGCMT 2016-C3 for "101 Hudson" (FWPs and 10-Ks), but the note holdings in those deals were not opened | C36 PRIMARY-READ; others EFTS index hit only |
| special servicer | **C-IV Asset Management LLC**, as special servicer of the 101 Hudson Street loan under the MSC 2016-BNK2 PSA, after Greystone sold its special-servicing division to C-IV on 2026-09-01 | WFCM 2016-C36 8-K filed 2026-09-02, PRIMARY-READ |
| owner now | A partnership of Birch Group (Mark Meisner) and 2020 Vision (Abe Greenhut). It bought from Veris Residential in Oct 2022 for $346M, assuming the $250M CMBS loan, plus $78M SKW preferred equity and $70M more equity | CO 2026-11-19 SECONDARY; 2022 package also in search summaries |
| trigger | **Maturity default**: missed the October 2026 maturity (CO, citing Morningstar Credit) | CO SECONDARY |
| latest status | 10/19/2026 C36 statement: payment status **5, non-performing matured balloon**, paid through 2026-09-11, 0 months delinquent, no SS transfer date populated yet. CO (2026-11-19) reports the transfer to special servicing | C36 PRIMARY-READ; CO SECONDARY |

### Events
| event_date | event_type | detail | value | value_basis | reported date | source | tier |
|---|---|---|---|---|---|---|---|
| 2016-09-06 | appraisal | as-is | $482,500,000 | as-is appraisal at origination | 2016-10-12 | WFCM 2016-C36 FWP | PRIMARY-READ |
| 2016-09-30 | origination | WF / BofA / Barclays, 3.117% IO | $250,000,000 | original whole loan | 2016-10-12 | WFCM 2016-C36 FWP | PRIMARY-READ |
| 2022-10 | sale | Veris Residential to the Birch Group / 2020 Vision JV, loan assumed | $346,000,000 | purchase price (reported) | 2026-11-19 | Commercial Observer (B. Pascus) | SECONDARY |
| 2026-09-01 | special servicer change | Greystone's SS division sold to C-IV AM; C-IV named SS of 101 Hudson under the BNK2 PSA | — | — | 2026-09-02 | WFCM 2016-C36 8-K | PRIMARY-READ |
| 2026-10-11 | maturity default | balloon not repaid; status 5 on the 10/19/26 distribution (determination date 10/13/26) | $67.5M A-2 note; $250M whole loan | scheduled balance | 2026-10-27 (10-D filed) | WFCM 2016-C36 10-D EX-99.1 | PRIMARY-READ |
| 2026-10/11 (exact date UNKNOWN) | SS transfer | transferred after missing maturity | $250M | whole-loan balance | 2026-11-19 | Commercial Observer | SECONDARY |

### Contradictions / open questions
- **$231M vs $250M:** every source read gives $250M original and the loan is interest-only, so the balance stays $250M. No source found for $231M. Treat $231M as unsupported unless the 11/09 sweep's source can be found.
- The SS transfer date is not in any filing read. The November C36 10-D (11/18/26 distribution) had not been filed when checked on 2026-11-30.
- CO's wording "originated ... in 2016" next to the 2022 "$250M CMBS loan from SKW" is internally muddled. The FWP settles it: the loan is from 2016 and was assumed in 2022.
- The Merrill Lynch lease date is relative ("five months") and its basis was not verified.

---

## 3. Equitable Plaza, Los Angeles CA

### Fields
| field | value | source / tier |
|---|---|---|
| property | Equitable Plaza, **3425 Wilshire Boulevard**, Los Angeles, CA 90010 (FWP). A search summary of The Real Deal gives **3435** Wilshire; kept separate | COMM 2014-UBS3 FWP (2014-05-16), PRIMARY-READ; RD SEARCH-SUMMARY |
| type / size / built | CBD office, 688,292 SF, built 1969, renovated 1993 | FWP PRIMARY-READ |
| occupancy | 85.8% as of 2014-04-28 (at issuance). Current occupancy UNKNOWN | FWP PRIMARY-READ |
| borrower / sponsor | Equitable Plaza, LLC. Sponsor David Y. Lee. Manager Jamison Services | FWP PRIMARY-READ |
| loan | $95,000,000 original. Seller **GACC** (German American Capital Corp). 4.61%, IO 60 months then 30-year amortization. First payment 2014-07-06, original maturity **2024-06-06**. Single loan, no additional debt | FWP PRIMARY-READ |
| current balance | **$74,098,472.30** ending scheduled balance (11/13/2026 distribution). Actual balance $74,492,541.73 | COMM 2014-UBS3 10-D EX-99.1 (filed 2026-11-24), PRIMARY-READ |
| deal | **COMM 2014-UBS3** (loan no. 3, Pros ID 3, loan ID 301981003) | PRIMARY-READ |
| special servicer | UNKNOWN by name (statement contacts not parsed for SS). SS transfer date 2024-04-17 | 10-D PRIMARY-READ |
| trigger | Not stated in a source read; servicer comments say "refer to Servicer Reports". Search summaries reference imminent default and the 2024 maturity | — |
| latest status (11/13/2026 dist.) | Status **5, non-performing matured balloon**. 1 month delinquent, paid through 2026-09-06. **Adjusted maturity 2026-10-06** (original 2024-06-06), so an extension to 10/6/2026 was granted and has now lapsed. Resolution strategy code **8 = "Resolved"**, which conflicts with status 5 | 10-D PRIMARY-READ |

### Events
| event_date | event_type | detail | value | value_basis | reported date | source | tier |
|---|---|---|---|---|---|---|---|
| 2014-03-12 | appraisal | as-is (as-stabilized $168.0M at 2016-03-12) | $150,500,000 | as-is appraisal at origination | 2014-05-16 | COMM 2014-UBS3 FWP | PRIMARY-READ |
| 2014-06 (first payment 7/6/2014) | origination | GACC | $95,000,000 | original balance | 2014-05-16 | FWP | PRIMARY-READ |
| 2024-04-17 | SS transfer | — | — | — | 2026-11-24 | COMM 2014-UBS3 10-D | PRIMARY-READ |
| 2024-06-06 | maturity | original maturity | — | — | 2026-11-24 | 10-D | PRIMARY-READ |
| 2025-08-13 | appraisal | most recent appraisal | **$57,700,000** | appraisal value (not a price) | 2026-11-24 (RD reported "about $58M" in July 2026, dated "prior August") | 10-D; RD | PRIMARY-READ; RD SEARCH-SUMMARY |
| 2025-12-31 | NOI | NOI $7,123,722, DSCR 1.2175 | $7,123,722 | servicer-reported NOI | 2026-11-24 | 10-D | PRIMARY-READ |
| (date UNKNOWN) | extension / modification | adjusted maturity 2026-10-06 | — | — | 2026-11-24 | 10-D | PRIMARY-READ |
| 2026-10-06 | maturity (extended) | lapsed; status 5 at the 11/13/26 distribution | $74,098,472.30 | ending scheduled balance | 2026-11-24 | 10-D | PRIMARY-READ |

### Contradictions / open questions
- What we hold ($74M; $57.7M vs $150.5M) is **confirmed at primary**.
- Earlier balance figures in trade press ($87.5M/$88M in CO 2024; $84.8M/$85M in RD Nov 2024) are search-summary only. They are probably the amortized balance at that time; not reconciled.
- 3425 (FWP) vs 3435 (RD summary) Wilshire is unresolved.
- Status 5 alongside strategy "Resolved" (8) is odd. A pending further modification, or a stale code, is possible. Needs the servicer comment file.

---

## 4. Executive Towers West, Downers Grove IL

### Fields
| field | value | source / tier |
|---|---|---|
| property | Executive Towers West, Downers Grove, IL 60515. Street address UNKNOWN (not in the term-sheet section read) | BANK 2018-BNK14 FWP (2018-09-12), PRIMARY-READ |
| type / size / built | Suburban office. Three Class B multi-story buildings, **671,416 SF**, 19.3 acres, built 1983–1987, renovated 2012–2017 | FWP PRIMARY-READ |
| occupancy | 89.8% leased as of 2018-05-01. A search summary of a Traded.co listing gives 63% current (date unverified). Another search summary of The Real Deal (Oct 2025) says it was flagged when occupancy fell below 80% | FWP PRIMARY-READ; others SEARCH-SUMMARY |
| tenants (2018) | State Farm 15.1% NRA (lease to Feb 2024; was occupying only about 50% of its space; the property was named in a 2017 State Farm closure release). Ambitech 11.4% (to Sep 2024). T-Mobile 8.1% (to May 2026). No source read names an exit as the trigger | FWP PRIMARY-READ |
| borrower / sponsor | Executive Towers Illinois Realty LP and Haddad Milestone Property SPE, LLC (as tenants-in-common). Sponsor and guarantor Raymond Massa (Group RMC) | FWP PRIMARY-READ |
| loan | $63,000,000 original, seller **MSMCH** (Morgan Stanley). Note date 2018-07-23, 4.85%, 30-year amortization, maturity **2028-08-01**. Acquisition loan | FWP PRIMARY-READ |
| current balance | **$54,085,733.64** (after the 10/19/2026 distribution; beginning $54,199,124.69) | BANK 2018-BNK14 10-D EX-99.1 (filed 2026-10-30), PRIMARY-READ |
| deal | **BANK 2018-BNK14** (Pros ID 6, loan 1853052) | PRIMARY-READ |
| special servicer | Rialto Capital Advisors, LLC (named special servicer in the BNK14 statement contacts) | 10-D PRIMARY-READ |
| trigger | Not stated in a filing: "Special Servicer comments are not available for this cycle". A search summary of Traded.co says "anticipated default and declining occupancy" | SEARCH-SUMMARY |
| latest status | SS transfer **2026-09-30**, workout strategy 13 (TBD). NOI $1,873,636.13, **DSCR 0.9393 as of 2026-06-30**. Loan not matured (2028) | 10-D PRIMARY-READ |

### Events
| event_date | event_type | detail | value | value_basis | reported date | source | tier |
|---|---|---|---|---|---|---|---|
| 2018-05-28 | appraisal | origination appraisal (still the only value in the 10/2026 statement) | $84,900,000 | appraisal at origination | 2026-10-30 | BNK14 10-D | PRIMARY-READ |
| 2018-07-23 | origination | MSMCH, Group RMC acquisition from Blackstone (seller named in a search summary only) | $63,000,000 | original balance | 2018-09-12 | BNK14 FWP | PRIMARY-READ |
| 2026-06-30 | NOI | DSCR 0.9393 | $1,873,636.13 | servicer-reported NOI | 2026-10-30 | BNK14 10-D | PRIMARY-READ |
| 2026-09-30 | SS transfer | strategy 13 TBD | $54,199,124.69 | beginning balance at the 10/2026 distribution | 2026-10-30 | BNK14 10-D | PRIMARY-READ |

### Contradictions / open questions
- What we hold ($54M, transferred to SS) is **confirmed**. The transfer date is 2026-09-30.
- A Real Deal Oct-2025 item headlined "CWCapital forecloses on Group RMC's Chicago-area office loan" appeared in search results with 681,000 SF and three buildings. That does **not** match this loan, which is serviced by Rialto, current to the 10/2026 statement, transferred 9/30/2026 and 671,416 SF. It may be a different Group RMC asset. Not verified, because RD is blocked.
- Current occupancy is unverified at primary.

---

## 5. 411 Seventh Avenue, Pittsburgh PA ("Chamber of Commerce Building")

### Fields
| field | value | source / tier |
|---|---|---|
| property | 411 Seventh Avenue, Pittsburgh, PA 15219. WPXI calls it the Chamber of Commerce Building. CBD office, 16 stories, 1.0-acre site at Seventh Ave and Smithfield St | GSMS 2015-GC28 424B5 (2015-02-27), PRIMARY-READ; WPXI SECONDARY |
| size / built | 301,771 SF, built 1900, renovated 1993 | 424B5 PRIMARY-READ |
| occupancy | Total occupancy figures 83.3% / 87% / 96% appear in the prospectus occupancy table, but the column dates were not parsed, so treat them as historical. Current occupancy UNKNOWN | 424B5 PRIMARY-READ (partial) |
| tenants (2015) | **Duquesne Light Company 42.3% of GLA, leases expiring Oct 2024 and Oct 2029** (its HQ, a tenant since 1994). Commonwealth of PA 15.8% (to Apr 2030). Greater Pittsburgh Literacy Council 4.6%. No source read states a tenant exit as the trigger | 424B5 PRIMARY-READ |
| borrower | 411 Seventh Avenue Associates, L.P. Guarantor Michael R. Bozzone. Manager Oxford Development | 424B5 PRIMARY-READ |
| loan | $22,350,000 original. **Originated by MC-Five Mile Commercial Mortgage Finance LLC on 2014-12-19**, with GSMC as the mortgage loan seller to the deal. 4.50%, 30-year amortization, maturity January 2025 (Annex: 01/06/2025; the servicer comment says it "matured on 12/6/2024") | 424B5 PRIMARY-READ; 10-D comment |
| current balance | $18,069,753.30 scheduled / $18,112,810.33 actual as of the 03/12/2025 distribution (the last SEC-reported). GSMS 2015-GC28 filed **Form 15-15D on 2025-04-08** and stopped SEC reporting, so there are no 2026 statements | GC28 10-D (filed 2025-03-25) PRIMARY-READ |
| deal | **GSMS 2015-GC28** (loan 623100172) | PRIMARY-READ |
| special servicer | Rialto Capital Advisors as of the 3/2025 statement. A search summary of ConnectCRE says the loan moved to **LNR Partners in July** (year not given). Kept separate | 10-D PRIMARY-READ; LNR SEARCH-SUMMARY |
| trigger | **Maturity default.** The 10-D comment reads "Loan transferred due to maturity default." | 10-D PRIMARY-READ |
| latest status | **The CMBS trust took title at the 2026-11-02 Allegheny County sheriff's sale** (no outside bids). REO / lender-owned from that date | WPXI SECONDARY |

### Events
| event_date | event_type | detail | value | value_basis | reported date | source | tier |
|---|---|---|---|---|---|---|---|
| 2014-11-15 | appraisal | as-is (as-stabilized $34.2M at 2015-07-15, assuming 90% occupancy) | $32,100,000 | as-is appraisal at origination | 2015-02-27 | GSMS 2015-GC28 424B5 | PRIMARY-READ |
| 2014-12-19 | origination | MC-Five Mile, 4.50% | $22,350,000 | original balance | 2015-02-27 | 424B5 | PRIMARY-READ |
| 2024-12-06 / 2025-01-06 | maturity default | the comment says matured 12/6/2024; the Annex shows 1/6/2025; paid through 12/06/24 | $18.1M | actual balance | 2025-03-25 | GC28 10-D | PRIMARY-READ |
| 2025-01-09 | SS transfer | to Rialto (the deal's SS); "PNL pending execution" | — | — | 2025-03-25 | GC28 10-D | PRIMARY-READ |
| 2025-04-08 | reporting stops | Form 15-15D filed by the trust | — | — | 2025-04-08 | EDGAR filing index | PRIMARY-READ (index) |
| July (year UNKNOWN) | SS change | transferred to LNR Partners | — | — | UNKNOWN | ConnectCRE (403-blocked) | SEARCH-SUMMARY |
| 2026-11-02 | sheriff's sale | plaintiff CMBS trust ("organized by an affiliate of Goldman Sachs") took title; no outside bids | **$1.4M bid** | **opening bid by the plaintiff (WPXI also calls it an "overbid"). This is NOT a sale price or a value** | 2026-11-04 | WPXI, citing Pittsburgh Business Times (T. Schooley) | SECONDARY |

### Contradictions / open questions
- What we hold ("trust took title at a $1.4M opening bid on 11/02/2026") is **confirmed at secondary**. WPXI uses both "opening bid" and "overbid", so treat $1.4M as a bid, not a price.
- No primary county record was read (Allegheny County sheriff / recorder were not tried within the time budget).
- The maturity date differs by source: 12/6/2024 (servicer comment) vs 01/06/2025 (Annex / statement).
- The LNR transfer is unverified and undated.
- Whether Duquesne Light left at its October 2024 lease expiry is UNKNOWN; it was not stated as the trigger in any source read.

---

## Source list
| # | URL | publisher | pub date | tier |
|---|---|---|---|---|
| 1 | https://www.sec.gov/Archives/edgar/data/1643661/000153949715000950/n493_prospx12.htm | CGCMT 2015-GC31 424B5 | 2015-07-08 | PRIMARY-READ |
| 2 | https://www.sec.gov/Archives/edgar/data/1643661/000162829726001001/ex99_1.htm | CGCMT 2015-GC31 10-D EX-99.1 (11/13/26 dist.) | 2026-11-25 | PRIMARY-READ |
| 3 | https://www.sec.gov/Archives/edgar/data/1636708/000162829726001000/ex99_1.htm (+ Form10DCCMT15GC29.htm) | CGCMT 2015-GC29 10-D (11/13/26 dist.) | 2026-11-25 | PRIMARY-READ |
| 4 | https://www.sec.gov/Archives/edgar/data/1639694/000185362026000270/gsms2015gc30_10d_112026.htm | GSMS 2015-GC30 10-D | 2026-11-23 | PRIMARY-READ |
| 5 | https://www.sec.gov/Archives/edgar/data/1840644/000162829726000971/ex99_1.htm | Benchmark 2021-B23 10-D EX-99.1 (10/19/26 dist.) | 2026-10-30 | PRIMARY-READ |
| 6 | https://www.sec.gov/Archives/edgar/data/1686150/000153949716003695/n754_x2-ts.htm | WFCM 2016-C36 FWP term sheet | 2016-10-12 | PRIMARY-READ |
| 7 | https://www.sec.gov/Archives/edgar/data/1686150/000188852426019312/wcm16c36_ex991-202610.htm | WFCM 2016-C36 10-D EX-99.1 (10/19/26 dist.) | 2026-10-27 | PRIMARY-READ |
| 8 | https://www.sec.gov/Archives/edgar/data/1686150/000188852426016525/wcm16c36_8k-09012026.htm | WFCM 2016-C36 8-K (Item 6.02, C-IV) | 2026-09-02 | PRIMARY-READ |
| 9 | https://www.sec.gov/Archives/edgar/data/1604083/000153949714000611/n312_x4-ts.htm | COMM 2014-UBS3 FWP | 2014-05-16 | PRIMARY-READ |
| 10 | https://www.sec.gov/Archives/edgar/data/1604083/000188852426020959/ccc14ub3_ex991-202611.htm | COMM 2014-UBS3 10-D EX-99.1 (11/13/26 dist.) | 2026-11-24 | PRIMARY-READ |
| 11 | https://www.sec.gov/Archives/edgar/data/1749973/000153949718001448/n1364_ts-x3.htm | BANK 2018-BNK14 FWP | 2018-09-12 | PRIMARY-READ |
| 12 | https://www.sec.gov/Archives/edgar/data/1749973/000188852426020021/msc18b14_ex991-202610.htm | BANK 2018-BNK14 10-D EX-99.1 (10/19/26 dist.) | 2026-10-30 | PRIMARY-READ |
| 13 | https://www.sec.gov/Archives/edgar/data/1630477/000153949715000264/n437_prosx17.htm | GSMS 2015-GC28 424B5 | 2015-02-27 | PRIMARY-READ |
| 14 | https://www.sec.gov/Archives/edgar/data/1630477/000188852425005315/gsm15g28_ex991-202503.htm | GSMS 2015-GC28 10-D EX-99.1 (3/12/25 dist.) | 2025-03-25 | PRIMARY-READ |
| 15 | https://commercialobserver.com/?p=586684 | Commercial Observer (B. Pascus), "$250M CMBS Loan Backed by Jersey City's 101 Hudson Street Sent to Special Servicing" | 2026-11-19 | SECONDARY |
| 16 | https://www.wpxi.com/news/local/chamber-commerce-building-sells-14m-sheriffs-sale/LGRQAUIWQBEADLRJYBGPA4VQ2Q/ | WPXI (citing Pittsburgh Business Times) | 2026-11-04 | SECONDARY |
| 17 | https://therealdeal.com/la/2026/07/14/jamisons-equitable-plaza-value-slashed/ | The Real Deal (403 blocked) | 2026-07-14 (from URL) | SEARCH-SUMMARY |
| 18 | https://www.connectcre.com/?p=504290 ; https://www.connectcre.com/?p=504076 | ConnectCRE (403 blocked) | UNKNOWN | SEARCH-SUMMARY |
| 19 | https://traded.co/deals/illinois/office/loan/1400-1411-1431-opus-place/ (ETW $54.09M listing per summary; URL slug names Opus Place, so its mapping to ETW is unverified) | Traded.co | UNKNOWN | SEARCH-SUMMARY |
| 20 | https://therealdeal.com/chicago/2025/10/13/cwcapital-forecloses-on-group-rmcs-chicago-area-office-loan | The Real Deal (not opened) | 2025-10-13 (URL) | SEARCH-SUMMARY |
