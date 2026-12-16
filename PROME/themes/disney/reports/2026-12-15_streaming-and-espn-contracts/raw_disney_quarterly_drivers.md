# Disney quarterly drivers, fiscal Q1 2025 to Q4 2026: Sports affiliate fees, streaming (SVOD / DTC), subscriber disclosure

Sub-reader raw file. Started 2026-12-15 22:39 ET (Bash `date`). Source: SEC EDGAR filing pages (The Walt Disney Company, CIK 1744489), read with WebFetch; 10-Q and 10-K MD&A text from Disney investor-relations PDF copies (s206.q4cdn.com) and an EDGAR mirror (boardroomalpha.com) where the EDGAR page was cut off. Status: COMPLETE for this pass, finished 2026-12-15 22:50 ET (Bash `date`).

Time-stamp correction: all reads took place between 22:39 and 22:50 ET by the Bash clock. Per-section access times written as "about 22:4x" or "about 22:5x" below were estimates typed during the work and run up to about 6 minutes late; the true window for every access in this file is 22:39-22:50 ET on 2026-12-15.

Key findings: (1) the Sports "fewer subscribers" drag was -7% to -8% on domestic ESPN affiliate fees through fiscal 2025, -4% (Q1 FY26) and -3% (Q2 FY26) on total Sports fees, and absent from the stated decomposition in Q3 and Q4 FY26 (full year FY26 -2%); Nielsen ESPN households 61 million (Sep 2025) to about 54 million (Sep 2026). (2) Disney+ and Hulu counts last reported for Q4 FY25 (Sep 27, 2025); ESPN+ last at Q3 FY25; announced in the Q3 FY25 10-Q. (3) Paid subscribers include wholesale (distributor-tier) subscribers. (4) From Q1 FY27 Disney stops disclosing SVOD operating income (Q4 FY26 release, filed 2026-11-17).

Caveat on quotes: WebFetch returns text through a summarizing model. Cells marked "quote" were requested verbatim from the page; treat any quote as checkable at the URL, not as a byte-exact copy.

## Earnings release index (8-K Item 2.02, exhibit 99.1), from the EDGAR 8-K browse page, accessed 2026-12-15 22:40 ET

| Fiscal quarter | Period | 8-K filing date | Accession | Exhibit 99.1 URL |
|---|---|---|---|---|
| Q1 FY25 | Oct-Dec 2024 | 2025-02-05 | 0001744489-25-000066 | https://www.sec.gov/Archives/edgar/data/1744489/000174448925000066/fy2025_q1xprxex991.htm |
| Q2 FY25 | Jan-Mar 2025 | 2025-05-07 | 0001744489-25-000096 | https://www.sec.gov/Archives/edgar/data/1744489/000174448925000096/fy2025_q2xprxex991.htm |
| Q3 FY25 | Apr-Jun 2025 | 2025-08-06 | 0001744489-25-000135 | https://www.sec.gov/Archives/edgar/data/1744489/000174448925000135/fy2025_q3xprxex991.htm |
| Q4 FY25 | Jul-Sep 2025 | 2025-11-13 | 0001744489-25-000154 | https://www.sec.gov/Archives/edgar/data/1744489/000174448925000154/fy2025_q4xprxex991.htm |
| Q1 FY26 | Oct-Dec 2025 | 2026-02-02 | 0001744489-26-000018 | https://www.sec.gov/Archives/edgar/data/1744489/000174448926000018/fy2026_q1xprxex991.htm |
| Q2 FY26 | Jan-Mar 2026 | 2026-05-06 | 0001744489-26-000036 | https://www.sec.gov/Archives/edgar/data/1744489/000174448926000036/fy2026_q2xprxex991.htm |
| Q3 FY26 | Apr-Jun 2026 | 2026-08-05 | 0001744489-26-000056 | https://www.sec.gov/Archives/edgar/data/1744489/000174448926000056/fy2026_q3xerxex991.htm |
| Q4 FY26 | Jul-Sep 2026 | 2026-11-17 | 0001744489-26-000065 | https://www.sec.gov/Archives/edgar/data/1744489/000174448926000065/fy2026_q4xerxex991.htm |
| Reporting change (Item 7.01) | from Q1 FY27 | 2026-11-17 | 0001744489-26-000067 | https://www.sec.gov/Archives/edgar/data/1744489/000174448926000067/fy2027_q1xreportingxchange.htm |

## Partial notes (fiscal 2025 releases), accessed 2026-12-15 22:41-22:43 ET

All dollar figures in millions unless stated. Source for every row = the exhibit 99.1 URL in the index table above for that quarter (filing date as listed).

### A. Sports segment (fiscal 2025)

| Quarter | Sports revenue (prior-year qtr) | Sports operating income (prior-year qtr) | Affiliate fee driver wording (quote) | Source |
|---|---|---|---|---|
| Q1 FY25 | $4,850 ($4,835) | $247 (loss $103) | Domestic ESPN: "Affiliate revenue was comparable to the prior-year quarter as effective rate increases were offset by fewer subscribers". International ESPN: "Lower affiliate revenue due to fewer subscribers". No percentage given. | Q1 FY25 ex 99.1, filed 2025-02-05, accessed 22:41 ET |
| Q2 FY25 | $4,534 ($4,312) | $687 ($778) | Domestic ESPN: "A modest increase in affiliate revenue reflecting higher effective rates, largely offset by fewer subscribers". ESPN+: "ESPN+ average monthly revenue per paid subscriber increased from $6.36 to 6.58 primarily due to increases in pricing..." Also "Sports operating income was adversely impacted by a write-off due to exiting the Venu joint venture". No percentage given. | Q2 FY25 ex 99.1, filed 2025-05-07, accessed 22:42 ET |
| Q3 FY25 | $4,308 ($4,558) | $1,037 ($802) | "Domestic ESPN operating income declined 7% versus the prior-year quarter"; "A decrease in affiliate revenue reflecting fewer subscribers, largely offset by higher effective rates". No percentage given. | Q3 FY25 ex 99.1, filed 2025-08-06, accessed 22:42 ET |
| Q4 FY25 | $3,980 ($3,914) | $911 ($929) | "Domestic ESPN operating income declined 3% vs. the prior-year quarter"; "Higher marketing costs due to the August 2025 launch of the ESPN direct-to-consumer service"; "An increase in subscription and affiliate revenue reflecting higher effective rates" partially offset by fewer subscribers (summarizer paraphrase of the offset clause; it also referenced a prior-year carriage suspension as comparison). International: higher affiliate revenue "due to an increase in effective rates", partially offset by fewer subscribers. No percentage given. | Q4 FY25 ex 99.1, filed 2025-11-13, accessed 22:43 ET |

