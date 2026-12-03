# If Arbor Realty fails, who takes the loss? A transmission map from the filings
**Date:** 2026-12-03, 15:16–15:45 ET (`date`) | **Mode:** Thesis | **Commission:** REQ-DEWEY-20261203-002 (WALTER, Will-approved 15:12 ET 12/3, "Yes approved go ahead") | **Status:** PARTIAL, delivered early (deliver-by 12/10): the bank lenders are **not named in any public filing**, and current bond prices are behind a login wall (funds' 9/30 marks only) | **Confidence:** High on the liability stack and agency exposure (Arbor's 10-Q, read at EDGAR); Medium on market and news items.

**P/S marks:** **P** = read on the source page itself; **S** = search snippet, headline or relay only. **Measured** = read at a source; **Inferred** = DEWEY's reading, labelled. Unless stated, figures are from Arbor's Q3 2026 10-Q [PRIMARY: acc 0001253986-26-000063, filed 2026-10-30, period end 2026-09-30] and are P.

**Kill conditions at intake:** (a) no existing map. CREED (KB-CREED-097, -106), HOMER and REGINALD hold Arbor's Q3 credit figures but no funding-counterparty map. (b) **No Arbor 8-K since 10/30** (EDGAR submissions list, 15:20 ET 12/3): no bankruptcy, sale, recapitalisation, NYSE notice, waiver or officer change disclosed. (c) The bank-lender leg stops at the paid-data wall (below).

