# How bank regulators are acting in 2026, and how that has changed

**Written:** 2026-11-28 08:45 ET (from `date`). The research ran 00:16 to about 00:47 ET, then 08:41 to 08:45 ET; the machine slept in between. Read-only researcher for PROME, Claude Code (Opus 5.5). Two read-only helper agents covered measure 3 (the 16 failures) and measure 5 (policy). Their figures keep their own tags and were not re-checked.

**Tags:**
- VERIFIED: read at the primary source.
- INFERRED: my arithmetic or reasoning.
- SEARCH-NOT-FOUND: searched and not found; the query is given.
- UNKNOWN: not established.
- "Parsed": my machine count of verified release text, hand-checked on 7 months. Treat the count itself as INFERRED.

## Answer

1. The 2026 failures look like regulators finally closing a backlog of long-known problem banks, not new damage spreading.
   - All 7 had formal regulator action on record before failing, against 1 of 9 failures in 2023 to 2025.
   - The failures equal about 12% of the problem-bank list at the start of the year, against 3% to 8% in earlier years.
   - The list fell from 60 to 39 in three quarters.
   - Prompt-corrective-action directives, the last capital order before closing, came back in 2026 after none in 2022 to 2025.
2. That does not show regulators deliberately moving faster.
   - No agency has said so.
   - The median gap from first formal action to closing was still about three years.
   - The two directives that came before failures ran 18 and 71 days, no faster than in 2016 to 2019.
   - On the same record, regulators are acting less in other ways: new formal actions down about 62% from the 2024 peak to their 2019 to 2022 level, the most terminations of 2019 to 2026, and FDIC staff cut 20%.
   - If those cuts matter, they would show up as later, costlier failures. None has appeared yet except United Fidelity, whose loss is 31% of its assets.
3. On balance the evidence moderately favours a backlog being cleared (a weak form of the tested hypothesis) over hypothesis (b).
   - It cannot rule out noise. Given how much the yearly count swung in 2015 to 2025, seven or more failures has about a one-in-seven chance. 2015 and 2017 each had eight.
   - It cannot yet test hypothesis (c), because its effects would come a year or more after the 2025 policy and staffing changes.

## Scorecard

| Hypothesis | Predicts | Seen | Verdict |
|---|---|---|---|
| (a) faster resolution, less tolerance | More PCA directives; more problem banks turned into failures; shorter time from flag to closing; agencies say so | For: 3 PCA directives in 2026 vs 0 in 2022 to 2025; failures 11.7% of the opening list vs 0% to 7.8%. Against: flag-to-close median about 1,123 days; directive-to-close 18 and 71 days vs a 2016 to 2019 median of 52; no agency statement (SEARCH-NOT-FOUND); stated policy points the other way ("least degree of OCC intervention") | Partly supported as a backlog being cleared; not supported as a deliberate speed-up |
| (b) more banks getting worse | Problem list rising; industry credit worsening; failures at newly weak banks | Against: list 60 to 39; FDIC Q3 2026 asset quality "stable", net income +7.0% year on year; every 2026 failure was flagged years earlier. For: banks already on the list kept getting worse until they failed | Not supported for the industry; true only inside the known problem group |
| (c) regulators acting less | Fewer new actions; more terminations; staff cuts; later, failures with no prior action and higher loss ratios | For: new actions down vs 2024 (though equal to 2019 to 2022); terminations high; FDIC staff −20%; United Fidelity 31.0% loss vs Republic First 11.1%; West Georgia review says a downgrade was supportable from December 2024. Against: 0 of 7 failures came without prior action; small-bank loss median 11.8% in 2026 vs 39.0% in 2023 to 2025 | The inputs are present, the consequences not yet visible; the 2026 failures were flagged in 2019 to 2024, so they cannot test it |
| (d) noise | Count inside the normal yearly spread | Seven is inside the 2015 to 2017 range (8, 5, 8). Chance of 7 or more is about 14% on the 2015 to 2025 yearly spread, 6% at a steady 2015 to 2025 rate, 1% at the 2019 to 2025 rate. 2026 has the highest failures per bank since 2014 | Cannot be ruled out |