### B. Entertainment Direct-to-Consumer (fiscal 2025)

| Quarter | DTC revenue (prior-year) | DTC operating income (prior-year) | Subscription driver wording (quote) | Source |
|---|---|---|---|---|
| Q1 FY25 | $6,072 ($5,546) | $293 (loss $138) | "Subscription revenue growth attributable to higher effective rates, reflecting increases in pricing"; "Higher subscriber-based fees for programming the Hulu Live TV service due to rate increases" | Q1 FY25 ex 99.1, filed 2025-02-05 |
| Q2 FY25 | $6,118 ($5,642) | $336 ($47) | "Subscription revenue growth attributable to higher effective rates, reflecting increases in pricing, and more subscribers,..." ; "An increase in advertising revenue due to growth in impressions, partially offset by lower rates" | Q2 FY25 ex 99.1, filed 2025-05-07 |
| Q3 FY25 | $6,176 ($5,805) | $346 (loss $19) | "Higher effective rates, reflecting increases in pricing"; "An increase in subscribers"; "The absence of Star India subscription revenue in the current quarter due to the Star India Transaction"; "Higher subscriber-based license fees attributable to more subscribers to bundles with third-party offerings"; "Lower marketing costs" | Q3 FY25 ex 99.1, filed 2025-08-06 |
| Q4 FY25 | $6,248 ($5,783) | $352 ($253) | "Higher effective rates, reflecting increases in pricing"; "An increase in subscribers"; "Higher marketing costs"; "Advertising revenue was comparable to the prior-year quarter as an increase in impressions was offset by lower rates". Guidance: "Operating margin of 10% for Entertainment DTC SVOD." and "Entertainment DTC SVOD operating income is a non-GAAP financial measure." | Q4 FY25 ex 99.1, filed 2025-11-13 |

No release in fiscal 2025 mentioned promotions or churn (per the page reads; SEARCH-NOT-FOUND, not VERIFIED absence).

### B2. Paid subscribers (millions) and average monthly revenue per paid subscriber, as disclosed in releases

Releases compare to the prior sequential quarter, not the prior-year quarter.

| Quarter end | Disney+ Domestic | Disney+ International (ex Hotstar) | Total Disney+ | Hulu SVOD Only | Hulu Live TV + SVOD | Total Hulu | ESPN+ | ARPU D+ Dom | ARPU D+ Intl | ARPU Hulu SVOD | ARPU Hulu Live | ARPU ESPN+ | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sep 28, 2024 (Q4 FY24, as restated in Q1 FY25 release incl. Southeast Asia) | 56.0 | 69.3 | UNKNOWN | 47.4 | 4.6 | UNKNOWN | 25.6 | $7.70 | $6.78 | $12.54 | $95.82 | $5.94 | Q1 FY25 ex 99.1 |
| Dec 28, 2024 (Q1 FY25) | 56.8 | 67.8 | UNKNOWN | 49.0 | 4.6 | UNKNOWN | 24.9 | $7.99 | $7.19 | $12.52 | $99.22 | $6.36 | Q1 FY25 ex 99.1, filed 2025-02-05 |
| Mar 29, 2025 (Q2 FY25) | 57.8 | 68.2 | 126.0 | 50.3 | 4.4 | UNKNOWN | 24.1 | $8.06 | $7.52 | $12.36 | $99.94 | $6.58 | Q2 FY25 ex 99.1, filed 2025-05-07 |
| Jun 28, 2025 (Q3 FY25) | 57.8 | 69.9 | 127.8 | 51.2 | 4.3 | 55.5 | 24.1 | $8.09 | $7.67 | $12.40 | $100.27 | $6.40 | Q3 FY25 ex 99.1, filed 2025-08-06 |
| Sep 27, 2025 (Q4 FY25) | 59.3 | 72.4 | 131.6 | 59.7 | 4.4 | 64.1 | not in table read (UNKNOWN) | $8.09 | $8.00 | $12.20 | $100.02 | UNKNOWN | Q4 FY25 ex 99.1, filed 2025-11-13 |

Q4 FY25 release text: "At the end of the quarter, 196 million Disney+ and Hulu subscriptions, an increase of 12.4 million vs. Q3 fiscal 2025"; "Domestic Disney+ average monthly revenue per paid subscriber was comparable to the prior sequential quarter as higher advertising revenue was offset by the impact of subscriber mix shifts." Hulu SVOD Only +8.5 million in one quarter (51.2 to 59.7, +17%): cause NOT read yet (see C, wholesale).

### D. Entertainment Linear Networks affiliate driver (fiscal 2025)

| Quarter | Wording (quote) | Percentage given? |
|---|---|---|
| Q1 FY25 | "A decrease in affiliate revenue attributable to fewer subscribers, partially offset by higher effective rates" | No |
| Q2 FY25 | "Affiliate revenue was comparable to the prior-year quarter as higher effective rates were offset by fewer subscribers" | No |
| Q3 FY25 | "Lower affiliate revenue attributable to fewer subscribers, partially offset by higher effective rates" (domestic Linear Networks revenue down 4%) | No |
| Q4 FY25 | "Lower affiliate revenue attributable to fewer subscribers, partially offset by higher effective rates" | No |


## Partial notes (fiscal 2026 releases and reporting-change exhibit), accessed 2026-12-15 about 22:41-22:43 ET (Bash clock read 22:41 after the last fetch; earlier "22:41-22:43" stamp on the FY25 block overstates by about two minutes, actual about 22:40-22:41 ET)

Format note: from Q1 FY26 Disney reports "Entertainment SVOD" (Disney+, Hulu SVOD, Disney+ Hotstar through November 14, 2024; "excluding Hulu Live TV and Fubo vMVPD services") in place of "Direct-to-Consumer". The quarterly SVOD revenue and operating income in releases are therefore NOT the same perimeter as the FY25 DTC line (DTC included Hulu Live TV). Prior-year SVOD figures quoted below are the release's own recast prior-year SVOD figures.

### A. Sports segment (fiscal 2026)

