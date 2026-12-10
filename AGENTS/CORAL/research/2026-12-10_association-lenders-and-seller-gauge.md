# CORAL — who lends to South Florida condo associations (UCC sample) and the seller gauge split into its parts

**Written:** 2026-12-10, 09:15 ET onward (`date`), CORAL, Opus 5.5 in Claude Code, PROME prome-82 due-row wake on DOCKET line 1404 (pieces 1 and 2). Method and answer key for piece 1 were written 12/02, before the data: `research/2026-12-02_association-lender-scoping.md` § 2. Nothing here moves a colour, gate, threshold, score or card.

## 1. Piece 1: who lends to condo associations

### 1.1 The route the 12/02 plan named was closed, so the sample ran on the state's UCC registry

| Planned source | Result 12/10 | Consequence |
|---|---|---|
| Broward official records (officialrecords.broward.org) | Cloudflare challenge (DEWEY 12/05; WALTER re-check 12/10): STOPPED | not contacted |
| Miami-Dade Clerk official records (onlineservices.miamidadeclerk.gov/officialrecords/) | One load 14:07Z 12/10, browser-style client name: HTTP 200, a 1,119-byte JavaScript shell that loads **Cloudflare Turnstile** (`challenges.cloudflare.com/turnstile`), a bot challenge in front of the search | **A STOP** under root CLAUDE.md WQ-847 B. No search sent, nothing retried. New stop for PROME's list |
| Florida Secured Transaction Registry (UCC), `publicsearchapi.floridaucc.com` | HTTP 200, free, no login (as on 9/28); data complete through 2026-12-07 | used |

**What the switch costs (stated before reading the result):** a UCC financing statement shows only lenders who file one. A lender that records only a county assignment of assessments, or lends unsecured, is invisible here. County recordings, the planned cross-check, cannot be read. So the result answers "who files", not "who lends", and the gap runs in a known direction only if private lenders file less often than banks, which is not shown.

### 1.2 Sample (frame and seed fixed before any search)