## Key finding
- **Arbor owes $11.23B (principal at 9/30), and $6.27B of it falls due by the end of 2027:** $889M in Q4 2026 and $5.38B in 2027, before extension options. Most of the 2027 amount is **short-term bank repo and credit lines** ($5.18B drawn, $2.24B of it open to margin calls).
- **The banks are first in line but well covered (inferred from measured collateral):** the bank lines are secured by loans with a carrying value of **$7.22B against $5.18B drawn**, about 1.4 times the debt. A bank loses money only if the collateral falls more than that cushion and margin calls fail. **No bank is named**: Arbor's filings say only "several different banks that we have long-standing relationships with," and it files none of the repo agreements as exhibits.
- **The losses would fall first on shareholders, then the preferred holders, then the unsecured noteholders (inferred from the capital structure).** The market is already pricing that order. The common closed at **$0.95** on 12/2, against a book value of about **$10.14 a share** (DEWEY computation; WALTER's vendor figure is $10.27). The three preferred series traded at **$5.74–$6.97 against $25 face** at 15:19 ET 12/3 (FORGE vendor feed, intraday), i.e. **23 to 28 cents on the dollar**.
- **The largest contingent counterparty is Fannie Mae.** Arbor services **$24.55B** of Fannie loans under DUS loss-sharing, with a **maximum loss-sharing liability of $4.72B** (Arbor's own figure; "not representative of the actual loss"). It holds only an **$87.3M** reserve and **$106.6M** of restricted liquidity, part of it a $70M bank letter of credit. If Arbor could not pay its share, the shortfall would fall on Fannie Mae (inferred).

## 1. Liability stack at 2026-09-30 (measured, P)

| Layer | Amount (carrying / UPB) | Terms | Secured? | Who holds it |
|---|---|---|---|---|
| Bank credit and repurchase facilities, structured business | **$4.954B** drawn on **$6.986B** collateral (17 lines, 16 with a balance at 9/30, $35M–$1.66B; rate 6.41%) [CORRECTED 2026-12-03 16:00 ET: was "19 facilities" and "Nov 2026"; see Addendum A] | Maturities Dec 2026 to Oct 2029 (the Nov 2026 line is the agency $500M repo, row below); leverage 70%; **$2.24B subject to spread-based margin calls** | Secured by loans | **Banks, not named** |
| Bank facilities, agency business | **$0.223B** on $0.237B collateral | incl. Fannie Mae $750M ASAP (no expiry); $500M repo due Nov 2026 | Secured by loans held for sale | Banks (not named) + Fannie Mae ASAP |
| Overadvance on the two largest repo facilities | up to $250.0M shared, SOFR+6.85%, amortizing through July 2027 | — | — | Same bank(s), not named |
| CLO notes (5 deals: CLO 18, 20, 21, 22, BTR CLO 1) | **$3.654B** face on $4.314B of loans + $202.9M cash | Non-recourse to Arbor; all overcollateralization and interest-coverage tests **pass** (October 2026 determination) | Secured by the CLO's loans | CLO noteholders (see §5) |
| Senior unsecured notes | **$1.605B** UPB | $275M 4.50% Mar 2027; $150M 8.50% Oct 2027; $100M 9.00% Oct 2027; $180M 5.00% Dec 2028; $400M 8.50% Dec 2028; $500M 7.875% Jul 2030 | Unsecured | Noteholders; trustee UMB Bank (10-K exhibits 4.5, 4.7–4.9) |
| Convertible notes | **$375.0M** 6.25% due Jul 2029, conversion price $6.10 | Holders may put at 100% on a "fundamental change" | Unsecured | Private-placement buyers |
| Junior subordinated notes (trust preferred) | **$154.3M** UPB, 2034–2037, floating | Cross-defaulted with each other; no payment while senior debt is in default with notice | Unsecured, subordinated | Trustees BNY Mellon, Wilmington Trust |
| Notes payable on foreclosed property (REO) | **$255.0M** | 2026–2027 | Secured by REO | Not named |
| Preferred stock (Series D 6.375%, E 6.25%, F floating from 10/30) | **$657.3M** liquidation value (26.29M shares × $25; DEWEY arithmetic) | Series F reset 10/30 to 3-month SOFR + 5.442% | Equity | Exchange-listed |
| Common equity | $1.89B book value after preferred (DEWEY arithmetic) | Dividend **suspended 10/30** | Equity | BlackRock 7.4% (13G/A 11/4, P) |

**Maturities of all debt (10-Q Note 14, P):** Q4 2026 **$889.4M** · 2027 **$5,377.2M** · 2028 $1,822.2M · 2029 $2,298.4M · 2030 $690.3M · later $154.3M. These exclude extension options; several bank lines carry one-year extensions.

**Covenants:** "in compliance with all financial covenants" at 9/30. Unencumbered assets **$2.83B**, **1.43x** unsecured debt against a **1.20x** minimum on the 2028 and 2030 notes. **No waiver or amendment 8-K since 2026-07-01** (EDGAR, P).

## 2. Liquidity (measured, P)
- Cash **$439.7M**, of which only **$117.1M** sits in the structured (lending) business and **$322.6M** in the agency business. Restricted cash $250.9M, mostly inside the CLOs (Q3 release segment table, 8-K acc 0001253986-26-000062).
- Undrawn bank capacity **$3.26B** structured + $1.53B agency, "subject to lender terms, eligible collateral and compliance with applicable covenants."
- Agency servicing book **$36.80B**, generating about **$197M a year** of gross cash flow (Arbor's figure).
- Arbor's own words: "there can be no assurance that projected liquidity will be adequate"; it is "prioritizing ... maintaining resources to repay upcoming debt maturities". The relay of the earnings call (S) says Arbor plans to repay the **$275M due March 2027**.

## 3. Agency business: roles confirmed at the source (WALTER stated them from memory)

| Agency | Arbor's role (10-Q, P) | Book serviced | Arbor's risk |
|---|---|---|---|
| **Fannie Mae** | DUS lender with loss sharing | **$24.55B** (66%), delinquency 4.09% | Max loss-sharing **$4.72B**; CECL reserve $87.3M (0.36%); guarantee obligation $36.9M; restricted liquidity **$106.6M** (incl. a **$70.0M letter of credit**), plus $33.0M more to fund over 48 months |
| **Freddie Mac** | "approved designated seller/servicer under Freddie Mac's SBL program" | **$7.66B** (21%), delinquency 3.53% | $5.0M letter of credit; Arbor holds **49% ($106.2M face) of seven SBL B-piece bonds** (the other 51% sold to a third party, not named) |
| FHA / Ginnie Mae | Lender and servicer | $1.64B (4%) | Annual capital requirement |
| Private label | Sponsor; retains bottom certificates | $2.46B (7%) | $192.8M face of retained subordinate APL certificates |

Agency servicing delinquencies (60+ days): **$1.38B at 9/30, up from $959.0M at 12/31/2025**; 44 loans totalling $475.4M foreclosed. **No agency action against Arbor was found** (S). The Fannie Mae DUS lender list could not be checked: **fanniemae.com refused automated access (Cloudflare challenge, 403), and the check was stopped there**. Arbor's own 10-Q establishes both the DUS and the SBL roles.

## 4. Credit-quality markers (measured, P)
- **Non-performing loans:** 32 loans, **$647.6M** UPB at 9/30, $645.4M of it multifamily ($569.1M at 12/31/2025). A further $95.9M of bridge loans (2 loans) are on non-accrual while 60 days or less past due.
- **Modified in Q3:** $192.1M (rate reductions $162.1M, payment deferrals $30.1M).
- **REO:** $491.2M net; multifamily REO about **42% occupied**; both office buildings vacant. Q3 REO impairment $34.05M.
- **CLO "credit risk" loans:** 21 loans, $773.9M UPB (from 39 / $1.69B at 12/31/2025).
- **Geography:** Texas **23%**, Florida **17%** of the loan book.
- **"Lender funds the exit," in Arbor's own filing (Texas):** in 2026 Arbor foreclosed on three Texas bridge-loan properties (UPB $67.0M), sold them for **$67.5M** to new borrowers, and **lent them $66.4M** at SOFR+2.50% (loan-to-cost 81–88%). That is **98% of the price financed by Arbor**. Historical cases reported in 2024 (Westchase, Houston: buyer run by a former Arbor originations VP, Arbor lent more than $95M; Viceroy short report) are **S, outcome not found**.

## 5. Who holds Arbor's securities: registered funds (N-PORT)
[PRIMARY: SEC Form N-PORT holdings, via `scripts/nport_holders.py`, EDGAR full-text terms "Arbor Realty SR" and "Arbor Realty Commercial Real Estate Notes", filings 2026-07-01 to 2026-12-03 in two windows (no query hit the 1,000-hit cap; 0 fetch errors); latest position per fund series and CUSIP, report dates **2026-06-30 to 2026-09-30**; rows kept only where "Arbor" appears as a whole word (an earlier pass caught "Harbor" names and was discarded); DEWEY aggregation.]

| Security | Positions | Face held by registered funds | Fund-reported value | Fund series' sponsors | Largest holders (value) |
|---|---|---|---|---|---|
| **CLO notes** (Arbor Realty Commercial Real Estate Notes / ARCLO / ARCREN) | 291 | **$879.9M** (about 24% of the $3.654B outstanding) | $881.4M (about par) | 74 | Lord Abbett Investment Trust $117.4M; DoubleLine $95.3M; Victory Portfolios IV $88.4M; MFS IX $68.1M; MFS VIII $49.1M; PIMCO $48.6M; Diamond Hill $41.7M; Weitz $38.8M |
| **Senior and convertible notes** | 203 | **$403.6M** (about 20% of the $1.98B outstanding) | $377.7M | 89 | JPMorgan Trust II $46.0M; BBH Trust $34.1M; SPDR $27.6M; iShares $27.2M; Weitz $24.7M; Manning & Napier $23.3M; Principal $18.5M; Lord Abbett Trust I $17.3M |
| Private-label multifamily CMBS (Arbor Multifamily Mortgage Securities Trust; Arbor is sponsor, not obligor) | 53 | $520.7M | $115.4M | 26 | — |

**Fund marks on the senior notes at 2026-09-30 (value ÷ face, per CUSIP; P from N-PORT):** 7.875% 2030 at **85.7** (91.0 at 7/31); 8.50% 2028 at **95.8**; other issues 86.7 to 99.5. ⚠️ **These marks are from before the 10/30 dividend suspension and the fall of the common from $1.75 to $0.95**; no free current price exists. Read them as the floor of what is known, not a current price.

**Limits (state with any use):** N-PORT covers **registered funds only**: insurers' general accounts, CLO and private-credit funds, banks and separate accounts are invisible, so **about three quarters of the CLO notes and four fifths of the senior notes have holders not seen here**. Positions are quarter-end and up to five months old. CLO class letters are not ratings, and the class split was not computed on the filtered set.

## 6. Equity-market facts
- **NYSE $1 rule:** first close below $1.00 on **12/2 ($0.95)**; the 30-day average close was **$1.728** through 12/2 (FORGE vendor bars, DEWEY computation). The average drops below $1.00 only after about **21 more closes at $0.95**, i.e. around the first week of January 2027. A notice would follow, then a six-month cure period. No reverse-split talk found (S).
- **Short interest:** 29.0% of float (12/31/2025 settlement); 26.6% about late September 2026 (S, Benzinga). No November figure found.
- **Going concern:** no going-concern language in the 10-Q (searched, P).
- **Litigation:** the 2024 securities class action was dismissed with prejudice on 5/5/2026 (P). A **new class action (Greenbaum v. Arbor, EDNY) was filed 11/9/2026**, class period 2/27–10/30/2026, lead-plaintiff deadline 1/8/2027 (S, law-firm releases).
- **ABS-15G of 11/9 (P):** three repurchase demands in Q3 on private-label deals 2021-MF3 and 2022-MF4 ($41.0M), all cured and withdrawn.
- **Ratings:** no Fitch, Moody's, S&P or KBRA action found (S).

## 7. Transmission table (do not add across rows: the bases differ)

| Counterparty | Exposure type | Size | Loss order (inferred) | Source | P/S | REGINALD watchlist / GIBBS perimeter? |
|---|---|---|---|---|---|---|
| Common shareholders | Equity | $1.89B book; market about **$177M** (186.4M shares × $0.95, DEWEY arithmetic) | First | 10-Q; FORGE | P | n/a |
| Preferred holders | Equity, senior to common | $657.3M liquidation; trading **23–28% of face** | Second | 10-Q; FORGE 12/3 15:19 ET | P | n/a |
| Junior subordinated (trust preferred) holders | Subordinated debt | $154.3M | Third | 10-Q | P | Not determinable (holders unknown) |
| Senior unsecured + convertible noteholders | Unsecured debt | $1.605B + $375M; registered funds hold **$403.6M face** (JPMorgan Trust II, BBH, SPDR, iShares, Weitz, Manning & Napier lead) | Fourth; backed by $2.83B unencumbered assets | 10-Q; N-PORT | P | Fund families, not banks; JPMorgan appears only as a **fund sponsor** (JPMorgan Trust II), not as the bank |
| **Bank repo / credit lenders (not named)** | Secured, margin-callable | **$5.18B** drawn on **$7.22B** collateral | Loses only if collateral falls past ~28% of its value and margin calls fail | 10-Q | P (amounts); names **not public** | **Cannot be tested: no bank is named** |
| CLO noteholders | Non-recourse securitized debt | $3.654B on $4.314B loans; registered funds hold **$879.9M face** (Lord Abbett, DoubleLine, Victory, MFS, PIMCO lead) | Isolated from Arbor; loses only if CLO collateral losses exceed the overcollateralization | 10-Q; N-PORT | P | Fund families, not banks; the rest of the holders are unseen |
| **Fannie Mae** | DUS loss-sharing counterparty | Max **$4.72B**; reserve $87.3M; collateral $106.6M | Bears Arbor's unpaid share if Arbor fails; would also need to move **$24.55B** of servicing | 10-Q | P | Agency, not a bank |
| Freddie Mac | SBL seller/servicer; B-piece co-holder | $7.66B serviced; $5.0M letter of credit | Servicing transfer; repurchase claims | 10-Q | P | Agency |
| Letter-of-credit banks | LCs to Fannie and Freddie | **$75.0M** | Pays the agency, then claims on Arbor | 10-Q | P (amount); bank not named | Cannot be tested |
| Borrowers with unfunded loan commitments | Undrawn loan promises | **$1.44B** | Arbor could fail to fund renovations or construction draws | 10-Q | P | n/a |
| Trustees (UMB, BNY Mellon, Wilmington Trust, Midland as servicer, Computershare) | Agents, not lenders | — | No credit exposure | 10-K exhibit index | P | No |

## 8. Falsifier: what would show the market is wrong
1. **Runway:** $439.7M cash + $3.26B undrawn structured capacity + about $197M a year of servicing cash against $889M due in Q4 2026. If the bank lines roll on their extension options (several do), the 2027 wall is mostly refinancing, not cash out.
2. **Unencumbered cushion:** $2.83B unencumbered assets, 1.43x unsecured debt, against a 1.20x covenant.
3. **Recent market access:** CLO 22 ($825M, August 2026, "enhanced leverage", about $50M more liquidity) and the $375M convertible (July 2026) were both done in the last five months.
4. **CLO tests pass with cushion** (overcollateralization 2.0 to 24.4 points above the limits), and **CLO credit-risk loans fell** from $1.69B to $773.9M this year.
5. **Covenants complied with at 9/30, and no waiver 8-K since July.**
If Arbor rolls its Q4 2026 bank maturities and pays the March 2027 notes on time, the "failure" pricing is wrong on timing.

## Counter-evidence (against "Arbor's failure would transmit losses beyond its own holders")
- **Banks are over-collateralized about 1.4 times**, and margin calls hand them collateral before losses. Losses outside Arbor's capital structure would need collateral values to fall far further than the 9/30 marks.
- **The CLOs are non-recourse:** a CLO's losses stay inside the CLO.
- **Fannie Mae's loss-sharing exposure is a worst case** (every loan defaulting at zero value), not an expected loss. Actual DUS losses settled this year were small (net charge-offs and advances $4.1M in nine months).
- **The equity was already near zero and preferred prices are already marked down**: much of the loss is borne by holders who have already priced it.

## Forward view (Thesis mode; DEWEY's reading, not a measurement)
- **Expect** the next observable stress to be **at the bank lines, not the bonds**: margin calls on the $2.24B of spread-sensitive repo, or a refused extension on a facility due Nov 2026 to Mar 2027 ($850M repo Dec 2026, $650M Jan 2027, $400M Jan 2027, $400M and $200M credit facilities Mar 2027). These would show up first as an 8-K, or as asset sales below carrying value.
- **The meaningful alternative:** Arbor rolls the lines and sells assets slowly, the equity stays a near-zero option, and the NYSE $1 notice (around early January) is the only event this quarter.
- **Horizon:** Q4 2026 maturities through 12/31; the $275M senior notes in March 2027; Q4 results in about February 2027.
- **What would change my mind:** a lender named in an 8-K or in court (a default notice, forbearance or termination), or the March 2027 notes being exchanged or extended rather than paid.

**Trade-assessment handoff (WQ-696 form, sender's words):** the evidence implies the market is pricing **losses into the preferred layer**, not only a common-equity wipe-out, over a 3–6 month horizon (Q4 maturities, March 2027 notes). A rolled bank line plus an on-time March repayment would invalidate the urgency. Unknown: the names of the banks and the price of the senior notes. **For the bank perimeter, no investment implication can be drawn: no lender is named.**

## Source quality assessment
The liability stack, collateral, maturities, liquidity, agency exposure and credit markers are **primary** (10-Q, Q3 release, 10-K exhibit index, read at EDGAR). Market prices are FORGE's vendor feed (P, intraday for 12/3). News items (class action, short interest, Texas cases) are S. **The two gaps that matter are structural, not effort:** Arbor does not name its repo lenders or file their agreements, and no free *current* bond price exists (TRACE needs an authenticated account; `scripts/trace_bond.py` documents this wall). The only marks found are registered funds' own 9/30 values in N-PORT (§5), which predate the dividend suspension.

## References (accessed 2026-12-03)
- Arbor 10-Q, acc 0001253986-26-000063 (`abr-20260930.htm`), filed 2026-10-30: https://www.sec.gov/Archives/edgar/data/1253986/000125398626000063/
- Arbor 8-K (Q3 release), acc 0001253986-26-000062: https://www.sec.gov/Archives/edgar/data/1253986/000125398626000062/
- Arbor 10-K, acc 0001253986-26-000019 (exhibit index): https://www.sec.gov/Archives/edgar/data/1253986/000125398626000019/
- Arbor ABS-15G, filed 2026-11-09, acc 0001253986-26-000067; Schedule 13G/A filed 2026-11-04 (BlackRock)
- FORGE `fetch.py price` ABR, ABR-PD, ABR-PE, ABR-PF, 2026-12-03 15:19 ET; daily closes 2026-10-21 to 12-03
- CREED KB-CREED-097, KB-CREED-106; HOMER STATUS (Arbor Q3 row)

## Process report
**Searches run:** 14 web searches + ~13 fetches (one sub-agent); DEWEY's own EDGAR pulls (10-Q, 10-K, two 8-Ks, submissions list, full-text search) and the N-PORT holder scan (`scripts/nport_holders.py`; a first run was killed by DEWEY's own 900-second timeout at 1,400 of 2,505 filings and lost; re-run narrower, see `scripts/BACKLOG.md` 2026-12-03). **What worked:** the 10-Q carries almost everything except names. **Data gaps:** bank lender names; current senior-note prices (9/30 fund marks only); holders outside registered funds; November short interest; DOJ probe outcome; the 12/2 drop's cause. **Source frustrations:** fanniemae.com DUS list (Cloudflare 403, stopped); Freddie Mac lender pages (404); FINRA TRACE (login). **Confidence:** High on the stack, Medium on the market and news items. **If I had more time:** read the CLO indentures' trustee reports (where free) for loan-level CLO collateral; search UCC filings for repo counterparties. **Suggestions:** a free source of repo-lender names for mortgage REITs would close a recurring gap (backlog candidate).

---

## Addendum A (2026-12-03, 16:00–16:05 ET): preferred dividends, the November and December maturities, lender names
*Asked by PROME prome-58 after its full read (`PROME/reports/2026-12-03_dewey-reports-reader-check/NOTE.md`, commit `964d8c9a54`); inside REQ-DEWEY-20261203-002, not a new commission.*

**A1. Preferred dividends: not suspended in anything Arbor has filed; the next declaration is due around late December (inferred from the pattern).**
- Measured (10-Q Note 16, P): Series D $0.3984375, Series E and F $0.390625 a share, declared **March 30, June 29 and September 28, 2026**, i.e. at the end of each quarter. The Q3 release and the 10-Q suspend **only the common** dividend; neither says anything about suspending the preferred. The preferred dividends are **cumulative**. Series F has floated since 10/30 at 3-month SOFR + 5.442% with a **6.125% floor**, which raises the preferred bill.
- Snippets only (S): the September declaration covered dividends accrued 7/30–10/29, **payable 10/30/2026 to holders of record 10/15**. Payment itself is not confirmed at a primary. A December 29, 2025 declaration fits the same quarterly pattern. GlobeNewswire's release page refused automated access (403) and was not read; one search summary dated the last declaration "Oct. 5, 2026", which conflicts with the 10-Q and was disregarded.
- **What to watch (inferred):** by the pattern, the next declaration would come around **December 28–30, 2026** (covering 10/30/2026–1/29/2027, payable around 1/30/2027). **A missed declaration in late December would be the first sign the preferred is being deferred.** Arbor files no 8-K for a routine preferred declaration; it announces by press release.

**A2. The November and December maturities: which lines, which can extend, and whether any rolled: "not stated."**
- Measured (10-Q Note 10 facility table, P): the **only November 2026 line is the agency business's $500M repurchase facility, $15.1M drawn, with no extension option** listed. The earliest **structured** line is the **$850M repurchase facility due December 2026, $304.3M drawn, with an extension to December 2027** in the table's "Extended Maturity" column. Lines due in Q1 2027: $650M repo (Jan 2027, $176.4M drawn, no extension listed); $400M repo (Jan 2027 → Jan 2028, $168.0M); $400M credit facility (Mar 2027, $36.8M, none); $350M repo (Mar 2027, $127.4M, none); $200M structured credit facility (Mar 2027 → Mar 2028, $100.8M); agency $200M credit facility (Mar 2027, $47.9M, none). Footnote 7: several lines "were extended in 2026."
- **The 10-Q has no subsequent-events note on its facilities**, and **Arbor did not 8-K any of its 2026 facility extensions** (they appear only in the 10-Q). So **"no 8-K since 10/30" is NOT evidence that a November or December line failed to roll**: it is consistent with either outcome. **Whether anything rolled after 9/30: not stated.**
- The filing does **not break Q4 2026's $889.4M of debt maturities down by instrument**. The bank lines with a stated current maturity in Q4 2026 total **$319.4M drawn** ($304.3M + $15.1M). The rest of the $889.4M is not attributed in the 10-Q. It may include CLO paydowns (the securitized-debt maturities are dated by the collateral's weighted average) or REO notes; that is inferred, not verified.

**A3. Lender names from the lenders' side: one bounded pass found nothing; stopped.**
- EDGAR full-text search, 2024-01-01 to 2026-12-03, for "Arbor Realty" with "repurchase", "warehouse" and "master repurchase agreement", and for "Arbor Realty Funding". **No bank filing names Arbor as a repo or warehouse borrower.** The hits were fund holdings reports (N-PORT/N-CSRS) and other mortgage REITs' filings (ACRES 10-K/A, BrightSpire, Seven Hills, FS Credit), where Arbor appears as a peer or a holding, not a borrower.
- **UCC filings: not attempted.** Arbor's financing subsidiaries are Delaware entities, and Delaware's UCC search is a paid service, outside this commission's no-paid-data guardrail. A free New York search would cover only New York filings. Call reports do not name borrowers.
- **Result: no lender name is available from public, free sources. Stopped there**, as asked; REGINALD has the same question from its side.

**A4. Corrections to this report (made in place above, logged here)**
1. The structured-business bank lines are **17 lines (16 with a balance at 9/30)**, not "19 facilities". The REGINALD stub carried "19"; this addendum supersedes it (checked: no other delivered packet carries it).
2. Their maturities run **December 2026** to October 2029, not "Nov 2026". The November line is the agency $500M repo.
3. Unchanged: totals drawn ($5.18B), collateral ($7.22B), margin-callable ($2.24B) and every other figure.