| Quarter | Sports revenue (prior-year) | Sports operating income (prior-year) | Subscription and affiliate fee wording (quote) | Source |
|---|---|---|---|---|
| Q1 FY26 | $4,909 ($4,850), +1% | $191 ($247), -23% | "A decrease in subscription and affiliate fees attributable to fewer subscribers," "the temporary suspension of carriage with an affiliate in the current quarter and the Star India Transaction," "partially offset by higher effective rates". Highlights: "Temporary suspension of YouTube TV carriage had an adverse impact to segment operating income of approximately $110 million". No percentage decomposition in the release. | Q1 FY26 ex 99.1, filed 2026-02-02 |
| Q2 FY26 | $4,609 ($4,534), +2% | $652 ($687), -5% | "An increase in subscription and affiliate fees due to higher effective rates and the NFL Transaction (refer to page 15)," "partially offset by fewer subscribers". "ESPN subscription and affiliate revenues grew 6% in the quarter compared to the prior-year quarter," "with the NFL transaction contributing 3%." "This growth was supported by our direct-to-consumer revenues." "ESPN is earlier in its monetization evolution, having launched the ESPN Unlimited plan last August." NFL Network: "In January 2026, ESPN acquired NFL Network and certain other media assets owned and controlled by NFL Enterprises LLC". | Q2 FY26 ex 99.1, filed 2026-05-06 |
| Q3 FY26 | $4,500 ($4,308), +4% | $858 ($1,037), -17% | "Sports segment subscription and affiliate fees increased 8% versus the prior-year quarter," "with the NFL transaction representing approximately 4%." "Growth in subscription and affiliate fees reflected increases of 5% from higher effective rates" "and 4% from the NFL Transaction." (No subscriber-decline percentage stated; 5 + 4 = 9 vs 8 total implies roughly -1% from other factors, INFERRED, not stated.) "Contributing to the lower-than-expected operating income were four-game sweeps in early rounds of the NBA Playoffs and the impact of a network carriage dispute." ESPN DTC: "We are encouraged that a growing number of subscribers are taking advantage of these options." "greater upsell to our trio bundle, which includes ESPN Unlimited." | Q3 FY26 ex 99.1, filed 2026-08-05 |
| Q4 FY26 (53-week quarter, ended Oct 3, 2026) | $4,614 ($3,980), +16% | $1,393 ($911), +53% | "Sports segment subscription and affiliate fee revenue increased 18% in the quarter to $3.4 billion" "from $2.9 billion in Q4 fiscal 2025, with advertising revenue growth of 20%." "We estimate that the 53rd week and NFL Transaction contributed 11% to segment revenue growth," "12% to subscription and affiliate fee revenue growth, and 9% to advertising revenue growth in the quarter." "Growth in subscription and affiliate fees was due to increases of 8% from the additional week of operations," "6% from higher effective rates and 4% from the NFL Transaction." (8 + 6 + 4 = 18 = total, so no separate subscriber-decline term appears in the decomposition, INFERRED.) "The decrease in marketing and sales costs was due to the comparison to marketing related to the launch of ESPN Unlimited" "in the prior-year quarter." "We also debuted RedZone at the US Open on ESPN Unlimited". Outlook items: "October / November – Lap prior year YouTube TV distribution dispute"; "October – Lap prior year Fubo Transaction (October 25, 2025)". | Q4 FY26 ex 99.1, filed 2026-11-17 |

Note on Fubo date: the Q1 FY26 release footnote says "On October 29, 2025, the Company and FuboTV Inc. (Fubo) ... combined certain Hulu Live TV assets with Fubo (the Fubo Transaction)"; the Q4 FY26 outlook says "October 25, 2025". Two dates in Disney's own releases (as returned by the page reader); UNKNOWN which is correct.

### B. Entertainment SVOD (fiscal 2026)

| Quarter | SVOD revenue (prior-year) | SVOD subscription fees (prior-year) | SVOD operating income (prior-year) | Driver wording (quote) | Source |
|---|---|---|---|---|---|
| Q1 FY26 | $5,346 ($4,816), +11% | $4,424 ($3,928), +13% | $450 ($261), +72%; margin 8.4% | "SVOD operating income increased $189 million to $450 million, resulting in SVOD operating margin of 8.4%". No subscriber, promotion or churn commentary in the release. | Q1 FY26 ex 99.1, filed 2026-02-02 |
| Q2 FY26 | $5,486 ($4,862), +13% | $4,708 (prior UNKNOWN from this read) | $582 ($310), +88% | "Higher subscription fees attributable to subscriber growth, an increase in effective rates and a favorable" "movement of major foreign currencies against the U.S. dollar"; "An increase in advertising revenue due to more impressions, partially offset by a decrease in rates". Churn only in risk factors: "bundling of our streaming services and impact on churn and subscriber additions". "revenue generated by our digital subscribers in Q2 more than offset secular declines in the linear subscriber universe." | Q2 FY26 ex 99.1, filed 2026-05-06 |
| Q3 FY26 | $5,532 ($4,972), +11% | $4,715 ($4,116), +15% | $712 ($329); margin 13% | "Growth in subscription fees was attributable to increases of 9% from more subscribers, 3% from higher effective rates" "and 1% from a favorable foreign exchange impact." "Higher advertising revenue was due to an increase of 8% from more impressions, partially offset by a decrease of 4% from lower rates." "we're pleased with the Q3 decline in Disney+ churn across our domestic and international services." "Entertainment SVOD operating margin was 13% in fiscal Q3, benefiting, in part, from the timing of marketing and programming spend." | Q3 FY26 ex 99.1, filed 2026-08-05 |
| Q4 FY26 (53 weeks) | $6,050 ($5,081), +19% | $5,127 ($4,201), +22% | $824 ($402); full-year SVOD margin 11.5% | "Growth in subscription fees was attributable to increases of 10% from more subscribers," "9% from the additional week of operations and 2% from higher effective rates." "Higher advertising revenue was due to increases of 8% from the additional week of operations and 6% from more impressions," "partially offset by a decrease of 6% from lower rates." "We believe our continued focus on product and technology will yield further benefits in engagement and churn over time." "In fiscal 2027 we expect to increase both content and marketing investment in support of our longer-term goals." | Q4 FY26 ex 99.1, filed 2026-11-17 |

Recast fiscal 2026 SVOD revenue by quarter (reporting-change exhibit 0001744489-26-000067, filed 2026-11-17): subscription fees $4,424 / $4,708 / $4,715 / $5,127 (FY26 $18,974); advertising $928 / $821 / $851 / $931 ($3,531); other ($6) / ($43) / ($34) / ($8) (($91)); total $5,346 / $5,486 / $5,532 / $6,050 ($22,414). Sports recast unchanged: revenue $4,909 / $4,609 / $4,500 / $4,614 ($18,632); operating income $191 / $652 / $858 / $1,393 ($3,094). Note: Q1 FY26 advertising 928 and other (6) here vs "SVOD advertising and other revenue 922" in the Q1 release: consistent (928 - 6 = 922).

### D. Entertainment linear networks affiliate driver (fiscal 2026)

