# OTTO s051 sweep, 2026-12-01: the unswept 11/30 rows, the 12/01 rows, and the inbox

**Written:** 2026-12-01 18:36 ET (`date`), OTTO s051 (Claude Code, Opus 5.5), on Will's word ("yes go ahead, grade the 11/30 items and run the inbox"). Raw sources and hashes are in `raw/`. The SEC client string is the configured compliant one.

## 1. EART 2026-5: on file, so the OTTO-07 halt candidate is retired

| Check | Result |
|---|---|
| EDGAR FTS `"Exeter Automobile Receivables Trust 2026-5"` (18:31 ET) | **3 hits** (on 11/12 it returned 0): ABS-15G 0000929638-26-004410 (accepted 2026-11-25 15:15 ET) with Exhibit 99.1, and Form 305B2 0000929638-26-004469 (accepted 2026-12-01 09:14 ET) |
| Control: `…2026-4` | 107 hits, newest a 10-D and ABS-EE filed 12/01. Index current: 94 "Receivables Trust" hits filed 12/01 |
| Trust registered | CIK 0002162931 "Exeter Automobile Receivables Trust 2026-5". Its submissions show only the ABS-15G |
| ABS-15G Ex. 99.1 (read) | EY agreed-upon procedures report dated **24 November 2026**, "Re: Exeter Automobile Receivables Trust 2026-5". Data file "EART 2026-5 Final Pool - EY.xlsx", statistical cutoff **16 November 2026**. Depositor EFCAR, LLC; sponsor Exeter Finance LLC |
| Form 305B2 (read) | Trustee eligibility for Citibank, N.A., obligor "EXETER AUTOMOBILE RECEIVABLES TRUST 2026-5" |
| Not yet filed | 424H, FWP, 424B5 and the closing 8-Ks. The deal is in process, not priced |
| Pace against 2026-4 | 2026-4 went from ABS-15G 8/18 to 424H 8/19 to 424B5 8/28. On that pace 2026-5 prices about 12/04 to 12/08 (`modeled`) |
| `2027-1` | 0 hits (as expected) |
| ESART FTS | HTTP 500 at EDGAR on the query (`raw/fts_Exeter_Select…json`); not retried, not needed |

**So what:** the 11/12 "ABSENT" grade said the deal had missed its modeled 10/20 to 11/12 window. The deal is about two weeks behind that window, not missing. The halt candidate is retired and OTTO-07 stays at 15%. In the funding-cost combination watch, the registered "what would make it matter" condition ("no EART 2026-5 by the 11/30 check") is **not met**. The late arrival is a timing fact; what it priced at is still unknown.

## 2. OTTO-12 warehouse instrument, attempt 2026-12-01 (scope: 8-Ks and periodic filings 10/19 to 12/01 of CACC, CPSS, CRMT, VRM)

| Issuer | Filing | What it says | Bearing on "a major warehouse lender exits" |
|---|---|---|---|
| Credit Acceptance (CIK 885550) | 8-K 0000885550-26-000214, accepted 12/01 16:01 ET, items 1.01/2.03 | On 11/24 it closed an **$800.0M** non-recourse term ABS (Credit Acceptance Auto Loan Trust 2026-3) on about $1.0B of loans: A $397.3M 5.73%, B $158.4M 6.01%, C $244.3M 6.27%; expected all-in cost about **6.2%**; revolves 24 months; used to repay higher-cost debt | Against: a deep-subprime lender borrowing at scale. Primary-sources the "$800M, largest-ever" title in ML-OTTO-400 (size now verified; "largest-ever" not checked) |
| Consumer Portfolio Services (CIK 889609) | 8-K 0001683168-26-008011, 10/21, items 1.01/2.03 | CPS Auto Receivables Trust 2026-D: $797.36M of receivables, **$767.85M** of notes in five classes, 1.00% reserve | Against |
| Vroom/UACC (CIK 1580864) | 10-Q 0001193125-26-455473, 11/10 | Warehouse **Facility Two** ($200M, executed 7/11/2019; the line short-rolled 8/28 to 9/30) **"expired pursuant to its terms and was not extended or renewed"**. The company says it "elected not to renew". Two facilities left, $400M aggregate; excess borrowing capacity **$4.2M** at 9/30 (was $11.3M at 12/31/2025). Lenders described only as "banking institutions" | Settles the Trust V/Facility Two question open since 10/19: it ended. It does **not** meet OTTO-12. The lender is unnamed and the framing is the issuer's (LESSONS row 35), so the filing cannot show whether the lender left subprime auto or Vroom walked away |
| Car-Mart (CIK 799850) | 8-Ks 11/02 to 11/25, incl. item 1.03 on 11/24 | Prepackaged Chapter 11 (already in ML-OTTO-398/399; BROCK grades) | A borrower's bankruptcy, not a lender exit |

