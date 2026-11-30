# Union County Savings Bank (Elizabeth, NJ): why its margin is negative, and which banks show United Fidelity's signature at 9/30/2026
**Date:** 2026-11-30 (written from about 01:42 ET, `date`) | **Mode:** Thesis | **Confidence:** High on filing cells and the order text; Medium on the screen criteria (fitted to one case); INFERRED arithmetic labelled.
**Commission:** PROME, Will's approval of option 7 (PROME's chat 2026-11-30 01:08 ET, verbatim "Options 1 through 11 approved."). Session DEWEY, Claude Code, $0, public free sources, client string `research-bot/1.0`. Method: `output/2026-11-30_self-lending-test-method.md`. **Interpretation belongs to REGINALD.** Every bank named here is named because a public filing put it on a screen; a screen hit is not an accusation and proves no distress.
**Tags:** VERIFIED (read at the record) · INFERRED · SEARCH-NOT-FOUND (a statement about my search) · UNKNOWN.

## Key finding
**Union County Savings Bank shows none of the tells that made United Fidelity worth the property work, so I stopped at step 0.** Its negative margin has a different cause: about $1.1B of long, low-yield U.S. agency bonds (VERIFIED: $801.1M in the 5-to-15-year bucket at 9/30/2026) funded by certificates of deposit and $150M of repurchase borrowing that now cost more than the bonds pay. Its loans are small (24% of assets) and clean (nonaccrual $3.7M, 1.1% of loans; no venture stakes; insider loans $1.5M). **New to our record:** the bank has been under New Jersey consent orders since 11/30/2022, amended and restated with the FDIC on 2/17/2026, on funds management, liquidity, capital planning, interest-rate risk and earnings (VERIFIED at the order text). **On the wider screen, no other bank shows more than one of the three United Fidelity tells at 9/30/2026.**

## 1. Who it is (step 0, identity)
| Item | Value | Source |
|---|---|---|
| FDIC certificate | **12013** (confirmed) | FDIC institutions API, index 2026-11-27, read 01:33 ET |
| Charter | State-chartered savings institution (class SI), New Jersey; FDIC is the federal supervisor; established 10/01/1883; 4 offices | same |
| Ownership | **Mutual** (MUTUAL = 1): owned by its depositors, no stockholders; no holding company on file; governed by a board of trustees | same; order text ("board of trustees") |
| Size 9/30/2026 | Assets $1,410.9M; deposits $1,328.2M | FDIC financials |

## 2. Why the margin is negative (FDIC financials, cert 12013, read 2026-11-30 01:34 ET; raw `research/2026-11-30_union-county/fdic/`)
| Quarter end | Assets $M | Securities, fair value | Unrealized loss, pre-tax | Loans | Time deposits % of deposits | Brokered % | Repo and fed funds | GAAP equity | Tier 1 capital | Leverage % | Margin, quarter % | Earning-asset yield / funding cost, quarter % | Net income YTD | Nonaccrual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12/2021 | 1,912.0 | 1,530.5 (80% of assets) | 38.7 | 90.1 | 75.7 | 0.0 | 0 | 261.3 | 263.2 | 13.87 | 1.06 | 1.62 / 0.56 | 7.4 | 0.4 |
| 12/2022 | 1,548.3 | 1,140.2 | 272.1 | 151.1 | 73.9 | 4.8 | 0 | −28.6 | 204.3 | 11.31 | 1.18 | 2.74 / 1.56 | −59.3 | 1.8 |
| 12/2023 | 1,425.5 | 1,117.6 | 259.1 | 220.4 | 79.5 | 6.6 | 0 | −29.8 | 191.5 | 11.28 | **−0.43** | 3.45 / 3.89 | −12.5 | 0.4 |
| 6/2024 | 1,458.1 | 1,062.4 | 264.1 | 254.6 | 80.6 | 7.7 | 0 | −45.7 | 177.9 | 10.38 | −0.80 | 3.58 / 4.38 | −13.6 | 0.7 |
| 12/2024 | 1,617.2 | 1,105.5 | 257.4 | 273.8 | 80.5 | 7.8 | 150.0 | −52.4 | 163.4 | 8.70 | −0.79 | 3.21 / 3.99 | −28.1 | 1.0 |
| 6/2025 | 1,515.2 | 1,054.8 | 216.2 | 285.4 | 81.0 | 7.9 | 150.0 | −25.5 | 151.4 | 8.63 | −0.43 | 3.32 / 3.76 | −12.0 | 1.6 |
| 9/2025 | 1,504.3 | 1,053.4 | 194.7 | 291.1 | 81.4 | 8.1 | 150.0 | −9.3 | 146.3 | 8.54 | −0.41 | 3.26 / 3.68 | −17.1 | 1.9 |
| 12/2025 | 1,502.6 | 1,051.4 | 187.3 | 280.8 | 81.6 | 8.0 | 150.0 | −7.0 | 141.3 | 8.32 | −0.40 | 3.18 / 3.58 | −22.1 | 1.6 |
| 3/2026 | 1,490.1 | 1,045.0 | 194.3 | 302.0 | 80.2 | 7.9 | 155.0 | −17.1 | 136.1 | 8.10 | −0.41 | 3.04 / 3.45 | −5.1 | 2.5 |
| 6/2026 | 1,478.9 | 1,030.5 | 196.0 | 308.6 | 79.4 | 9.1 | 150.0 | −23.5 | 129.3 | 7.71 | −0.32 | 3.16 / 3.48 | −10.8 | 2.8 |
| **9/2026** | **1,410.9** | **890.0 (63%)** | **234.4** | **343.0 (24%)** | 79.0 | 8.8 | 150.0 | **−69.9** | **120.6** | **7.27** | **−0.35** | 3.31 / 3.66 | **−20.6** | 3.7 |