The noise test is INFERRED. Yearly failures for 2015 to 2025 come from the FDIC failed-bank list (VERIFIED) and average 3.45 with a variance of 8.67. The 14% uses a distribution that allows that wider spread; the 6% and 1% assume a steady rate.

## 1. Enforcement tempo, Jan to Oct each year, formal actions against banks only

The comparison uses January to October so every year has the same coverage:
- **OCC:** latest action dated 10/23/2026.
- **FDIC:** monthly releases run through October 2026.
- **Fed:** file runs to 11/16/2026.

New actions:
- **OCC:** cease-and-desist orders, formal agreements, PCA directives and capital directives.
- **FDIC:** consent orders, written agreements and PCA directives.
- **Fed:** cease-and-desist orders, written agreements and PCA directives.

"Ended" counts terminations of the same kinds.

| Year | OCC new | OCC ended | FDIC new | FDIC ended | Fed new | Fed ended | All new | All ended | Net |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019 | 13 | 26 | 20 | 33 | 4 | 15 | 37 | 74 | −37 |
| 2020 | 13 | 8 | 17 | 20 | 6 | 17 | 36 | 45 | −9 |
| 2021 | 15 | 18 | 6 | 19 | 5 | 10 | 26 | 47 | −21 |
| 2022 | 9 | 15 | 15 | 15 | 2 | 9 | 26 | 39 | −13 |
| 2023 | 9 | 5 | 14 | 5 | 14 | 11 | 37 | 21 | +16 |
| 2024 | 33 | 11 | 26 | 11 | 18 | 7 | 77 | 29 | +48 |
| 2025 | 10 | 22 | 12 | 25 | 2 | 17 | 24 | 64 | −40 |
| 2026 | 6 | 27 | 16 | 29 | 7 | 22 | 29 | 78 | −49 |

**Sources:**
- OCC: the OCC's enforcement-search API (`https://apps.occ.gov/EASearch/api/WebSearch/Actions`, institutions only), pulled 2026-11-28 00:21 ET. VERIFIED listing.
- FDIC: 94 monthly enforcement releases at `https://www.fdic.gov/news/press-releases/<year>`, for example `https://www.fdic.gov/news/press-releases/2026/fdic-publishes-october-enforcement-actions` (published 11/27/2026). Parsed.
- Fed: `https://www.federalreserve.gov/supervisionreg/files/enforcementactions.csv`, read 00:44 ET. VERIFIED listing. The file covers banks and holding companies, and the Fed says it is "not guaranteed to be comprehensive".

**What changed (INFERRED):**
- New actions in 2026 are 62% below 2024 but only 7% below the 2019 to 2022 average.
- 2026 has the most terminations in this window.
- The FDIC made terminations easier on 2025-09-08 (FIL-42-2025: orders may end on "substantial compliance"). That is VERIFIED through Hill's testimony of 2026-02-26, via the helper.
- American Banker says FDIC terminations went from 40 in 2024 to 89 in 2025 [NEWS]. My count of FDIC "orders terminating consent orders" for full years is 15 and 30. The bases differ.

**OCC full years** (bank actions / cease-and-desist / formal agreement / PCA directive / civil money penalty / terminations):

| Year | Bank actions | C&D | Formal agreement | PCA directive | Civil money penalty | Terminations |
|---|---:|---:|---:|---:|---:|---:|
| 2019 | 24 | 5 | 9 | 2 | 8 | 35 |
| 2020 | 28 | 9 | 6 | 0 | 13 | 10 |
| 2021 | 24 | 6 | 9 | 1 | 8 | 23 |
| 2022 | 15 | 5 | 5 | 0 | 4 | 23 |
| 2023 | 21 | 5 | 8 | 0 | 4 | 5 |
| 2024 | 42 | 15 | 22 | 0 | 5 | 17 |
| 2025 | 10 | 3 | 7 | 0 | 0 | 37 |
| 2026 (to 10/23) | 9 | 4 | 0 | 2 | 3 | 31 |