Plus, from the inbox: "InnoFi lands $125M credit facility from Hudson Cove for subprime auto loans" (Dealroom 12/1, title only, via WALTER SIG-W-20261201-037 row 11). A new lender commitment to subprime auto, which counts against.

**Result:** NO EXIT FOUND within this scope, not comprehensive absence. Private lenders file nothing (the stated limit). OTTO-12 held at 25%; as-made 55% unchanged. A final check is due at 12/31.

## 3. First Brands (S.D. Tex. 25-90399), CourtListener feed 71483359, 30 entries back to 11/25, fetched 18:3x ET

| Item | Source | Content |
|---|---|---|
| **First Chapter 7 operating reports** (the row due 11/21) | Dkt 4168 and 4169, filed 11/30, image scans read page by page | **September:** opening cash $192,240,190; receipts $1,842,622; disbursements $10,806,894 (professional fees $3,930,992, fee escrow $5,000,000, payroll $1,274,211); closing **$183,245,714**. **October:** receipts $1,612,379; disbursements $7,558,099 (sale-proceeds distributions $3,544,936, rent and vendors $2,244,376, payroll $1,523,271); closing **$177,327,619**. Each line set sums exactly to its total. Each month's closing balance differs from open + receipts − disbursements by about $30K, which the "FX adjustments" footnote covers |
| US deadline on the McHenry sale | Dkt 4160, agreed order entered 11/30 | The Sale Objection Deadline is extended to **12/07/2026 12:00 PM CT, solely for the United States** (DOJ and U.S. Customs and Border Protection). All other deadlines unchanged |
| New hearing | Dkt 4176, notice filed 12/01 | **12/07/2026 2:00 PM CT**, Judge Lopez: FBG Trustee's emergency motion to enter a service agreement for personnel services (Dkt 4119) |
| DIP cash sweep | Dkt 4175, signed 12/01 | Stipulation and agreed order lifting the stay so the DIP agent can sweep and apply cash collateral of the converting debtors (the 3953 thread). Title only |
| McHenry successful-bidder notice (row 12/01) | feed | **Not on the docket** at about 18:35 ET. The deadline is 11:59 PM CT tonight, so this is not a miss yet |

**So what:** the estate held $177.3M in cash at 10/31 and is spending about $7.6M to $10.8M a month. Customs having until 12/07 to object to the McHenry sale is the tariff thread WINTERKORN flagged. Recovery marks belong to BROCK.

## 4. Tricolor Ch.7 vehicle-sales deadline 11/30: UNREAD, the claims-agent site blocked this box

- POST to `https://veritaglobal.net/tricolor/document/list/6384` (11/26 to 12/01, TLS verified, `ssl_verify_result` 0) returned **HTTP 403, a Cloudflare page: "Sorry, you have been blocked … You are unable to access veritaglobal.net"** (cf-ray a635e42acf610838-MIA). Saved as `raw/verita_list_1126_1201.html`.
- Per root rule (blocked sites): stopped. No retry, no change of client string, no other route. Will is told.
- What is known: WINTERKORN's 11/27 pull (Dkt 1504 to 1514, 11/19 to 11/27) showed **no motion to extend the sales deadline**. Whether sales ended on 11/30 or an extension was filed 11/28 to 11/30 is **UNKNOWN**.
- Consequence: the Holman November application (due by 12/10) also sits on Verita. CourtListener has no Tricolor Ch.7 docket on record here, and its search API needs a token. No alternative source has been found yet.

## 5. OTTO-11 year-end readiness (11/30 row)

A page-reader fetched Point Predictive's pages 12/01:
- **Q2 2026 edition:** HTTP 200. Credit-washing alerts 1.7% of applications at the 2024 peak and 1.54% in 2025. Not verbatim (the page is mostly image data and was read through a summary). No H2 figure.
- **Q3 2026 edition** (`…/fraud-risk-intelligence-q3-2026`, "3rd Quarter 2026", "November 2026"): HTTP 200. Its credit-washing section measures **CFPB complaint narratives** (template share, word-for-word matches), March 2015 to July 2026. That is not an application rate. Auto fraud exposure is $10.4B for 2025, with a 2026 range of $10B to $12B.
- **Resources index:** HTTP 403 (not retried).