| Quarter | Wording (quote) | Percentage given? |
|---|---|---|
| Q1 FY26 | Entertainment: "Higher subscription and affiliate fees due to an increase in effective rates, the Fubo Transaction and subscriber growth," "partially offset by a decrease from the Star India Transaction and the temporary suspension of carriage" (this is the Entertainment segment fee line, which from Q1 FY26 includes Fubo vMVPD subscribers, so "subscriber growth" is not a linear-network subscriber figure) | No |
| Q2 FY26 | No linear-network affiliate bullet in release. "As consumers shift from linear TV to streaming, we are managing through a monetization transition for these brands." | No |
| Q3 FY26 | No linear affiliate fee figures or subscriber declines in release (per page read). Entertainment fees rose partly from "the Fubo Transaction," which added 4% to subscription and affiliate fee growth (page reader's wording, not a verified verbatim quote). | No |
| Q4 FY26 | No linear subscriber-decline wording found (per page read). | No |

### E. Fiscal 2027 reporting change: SVOD operating income no longer disclosed

Quote, Q4 FY26 earnings release (exhibit 99.1, 8-K filed 2026-11-17, https://www.sec.gov/Archives/edgar/data/1744489/000174448926000065/fy2026_q4xerxex991.htm, accessed 2026-12-15 about 22:41 ET): "Beginning with the first fiscal quarter of 2027, which we expect to report in February," "we will update our disclosure as summarized below." ... "We no longer believe the supplemental disclosure of SVOD operating income reflects this segment focus and strategy." "Accordingly, we do not plan to continue providing this disclosure going forward."

Companion exhibit (8-K Item 7.01 filed 2026-11-17, https://www.sec.gov/Archives/edgar/data/1744489/000174448926000067/fy2027_q1xreportingxchange.htm): "Effective with the first quarter of fiscal 2027, the Company will report Entertainment segment revenues as follows:" "Subscription-video-on-demand (SVOD) services, primarily consisting of subscription fees and advertising"; "Content and IP, primarily consisting of content sales and consumer products"; "Linear networks and vMVPD services, primarily consisting of subscription and affiliate fees and advertising". "Effective with the first quarter of fiscal 2027, the Company will exclude equity income from Entertainment segment operating results." Merchandise Licensing and Publishing move from Experiences to Entertainment. So SVOD REVENUE (with subscription fees) continues; SVOD OPERATING INCOME stops. No Sports structure change.

## 10-Q MD&A percentage decompositions

Access note: the EDGAR 10-Q iXBRL pages (e.g. https://www.sec.gov/Archives/edgar/data/1744489/000174448925000067/dis-20241228.htm) are cut off by WebFetch at about 87,000 characters, inside the financial-statement notes, before the MD&A (UNREADABLE by this tool, not a site refusal). Workaround: Disney's investor-relations PDF copies on its q4cdn host, saved by WebFetch and text-extracted locally with pdfminer.

### Q3 FY26 10-Q (quarter ended June 27, 2026; EDGAR filing 0001744489-26-000057 filed 2026-08-05; text read from IR PDF https://s206.q4cdn.com/979796730/files/doc_financials/2026/q3/6cb3fe4e-d0ee-4bbf-84e5-17cc436ed37e.pdf, first page reads "FORM 10-Q ... For the quarterly period ended June 27, 2026"; accessed 2026-12-15 about 22:50 ET)

| Segment, period | Subscription and affiliate fees ($M, current vs prior) | Decomposition (verbatim quote) |
|---|---|---|
| Sports, quarter (Q3 FY26) | $3,142 vs $2,899, +8% | "Growth in subscription and affiliate fees reflected increases of 5% from higher effective rates and 4% from the NFL Transaction." (no subscriber term stated for the quarter) |
| Sports, nine months (Q1-Q3 FY26) | $9,376 vs $9,036, +4% | "Growth in subscription and affiliate fees reflected increases of 6% from higher effective rates and 2% from the NFL Transaction, partially offset by decreases of 3% from fewer subscribers and 1% from the temporary suspension of carriage with an affiliate in the current period." |
| Entertainment (whole segment: SVOD + linear networks + vMVPD), quarter | $7,545 vs $6,765, +12% | "Growth in subscription and affiliate fees was due to increases of 4% from the Fubo Transaction, 3% from higher effective rates, 3% from more subscribers and 1% from a favorable foreign exchange impact." |
| Entertainment, nine months | $22,596 vs $20,343, +11% | "Growth in subscription and affiliate fees was due to increases of 5% from the Fubo Transaction, 4% from higher effective rates, 2% from more subscribers and 1% from a favorable foreign exchange impact." |

D (linear subscriber decline): the FY26 10-Q MD&A reports Entertainment subscription and affiliate fees as ONE line (streaming + linear + vMVPD); the subscriber term is net "more subscribers", so a separate linear-network subscriber-decline percentage is NOT disclosed in this 10-Q (VERIFIED for the Q3 FY26 10-Q text by keyword search for "subscriber"; other quarters below).

Other Q3 FY26 10-Q facts: "Pursuant to an agreement entered into as part of the Fubo Transaction, the Company is the exclusive distributor of the Hulu Live TV service for five years (renewable for an additional five-year term by mutual agreement) and pays a wholesale fee to Fubo based on Fubo's cost to program Hulu Live TV." Remaining performance obligations: "$16 billion, primarily for IP to be made available in the future under existing agreements with merchandise and co-branding licensees and sponsors, wholesalers of SVOD streaming services, sports sublicensees and television station affiliates."

### Q2 FY26 10-Q (quarter ended March 28, 2026; EDGAR 0001744489-26-000037 filed 2026-05-06; text from IR PDF https://s206.q4cdn.com/979796730/files/doc_financials/2026/q2/69985470-844d-45f6-aaac-2176d5ec3ac4.pdf, cover reads "For the quarterly period ended March 28, 2026"; accessed 2026-12-15 about 22:46 ET)

| Segment, period | Subscription and affiliate fees ($M) | Decomposition (verbatim quote) |
|---|---|---|
| Sports, quarter (Q2 FY26) | $3,251 vs $3,080, +6% | "Growth in subscription and affiliate fees reflected increases of 6% from higher effective rates and 3% from the NFL Transaction, partially offset by a decrease of 3% from fewer subscribers." |
| Sports, six months (Q1-Q2 FY26) | $6,234 vs $6,137, +2% | "Growth in subscription and affiliate fees reflected increases of 6% from higher effective rates and 1% from the NFL Transaction, partially offset by decreases of 4% from fewer subscribers and 1% from the temporary suspension of carriage with an affiliate in the current period." |
| Entertainment (whole segment), quarter | $7,801 vs $6,858, +14% | "Growth in subscription and affiliate fees was due to increases of 5% from the Fubo Transaction, 5% from higher effective rates, 2% from a favorable foreign exchange impact and 2% from more subscribers." |
| Entertainment, six months | $15,051 vs $13,578, +11% | "Growth in subscription and affiliate fees was due to increases of 5% from higher effective rates, 5% from the Fubo Transaction, 1% from more subscribers and 1% from a favorable foreign exchange impact." |

Derived Q1 FY26 Sports subscription and affiliate fees (six months minus Q2, INFERRED arithmetic): $6,234 - $3,251 = $2,983 vs $6,137 - $3,080 = $3,057, about -2.4%. Q1 FY26 quarter decomposition itself: UNKNOWN (Q1 FY26 10-Q not read). The six-month "fewer subscribers" -4% with Q2 at -3% implies Q1 FY26 roughly -4% to -5% from fewer subscribers (INFERRED, weights approximate, not stated).

Q2 FY26 Entertainment equity income: "Income from equity investees decreased $16 million, to $108 million from $124 million, due to lower income from A+E attributable to decreases in advertising and affiliate revenues".

### Q3 FY25 10-Q (quarter ended June 28, 2025; EDGAR 0001744489-25-000136 filed 2025-08-06; text from IR PDF https://s206.q4cdn.com/979796730/files/doc_financials/2025/q3/4db885d8-aada-4fab-85c1-2553b1e79a87.pdf, cover reads "For the quarterly period ended June 28, 2025"; accessed 2026-12-15 about 22:46 ET). FY25 structure: Entertainment = Linear Networks / Direct-to-Consumer / Content Sales; Sports = ESPN domestic / international / Star India.

| Line, period | $M | Decomposition (verbatim quote) |
|---|---|---|
| Entertainment Linear Networks affiliate fees, quarter: domestic $1,416 vs $1,451 (-2%); international $134 vs $275 (-51%); total $1,550 vs $1,726 (-10%) | see left | "The decrease in domestic affiliate revenue was due to a decline of 9% from fewer subscribers, partially offset by an increase of 7% from higher effective rates. Lower international affiliate revenue was attributable to decreases of 39% from the Star India Transaction, 7% from lower effective rates and 3% from fewer subscribers." |
| Linear Networks affiliate fees, nine months: domestic $4,377 vs $4,437 (-1%); international $471 vs $814 (-42%) | see left | "The decrease in domestic affiliate revenue was due to a decline of 9% from fewer subscribers, partially offset by an increase of 7% from higher effective rates. Lower international affiliate revenue was attributable to decreases of 28% from the Star India Transaction, 8% from lower effective rates and 3% from fewer subscribers." |
| Direct-to-Consumer subscription fees, quarter: $5,215 vs $4,729 (+10%) | see left | "Growth in subscription fees reflected increases of 8% from higher effective rates attributable to increases in pricing and 4% from more subscribers, partially offset by decreases of 1% from the Star India Transaction and 1% from an unfavorable movement of the U.S. dollar against major currencies (Foreign Exchange Impact)." |
| DTC subscription fees, nine months: $15,495 vs $14,041 (+10%) | see left | "Growth in subscription fees reflected increases of 9% from higher effective rates attributable to increases in pricing and 4% from more subscribers, partially offset by decreases of 2% from an unfavorable Foreign Exchange Impact and 1% from the Star India Transaction." |
| Sports ESPN affiliate fees, quarter: domestic $2,214 vs $2,239 (-1%); international $270 vs $272 (-1%); Star India $0 vs $60; total $2,484 vs $2,571 (-3%) | see left | "Domestic ESPN affiliate revenue reflected a decrease of 8% from fewer subscribers, largely offset by an increase of 7% from higher effective rates. International ESPN affiliate revenue reflected an unfavorable Foreign Exchange Impact and fewer subscribers, largely offset by higher effective rates." |
| ESPN affiliate fees, nine months: domestic $6,951 vs $6,947; international $784 vs $783 | see left | "Domestic ESPN affiliate revenue was comparable to the prior-year period as an increase of 7% from higher effective rates was offset by a decrease of 7% from fewer subscribers. International ESPN affiliate revenue was comparable to the prior-year period as higher effective rates were offset by an unfavorable Foreign Exchange Impact and fewer subscribers." |
| Sports subscription fees (ESPN+), quarter: $415 vs $414 (Note 3) | see left | "Subscription fees were comparable to the prior-year quarter as an increase of 5% from higher effective rates was largely offset by a decrease of 4% from fewer subscribers." |
| Sports subscription fees (ESPN+), nine months | UNKNOWN $ | "The increase in subscription fees was due to an increase of 5% from higher effective rates, partially offset by a decrease of 3% from fewer subscribers." |

10-Q paid subscriber table, Q3 FY25 (June 28, 2025 / March 29, 2025 / June 29, 2024), millions: Disney+ Domestic 57.8 / 57.8 / 54.8; International Disney+ 69.9 / 68.2 / 66.0; Total Disney+ 127.8 / 126.0 / 120.8; Hulu SVOD Only 51.2 / 50.3 / 46.7; Hulu Live TV + SVOD 4.3 / 4.4 / 4.4; Total Hulu 55.5 / 54.7 / 51.1. Supplemental: Domestic standalone 53.1 / 54.7 / 60.6; Domestic (U.S.) multi-product 33.2 / 31.7 / 25.3; Domestic total 86.3 / 86.4 / 85.9; International 69.9 / 68.2 / 66.0; Total 156.2 / 154.6 / 151.9. "At June 28, 2025, there were 15.4 million and 17.8 million paid subscribers to two-service and three-service multi-product offerings, respectively."

## C. Paid subscriber definition (verbatim, Q3 FY25 10-Q, same source as above)

"Depending on the market, our services can be purchased on our websites or through third-party platforms/apps or are available via wholesale arrangements." "Paid subscribers reflect subscribers for which we recognized subscription revenue. Certain product offerings provide the option for an extra member to be added to an account (extra member add-on). These extra members are not counted as paid subscribers. Subscribers cease to be a paid subscriber as of their effective cancellation date or as a result of a failed payment method. Subscribers to multi-product offerings in the U.S. are counted as a paid subscriber for each of the Company's services included in the multi-product offering, and subscribers to Hulu Live TV + SVOD are counted as one paid subscriber for each of the Hulu Live TV + SVOD, Disney+ and ESPN+ services. Subscribers include those who receive an entitlement to a service through wholesale arrangements, including those for which the service is available to each subscriber of an existing content distribution tier. When we aggregate the total number of paid subscribers across our DTC streaming services, we refer to them as paid subscriptions." ARPU: "The average revenue per paid subscriber is net of discounts on offerings that carry more than one service. Revenue is allocated to each service based on the relative retail or wholesale price of each service on a standalone basis." "In general, wholesale arrangements have a lower average monthly revenue per paid subscriber than subscribers that we acquire directly or through third-party platforms."

Reading: distributor-provided subscribers (a distributor such as Charter including the app in a video tier) COUNT as paid subscribers ("available to each subscriber of an existing content distribution tier"). Charter is not named in the footnote; the Q3 FY25 release outlook ties the expected Q4 FY25 Hulu increase to the "expanded Charter deal" (page reader's quote fragment). Free trials: not addressed in the definition (SEARCH-NOT-FOUND); since the test is "recognized subscription revenue", a free-trial user would not meet it (INFERRED). Same core definition appears in Q1-Q4 FY25 releases (page reads, see above).

## B3. The statement announcing the end of subscriber and ARPU disclosure (verbatim)

Q3 FY25 10-Q (filed 2025-08-06), MD&A heading "PLANNED REPORTING CHANGES": "Since we began reporting the number of paid subscribers and average monthly revenue per paid subscriber, our DTC strategy and the DTC marketplace have evolved. Given this evolution, we plan to implement changes to our Entertainment and Sports financial disclosures. Among our planned changes, because we believe quarterly updates on the number of paid subscribers and average monthly revenue per paid subscriber have become less meaningful to evaluating the performance of our businesses, we will no longer report these metrics starting the first quarter of fiscal 2026 for Disney+ and Hulu and the fourth quarter of fiscal 2025 for ESPN+. We will also consolidate the lines of business in our Entertainment reporting, though will provide information on Entertainment Direct- to-Consumer profitability."

So: last Disney+ and Hulu counts = Q4 FY25 (Sep 27, 2025, release filed 2025-11-13); last ESPN+ count = Q3 FY25 (June 28, 2025: 24.1 million, ARPU $6.40). The Q3 FY25 earnings release (ex 99.1) did not carry this statement (page reader, SEARCH-NOT-FOUND); it is in the 10-Q filed the same day.

### FY26 10-K (fiscal year ended October 3, 2026, 53 weeks; text from IR PDF https://s206.q4cdn.com/979796730/files/content_files/q4-fy26-10k.pdf, cover reads "For the fiscal year ended October 3, 2026"; EDGAR accession not read; accessed 2026-12-15 about 22:47 ET)

| Segment, full year FY26 vs FY25 | Decomposition (verbatim quote) |
|---|---|
| Sports subscription and affiliate fees (+7% per the table read; $ figures garbled in extraction, UNKNOWN) | "Growth in subscription and affiliate fees was due to increases of 6% from higher effective rates, 3% from the NFL Transaction and 2% from the additional week of operations, partially offset by a decrease of 2% from fewer subscribers." |
| Entertainment subscription and affiliate fees (+13% per the table read) | "Growth in subscription and affiliate fees was attributable to increases of 5% from the Fubo Transaction, 4% from higher effective rates, 2% from more subscribers and 2% from the additional week of operations." |

Sports operating income FY26 $3,094 vs $2,882; Sports revenue $18,632 vs $17,672 (10-K table as extracted). The FY26 10-K text contains no "paid subscriber" definition (keyword search, VERIFIED for this PDF text).

### Q1 FY25, Q2 FY25 and Q1 FY26 10-Q MD&A, read via a third-party EDGAR mirror (boardroomalpha.com; MIRROR, not the SEC page; quotes arrive as fragments joined by the page reader; verify at EDGAR before citing)

Q1 FY25 10-Q (quarter ended Dec 28, 2024; EDGAR 0001744489-25-000067 filed 2025-02-05; mirror https://www.boardroomalpha.com/sec/dis-10-q-2025-02-05-0001744489-25-000067 read at offset 100000; accessed 2026-12-15 about 22:50 ET):

| Line | $M current vs prior | Decomposition (quote fragments) |
|---|---|---|
| Linear Networks domestic affiliate | $1,454 vs $1,480, -2% | "The decrease in domestic affiliate revenue was due to a decline of 8% from fewer subscribers," partially offset by "an increase of 7% from higher effective rates." |
| Linear Networks international affiliate | $201 vs $286, -30% | "Lower international affiliate revenue was due to declines of 14% from Star India, 8% from lower effective rates," and "5% from fewer subscribers and 2% from an unfavorable Foreign Exchange Impact." |
| DTC subscription fees | $5,065 vs $4,507, +12% | "Growth in subscription fees reflected increases of 9% from higher rates attributable to increases in pricing" and "6% from more subscribers, partially offset by a decrease of 2% from an unfavorable Foreign Exchange Impact." |
| Domestic ESPN affiliate | $2,345 vs $2,339, flat | "Domestic ESPN affiliate revenue was comparable to the prior-year quarter," ... "an increase of 7% from higher effective rates was offset by a decrease of 7% from fewer subscribers." |
| International ESPN affiliate | $254 vs $265, -4% | "The decrease in international ESPN affiliate revenue was attributable to an unfavorable Foreign Exchange Impact" and, "to a lesser extent, fewer subscribers, largely offset by higher effective rates." |
| Sports subscription fees (ESPN+) | $427 vs $415, +3% | "Subscription fees increased $12 million, to $427 million from $415 million, due to higher rates." |

Q1 FY25 supplemental paid subscribers (millions; Dec 28, 2024 / Sep 28, 2024 / Dec 30, 2023): Domestic standalone 57.0 / 59.6 / 53.8; Domestic multi-product 29.6 / 27.1 / 23.7; Domestic total 86.6 / 86.7 / 77.5; International 67.8 / 69.3 / 68.8; Total 154.4 / 156.0 / 146.3. Dec 28, 2024: 10.5 million two-service and 19.1 million three-service multi-product subscribers.

Q2 FY25 10-Q (quarter ended Mar 29, 2025; EDGAR 0001744489-25-000098 filed 2025-05-07; mirror https://www.boardroomalpha.com/sec/dis-10-q-2025-05-07-0001744489-25-000098 at offset 100000; accessed about 22:50 ET):

| Line | $M current vs prior | Decomposition (quote fragments; unquoted text is the page reader's paraphrase) |
|---|---|---|
| Linear Networks domestic affiliate | $1,507 vs $1,506, flat | "Domestic affiliate revenue was comparable to the prior-year quarter as an increase of 9% from higher effective rates" ... "a decline of 8% from fewer subscribers." |
| Linear Networks international affiliate | $136 vs $253, -46% | "Lower international affiliate revenue was due to decreases of 31% from the Star India Transaction," plus 9% from lower effective rates and 4% from fewer subscribers (paraphrase). |
| DTC subscription fees | $5,215 vs $4,805, +9% | "Growth in subscription fees reflected increases of 9% from higher effective rates attributable to increases in pricing" and "3% from more subscribers, partially offset by decreases of 2% from an unfavorable Foreign Exchange Impact" and "1% from the Star India Transaction." |
| Domestic ESPN affiliate | $2,392 vs $2,369, +1% | "The increase in domestic ESPN affiliate revenue reflected an increase of 8% from higher effective rates," offset by a 7% decrease from fewer subscribers (paraphrase). |
| International ESPN affiliate | $260 vs $246, +6% | "The increase in international ESPN affiliate revenue was attributable to higher effective rates," partially offset by FX and fewer subscribers (paraphrase). |
| Sports subscription fees (ESPN+) | $428 vs $417, +3% | "The increase in subscription fees was due to an increase of 5% from higher effective rates," partially offset by a 2% decrease from fewer subscribers (paraphrase). |

Q1 FY26 10-Q (quarter ended Dec 27, 2025; EDGAR 0001744489-26-000019 filed 2026-02-02; mirror https://www.boardroomalpha.com/sec/dis-10-q-2026-02-02-0001744489-26-000019, first 100,000 characters; accessed about 22:49 ET):

| Segment | Decomposition (quote fragments) |
|---|---|
| Sports subscription and affiliate fees (about $2,983 vs $3,057, -2%, derived above) | "Lower subscription and affiliate fees reflected decreases of 4% from fewer subscribers," "3% from the temporary suspension of carriage with an affiliate in the current quarter" "and 1% from the Star India Transaction, partially offset by an increase of 6% from higher effective rates." |
| Entertainment subscription and affiliate fees (whole segment) | "Growth in subscription and affiliate fees was due to increases of 4% from higher effective rates," "4% from the Fubo Transaction and 1% from more subscribers, partially offset by decreases of 1%" [from the Star India Transaction and] "1% from the temporary suspension of carriage with an affiliate in the current quarter." |


### FY25 10-K (fiscal year ended Sep 27, 2025; EDGAR 0001744489-25-000155 filed 2025-11-13). Main document https://www.sec.gov/Archives/edgar/data/1744489/000174448925000155/dis-20250927.htm (first 100,000 characters, accessed about 22:52 ET) and MD&A via mirror https://www.boardroomalpha.com/sec/dis-10-k-2025-11-13-0001744489-25-000155 (offsets 100000 and 200000, accessed about 22:51 ET)

| Line, FY25 vs FY24 | $M | Decomposition (quote fragments; unquoted = page reader paraphrase) |
|---|---|---|
| Linear Networks domestic affiliate | $5,744 vs $5,826, -1% | "The decrease in domestic affiliate revenue was due to a decline of 9% from fewer subscribers," partially offset by "an increase of 7% from higher effective rates." |
| Linear Networks international affiliate | $604 vs $1,046, -42% | "Lower international affiliate revenue was attributable to decreases of 29% from the Star India Transaction," plus 9% lower effective rates and 4% fewer subscribers. |
| DTC subscription fees | $20,772 vs $18,796, +11% | "Growth in subscription fees was due to increases of 8% attributable to higher effective rates reflecting increases in pricing." plus 4% from more subscribers, offset by FX and Star India 1% each. |
| Domestic ESPN affiliate and subscription fees | $10,837 vs $10,781, +1% | "Domestic ESPN affiliate and subscription fees were comparable to the prior year." ... "an increase of 7% from higher effective rates was offset by a decrease of 7% from fewer subscribers." |
| International ESPN affiliate | $1,076 vs $1,049, +3% | "International ESPN affiliate fees reflected higher effective rates," ... "partially offset by decreases from an unfavorable Foreign Exchange Impact and fewer subscribers." |

FY25 10-K definitions (mirror, offset 200000): "Paid subscribers for Entertainment DTC services reflect subscribers for which we recognized subscription revenue." "Subscribers include those who receive an entitlement to a service through wholesale arrangements" ... "the service is available to each subscriber of an existing content distribution tier." "Subscribers to bundled offerings in the U.S. are counted as a paid subscriber for each of the Company's services". Free trials not addressed. 43.7 million Disney+/Hulu bundle subscribers at Sep 27, 2025 (page reader, footnote 2).
FY25 10-K on ESPN DTC: "ESPN offers a U.S. subscription-based DTC service with two plans:" "ESPN Select and ESPN Unlimited, which started in August 2025." "ESPN Select, previously the ESPN+ service through August 2025,"

Derived Q4 FY25 quarter dollars (FY25 10-K minus Q3 FY25 10-Q nine months; INFERRED arithmetic): Linear Networks domestic affiliate $1,367 vs $1,389 (about -1.6%); DTC subscription fees $5,277 vs $4,755 (about +11%). Q4 FY25 quarter percentage decomposition: UNKNOWN (10-K gives full year only; the Q4 FY25 release gives wording without percentages).

### Linear channel subscriber estimates from 10-K Item 1 (Nielsen)

| Channel | Sep 2025 (FY25 10-K, EDGAR, table) | Sep 2026 (FY26 10-K, IR PDF) | Change |
|---|---|---|---|
| ESPN | 61 million | "approximately 54 million" | about -11% (INFERRED) |
| ESPN2 | 61 million | "approximately 54 million" (sentence: "The number of subscribers for each of ESPN and ESPN2 is approximately 54 million (based on Nielsen Media Research estimates as of September 2026).") | about -11% |
| Disney Channel / Freeform / FX / National Geographic | 61 / 51 / 62 / 61 million | "The number of subscribers for each of our significant domestic branded channels is approximately 54 million (based on Nielsen Media Research estimates as of September 2026)." | about -11% for Disney Channel, FX, Nat Geo (INFERRED; FY26 gives one rounded figure, not per channel) |

FY25 footnote: "Based on Nielsen Media Research estimates as of September 2025." "Estimates include traditional MVPD and vMPVD subscriber counts." Caution: the 61 to 54 million step is larger than the 7-9% "fewer subscribers" in the affiliate decompositions; a Nielsen method or YouTube TV dispute timing effect cannot be excluded (UNKNOWN; not checked).

## Consolidated quarterly view (the core table)

Basis warning: FY25 rows decompose DOMESTIC ESPN AFFILIATE fees (MVPD, excludes ESPN+ subscription fees, which are a separate line); FY26 rows decompose TOTAL SPORTS "subscription and affiliate fees" (MVPD + ESPN DTC + international + NFL Network). The two are not like-for-like. Sources and access times as in the sections above.

| Quarter | Sports / ESPN fee change | "Fewer subscribers" | "Higher effective rates" | Other terms | Entertainment linear domestic affiliate: fewer subs / rates | DTC or SVOD subscription fees: more subs / rates | D+ Dom subs (M) | D+ Intl subs (M) | Hulu total subs (M) | ESPN+ subs (M) |
|---|---|---|---|---|---|---|---|---|---|---|
| Q1 FY25 | Domestic ESPN affiliate $2,345 vs $2,339, flat | -7% | +7% | ESPN+ fees +3% "due to higher rates" | -8% / +7% | DTC +6% / +9% (FX -2%) | 56.8 | 67.8 | 53.6 (49.0 + 4.6, sum INFERRED) | 24.9 |
| Q2 FY25 | Domestic ESPN affiliate $2,392 vs $2,369, +1% | -7% | +8% | ESPN+ fees: -2% subs, +5% rates | -8% / +9% | DTC +3% / +9% (FX -2%, Star India -1%) | 57.8 | 68.2 | 54.7 | 24.1 |
| Q3 FY25 | Domestic ESPN affiliate $2,214 vs $2,239, -1% | -8% | +7% | ESPN+ fees: -4% subs, +5% rates | -9% / +7% | DTC +4% / +8% (Star India -1%, FX -1%) | 57.8 | 69.9 | 55.5 | 24.1 (last ESPN+ count) |
| Q4 FY25 | Release wording only: higher effective rates, partially offset by fewer subscribers | UNKNOWN (FY25 full year domestic ESPN: -7%) | UNKNOWN (FY25: +7%) | ESPN DTC launched August 2025 | UNKNOWN (FY25: -9% / +7%) | UNKNOWN (FY25: +4% / +8%) | 59.3 (last) | 72.4 (last) | 64.1 (last; Hulu SVOD Only +8.5M q/q, Charter tied) | not reported |
| Q1 FY26 | Sports total, about $2,983 vs $3,057, about -2% | -4% | +6% | -3% carriage suspension (YouTube TV; about $110M operating income hit), -1% Star India | Not disclosed (Entertainment combined: +1% more subs, +4% rates, +4% Fubo) | SVOD fees +13%; no decomposition in release | not reported | not reported | not reported | not reported |
| Q2 FY26 | Sports total $3,251 vs $3,080, +6% | -3% | +6% | +3% NFL Transaction (NFL Network acquired January 2026) | Not disclosed (Entertainment combined: +2% more subs, +5% rates, +5% Fubo, +2% FX) | SVOD: "subscriber growth, an increase in effective rates and a favorable" FX (no %) | n/r | n/r | n/r | n/r |
| Q3 FY26 | Sports total $3,142 vs $2,899, +8% | not stated (no term) | +5% | +4% NFL Transaction | Not disclosed (Entertainment combined: +3% more subs, +3% rates, +4% Fubo, +1% FX) | SVOD fees +15%: +9% more subs, +3% rates, +1% FX | n/r | n/r | n/r | n/r |
| Q4 FY26 (53 weeks) | Sports total about $3.4B vs $2.9B, +18% | not stated (no term; 8 + 6 + 4 = 18) | +6% | +8% extra week, +4% NFL Transaction | Not disclosed | SVOD fees +22%: +10% more subs, +9% extra week, +2% rates | n/r | n/r | n/r | n/r |
| FY26 full year (10-K) | Sports total, +7% | -2% | +6% | +3% NFL, +2% extra week | Not disclosed (Entertainment combined: +2% more subs, +4% rates, +5% Fubo, +2% extra week) | n/a | | | | |

Reading of the table (INFERRED, for the parent reader): the Sports "fewer subscribers" drag ran -7% to -8% on the domestic ESPN affiliate base through FY25, was -4% and -3% on the broader Sports base in Q1 and Q2 FY26, and vanished from the stated decomposition in Q3 and Q4 FY26 (full year -2%), while Nielsen's ESPN household estimate fell from 61 million (Sep 2025) to about 54 million (Sep 2026). Disney's fee base from Q1 FY26 includes ESPN DTC subscription revenue, so DTC sign-ups can offset linear losses inside the "subscribers" term; the filings do not split the two (UNKNOWN). Streaming price contribution shrank from +8% to +9% (FY25 DTC) to +3% and +2% (Q3, Q4 FY26 SVOD), with volume (+9%, +10% more subscribers) carrying growth, while disclosed advertising rates fell (-4% Q3 FY26, -6% Q4 FY26).

## Gaps (UNKNOWN)

- Q4 FY25 quarter-level percentage decomposition (only full-year in 10-K).
- Q1 FY26 10-Q text beyond 100,000 characters on the mirror (SVOD-level decomposition, if any) not read.
- Separate linear-network subscriber-decline percentage for any FY26 quarter: not disclosed in releases or 10-Q/10-K text read (Entertainment fees reported as one line). VERIFIED absent in Q2 and Q3 FY26 10-Q and FY26 10-K text by keyword search; Q1 FY26 not fully read.
- International Disney+ "excluding Disney+ Hotstar": from Q1 FY25 Hotstar was no longer presented ("Disney+ Hotstar is no longer presented as this business was included in the Star India Transaction."); International Disney+ figures in this file are therefore ex-Hotstar, with Southeast Asia moved in.
- Fubo transaction date: Disney's own documents read tonight say October 29, 2025 (Q1 FY26 release) and October 25, 2025 (Q4 FY26 outlook). Unresolved.
- Hulu Live TV counting after the Fubo transaction (whether Hulu Live TV subscribers still count as Hulu subscribers): moot after subscriber reporting ended; not read.

## Sites that stopped me

None. No CAPTCHA, challenge, block page, pay-per-crawl gateway or HTTP refusal was met. Every site used answered: sec.gov (EDGAR browse pages, filing indexes, exhibits, 10-K), s206.q4cdn.com (Disney investor-relations PDFs), investors.thewaltdisneycompany.com, boardroomalpha.com (EDGAR mirror), bullfincher.io (index page only, no filing text). Not a stop but a tool limit: WebFetch cuts EDGAR 10-Q iXBRL pages at about 87,000 characters, before the MD&A. No SEC API (data.sec.gov / efts) was called; no excluded site was tried; no sign-ins; no Quartr.

Finished 2026-12-15 22:50 ET (Bash `date`).