Using the OCC's own subject tags, actions about capital, asset quality, earnings, liquidity or PCA were 24 of 37 in 2024, 10 of 10 in 2025, and 2 of 6 in 2026. The two in 2026 are United Fidelity's directives. INFERRED.

**FDIC full years, parsed** (consent orders / PCA directives / orders ending consent orders):

| Year | Consent orders | PCA directives | Orders ending consent orders |
|---|---:|---:|---:|
| 2019 | 22 | 2 | 36 |
| 2020 | 20 | 0 | 23 |
| 2021 | 9 | 1, amended only | 23 |
| 2022 | 19 | 0 | 15 |
| 2023 | 22 | 0 | 10 |
| 2024 | 29 | 0 | 15 |
| 2025 | 13 | 0 | 30 |
| 2026 (to Oct) | 13, plus 1 written agreement | 2: Old Glory Bank, one directive and one amendment | 29 |

**Fed full years** (actions / terminations): 2019 14/21; 2020 19/19; 2021 14/11; 2022 9/11; 2023 18/12; 2024 28/9; 2025 5/24; 2026 to 11/16 7/22.

## 2. PCA directives, 2015 to 2026

"Days" is directive to closing. INFERRED arithmetic from the sources in section 1.

| Year | OCC | Fed | FDIC |
|---|---|---|---|
| 2015 | 0 | 1: Cecil Bank (did not fail) | UNKNOWN |
| 2016 | 0 | 2: Allied Bank 39 days; Fayette County Bank 207 days | UNKNOWN |
| 2017 | 3 directives at 2 banks: Guaranty Bank 66 days; Washington Federal 8 days | 1: Heartland Bank, Little Rock (did not fail) | UNKNOWN |
| 2018 | 1: City National Bank of New Jersey, 365 days | 0 | 2 (June, December); banks UNKNOWN |
| 2019 | 2: City National NJ again, 128 days; Resolute Bank 37 days | 0 | 2 (January, November); banks UNKNOWN |
| 2020 | 0 | 0 | 0 |
| 2021 | 1: FNB&T of Vinita (did not fail) | 0 | 1 amendment only |
| 2022 to 2025 | 0 | 0 | 0 |
| 2026 | United Fidelity 9/17 (amended 9/29), 71 days | Small Business Bank 6/29, 18 days | Old Glory Bank, Elmore City OK, August (amended September); still open |

- For the 2016 to 2019 failures that had a directive, the days to closing were 8, 37, 39, 66, 207 and 365, a median of 52.5. The two 2026 cases were 18 and 71.
- **Old Glory Bank** (FDIC cert 18924), from FDIC BankFind, VERIFIED cells:
  - $284.1M of assets.
  - Leverage ratio 2.69% at 6/30/2026 and 4.05% at 9/30/2026; equity rose in the third quarter (INFERRED: a capital injection).
  - Net loss of $11.7M year to date at 9/30, and noncurrent loans of 6.5%.
  - This is something to watch, not a forecast.

## 3. The 16 failures, 2023 to 2026

From the failures helper. Cells are VERIFIED at the FDIC press release, the enforcement record or the inspector-general review. Loss percentages and day counts are INFERRED. "Loss" is the FDIC's estimated cost to its insurance fund at closing.