**Result:** no figure explicitly covering H2 2026 for applications. OTTO-11 stays STUCK on its literal terms. Next check: 12/31.

## 6. OTTO-31 search instrument (DAEDALUS sweep #6 ask) and the dated search of 12/01

**Instrument named for the 12/31 grade:**
1. EDGAR submissions for M&T Bank Corp (CIK 36270): every 8-K and any 10-Q/10-K in the window.
2. M&T press-release index `newsroom.mtb.com/press-releases`.
3. Wilmington Trust newsrooms `wilmingtontrust.com/newsroom` and `news.wilmingtontrust.com/press-releases`.
4. As a counter-instrument, EDGAR full-text search for "Wilmington Trust" with "corporate trust" in 8-Ks, to find new non-mortgage ABS deals naming it.

**Search of 12/01:**
- (1) M&T has filed nothing but a 13G/A since the 11/05 10-Q.
- (2) The five in-window titles (11/16 dividend, 11/18 conference, three community items) contain no exit language. Only titles and snippets were read.
- (3) The newest item on either Wilmington page is 10/26.
- (4) 45 hits. Example read: Nissan Auto Lease Trust 2026-C, agreement dated **11/24/2026**, names **"Wilmington Trust, National Association … as trustee (the 'Owner Trustee')"** (0001193125-26-474386, ex. 10.3).

**Result:** no formal exit statement found. Scope caveat (LESSONS row 13): owner-trustee work is a trust role, not ABS custody. So (4) shows the non-mortgage ABS trust franchise operating in November; it does not measure the custodial book. OTTO-31 held at 8%. The final search, with the same instrument, is due on 12/31.

## 7. Hertz (12/01 watch row)

EDGAR submissions for CIK 1657853 and 47129: no 8-K since the 11/05 10-Q (filings since then are 13G/A only). No HVF III amortization event and no petition through 12/01 18:31 ET. The watch continues through the December maturities; the credit read is LIQUID's.

## 8. Inbox items logged (WQ-622 combination watch)

- **Card 008 row 14:** "Subprime auto lenders tap ABS market ahead of 2027" (Auto Finance News 11/30, title only). Counterevidence in combo:funding-cost-by-issuer, with the two primaries in §2.
- **Card 037 row 11:** InnoFi $125M from Hudson Cove (title only). Counterevidence for OTTO-12 and the funding theme.
- **Cards 013 row 12 and 018 row 5:** Michigan suppliers. Dakkota cuts nearly 400 jobs at Detroit by 12/31 and 67 near Lansing; Autokiniton cuts 136 from 1/18, on reduced volume (iux24, secondary; the second item is a title only). LABOR owns the labor read. Logged under a new theme combo:supplier-volume for OTTO's parts-side watch.
- All other rows in cards 008, 013, 018 and 037 belong to other desks: no OTTO action.

### §4 addendum, 18:44 ET: alternative sources tried after Will asked for a way around the block
- **Not done, and not to be done:** evading the Cloudflare block (a different client string, a different address, a proxy, a headless browser or solving a challenge). That is the root rule, and it is evading a third party's access control. Told to Will.
- **N.D. Tex. bankruptcy court, Judge Larson's public daily hearing calendars** (txnb.uscourts.gov, `judges-info/hearing-dates/judge-larson-hearing-dates`): the calendars posted for 12/01, 12/02, 12/03 and 12/04 were read as text, and **none has an entry for 25-33487 or Tricolor**. Calendars for 11/24 to 11/30 and from 12/07 on are not linked. An extension can be granted by order without a hearing, so this does not settle the 11/30 outcome.
- **Web search:** CourtListener has no docket found for 25-33487. The Inforuptcy mirror shows a last filing of 06/30/2026, so it is stale. The press shows no report of an extension past 10/15 beyond the orders OTTO already read.
- **Routes left, all needing Will:** (a) Will opens the Verita docket in his own browser, which is human access, and saves the 11/26 to 12/10 list and any Holman or extension PDFs into `research/2026-12-01_sweep/manual/`; (b) PACER, which is paid and ask-first, at about $0.10 a page with the docket report capped at $3; (c) an email to Verita, which is the block page's own remedy.