Fields: ASSET, SC, SCAA+SCHA less SCAF+SCHF, LNLSGR, NTRTIME/DEP, BRO/DEP, FREPP, EQ, RBCT1J, RBC1AAJ, NIMYQ, INTINCYQ/INTEXPYQ, NETINC, NALNLS. Year-to-date margin 9/30/2026: **−0.36%** (NIMY). Full 2018–2026 series: `research/2026-11-30_union-county/out/ucsb-trend.tsv` (13 quarters shown; 35 pulled).

**Reading (VERIFIED cells; the causal sentence is INFERRED):**
- **Balance sheet:** a bond book, not a loan book. Securities were 80% of assets at 12/2021 and 63% at 9/30/2026; $820.2M is U.S. agency non-mortgage debt, $801.1M of it with 5 to 15 years left; mortgage-backed $18.5M; no municipals, no Treasuries.
- **The 2022 turn:** in Q1 2022 the whole held-to-maturity book ($1,503.3M at 12/2021) was reclassified as available-for-sale (SCHA to 0), so its market loss runs through GAAP equity. 2022 also carried $28.6M of realized securities losses and a $59.3M net loss.
- **Funding:** deposits are 79% certificates of deposit; estimated insured $1,116.8M (84%), uninsured $212.1M; brokered $116.2M (8.8%, all insured); deposits gathered through listing services $22.2M; repurchase agreements and fed funds bought $150.0M, flat since 12/2024; no Federal Home Loan Bank advances reported. $680.3M of securities are pledged.
- **The margin:** in the nine months to 9/30/2026, interest income $34.5M against interest expense $38.4M (deposits $32.6M). Securities income $18.4M on about $1.2B of book is roughly 2.1% a year; deposits cost roughly 3.2% a year; the repo line roughly 5% (all three INFERRED from year-to-date cells and average balances). **So the margin is negative because long bonds bought at low yields are funded by certificates that repriced to market rates.**
- **Credit:** none of note. Loans $343.0M at 9/30: 1-to-4 family $187.7M, nonfarm commercial $118.8M (up from $7.6M at 12/2021), multifamily $18.3M (5.3%), construction $4.8M, business $10.2M. Nonaccrual $3.7M ($3.5M of it 1-to-4 family); 30 to 89 days late $0.5M; 90+ $0; foreclosed property $0; allowance $2.3M.
- **Ventures and insiders:** real-estate ventures $0; unconsolidated subsidiaries $0; loans to insiders $1.5M (1.2% of tier 1).
- **Capital:** tier 1 fell from $263.2M (12/2021) to $120.6M (9/30/2026). That $142.6M equals the sum of net losses 2022 through 9/2026 ($59.3M + $12.5M + $28.1M + $22.1M + $20.6M). The regulatory ratios exclude the bond market loss (accumulated other comprehensive income); GAAP equity includes it: −$69.9M. Leverage 7.27%, total capital 15.68% (well capitalized on both). Total capital fell from 22.08% to 15.79% in Q2 2026; the cause was not read.
- **Q3 2026:** amortized cost of securities fell $102.1M with a $4.4M realized loss, loans rose $34.4M, deposits fell $21.7M, and the unrealized loss still widened from $196.0M to $234.4M. Consistent with a loss-taking bond sale funding loans (INFERRED).