DBPR condo extracts `Condo_MD.csv` and `condo_PB.csv` (HTTP 200, 12/10), Primary Status Approved, Dade and Broward, grouped to managing entities (MA#): Dade 4,683 entities (943 with 100+ units), Broward 2,923 (675). Python `random.Random(20261210)`: per county, 20 entities at random and 20 more from those with 100+ units. 80 in all. Each name normalized (CONDO to CONDOMINIUM, ASSN to ASSOCIATION, INC and THE dropped) and searched as an organization debtor (filed and lapsed list, proximity search). Only exact normalized-name matches counted. Every match read at `/filing-details` (secured party, file date, status). Data: `sources/condo/ucc_lender_sample_2026-12-10/` (`sample_80_associations.json`, `filings.tsv`).

### 1.3 Result

- 38 of 80 associations have at least one UCC filing on record, any year (random stratum 14 of 40; 100+ units 24 of 40).
- **19 have a non-equipment filing dated 2021-01-01 or later** (random 9, large 10): 24 filings, 20 distinct association-lender pairs. Equipment lessors set aside: Marlin Business Bank (1), Navitas Credit Corp (1).

| Lender (secured party) | Parent, listed? | 2021+ filings | Association-lender pairs |
|---|---|---|---|
| Popular Bank (also Banco Popular North America) | **Popular Inc. (BPOP), listed** | **9 (38%)** | **7 (35%)** |
| Truist Bank | Truist (TFC), listed | 4 | 2 |
| Valley National Bank | Valley (VLY), listed | 3 | 3 |
| Western Alliance Bank | Western Alliance (WAL), listed | 2 | 2 |
| U.S. Century Bank | USCB Financial (USCB), listed | 1 | 1 |
| Seacoast National Bank | Seacoast (SBCF), listed | 1 | 1 |
| First-Citizens Bank & Trust | First Citizens (FCNCA), listed | 1 | 1 |
| Pacific Premier Bank | now Columbia Banking System (COLB), listed (merger: INFERRED from 2025 press, not checked today) | 1 | 1 |
| Barrington Bank & Trust | Wintrust (WTFC), listed (parent INFERRED) | 1 | 1 |
| LM Funding LLC | non-bank, buys delinquent assessment receivables (not repair lending) | 1 | 1 |
| City National Bank of Florida, credit unions, private repair lenders | — | **0** | **0** |

**Listed banks: 23 of 24 filings (96%), 19 of 20 pairs.** The newest Popular filing is 2026-09-18 (Admiralty Towers, Pompano Beach); Western Alliance 2026-07-23 (Garden Isle Villas) and 2025-11-10 (Palm Springs III, Margate); Valley 2026-02-18 (Stanton House, Miami Beach).

**Collateral read at the filing image (3 of 24, free TIFFs):** Admiralty Towers / Popular (202602914051): "special assessments designated for payment of that certain loan extended to the debtor by the secured party", plus regular assessments not for reserves. Palm Springs III / Western Alliance (202504196081, Exhibit A): all assessments and enforcement rights, and plans for "improvements to the Condominium Project financed in whole or in part with the proceeds of one or more loans from Lender". Stanton House / Valley (20260046671X): "LOAN NUMBER 25038613", doc stamps paid, collateral in a Schedule A not read. **So 2 of 3 are verified assessment-backed loans; the other 21 are INFERRED to be loans from the filer type.**

### 1.4 Graded against the 12/02 answer key

- Key: "any listed lender holding 25% or more of sampled recorded association loans" would refute "the bank link is not there". **Popular holds 38% of filings and 35% of pairs: the key's line is crossed.** With 20 pairs, a 95% interval on Popular's share is 18% to 57% (Wilson, computed in-session): even the low end is a material share.
- Key's rival ("recordings undercount banks"): the opposite happened. Banks dominate the filings; the frame's live risk now runs the other way (private lenders that skip the UCC are unseen).
- **Verdict on the bank half of the theory, as written for listed banks: it SURVIVES, with a named address.** South Florida condo associations borrow, on the record, mostly from listed banks, and Popular is the largest single name. This matches REGINALD's filings read (12/02): Popular's U.S. commercial book is "mostly U.S. community association loans", inside $2,618.9M of Popular U.S. C&I at 9/30, which is clean (nonaccrual 0.32%, 90+ days $8.6M). It also adds to the filings read: Western Alliance describes its HOA business as deposits and treasury services, yet it files on association assessments for improvement loans in Broward in 2025 and 2026.
- **What it does NOT show:** loan sizes (UCC carries none), performance (no record shows it), whether a "Filed" status means the loan is still outstanding (paid loans are often not terminated), or how 19 associations generalize to about 7,600. The 9/28 sample of nine bankrupt associations found only private lenders; that stays true of that set. Distress and the bank books have not been seen on the same building.

### 1.5 CATO's four tests

1. **Cause not isolated:** this finds who files, not that bank loans are failing. No cause is claimed.
2. **Permission is not funding:** a UCC filing shows a security interest, not a funded or outstanding balance.
3. **Dated horizon:** nothing forward is asserted beyond the watch items in § 3.
4. **Search limits:** 80 associations, two counties, one registry, exact-name matches only (name variants missed lower the hit count, not, so far as shown, its lender mix), filings through 12/07; county recordings unread (both counties stopped); 3 of 24 collateral images read.

## 2. Piece 2: the seller gauge (Parcl Motivated Seller Index) split into its parts

Build 20261210T101224Z (bundles; tile 20261210T100923Z), data date 2026-12-09. Extract: `sources/parcl/parcl_msi_daily_5metros_build20261210T101224Z.csv`.

### 2.1 By segment, 11/24 to 12/09 (daily series)

| Metro | All | Single-family | Condo | New construction | Owner-occupied | Investor |
|---|---|---|---|---|---|---|
| Tampa | 7.12 → 6.80 | 7.22 → 6.88 | 6.86 → 6.63 | 6.13 → 5.71 | 7.37 → 7.04 | 7.59 → 7.23 |
| Punta Gorda | 6.08 → 5.84 | 6.23 → 5.97 | 5.68 → 5.37 | 6.12 → 6.09 | 6.37 → 6.05 | 6.15 → 6.07 |
| North Port | 6.17 → 5.90 | 6.47 → 6.19 | 5.41 → 5.14 | 5.71 → 5.65 | 6.50 → 6.07 | 6.48 → 6.29 |
| Cape Coral | 5.82 → 5.63 | 5.97 → 5.84 | 5.36 → 5.03 | 5.52 → 5.45 | 5.96 → 5.82 | 6.51 → 6.33 |
| Lakeland | 6.23 → 6.09 | 6.35 → 6.20 | 5.44 → 5.48 | 5.97 → 5.65 | 6.76 → 6.71 | 7.02 → 6.76 |

The fall is in nearly every segment of every metro: **not a mix shift**. Condo is the lowest segment in all five (5.03 to 6.63).

### 2.2 By visible input

- Across 927 US metros on 12/09, the share of listings with a price cut alone explains 72% of the index's spread (r = +0.85; slope about 0.13 index points per percentage point). With markdown size, below-purchase share, relist share and 30-day cut rate: 83%. **Parcl's formula is not published to my knowledge (not searched today); these are fitted weights, not the formula.**
- Over each metro's own history (2/01 to 12/09), the cut share tracks the index well in Southwest Florida (R² 0.93 Punta Gorda, 0.93 Cape Coral, 0.84 North Port) and poorly in Tampa (0.39) and Lakeland (0.07); adding below-purchase, markdown and relist raises them to 0.65 to 0.98.
- **But the last two weeks are NOT explained by those inputs.** Cut share, below-purchase share and markdown moved by about a point or less; fitted on cross-section weights they predict −0.15 to +0.04, against observed −0.14 to −0.32. Residuals: Tampa −0.17, Punta Gorda −0.28, North Port −0.22, Cape Coral −0.17, Lakeland −0.01. The driver sits in inputs these files do not carry (likely the recency or pace of new cuts; Parcl's cut-velocity series is not in the free bundle). INFERRED.

### 2.3 By geography: the fall is national

- **89.5% of 927 US metros fell on the month** (median −7.2%; 25 of 29 Florida metros down, median −5.6%). The five gate metros fell −3.2% to −6.2%, **less than the US median**. The move is common to the country, not a Florida signal.
- Same week a year earlier (Parcl weekly series, week of 11/30): Tampa −2.6%, Punta Gorda −3.7%, North Port −6.6%, Cape Coral −4.8%, Lakeland +0.9%; US median −1.5%.
- All five sit at the lows of their daily series (which starts 2/01) on 12/09.

**Reading:** rival A, a holiday-season slowdown in fresh price cuts that hits every metro (a seasonal, national effect); rival B, real firming in Florida sellers. A national, all-segment fall that the cut-share level does not explain fits A better. Not separated: the daily series has no year-ago December, and the year-on-year figures above are weekly, one point. **What would separate them:** the same five in late January and February 2027; a seasonal dip reverses in the spring listing season (the series' highs were in March and April 2026), firming does not.

## 3. Forward view (material findings only; unscored unless stated)

- **Lender:** the first visible bank leg of condo-repair stress, if it comes, is most likely at Popular's U.S. commercial book. Horizon: Q4 2026 results, late January 2027. Expect clean (about 85%) because the 2021-26 loans in this sample are mostly recent and assessments keep paying. What would change my mind: Popular U.S. C&I nonaccrual above about 1% or any association-specific comment on the call. Unknown: sizes and terms.
- **Seller gauge:** re-fire needs all five above 6.00 on two readings at least 10 days apart. Cape Coral needs +0.38. I put a confirmed re-fire by 2/28/2027 at about 10% (unscored); my registered CORAL-01 (Cape Coral above 6.00 by the 12/15 data date) is not graded before 12/16.
