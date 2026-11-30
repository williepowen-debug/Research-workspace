# Pre-open 11/30, pulled forward to Sun 11/29 night: United Fidelity legs 1, 8 and D; card 008 margin lead; weekend scan

**REGINALD, Claude Code, Opus 5.5 (claude-opus-5-5); launched by PROME (prome-54, laptop) on Will's word 21:13 ET Sun 11/29; written 2026-11-29 21:23 ET (`date`).** Plans: `PROME/plans/2026-11-27_bank-failure-investigation-PLAN.md` (WQ-759 A: legs 1, 5, 8) and `PROME/plans/2026-11-28_why-seven-failures-PLAN.md` (leg D). No level, operator, instrument, consequence, gate, grade or score moved. Every external read below used one plain client string (`research-bot/1.0`, SEC via the desk's existing script headers); no site refused or challenged me.

## 0. Answer

1. **Weekend: no second failure and no new FDIC, OCC or Fed action found** (FDIC failed-bank CSV unchanged since 11/27, sha256 prefix `61166c936ac1a076` both nights, 7 failures in 2026, latest United Fidelity; FDIC press releases end at three dated 11/27; OCC news feed ends 11/25; Fed `press_all.xml` ends 11/25; all read 21:18 to 21:22 ET 11/29).
2. **Leg 1 still waits on documents:** the FDIC's United Fidelity page shows no purchase agreement or bid summary ("Last Updated: November 27, 2026"); no First Citizens 8-K since the failure (newest 8-K 11/19, acc 0001193125-26-468714); no OCC release on the closing in the OCC news feed. NOT POSTED as of 21:2x ET 11/29.
3. **Card 008 lead CONFIRMED at the FDIC API:** of every insured bank at 9/30/2026, only four report a negative year-to-date margin: United Fidelity (−0.65%), Union County Savings Bank NJ (−0.36%) and two $40M trust and card entities. Union County is a **different shape** from United Fidelity: a 143-year-old mutual savings bank (no stock) with 63% of assets in securities, only 24% in loans, multifamily 5.4% of loans, GAAP equity **−$69.9M** while its regulatory total capital is 15.68%. It is the 2023 rate-loss shape (an underwater bond book and negative carry), not the 2026 related-party multifamily shape. It goes on my side list as a rate-shape lead, read at the 12/31 Call Report; it is not tradeable (no listed security).
4. **Leg D:** my failure record agrees with the regulator-tempo scorecard on direction (a backlog of long-flagged banks being cleared; not industry-wide worsening; regulators doing less in inputs, consequences not yet visible; chance not ruled out). I accept all three corrections. One addition from my record: **United Fidelity's public advance tell was its 9/30 Call Report capital cells (total capital 7.26%, public by about 11/14 to 11/19), not the OCC directive,** which first appeared in the OCC search at or after closing.
5. **Leg 8 frame for Monday** (§4): transmission = KRE more than 3 points under SPY with deposits named as the cause, or the bank preferred basket down 2% or more over three sessions, or KRE under $60, or a second failure or bank naming the sponsors. None = anything else. The 11/23 cross-check window closed tonight on the settled 11/27 bars: **BANK-ABSENT** (basket −0.75% over three sessions, flip needs −2%).

## 1. Weekend scan and leg 1 (FDIC, OCC, First Citizens)

| Check | Source, read 11/29 | Result |
|---|---|---|
| Second failure | FDIC failed-bank CSV `fdic.gov/bank-failures/download-data.csv`, 21:19 ET | NOT FOUND: top row United Fidelity 27-Nov-26 (fund 10556), then Nano Banc 25-Sep-26; sha256 prefix `61166c936ac1a076`, identical to the 11/27 pull (LEG4 report §Sources) |
| FDIC actions | FDIC press releases 2026 index, 21:2x ET | NOT FOUND after 11/27: newest three are dated 11/27 (First-Citizens assumes; IT examinations input; October enforcement actions, which card 022 carried) |
| OCC actions | OCC news RSS, 21:2x ET | NOT FOUND: newest item 11/25 (appraisal thresholds); the November enforcement release (nr-occ-2026-104) is dated 11/24; no release on the United Fidelity closing in the feed |
| Fed actions | `federalreserve.gov/feeds/press_all.xml`, 21:2x ET | NOT FOUND after 11/25 |
| FDIC purchase agreement, bid summary | FDIC failed-bank page `bank-failures/failed-bank-list/united-fidelity-bank-fsb` | NOT POSTED: links only to the 11/27 press release and an FAQ; "Last Updated: November 27, 2026"; holding company Fidelity Federal Bancorp is outside the receivership |
| First Citizens filing | SEC submissions, First Citizens BancShares (CIK 798941) | NOT FILED: newest 8-K 2026-11-19 (items 8.01, 9.01), before the failure; Form 4 dated 11/23 is the newest filing |
| FDIC failures API | `api.fdic.gov/banks/failures` | LAGS: lists 4 of the 7 2026 failures and ends at Small Business Bank (7/17); Tioga-Franklin, Nano Banc and United Fidelity are missing. My count uses the CSV |