## 3. Enforcement (public record)
| Date | Action | Stated subject | Source |
|---|---|---|---|
| 2022-11-30 | NJ Department of Banking and Insurance consent order | Management supervision, board oversight, internal controls, interest-rate sensitivity, earnings | NJ DOBI depository enforcement page, read 01:36 ET [PRIMARY] |
| 2024-05-29 | NJ DOBI consent order | Liquidity and funds management | same |
| 2026-02-17 | **Amended and restated consent order**, consolidating the two; signed by the Acting Commissioner and ten trustees | Board supervision; a funds management plan with a contingency funding plan, fixing liquidity deficiencies named in the **June 30, 2025 report of examination issued jointly by the FDIC and NJ DOBI**; breach of plan limits reported within 5 business days; strategic plan to "reduce interest rate risk exposure and improve profitability"; profit plan reviewed monthly; capital plan fixing "capital monitoring triggers and early warning indicators"; quarterly progress reports | Order PDF `nj.gov/dobi/division_banking/depositories/enforcement/UCSB2026.pdf`, all 6 pages read (scanned; rendered and read page by page) [PRIMARY]. Copy: `research/2026-11-30_union-county/raw/UCSB2026.pdf` |
| Feb 2026 | FDIC lists an "Amended and Restated Consent Order: Union County Savings Bank, Elizabeth, New Jersey" | Text not read | FDIC press release "FDIC Publishes Enforcement Orders for February 2026", 2026-03-27, govdelivery copy [PRIMARY listing] |

The order says nothing about insiders, affiliates, related parties, concentrations or credit quality. No order or prompt corrective action directive dated after 2/17/2026 was found (SEARCH-NOT-FOUND: one web search; the FDIC orders database is unreachable from this box, a TLS chain error on 11/11 and 11/27, not re-tried). NJ DOBI's rescinded-actions list does not include this bank (search summary, not read).

## 4. Does it show United Fidelity's tells? No. Stop at step 0.
| Tell (method note, ranked) | United Fidelity 9/30/2026 | Union County 9/30/2026 |
|---|---|---|
| 1. Real-estate venture stakes against capital | 257% | **0%** |
| 2. Multifamily or construction lending above 300% of capital, grown fast on brokered money | Multifamily 89% of loans, 678% of capital (with construction); brokered 18.7%, from $25.5M to $1,998.3M in two years | **Multifamily plus construction $23.1M, about 19% of total capital; brokered 8.8%, flat near $110–120M since 2024** |
| 3. Owner or regulator document describing a develop-own-finance model | Offering circular; OCC CRA evaluation | **None found.** A mutual files no offering documents; the order is about liquidity, rates and earnings |
| 4. Nonaccrual jump with no prior past-dues; tiny allowance | $0.121M to $2,143.2M; allowance $6.3M | **$2.8M to $3.7M**; mostly home loans |
| Negative margin (not a tell on its own) | −0.65% year to date | −0.36% year to date |

**This is a different thing altogether:** a 2022–23 rate-loss shape, under supervision for four years. No related-party question arises from the public record, so I did not open step 1, 2 or 3. That is the complete answer for this bank.

**Brief check:** at 9/30/2026 only four insured banks report a negative year-to-date margin (NIMY): United Fidelity (−0.65%), Union County (−0.36%) and two of about $40M (Credit First National Association, OH, and Private Bank & Trust, GA). None between $100M and $1B. The brief's premise holds (`research/2026-11-30_union-county/fdic/pop-20260930.json.gz`).

## 5. The wider screen: United Fidelity's step-0 signature at 9/30/2026
**Script:** `research/2026-11-30_union-county/signature_screen.py` on the 11/27 population files plus two supplementary pulls (NIMY, guaranteed nonaccrual). Universe as on 11/27: insured banks, not OI/NC, loans at least 10% of assets. Thresholds were set knowing United Fidelity's values. **The screen is fitted to one case: it must find United Fidelity, and that is no evidence it can find anything else.**
- **S1, silent nonaccrual:** nonaccrual at least 2% of loans, up at least 1 point of loans in Q3, and the Q3 rise at least 4 times the accruing loans 30+ days late at 6/30. The Call Report does not split nonaccrual by days late; this asks whether the new nonaccrual could have come from loans already late.
- **S2, venture book:** real-estate ventures plus unconsolidated subsidiaries at least 25% of total capital.
- **S3, concentrated and brokered:** multifamily plus construction at least 300% of total capital, and brokered at least 15% of deposits.