| # | Bank, closed | Regulator, closed by | Assets | Loss (% of assets) | First formal action on the bank | Days to close | PCA directive | Inspector-general review |
|---|---|---|---:|---:|---|---:|---|---|
| 1 | Silicon Valley Bank, 3/10/23 | Fed; California | $209.0B | ~$20B (9.6%) | none | – | none | Fed OIG 2023-SR-B-013; Barr review |
| 2 | Signature Bank, 3/12/23 | FDIC; New York | $110.4B | ~$2.5B (2.3%) | none found | – | none | FDIC OIG EVAL-24-02 |
| 3 | First Republic, 5/1/23 | FDIC; California | $229.1B | ~$13B (5.7%) | none | – | none | FDIC OIG EVAL-24-03 |
| 4 | Heartland Tri-State, 7/28/23 | Fed; Kansas | $139M | $54.2M (39.0%) | none | – | notice only | Fed OIG 2024-SR-B-004 |
| 5 | Citizens Bank, Sac City IA, 11/3/23 | FDIC; Iowa | $66M | $14.8M (22.4%) | consent order 8/1/23 | 94 | notice only | FDIC OIG AEC 24-01 |
| 6 | Republic First, 4/26/24 | FDIC; Pennsylvania | ~$6B | $667M (11.1%) | none issued: a consent order was approved 8/17/23, then replaced by an informal agreement 2/2024 | – | notice only | FDIC OIG EVAL-25-01 |
| 7 | FNB of Lindsay, 10/18/24 | OCC | $107.8M | ~$43M (39.9%) | none after 2009 | – | none | Treasury OIG-25-024 |
| 8 | Pulaski Savings, 1/17/25 | FDIC; Illinois | $49.5M | ~$28.5M (57.6%) | none (informal only) | – | none | FDIC OIG REV-25-02 and EVAL-26-01 |
| 9 | Santa Anna NB, 6/27/25 | OCC | $63.8M | ~$23.7M (37.1%) | none found (OCC search "Santa Anna") | – | none | Treasury OIG-26-023 |
| 10 | Metropolitan Capital, 1/30/26 | FDIC; Illinois | $261.1M | ~$19.7M (7.5%) | consent order 8/2019, ended 7/2021 | ~2,344–2,374 | notices only | FDIC OIG REV-26-01 |
| 11 | CB&T West Georgia, 5/1/26 | FDIC; Georgia | $288M | ~$97M (33.7%) | earlier 2012 order lifted 5/16/24; new consent order 1/12/26; Fed order on the parent 4/14/26 | 109 | notices only | FDIC OIG EVAL-27-01, 11/2/26 (new) |
| 12 | Kentland Federal S&LA, 7/10/26 | OCC | $3.73M | ~$1.2M (32.2%) | OCC cease-and-desist 4/10/23 (new) | 1,187 | none | SEARCH-NOT-FOUND |
| 13 | Small Business Bank, 7/17/26 | Fed; Kansas | $73M | ~$5.7M (7.8%) | Fed cease-and-desist 9/1/23 | 1,050 | 6/29/26, 18 days | Fed OIG in progress |
| 14 | Tioga-Franklin, 8/21/26 | FDIC; Pennsylvania | $68M | ~$5.5M (8.1%) | consent orders April 2024 | ~843–872 | notices only | FDIC OIG REV-27-01 |
| 15 | Nano Banc, 9/25/26 | Fed; California | $736M | ~$114M (15.5%) | Fed written agreement and state order 2/24/21 | 2,039 | none | Fed OIG in progress |
| 16 | United Fidelity, 11/27/26 | OCC | ~$5.9B | $1.83B (31.0%) | OCC cease-and-desist 10/31/23 | 1,123 | 9/17/26, 71 days | required by law; none yet |

**Comparison, INFERRED:**

| Measure | 2023 to 2025 | 2026 |
|---|---|---|
| Formal action before failure | 1 of 9 | 7 of 7 |
| Median days, first action to closing | n/a | ~1,123 |
| Median loss, banks under $1B | 39.0% (5 banks) | 11.8% (6 banks) |
| Loss across all failed assets | 6.5% | 28.2% |

- **Longer baseline:** in the FDIC failures API (`https://api.fdic.gov/banks/failures`, current estimates), 2015 to 2020 had a median loss of 15.1% across 29 failures.
- **United Fidelity:** 31.0% is the highest loss ratio of any failure over $1B since 2015 in this data. Doral was 11.7%, First NBC 21.7%, Guaranty 12.8%, Republic First 11.1%.

**What the inspector-general reviews say about supervision** (quotes from the helper):
- **Faulted supervision:**
  - **2023 large banks:** "missed opportunities" and too slow. Signature's review adds "resource shortages".
  - **Republic First:** forbearance. The reason for "a new MOU rather [than] the Consent Order that was previously approved" was "limited".
  - **Pulaski:** timely exams, but the CEO was not identified as a dominant official.
  - **West Georgia:** "generally timely", but a downgrade was "supported... as early as December 2024".