**Open for leg 1 (unchanged question):** the acquirer's asset discount of about $2.6B against United Fidelity's own Q3 charge-offs of **$362.5M** (FDIC API `NTLNLSQ` 362,454K [Q3 2026], CONFIRMED tonight) leaves about $2.2B to be explained by the purchase agreement (what the receiver kept, any loss share) and the First Citizens 8-K. A retained multifamily pool or a single bidder opens plan branches (b) and (c); neither can be read before the documents post.

## 2. Card SIG-W-20261129-008 and PROME's margin lead (packet 11/29 evening)

**Method:** FDIC BankFind financials API, REPDTE 20260930, `NIMY` (year-to-date annualized margin), read 21:1x ET 11/29.

| Screen | PROME's figure | My pull | Token |
|---|---|---|---|
| Over $1B assets, NIMY ≤ 1.25% | 24 rows | 24 | CONFIRMED |
| Over $1B, NIMY ≤ 0 | 15 rows, 13 foreign branches at 0.00 | 15; the 13 zeros are US branches of foreign banks | CONFIRMED |
| Over $1B, negative | United Fidelity −0.65%, Union County −0.36% | same | CONFIRMED |
| $100M to $1B, NIMY ≤ 0 | none negative | 4 rows, all 0.00, none negative | CONFIRMED |
| **All sizes, negative (my extension)** | not run | **4:** United Fidelity, Union County, Credit First NA (OH, $40M), Private Bank & Trust (GA, $39M) | new |
| **All sizes, GAAP equity ≤ 0 (my extension)** | not run | **4:** Union County (−$69.9M, the only one over $1B), Mauch Chunk Trust PA ($663M, −$3.4M), Phenix-Girard AL ($322M, −$3.0M), Union Banking Co OH ($51M, −$0.6M) | new |

**Union County Savings Bank, Elizabeth NJ (cert 12013), FDIC API cells:**

| Item | Value | Date |
|---|---|---|
| Charter | mutual savings bank (`MUTUAL` 1), FDIC-supervised, est. 1883, 4 offices, no holding company | institutions file 11/27 |
| Assets / loans / securities | $1,410.9M / $340.7M (24%) / $890.0M available for sale (63%) | 9/30/26 |
| Loans | real estate 96.7%; multifamily 5.4%; 1–4 family $187.7M; nonfarm nonresidential $118.8M; noncurrent $3.7M (1.1% of loans) | 9/30/26 |
| Margin (NIMY) | **negative 11 straight quarters**: −0.70% Q1 2024 → −0.36% Q3 2026; positive but falling 1.13% → 0.19% across 2022–23 | quarterly |
| Earnings | net loss in every year-to-date figure since Q1 2022; Q3 2026 alone −$9.8M (YTD −$20.6M vs −$10.8M at 6/30; Q3 ROA −2.72%) | 9/30/26 |
| GAAP equity | **−$69.9M** (−$23.5M at 6/30; negative since 9/30/2022) | 9/30/26 |
| Regulatory capital | total risk-based 15.68%; leverage **7.27%** (13.34% Q1 2022; 7.71% at 6/30) | 9/30/26 |
| Funding | deposits $1,328.2M (−4.2% from $1,385.9M at 6/30/25); estimated insured 84.0%; uninsured $212.1M; brokered $116.2M (8.8%); fed funds and repo $150.0M, flat for five quarters | 9/30/26 |