**Result: 32 banks show at least one tell. Only United Fidelity shows two or three (it shows all three).** Full table: `research/2026-11-30_union-county/out/signature-20260930.tsv`.

| Rank | Bank (cert), assets $M | Tells | What it shares, and what it lacks | Caveat |
|---|---|---|---|---|
| ref | United Fidelity (29566), 5,915.5 | S1 S2 S3 | Nonaccrual 0.47% to 70.57%; ventures 257%; multifamily and construction 678% of capital; brokered 18.7% | Closed 11/27 |
| 1 | Locus Bank (58658, VA), 371.3 | S1, plus half of S3 | Nonaccrual 0.62% to 6.57% ($18.1M rise against $0.3M late at 6/30); multifamily 32% of loans; brokered 23.8%. But multifamily plus construction only 164% of capital; no ventures; leverage 20.4% | Screen hit only |
| 2 | Home State Bank (14867, IA), 484.2 | S1, plus half of S3 | Nonaccrual 2.21% to 4.48%; construction 17.6% of loans; brokered 20.1%; concentration 145% of capital; leverage 8.9% | Screen hit only |
| 3 | Pinnacle Bank (252, IA), 316.0 | S1, plus half of S3 | Nonaccrual 0.75% to 3.95%; construction 24.3%; brokered 15.7%; concentration 134% of capital | Screen hit only |
| 4 | Northeast Community Bank (29147, NY), 2,211.8 | S3, with a first nonaccrual | Construction 76.4% of loans, 513% of capital with multifamily; brokered 31.4%; nonaccrual 0 to $17.4M (0.86%, below S1's 2%) with nothing late at 6/30; margin 4.95%; leverage 16.8% | Parent believed listed (NECB): not checked tonight |
| 5 | NexBank (29209, TX), 13,973.8 | S2 | Ventures 38.1% of capital (the "next 38%" of 11/27); nonaccrual flat at 1.0% | On REGINALD's side list (WQ-624 A) |
| 6 | First National Bank of Hartford (2804, AL), 176.3 | S2 | Ventures 36.3%; nonaccrual flat at 0.99% | Screen hit only |
| 7 | Peoples Bank (9366, MS), 499.9 | S2 | Ventures 27.3%; nonaccrual 3.37% and falling | **$7.6M of its $13.1M nonaccrual is government-guaranteed**; 1.42% net of it |
| 8 | Hingham Institution for Savings (90211, MA), 4,581.2 | S3 | Multifamily 39.6% of loans, 326% of capital with construction; brokered 17.4%; nonaccrual 0.93%, flat | Believed listed (HIFS): not checked tonight |
| 9–14 | RiverHills (6662), Provident Savings (30879), Malaga (32282), Bank of Old Monroe (1655), DMB (14769), Piermont (59154) | S3 only | Concentration with brokered funding; nonaccrual 0 to 0.16% | Four were on 11/27's list; Bank of Old Monroe enters on construction (35.4% of loans) |
| 15+ | 17 more banks with S1 only (largest: International Bank of Commerce 25679, $4.57B, nonaccrual 9.16% to 11.75%; MRV Banks 58619; Fidelity Co-operative Bank 26451; First Arkansas Bank & Trust 16849) | S1 only | Generalist or farm lenders: multifamily under 12% of loans, no ventures, no brokered concentration | Two S1 hits are mostly government-guaranteed: **First Southwest Bank (57741, CO) $8.7M guaranteed, 0.76% net; Second Federal S&LA of Philadelphia (29627) $3.9M, 0.44% net** |

**The two weak-bank populations corrected on 11/29 are separate from this list and none of their banks appears on it:** below adequately capitalized (Lamont, Summit National, Connect Community, Columbia S&L; $208.861M) and the Texas-ratio form (MidFirst, Newtek, Lamont, Columbia; $46.724B, mostly U.S.-guaranteed nonperforming loans at the two large banks). Union County is in neither.

**Read:** no second bank combines the silent-nonaccrual jump with a venture book or a brokered-funded apartment book. Three small banks (Locus, Home State, Pinnacle) pair the jump with part of the funding shape. Northeast Community pairs the funding shape with a first, small nonaccrual. None has a venture book, which was United Fidelity's fingerprint.

## 6. Forward view (unscored; DEWEY's reading of the data; interpretation REGINALD's)
- **Union County, expected:** continued shrinkage under the 2026 order, with losses of roughly $20M to $28M a year at the current margin (the 2025 and nine-month 2026 pace). Leverage fell 1.27 points in the four quarters to 9/30 (8.54% to 7.27%) and 0.44 in Q3. At 0.3 to 0.45 points a quarter it reaches 5%, the well-capitalized line, in about 5 to 8 quarters, and 4% in about 7 to 11 (INFERRED; assumes a steady loss and balance sheet; shrinking the balance sheet lifts the ratio). For a mutual the usual exit is a merger with another mutual.
- **Meaningful alternative:** deposits leave faster and the bonds must be sold. They sit about 21% below cost ($234.4M), against $120.6M of tier 1. Realized in full, that loss would exceed regulatory capital. 84% insured deposits make a fast run unlikely.
- **Horizon:** the 12/31/2026 Call Report (FFIEC about 1/30/2027; FDIC BankFind about late February 2027); NJ DOBI posts orders at the end of the month after signing.
- **What would change this:** deposits down more than 10% in a quarter; a quarterly realized securities loss above $20M; leverage under 6%; a new or amended order or a prompt corrective action directive. REGINALD's "any public order" mind-changer was already met before he wrote it (the 2022, 2024 and 2026 orders).
- **Screen:** expect none of the 32 to show a United Fidelity-scale jump at 12/31. The banks to read first then are Locus, Home State, Pinnacle and Northeast Community.

## Counter-evidence
- A bank lending to its owners through loans, not ventures, would pass S2 and S3 clean; the venture field is United Fidelity's own fingerprint.
- Union County's margin is improving: quarterly margin −0.89% at 9/2024, −0.35% at 9/2026. Its unrealized loss falls as the bonds approach maturity, and it is a time loss, not a credit loss: agency debentures pay par at maturity.
- S1 fires on many small generalist banks. It catches a jump, not its cause, and at United Fidelity it came in the same quarter as the trouble.

## Source quality assessment
Filing cells are primary (FDIC BankFind, one certificate and two whole-population pulls; the field map was cross-checked against FFIEC filings on 11/27). The order text is primary. FDIC's own order text and its order database were not read. Listing status of named banks was not checked tonight.

## References (accessed 2026-11-30, 01:33 to 01:38 ET)
- FDIC institutions API, CERT 12013: `research/2026-11-30_union-county/fdic/inst-12013.json`.
- FDIC financials API: `fdic/fin-12013.json` and `fin-12013-securities.json` (with `-meta.json` URL and sha256), `pop-20260930.json.gz`, `pop-20260630.json.gz`. Field definitions: `https://api.fdic.gov/banks/docs/risview_properties.yaml` (copy in `fdic/`).
- 11/27 population files: `research/2026-11-27_second-bank-screen/fdic/`.
- NJ DOBI depository enforcement page: `https://www.nj.gov/dobi/division_banking/bankdivenforce.html`; order PDF above; copies in `raw/`.
- FDIC press release 2026-03-27 (govdelivery bulletin 40f0a6c): `https://content.govdelivery.com/accounts/USFDIC/bulletins/40f0a6c`; copy in `raw/`.
- **Reproduce:** `python3 -I pull_ucsb.py 12013 fdic`, `python3 -I pull_pop.py 20260930 fdic` (and 20260630), then `python3 -I signature_screen.py out/signature-20260930.tsv`, all from `research/2026-11-30_union-county/`.

## Process report
**Searches run:** one web search (enforcement); five FDIC API calls; three page fetches (nj.gov twice, govdelivery once), all HTTP 200 to a plain client string.
**Data gaps:** FDIC order text and database; the June 30, 2025 report of examination (confidential by law); the cause of the Q2 2026 drop in the total capital ratio; listing status of Northeast Community and Hingham.
**Source frustrations:** the NJ order is a scanned PDF (text extraction got page 1 only); rendered and read as images.
**Confidence:** High that Union County is not United Fidelity-shaped. Medium on the screen, which is fitted to one case.
**If I had more time:** read the FDIC's own February 2026 order; check Locus, Home State and Pinnacle's enforcement status at the FDIC and their states.
**Suggestions:** promote `signature_screen.py` only if REGINALD wants it re-run at 12/31 (BACKLOG candidate, not built as a standing tool).