- **Found supervision timely:**
  - **Heartland, Citizens, Metropolitan and Tioga-Franklin:** timely.
- **No verdict:**
  - **Lindsay and Santa Anna:** fraud hid loan problems; no supervision verdict yet.
  - **Kentland, Small Business Bank, Nano Banc and United Fidelity:** none published.

URLs are in the failures helper's notes: `/tmp/claude-1000/-home-willi-Research-workspace-PROME/8654c74a-a566-45fd-86ca-fffc43df16d9/scratchpad/legA_failures.md`.

## 4. FDIC problem-bank list

Counts are VERIFIED from the FDIC's Q3 2026 Quarterly Banking Profile workbook (`https://www.fdic.gov/quarterly-banking-profile/qbp-deposit-insurance-fund-trends-charts-and-data-third-quarter-2026.xlsx`).

| Year | Q1 | Q2 | Q3 | Q4 |
|---|---:|---:|---:|---:|
| 2019 | 59 | 56 | 55 | 51 |
| 2020 | 54 | 52 | 56 | 56 |
| 2021 | 55 | 51 | 46 | 44 |
| 2022 | 40 | 40 | 42 | 39 |
| 2023 | 43 | 43 | 44 | 52 |
| 2024 | 63 | 66 | 68 | 66 |
| 2025 | 63 | 59 | 57 | 60 |
| 2026 | 54 | 47 | **39** | – |