**Reading (INFERRED, mine):**
- The gap between GAAP equity (−$69.9M) and regulatory capital (leverage 7.27% ≈ $105M of tier 1) implies unrealized losses on the bond book of roughly $175M, excluded from regulatory capital. Not checked at the Call Report (RC-R, RC-B); the API's `EQCCOMPI` −$42.2M matches the year-to-date other-comprehensive-income flow (−$62.9M equity change less −$20.6M net loss), not the accumulated balance.
- Securities fell $140.5M in Q3 while loans rose $34.1M and the quarterly loss doubled: consistent with a loss-taking bond sale reinvested in loans. Not checked at the filing.
- **Shape:** this is the 2023 rate-loss shape (long bonds bought at low yields, funded by deposits now costing more), not United Fidelity's (related-party multifamily, 89% of loans, collateral-dependent nonaccrual). Its loans are clean and small.
- **Runway:** leverage fell 0.44 points in Q3. At that pace it reaches 5% (the well-capitalized leverage line) in about five quarters and 4% in about seven. It would bite earlier if deposits ran and the bond book had to be sold at a loss; 84% insured deposits make a run less likely. A mutual's usual exit is a merger with another mutual.
- **Decision for PROME's ask:** side list, beside Preferred and NexBank (WQ-624 A), labelled rate-shape; read at the 12/31 Call Report (~late Jan 2027): leverage, deposits, securities and any realized losses. Not added to DEWEY's 43-bank pool (DEWEY's; Union County is not in it, grep of `AGENTS/DEWEY/output/` 11/29). No trade: no listed security.
- **PROJECTION (unscored):** under 1 in 10 that Union County fails or is placed in a supervisory merger within 12 months; the meaningful alternative is a voluntary merger announced in 2027. What would change my mind: deposits down more than 10% in a quarter, leverage under 6%, or any public order.

**Containment, one paragraph for Will (PROME's ask):** I rest "containment" on two things, not on any one screen. First, DEWEY's shape test, because it tests how United Fidelity actually lost the money (a related-party multifamily book plus ventures): at 9/30 it found no second bank on its criteria (real-estate ventures 257% of capital at United Fidelity, next 38%). Second, the failure-cause record: all seven 2026 failures were long-flagged banks and five failed on five unrelated causes. The margin screen supports this from a different side: only two banks over $1B bled carry at 9/30, and the second is a rate-loss mutual, not a multifamily lender. Rebel Cole's concentration test is the weakest of the three at separating the next failure from the many banks that will not fail: 175 of 889 banks of $1–10B sit at or above 300% CRE to capital at 9/30 (KB ML-REG-304), almost all with clean loans. **What would overturn containment:** a second failure, capital directive or sudden nonaccrual jump at a multifamily- or insider-heavy bank; at the 12/31 Call Reports (~late Jan), other banks showing United Fidelity's signature (nonaccrual up with past dues near zero, the collateral-dependent election); a sponsor bond default outside the bank (plan leg 2); or Monday's tape meeting the §4 transmission letter. ⚠️ All three screens are 9/30 snapshots; a bank closed in Q4 files no 12/31 report.

## 3. Leg D: the regulator-tempo report against my record

Read: `PROME/reports/2026-11-28_regulator-tempo/REPORT.md` (PARTIAL) and `SOURCE_CHECK_2026-11-28.md` (PROME, 14 claims checked, 11 as written, 3 reworded), both whole; DEWEY's pool packet (`inbox/2026-11-28_from-DEWEY_weak-bank-pool.md`).

### (1) Does my record agree with the four-way scorecard?

| Explanation | Report's verdict | My record | Agree? |
|---|---|---|---|
| H1 faster closing of known problem banks | partly supported as a backlog being cleared, not as a deliberate speed-up | Leg 4: every 2026 failure was a long-known problem bank; at least 4 of 7 had insider or dominance findings. Agrees. Two of seven (Metropolitan, order lifted 2021; West Georgia, new order 109 days old after a 2024 lift) fit "failure after a lifted order" better than "backlog" (PROME's reading; I accept it, n=2) | Agree, with the lifted-order caveat |
| H2 more banks getting worse | not for the industry; true inside the known group | DEWEY's pool: broad weak-bank union flat to down since its 2023 peak (71 avg → 43 at 9/30/26); deep tail below adequately capitalized up from 1.0–1.8 (2022–24) to 4.2–5.7 (2025–26), all under $1B except United Fidelity. My own: Q3 problem loans up at 7 of my 10 names; L180 breadth BROADER on its letter, weak (11/07); REG-03 Q3 CRE NCO rise 1.417×, mostly United Fidelity | Agree; the below-adequately-capitalized tail growth is real but tiny banks. **CORRECTED 11/29 22:45 (CATO RC29-1):** the Texas-form group is not tiny ($46.72B ex United Fidelity, MidFirst $43.83B, Newtek $2.82B); ex U.S.-guaranteed loans both fall out of the form (25%, 31%): `ADDENDUM_sunday-night.md` §A |
| H3 regulators doing less | inputs present, consequences not visible | West Georgia OIG: an asset-quality COMPONENT downgrade supportable from December 2024 (17 months before closing), supervision "generally timely". United Fidelity 31% loss is a concentration story first (leg 4 reading 3). Weak support | Agree; weak evidence either way |
| H4 chance | cannot be ruled out | 7 failures sit inside the 2015 to 2017 range (8, 5, 8) | Agree |

**Where my record disagrees or adds:**
- **Headline count:** say both. 7 of 7 had a public formal action at some date before closing (Kentland now known); 5 of 7 were under an open order for more than two years at closing.
- **Loss-ratio comparison:** the report's 39.0% vs 11.8% small-bank medians mix closing-day and revised estimates (PROME's basis note); on current estimates the 2023–25 median is 30.6%. Direction holds, gap smaller.
- **The advance tell (my addition):** the OCC's 9/17 capital directive was absent from its 10/22 and 11/24 monthly releases (DEWEY, KB ML-REG-338) and visible in the OCC search only at or after closing. United Fidelity's **public** warning was the 9/30 Call Report: total capital 7.26% and leverage 5.82%, below the 8% adequately-capitalized line, posted by the FFIEC about 11/14 and in the FDIC API index of 11/19 (index timestamp `risview_20261119`), 8 to 13 days before closing. So, n=1: at the OCC a directive is not an advance tell; the quarterly capital cells are. The Fed's Small Business Bank directive (6/29, 18 days before closing): when it became public is NOT CHECKED.
- **Problem-bank series:** I carry only the 9/30 count (39) and hold no independent series; the report's table is from the FDIC QBP workbook. No disagreement.
- **FDIC failures API lag:** confirmed again tonight (4 of 7 listed). Any 2026 count built on the API undercounts.

### (2) What I accept

| # | Item | Accepted? | Where it lands |
|---|---|---|---|
| 1 | Kentland: OCC cease-and-desist 4/10/2023 (AA-CE-2023-5), terminated 7/10/2026 | ACCEPTED, correction | LEG4 addendum 11/29; STATUS: prior formal action 7 of 7 (5 of 7 open more than two years) |
| 2 | West Georgia OIG EVAL-27-01 posted, executive summary 11/2/2026; component downgrade supportable from 12/2024 | ACCEPTED, correction (my gap line said not posted) | LEG4 addendum; real estate stays at 2 of 7 (the review is not read by me for cause; PROME's check quotes supervision, not a real-estate cause) |
| 3 | West Georgia loss 31.8% / 33.8% / 34% | ACCEPTED as a basis note; 31.8% stays, labelled "FDIC failures API asset basis ($97.284M / $305.7M)" | LEG4 addendum |

### (3) Forward view to the Q4 profile (~late Feb 2027), unscored, not registered

- **Failures:** central, 2026 ends at 7 (no further closing by 12/31), about 75%. Alternative, an 8th, about 25%: 2026 has run at about 0.6 a month, and DEWEY found four tiny banks below adequately capitalized at 9/30 ($209M combined). An 8th that is one of those four changes nothing; one with no prior public order would.
- **Problem-bank count at 12/31/2026:** central 34 to 40 (removals exceeded additions three quarters running; United Fidelity exits by failure). Alternative, 45 or more: examiners respond to United Fidelity by re-rating concentrated multifamily or related-party books. That would raise the list for supervisory reasons, so it would read as H1 tightening, not H2.
- **What would change my mind:** Q4 additions above removals; a failure with no prior public order (H3's marker); a capital directive at a bank over $1B; the FDIC OIG staffing audit citing delay.
- **Why unscored:** no existing instrument row grades these, and Will's 11/19 rule registers material calls under existing rules only.

## 4. Leg 8 and the pre-open read for Mon 11/30 (existing triggers only)

**Reference closes, Fri 11/27 half session, settled, Yahoo via `market.py` and yfinance, single witness:** KRE $70.35 · SPY $728.32 · IWM $273.79 · WAL $71.38 · OZK $49.37 · FLG $10.75 · VLY $14.27 · EGBN $33.43 · ZION $63.01 · PFF $27.52. The closing was announced on Friday 11/27 after the 13:00 ET half-session close (INFERRED: this desk's 12:45 ET session that day did not carry it; release time not read), so **Monday is the first market test.**

**What I would count as transmission (any one, at Monday's settled close):**

| # | Letter | Source of the letter | Consequence (unchanged) |
|---|---|---|---|
| T1 | KRE's 11/27 → 11/30 return more than 3 percentage points below SPY's, **and** deposits or funding named as the cause (issuer, regulator or reported news) | plan leg 8 | opens the plan's spread branch; logging, no gate |
| T2 | the 10-name bank preferred basket (ZIONP, WAL-PA, OZKAP, VLYPO, VLYPP, CFG-PE, HBANL, HBANM, KEY-PI, TFC-PR) down 2% or more over a 3-session window while HY is still wide | flip datum, `reports/2026-07-30_bank-side-HY-attribution.md` §E | BANK-ABSENT → bank credit participating; the window started Monday completes Wed 12/02 |
| T3 | KRE closes under $60 (−14.7% from $70.35) | `REG-T-01` | 🔴 ALL |
| T4 | a second failure, an FDIC, OCC or Fed action on another bank, or a listed bank naming exposure to Pedcor or Birge & Held, or a small bank disclosing deposit outflows | plan legs 1, 3, 6 | read and route; no gate |

**What I would count as none:**
- KRE within 3 points of SPY, whatever the level.
- A KRE gap over 3 points with no deposit cause named: rates (10Y 4.85% [FRED 11/25]; ^TNX 4.94 vendor [11/27]), the 11/30 month-end index rebalance, or general small-cap selling. I log that as UNATTRIBUTED, not transmission, and re-read Tuesday.
- Single names moving on their own news (FLG, WAL, OZK).
- Basket moves under 2% over the window.

**Not graded Monday (unchanged):** `REG-T-04` stays FIRED, exit run 0; HY [11/27] at FRED (expected about Mon 11/30) counts at my 12/01 row, not tonight and not on the tape. `REG-T-08`: the 11/27 SOFR prints Monday morning (run 0 of 3, +5 [11/25]). `REG-T-02`: graded from the 11/30 close.

**The 11/23 cross-check window, closed tonight on settled 11/27 bars:** basket mean −0.75%, median −0.85% (n 10; worst TFC-PR −3.18%, WAL-PA −1.55%; ZIONP +1.70%); PFF −0.76%; KRE +1.16% vs SPY +0.83%; 11/27 alone basket +0.07%. **BANK-ABSENT** (flip needs −2% over three sessions). Ex-dividend dates for this window were NOT re-checked tonight (checked 11/19 for the earlier window). Since 11/18: basket −0.16%, WAL-PA −2.53%, VLYPP −2.48% (single route, Yahoo).

**PROJECTION (unscored, unchanged from 11/27):** about 80% that Monday shows no transmission on the letter above, because United Fidelity had no listed parent, First Citizens took $4.5B of $5.37B deposits, and the cause is a related-party book. Alternative, about 15–20%: a broad small-bank sell-off on the "more cockroaches" story, KRE 2 to 4 points under SPY; I would count it only with a deposit cause or the basket confirming.

## 5. Leg 5 funding read (PROME packets 11/28 23:07 ET and 11/29 00:28 ET)

- **Parent-group junior debt (Y-9C 9/30, PROME at the cells):** it widens who bears the loss outside the receivership. The consolidated top company carries subordinated notes $196.6M, notes to trust-preferred trusts $61.6M and other borrowed money $69.3M, against $0.1M of top-company cash. About $110M of the junior paper ($56M + $54M) has no identified issuer or holder (PROME's arithmetic, INFERRED). With the bank's equity gone, recovery depends on the group's non-bank assets (UNKNOWN). Who holds it decides whether any of it reaches other banks: UNKNOWN; BANX's 55% mark on the bank's preferred [9/30] is the only holder mark in the record. It does not change the deposit side, which is closed.
- **Naples chain (six recorded instruments):** at this one property the 2023 refinancing released the 2020 bond-backed mortgages the same day, so the 2020 bondholders were most likely repaid then (INFERRED; redemption not read at EMMA) and the loss now sits with the bank's receivership, not with outside bondholders. It is one property; how the rest of the book was built is UNKNOWN.
- **OZK and WAL (their channel entries):** OZK has no holding company, bank-level sub notes, brokered $3.02B = 8.7% of deposits [9/30]; WAL found neither sponsor. No repricing evidence anywhere yet; Monday's tape (T1, T2) is the first test; small-bank debt and preferred marks next at the fund reports.

## 6. Limits

- One quarter-end (9/30) for every bank screen; fields taken as the FDIC API returns them; nothing above checked at a Call Report form.
- Vendor bars are a single witness (Yahoo); 11/27 was a half session.
- The regulator-tempo report's enforcement-count tables and chance test were not checked by PROME or me.
- No trade, spend or external send. Union County, the forward views and the Monday projection are mine and unscored.