- **The 39 is VERIFIED.** The FDIC statement of 11/24/2026 says the list fell "by a net of eight in the third quarter, with two banks added and ten removed"; four banks failed in the quarter.
- **Assets of problem banks**, VERIFIED from Quarterly Banking Profile PDFs and statements except where marked:
  - Q4 2019 $46B; Q4 2020 $55.8B; Q4 2021 $170.1B.
  - Q4 2022 $47.5B; Q4 2023 $66.3B.
  - Q1 2024 $82.1B; Q2 2024 $83.4B; Q3 2024 $87.3B.
  - The FDIC stopped publishing this figure from the Q4 2024 report (Acting Chairman Hill's statement of 2025-02-25, `https://www.fdic.gov/quarterly-banking-profile/statement-acting-chairman-travis-hill-problem-bank-assets`, VERIFIED).
- **Failures as a share of the problem list at the start of each year.** Counts VERIFIED (QBP 2019 Table I-A and the failed-bank list); ratios INFERRED.

  | Year | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
  |---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
  | Failures | 8 | 5 | 8 | 0 | 4 | 4 | 0 | 0 | 2 small | 2 | 2 | 7 |
  | Opening list | 291 | 183 | 123 | 95 | 60 | 51 | 56 | 44 | 39 | 52 | 66 | 60 |
  | Share | 2.7% | 2.7% | 6.5% | 0% | 6.7% | 7.8% | 0% | 0% | 5.1% | 3.8% | 3.0% | **11.7%** |

  Whether each failed bank was on the list is confidential, so this is an approximation.
- **Composition of the 2026 drop (INFERRED):** in Q1 to Q3 2026 the list fell by a net 21 while 6 banks failed. At least 15 net left by upgrade, merger or other exit. That fits real repair or a softer rating approach equally; the Fed reported rating upgrades exceeded downgrades in the second half of 2025.
- **Failures per bank (INFERRED):** 2026 is 7 of 4,205 banks (0.17%), the highest since 2014 (0.28%). 2015 was 0.13% and 2017 0.14%.

## 5. Policy and capacity, 2025 to 2026

From the policy helper; agency text VERIFIED unless marked, news readings marked [NEWS]. Its notes are at `/tmp/claude-1000/-home-willi-Research-workspace-PROME/8654c74a-a566-45fd-86ca-fffc43df16d9/scratchpad/legB_policy.md`.

| Date | Agency | What the agency announced (status) | Direction |
|---|---|---|---|
| 2025-06-09 | Fed | Bowman becomes Vice Chair for Supervision: "early detection and remediation of material financial risks" (VERIFIED) | neutral |
| 2025-07-15 | OCC | Gould becomes Comptroller; 2025-10-06: "tailor our risk-based supervision to focus on material financial risk" (VERIFIED) | neutral to less |
| 2026-01-13 | FDIC | Hill sworn in (acting chair from 2025-01). Supervision "less process-driven"; closing out criticisms that do not fit the new approach (testimony 2026-02-26, VERIFIED) | less |
| 2025-02-25 | FDIC | Stops publishing problem-bank assets (VERIFIED) | less transparency |
| 2025-09-08 | FDIC | FIL-42-2025: orders can end on "substantial compliance" (VERIFIED via testimony; termination counts [NEWS]) | less |
| 2025-10-06, in force 2026-01-01 | OCC | Bulletin 2025-24: removes exam activities set by OCC policy for community banks; the legal exam cycle stays (VERIFIED, `https://www.occ.gov/news-issuances/bulletins/2025/bulletin-2025-24.html`) | less (scope) |
| 2025 | FDIC | Staff from over 6,300 to just over 5,000 (−20%); risk examiners 1,506 (−13.1%); compliance examiners 378 (−21.1%) (VERIFIED: FDIC OIG March 2026 report and budget memo, `https://fdic.gov/board/board-memo-proposed-2026-fdic-operating-budget.pdf`) | less (capacity) |
| open | FDIC OIG | Audit of how the staffing cuts affect exams not yet issued (VERIFIED) | unknown |
| 2025 to 2026 | OCC | Staff about 3,600 to about 2,600 [NEWS, Bloomberg Law]; no OCC document found | less |
| 2025-11 to 2026-07 | Fed | Supervisory operating principles; small-bank findings fell; upgrades exceeded downgrades (VERIFIED). Supervision staff cut about 30% [NEWS only] | less |
| 2026-03-19 | FDIC | Rescinds failed-bank buyer policy to "remove regulatory barriers to nonbanks" (VERIFIED) | neutral on timing |
| 2026-05-19 | FFIEC | CAMELS overhaul proposed, still a proposal (VERIFIED) | less |
| 2026-08-27 | OCC | Enforcement manual: "least degree of OCC intervention", with an exception "where bank failure may occur" (VERIFIED, `https://occ.treas.gov/news-issuances/news-releases/2026/ppm-5310-3.pdf`) | less; failing-bank path unchanged |
| 2026-08-27, in force 11/2 | OCC + FDIC | Definition of "unsafe or unsound practice" (VERIFIED; in-force date from a Federal Register snippet) | less; too late for 2026 closings |
| 2026-09-10 | all three | 18-month exam cycle extended to banks under $6B rated 1 or 2 (VERIFIED) | less; excludes problem banks |
| 2026 | any | A statement that problem banks are being closed faster: SEARCH-NOT-FOUND ("regulators closing troubled banks sooner 2026 prompt corrective action problem banks") | – |

Unchanged: a bank whose tangible equity falls to 2% or less must go into receivership within 90 days. INFERRED from rule text; nobody changed it.

## 6. State regulators

- **2026:** 5 of the 7 failures were state-chartered and were closed by their state: Illinois (Metropolitan), Georgia (West Georgia), Kansas (Small Business Bank), Pennsylvania (Tioga-Franklin) and California (Nano Banc). The OCC closed Kentland and United Fidelity. VERIFIED from the FDIC releases.
- **2023 to 2025:** states closed 7 of 9.
- **Repeat closers:** Kansas, Pennsylvania, Illinois and California.
- **Practice change:** no state announced a change in how it supervises or closes banks. SEARCH-NOT-FOUND, covering CSBS and the six state departments.

## What this cannot show

- **Hidden supervision.** Informal actions, CAMELS ratings and membership of the problem list are confidential.
- **Lag in public counts.** Actions publish one to two months late.
- **FDIC orders unreadable.** The FDIC's order texts are unreadable here, so its consent orders cannot be split by subject.
- **Mixed bases.** The FDIC counts are parsed, and the Fed file includes holding companies.
- **Small samples.** United Fidelity is about 80% of 2026's failed assets and 88% of its cost.
- **Timing.** The 2026 failures were flagged in 2019 to 2024, before most of the changes.
- **Ambiguous problem list.** Its shrinkage fits repair or softer ratings, and its assets are no longer published.

## Forward view

Re-test at the FDIC's Q4 2026 profile (about late February 2027), its Q1 2027 profile (about late May 2027), the monthly enforcement lists, and the inspector-general reviews (Small Business Bank, Nano Banc, United Fidelity).

| If this is true | Expect by mid-2027 |
|---|---|
| (a) | The list keeps falling; failures only at banks with years of formal action; Old Glory Bank recapitalised, sold or closed |
| (b) | Additions to the list exceed removals; the industry's bad-loan rates rise; new actions rise |
| (c) | New actions stay low while terminations stay high; a failure with no public formal action, or after a recently lifted order (the West Georgia pattern); small-bank losses back toward 30% to 40%; the FDIC OIG staffing audit or the new reviews cite delay |
| (d) | 2027 has 0 to 4 failures |

## Sources refused or unreachable

- **orders.fdic.gov:** failed the certificate check (curl error 60) at 00:17 ET; not bypassed.
- **FDIC monthly enforcement releases for 2015 to 2017:** not found.
- **FDIC problem-bank assets after Q3 2024:** no longer published.
- **Paywalled:** Bloomberg Law, American Banker and S&P Global; search snippets only.
- **Treasury OIG search:** needs JavaScript; I used its static report list.
- **No blocks:** no CAPTCHA or 403 anywhere; one plain client string throughout.

## Corrections to fleet records (for their owners)

- **Kentland's prior action is now known:** an OCC cease-and-desist of 4/10/2023 (AA-CE-2023-5). Prior formal action is 7 of 7, not 6 of 7.
- **West Georgia's material loss review is posted:** FDIC OIG EVAL-27-01, dated 11/2/2026.
- **West Georgia's assets:** its FDIC release states $288M at 12/31/2025, which puts the loss at 33.7%. REGINALD's leg 4 uses 31.8%.

## NOT DONE / UNVERIFIED

- **Not done:**
  - FDIC PCA directive counts for 2015 to 2017.
  - The names of the banks behind the FDIC's 2018 and 2019 PCA directives (blocked by the certificate failure).
  - A 2015 to 2022 baseline for days from first action to closing.
  - A split of FDIC consent orders by subject.
  - A re-check of the helper agents' figures at their sources.
- **NEWS only:**
  - OCC staff about 3,600 to about 2,600.
  - Fed supervision staff cut about 30%.
  - FDIC terminations 40 to 89 (American Banker).
  - The FDIC appeals office opening on 8/4/2026.
  - The in-force dates of the reputation-risk rule (about 6/9/2026) and the unsafe-or-unsound rule (11/2/2026, from a Federal Register snippet).
- **INFERRED:**
  - All ratios, medians and day counts.
  - The noise test.
  - The share of the problem list that failed.
  - Problem-bank assets for Q3 2022 and Q3 2023.
  - Old Glory Bank's capital injection.
  - All parsed FDIC counts.
  - Signature having no formal action.
  - The FDIC OIG's line "In 2026, the FDIC proposed rules..." (unverified).
- **Machine sleep:** the machine slept from about 00:47 to 08:41 ET, so the report was finished at 08:45 ET.
- **Files:** the raw data is in the scratchpad at `/tmp/claude-1000/-home-willi-Research-workspace-PROME/8654c74a-a566-45fd-86ca-fffc43df16d9/scratchpad/dl/`. A reboot can clear it.

No trade recommendation.

---
*Filing note (PROME, 2026-11-28): the researcher's file write was refused by its runtime, so PROME saved this text unchanged from the researcher's final message. Status: PARTIAL, stopped at a restart checkpoint; PROME has not yet checked its load-bearing claims at the agency pages. The helper notes are beside this file as NOTES_legA_failures.md and NOTES_legB_policy.md.*
