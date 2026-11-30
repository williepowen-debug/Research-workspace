# Helper B: Q3 2026 CRE mREIT census, fixed 11-name cohort

**Pulled 2026-10-28, late evening ET.** Read-only. No repo file was edited.

**Method.** I pulled the EDGAR submissions list for all 11 cohort names plus ABR, ACR, FBRT, CMTG, SACH and LFT, covering filings from 9/20 to 10/28. For each Item 2.02 8-K, I read the EX-99.1 release and the supplement text layer. Q2 comparators come from the Q2 8-Ks and from XBRL companyfacts.

**Tiers.** PRIMARY-READ means I read the filing. DERIVED means my own arithmetic on PRIMARY-READ inputs. SECONDARY means a named outlet.

**Supplement caveat.** The supplements are mostly page images. I read only their HTML text layer, so I did not check chart-only figures (trap #7 shape).

## 1. Who has reported (as of 10/28 evening)

| Ticker | Q3 reported? | Release date / source | Next date if not reported (tier) |
|---|---|---|---|
| LADR | YES | 8-K 10/16 (EX-99.1); 10-Q filed 10/26. PRIMARY-READ | — |
| TRTX | YES | 8-K and 10-Q 10/26. PRIMARY-READ | — |
| BRSP | YES | 8-K 10/27; 10-Q 10/28. PRIMARY-READ | — |
| KREF | YES | 8-K and 10-Q 10/28. PRIMARY-READ | Call 10/29 11:00 ET |
| BXMT | NO | — | **Thu 10/29**: earnings presentation and 10-Q, call 9:00 ET. Date announced by the company 10/7 (SECONDARY, Finviz/BusinessWire repost) |
| STWD | NO | — | **Fri 11/6** before the open, call 10:00 ET. Company release 10/12 (SECONDARY, Finviz repost) |
| ACRE | NO | — | **Fri 11/6** before the open, call 10:00 ET. Company release 10/23 (SECONDARY, Finviz/Placera repost) |
| NREF | NO | — | **~Thu 11/5** before the open, per Earnings Whispers ("confirmed"). No company release found. SECONDARY / UNCONFIRMED |
| RC | NO | — | **NOT ANNOUNCED.** Estimates conflict (EW lists both 11/5 and 11/9 after close). Q3-25 precedent: 11/6. UNCONFIRMED |
| GPMT | NO | — | **NOT ANNOUNCED.** Pattern suggests early Nov (Q3-25: 11/5 after close). UNCONFIRMED |
| ARI | NO (in liquidation) | — | No Q3 release expected. Form 25 filed 10/27; last NYSE day 11/6; SEC deregistration ~11/9; liquidating trust files only 10-K and 8-K (8-K 10/16, PRIMARY-READ) |

**Reporters so far: 4 of 11** (LADR, TRTX, BRSP, KREF). **Non-reporters: 7**, of which ARI will never report on the standard basis.

## 2. Reporters: book value, credit, dividend, actions

### BVPS, 6/30 → 9/30

| Ticker | Basis | 6/30/26 | 9/30/26 | Δ | Tier | Corporate-action check |
|---|---|---|---|---|---|---|
| KREF | GAAP common BVPS (company) | $10.24 | $10.14 | **−$0.10 / −1.0%** | PRIMARY-READ (Q2 and Q3 supplements) | No split or ROC. Buybacks were accretive: 1.6M shares at $7.26 in July. Q3 net loan losses were −$0.11/sh |
| TRTX | GAAP BVPS (company) | $10.95 | $10.85 | **−$0.10 / −0.9%** | PRIMARY-READ | No split or ROC. Bridge: credit loss −$0.11; buybacks +$0.04 (1.16M shares at $8.00) |
| BRSP | GAAP BVPS (company) | $6.81 | $7.08 | **+$0.27 / +4.0%** | PRIMARY-READ | Up because of the GAAP gain on the NNN industrial sale plus buybacks |
| BRSP | **Undepreciated** BVPS (company) | $8.10 | $7.87 | **−$0.23 / −2.8%** | PRIMARY-READ (supplement bridge) | Bridge: buybacks +$0.06; RE impairment −$0.15; change in CECL −$0.12; earnings less dividends −$0.02. **The sign flips with the basis** |
| LADR | GAAP BVPS, **DERIVED** = total shareholders' equity / shares outstanding | $11.27 ($1,429.3M / 126.87M) | $11.61 ($1,463.1M / 125.99M) | **+$0.35 / +3.1%** | DERIVED from PRIMARY-READ balance sheets | Q3 gain on a Jacksonville FL office sale. LADR's own undepreciated BVPS is in the IR supplement, which I did not read |

**Count, per the brief (no cohort verdict):**
- **GAAP basis: 2 of 4 reporters showed BVPS declines**, KREF −1.0% and TRTX −0.9%. Both are about −$0.10/sh.
- BRSP declined **only on its undepreciated basis** (−2.8%); its GAAP BVPS rose 4.0%.
- LADR rose 3.1% (derived GAAP).
- **ARI is excluded from any erosion count.** Its distributions are return of capital (see §3).

### Credit, office, risk ratings, dividend, actions

| Ticker | Q3 provision | Allowance 9/30 (vs 6/30) | Office exposure | Risk-rated 4/5, nonaccrual | Q3 dividend (declared) vs Q2 | Strategic / capital action |
|---|---|---|---|---|---|---|
| KREF | Provision $1.4M, plus a $5.2M loss on a held-for-sale loan. **Realized write-offs $155.9M ($2.70/sh)**, so Distributable loss was −$2.64/sh. The write-offs drew down the reserve: allowance fell, but BVPS barely moved because Q2 had already taken the hit | $187.4M (vs $291.9M 6/30; $201.9M 12/31). XBRL PRIMARY-READ | **24% all-office** (Legacy 18% + Recent 6%) vs **21% at 6/30**. Office outstanding $759.3M of $3,151.5M | **RR5 $329M** principal (Minneapolis office $194M, Chicago office $91M, Carrollton MF $44M); **RR4 $0**. 2Q was RR5 $674M / RR4 $42M. Three resolutions, no downgrades. ⚠️ A chart-layer string reads "15%" at RR5, which does not reconcile to $329M / $3.15B (10.4%); unchecked shape | $0.10, flat vs Q2 $0.10 (that $0.25 → $0.10 cut was in Q2). No October declaration seen | Strategic review (opened 7/21) **ongoing**: $1.46M of review expenses in Q3, no outcome. Redeemed both CLOs ($564M IG). July buyback |
| TRTX | Credit loss expense $8.6M GAAP (−$0.11/sh); $13.0M including REO-related items in the DE bridge | $76.1M total, 147 bp of commitments (vs $80.7M, 179 bp). Balance-sheet allowance $74.0M (vs $77.8M) | **7.9%** office in the property-type mix (supplement text layer; basis not confirmed beyond that) | **RR4 $120.1M** (vs $162.3M 6/30); **RR5 $0** (both quarters). WA risk rating 3.0, unchanged | $0.24 declared **9/17**, flat. No October declaration | **New $50M buyback authorized 10/26**, doubling the prior program. Closed the $1.0B FL8 CRE CLO 10/2 |
| BRSP | Change in CECL ≈ +$7M (general reserve $100M → $107M); no specific reserve. RE impairment −$0.15/sh (undepreciated basis) | $106.3M (XBRL) vs $98.7M; company states $107M ($0.86/sh, 332 bp) | **19% office** of the loan book ($572M of $3,082M) vs 20% at Q2. NNN office is extra: about 16% of net-lease and other RE | **RR4 watch list $187M, 6% of loans** (vs $136M, 5%; +38%). Two office loans downgraded to RR4 (Blue Bell PA, $30M + $30M). No RR5. RR4/5 CECL is $43M of the $107M | $0.16 declared **9/14**, flat. No October declaration | Sold its largest asset (NNN industrial). FL4 CLO closed 10/16. **Activist: CW Investment Advisers / CWRE SSF (Hon Kit Shing, Andrew Freedman), 8.7%, switched 13G → 13D on 9/29** after the board twice refused an ownership-limit waiver. The filing says shares trade at about 57% of undepreciated book (13D PRIMARY-READ) |
| LADR | Provision $13K. **Charge-off $3.5M** (Minneapolis office loan) | $43.6M loans + $0.7M unfunded = $44.3M (vs $47.1M 6/30). PRIMARY-READ 10-Q | **21.7% of HFI loans** ($639.5M office of $2,951.5M). DERIVED from the 10-Q table | **Nonaccrual $60.6M** (one hotel $50.7M, one office $9.9M), vs $129.7M at 12/31. LADR does not publish an RR4/5 table in the release | $0.23, flat | Sold the Jacksonville FL office, adjusting the gain by $34.3M of prior depreciation (a Florida item, so CORAL-relevant) |

## 3. Non-reporters: actions since 9/26 (EDGAR 8-K list, PRIMARY-READ unless marked)

| Ticker | Item |
|---|---|
| ARI | **Initial cash liquidating distribution of $4.10/sh**, declared 10/9, record date 10/20, paid **10/29**. **Ex-date 10/30**, with due bills from the record date through 10/29 (SECONDARY: company release reposted on Finviz; not filed as an 8-K). The proxy range was $3.70–4.00. **⚠️ The ex-date 10/30 price drop of roughly $4.10 is return of capital, not erosion (trap #1).** Form 25 filed 10/27; liquidating trust to follow (8-K 10/16 PRIMARY-READ). Excluded from erosion counts |
| GPMT | 8-K 10/5: amended JPM repo (facility up to $727.0M; assets moved over from the Citi and Morgan Stanley facilities; **Minimum Interest Expense Coverage covenant modified**). 8-K 10/6: reverse-split mechanics (already logged). No review outcome |
| ACRE | 8-K 10/9: **covenant relief.** Minimum tangible net worth cut from $500M to $400M on the Citi, Morgan Stanley and Wells repo facilities (Wells adds 80% of future equity proceeds). 8-K 9/22: sold a North Carolina REO office for $64M (closed 9/18) |
| RC | 8-K 9/28: closed $225M of 10.00% senior secured notes due 2031; redeemed $350M of 4.50% notes due 2026. The 9/18 covenant loosening was already logged |
| BXMT, STWD, NREF | No 8-K 9/20 to 10/28 (Forms 4 and 144 only). **Weak negative:** a dividend can be declared by press release without an 8-K |

**Dividend declarations in October:** none found for any cohort name. Cohort Q3 dividends were declared in mid-September (TRTX 9/17, BRSP 9/14, and per the prior census). ARI's $4.10 is a liquidating distribution, not a regular dividend. **This is the weak form:** EDGAR 8-Ks plus the releases read, with no IR-site check per name.

## 4. Outside the cohort (since 2026-09-26)

| Ticker | Finding | Tier |
|---|---|---|
| FBRT | Reported Q3 on 10/28. Dividend **$0.20, flat** (2026 Q1–Q3 all $0.20; the cut from $0.355 predates the window). Fully converted BVPS $14.26 vs $14.24 (+$0.02); buybacks added $0.55. **Provision $43.1M** (core $37.7M: specific $38.7M, general −$1.0M) vs Q2 $7.2M. Allowance $71.9M vs $54.5M. **Watch list 13 loans, $333.6M: 6 RR4 and 7 RR5.** Buyback extended to 12/31/27 | PRIMARY-READ |
| LFT | 8-K 10/6: regained NYSE $1 minimum-price compliance. **No new dividend action seen** (the 9/18 suspension predates the window) | PRIMARY-READ |
| SACH | 8-K 10/23: annual meeting only (directors, auditor, say-on-pay) | PRIMARY-READ |
| ABR, CMTG, ACR | No 8-K 9/20 to 10/28 (13G/A and Form 4 only). No cut or strategic action found; weak negative. ABR typically declares with Q3 earnings (late Oct / early Nov), which has not happened yet | PRIMARY-READ (absence) |

**Result: no outside-cohort dividend cut or strategic action found since 9/26.** Weak form: 8-K list plus one news search.

## 5. Caveats

1. **The BRSP basis flip** is the main finding to carry forward. GAAP +4.0% and undepreciated −2.8% are both correct, and they point in opposite directions.
2. **LADR BVPS is my own derivation**, not a company figure. LADR's undepreciated BVPS was not read.
3. **KREF write-offs vs book value.** The $155.9M Q3 write-offs are realized recognition of losses reserved earlier, so they barely touch Q3 BVPS. Do not read "−1.0% BVPS" as "light quarter." Distributable loss was −$2.64/sh.
4. **KREF office share rose (21% → 24%) while legacy office was flat at 18%.** The cause is a shrinking book ($1.2B of repayments) plus a new $77.5M Frisco office origination. This is a denominator effect (trap #6).
5. **Cohort read through 10/28 covers only 4 of 11.** BXMT, the largest office-exposed name, reports 10/29.

Sources: EDGAR accessions 0001628280-26-067907 (KREF Q3), 0001628280-26-049023 (KREF Q2), 0001630472-26-000031 (TRTX), 0001717547-26-000072 (BRSP), 0000921895-26-002666 (BRSP 13D), 0001577670-26-000050 / -000055 / -000032 (LADR), 0001562528-26-000035 / -000025 (FBRT), 0001193125-26-424253 (ARI), 0001628280-26-065542 / -063051 (ACRE), 0001703644-26-000038 (GPMT), 0001628280-26-063725 (RC), 0001104659-26-114127 (LFT), 0001682220-26-000067 (SACH); XBRL companyfacts.
Web: https://finviz.com/news/400834/apollo-commercial-real-estate-finance-inc-declares-initial-cash-liquidating-distribution ; https://finviz.com/news/400067/blackstone-mortgage-trust-announces-third-quarter-2026-earnings-release-and-conference-call ; https://finviz.com/news/401414/starwood-property-trust-announces-date-for-third-quarter-2026-earnings-release-and-conference-call ; https://finviz.com/news/407416/ares-commercial-real-estate-corporation-schedules-earnings-release-and-conference-call-for-the-third-quarter-ended-september-30-2026 ; https://www.earningswhispers.com/stocks/nref ; https://www.earningswhispers.com/stocks/rc

---

## Addendum 2026-10-30 — BXMT reported (census now 5 of 11)

**Source:** BXMT 8-K 2026-10-29 (acc 0001061630-26-000099; EX-99.1, EX-99.2) — BVPS, dividend and EPS read by CREED at sec.gov 10/30 (PRIMARY-READ); 10-Q (acc 0001061630-26-000097) read by CREED's verifier 10/30. Recorded as `KB-CREED-091`.

| Ticker | GAAP BVPS 6/30 → 9/30 | Reserve-and-D&A-neutral (DERIVED) | Q4 dividend vs Q3 | Credit events |
|---|---|---|---|---|
| BXMT | $19.31 → $17.06 (**−11.7%**) | $22.50 → $21.63 (−3.9%) | **$0.30 vs $0.47 (−36%) — CUT** | CECL $410M → $606M; 6 newly impaired loans $787.8M (5 office, 1 hotel); $63.9M HFS mark on 8 loans (6 office, 2 MF); new REO Richmond CA mixed-use $82.9M (deed-in-lieu); charge-offs $6.9M |

**Count after BXMT:** reporters 5 of 11; GAAP decliners 3 of 5 (BXMT −11.7, KREF −1.0, TRTX −0.9); **erosion > 3%: BXMT only**; dividend cuts in the cohort **5 of 11** (`VX-10.01`). **`CREED-T-08b` NOT re-graded** — erosion is one name, not cohort-wide; most of BXMT's drop is reserve build plus a held-for-sale mark, not realized charge-offs (adjudicate 'realized' at the full census, not on the cleanest leg). Still to report: NREF Thu 11/5 (company release via repost, SECONDARY), STWD + ACRE Fri 11/6, RC and GPMT undated. ⚠️ No covenant amendment found; TNW headroom is not computable from GAAP equity — do not cite "$38M of headroom".

## Addendum 2026-11-05 — GPMT and NREF reported (census now 7 of 11)

**Sources:** GPMT 8-K + supplement 2026-11-04 (acc 0001703644-26-000043; 10-Q -000044 not read); NREF 8-K 2026-11-05 (acc 0001193125-26-448417, EX-99.1, EX-99.2). PRIMARY-READ by CREED 11/05 at sec.gov. Recorded as `KB-CREED-096`. ⚠️ All GPMT per-share figures are restated for the one-for-ten reverse split of 10/5 (trap #1): $0.10 is the old $0.01, so no new cut.

| Ticker | GAAP BVPS 6/30 → 9/30 | Realized in Q3 | Q4 / latest dividend | Notes |
|---|---|---|---|---|
| GPMT | $56.96 → $44.54 (**−21.8%**) | Write-offs **$25.3M** ($5.25/sh, 9.2% of opening book, DERIVED) of a $60.3M GAAP loss; provision $45.4M | $0.10 (= $0.01 pre-split), flat | CECL $185.9M, 13.7% of commitments; 5 RR5 loans $260.4M, ~45.6% reserved; office 50.8%; fully extended remaining term 0.5 years; cash $44.7M → $38.8M at 11/2; board review continuing |
| NREF | $18.60 → $17.63 (**−5.2%**), per diluted share incl. redeemable NCI | No write-off disclosed; **$21.9M unrealized** add-back, provision $0.46M | $0.50 held (declared 10/26) on guided Q4 EAD $0.42 (0.84x), CAD $0.55 (1.10x) | Life sciences 40.7% of book; MA 31%. Which positions were marked is not stated. Absence from the exhibits is not a clean book. WALTER's figures reproduced |

**All seven reporters:** GPMT −21.8 · BXMT −11.7 · NREF −5.2 · KREF −1.0 · TRTX −0.9 · BRSP +4.0 GAAP / −2.8 undepreciated · LADR +3.1.

| Read | Count | Who |
|---|---|---|
| Cut or liquidating (leg 1) | **5 of 11** | ARI, KREF, RC, GPMT, BXMT |
| BVPS erosion > 3% | **3 of 7** | GPMT, BXMT, NREF |
| Realized write-offs > 5% of opening book | **2 of 7** | KREF 26.4% ($2.70/$10.24), GPMT 9.2%; both already cut |

**Working read, T-08b: NOT FIRED so far; NOT re-graded; the final grade waits for the last three reporters.** Leg 1 is met. Leg 2 is the frozen phrase "realized book erosion ACROSS the cohort", and the erosion so far is mostly reserves or marks in a minority of names, while the one name with large realized write-offs barely moved book because Q2 had reserved it. ⚠️ Updated 11/05: the 5% line is now the ruled term (WQ-620 A, see the Pre-grade note below); the 3% line stays beside the grade, ungraded.

**Still to report:** RC after the close Thu 11/5, call 11/6 8:30 ET (company release via Finviz repost, SECONDARY) · STWD + ACRE Fri 11/6 · ARI never (last NYSE day 11/6).

**Outside the cohort (`KB-CREED-097`, counted nowhere in T-08b):** ABR suspended its dividend 10/30; CMTG and ACR detail in that row.

## Pre-grade note: how leg 2 could be read, written 2026-11-05 13:35 ET, before RC, STWD and ACRE

**Proposal as written at 13:35 ET, for Will; RULED 15:35 ET, see the end of this section. This note changed no term, band or state cell.** The frozen letter is "realized book erosion ACROSS the cohort"; no number or window is in it. Written after seeing 7 of the 10 names that will report, so it is not a clean advance definition.

Write-offs as a percent of opening total equity, XBRL `StockholdersEquity` and allowance roll-forward lines (10-Qs and 10-Ks, PRIMARY-READ via SEC companyfacts, 2026-11-05); KREF 2026 quarters use its reported "Realized loss on loan write-offs" line (8-K EX-99.1, acc 0001628280-26-067907). DERIVED.

| Name | Q2 2026 | Q3 2026 | Four quarters to 6/30/26 | Four quarters to 9/30/26 |
|---|---|---|---|---|
| KREF | 3.9 | 16.7 | 5.7 | 17.3 |
| GPMT | 5.5 | 5.3 | 8.5 | 9.5 |
| BXMT | 0.8 | 0.2 | 15.0 | 14.2 |
| BRSP | 0.1 | 0.9 | 7.7 | 6.7 |
| RC | 1.0 | not reported | 13.6 | 5.5 before Q3 |
| TRTX | 0.0 | 1.2 | 0.0 | 1.2 |
| LADR | 0.0 | 0.2 | 0.3 | 0.6 |

NREF: no write-off disclosed, no tagged line. STWD, ACRE: no tagged 2026 line found; read their filings.

**Bases.** Total equity includes preferred, so these run below the common-book figures in KB-096 (KREF 26.4, GPMT 9.2). On common book, KREF Q2 is about 5.7 ($0.68 on about $11.87, DERIVED), which makes Q2 two names, not one. RC's write-offs are not CRE only. KREF's allowance line shows Q3 $105.9M against the reported $155.9M, and the two are not reconciled, so the reported realized-loss line governs where a company gives one.

**The window decides the outcome.** Same quarter: Q3 2 of 10 so far, Q2 2 names, consistent with the 9/26 NOT FIRED grade. Four quarters: 5 of 10 already over 5% at 9/30, and the same 5 at 6/30, so at a one-half line that window would have fired at the 9/26 grade.

**CREED's proposal:** count a name when write-offs realized in the quarter reach 5% of opening common book, reported line first; reserves, unrealized and held-for-sale marks, return of capital and buybacks do not count; leg 2 is met at 5 of the 10 reporting names in the same quarter. Show BVPS erosion over 3% and the four-quarter count beside the grade, ungraded. Against: write-offs are lumpy, so this is a high bar that might miss a slow spread.

**RULED 2026-11-05 15:35 ET: Will, WQ-620 A, verbatim *"620 A and 621 A"* (`PROME/proposals/2026-11-05_wq620-621-RULED.md`).** The proposal above is now the leg 2 term, as written; encoded at `registry/THRESHOLDS.tsv` and `thesis/THESIS.md`. The note's "proposal only" line is the record of 13:35 ET. On the term, 2 of the 7 reported count (KREF 26.4, GPMT 9.2 of opening common book, Q3), so a Q3 fire needs all 3 of RC, STWD and ACRE. Not a grade.

## Addendum 2026-11-06 — RC, STWD and ACRE reported; census COMPLETE; `CREED-T-08b` GRADED NOT FIRED

**Sources, all PRIMARY-READ by CREED 2026-11-06 at sec.gov:** RC 8-K accepted 2026-11-05 17:04 ET, acc 0001628280-26-071156 (EX-99.1, supplement); STWD 8-K acc 0001465128-26-000030 (EX-99.1) and 10-Q acc 0001465128-26-000031; ACRE 8-K acc 0001628280-26-071276 (EX-99.1, EX-99.2). Recorded as `KB-CREED-109..112`. Earnings calls unheard. RC, ACRE and NREF 10-Qs were not on EDGAR at the grade. WALTER cards 063 and 002 reproduced; WALTER's RC 4.8% is confirmed on the actual opening common book, not September shares.

### The grade: leg 2 on the ruled term (WQ-620 A), Q3, same quarter

| Name | Realized line used | Q3 $M | % of opening common book | Counts (≥5%)? |
|---|---|---|---|---|
| KREF | Realized loss on loan write-offs | 155.9 | **26.4** ($2.70 / $10.24) | **YES** |
| GPMT | Write-offs | 25.3 | **9.2** ($5.25 / $56.96) | **YES** |
| RC | Realized losses on sale of investments, including the $28.7M charge-off of specific reserve | 53.87 | **4.8** (of $1,127.8M) | no, $2.5M short |
| TRTX | Allowance roll-forward | see pre-grade note | 1.2 on opening total equity | no |
| BRSP | Allowance roll-forward | see pre-grade note | 0.9 on opening total equity | no |
| STWD | Realized losses on foreclosed property sales; no Q3 charge-off | 38.4 | **0.6** (of $6,499.0M) | no |
| BXMT | Charge-offs | 6.9 | 0.2 on opening total equity | no |
| LADR | Charge-off | 3.5 | 0.2 on opening total equity | no |
| ACRE | Realized losses on loans | 0 | **0.0** | no |
| NREF | None disclosed; 10-Q not filed | unknown | unknown | not counted |

**Leg 2: 2 of 10, needs 5. NOT MET. Leg 1: MET, 5 of 11 (ARI, KREF, RC, GPMT, BXMT); no new cut (RC $0.01, STWD $0.48, ACRE $0.15, all flat). The legs are joined by AND: `CREED-T-08b` NOT FIRED for Q3.** The verdict does not turn on a close call: counting RC and NREF anyway gives 4.

**RC's line.** The supplement splits the $53.87M into $25.15M realized losses and $28.72M charge-off of specific reserve, which sums exactly. Opening common book: $1,239.206M RC equity less $111.378M preferred = $1,127.828M at 6/30 (DERIVED; the same subtraction at 9/30 gives the company's stated $1,063,143K). Net of tax $51.94M is 4.6%; the charge-off alone 2.5%. RC's book is not CRE only.

### Beside the grade, ungraded, as ruled

| Measure | Reading | Who |
|---|---|---|
| BVPS erosion >3%, Q3, GAAP | **5 of 10** | GPMT −21.8, BXMT −11.7, STWD −8.6, RC −5.7, NREF −5.2. Not over: KREF −1.0, TRTX −0.9, ACRE +0.5, LADR +3.1, BRSP +4.0 (−2.8 undepreciated) |
| Four-quarter write-offs >5% at 9/30 | **5 of 10** | KREF 17.3, GPMT 9.5, BXMT 14.2, BRSP 6.7 (opening total equity, table above), RC 16.8 ($279.6M reported line over 9/30/25 common book $1,663.3M) |

⚠️ **Both of these sit exactly at the one-half line that leg 2 uses, and leg 2 itself sits at 2.** They are not fires and no term moved. Most of the erosion is reserves and marks: STWD's −8.6% is a $336.6M provision against $38.4M realized, and the 10-Q attributes the provision to higher projected rates. Reserves taken now can become realized write-offs in later quarters, as KREF's did (Q2 reserve, Q3 write-off); this grade says only that Q3 did not meet the term. ⚠️ The term was written after seeing 7 of the 10 names.

**Bases.** The four-quarter row mixes bases, named above. STWD: charge-off line $25.0M over nine months (0.4% of 9/30/25 common book $6,864.3M); no Q4 2025 charge-off in the 10-K roll-forward wording (INFERRED from the foreclosure dates), other quarters' property-sale losses unread, and it would take over $340M to reach 5%. ACRE: $3.34M in Q1, 0.7% of 12/31 equity. STWD BVPS is DERIVED: $6,498.963M / 370,628,310 shares net of treasury = $17.54; $5,835.660M / 364,056,685 = $16.03. Its website supplement (undepreciated book) was not read.

**Correction to the pre-grade table above, no grade moves:** its RC row is the allowance line. On the reported line RC's quarters are Q4-25 3.9, Q1-26 8.3, Q2-26 3.4, Q3-26 4.8 of opening common book, and the Q2 same-quarter count stays 2 names.

**Predictions:** `PRED-011` NO-VERDICT (RC $6.44). `PRED-012` FALSE (ACRE $8.86), Brier 0.3025.

## Addendum 2026-11-06 close refresh — RC 10-Q read; `CREED-T-08b` grade holds

**Source, PRIMARY-READ by CREED 2026-11-06 at sec.gov:** RC 10-Q accepted 16:18 ET, acc 0001628280-26-071703. NREF and ACRE 10-Qs were not on EDGAR at this pass; both stay owed.

| RC line, Q3 | $M | Reading |
|---|---|---|
| Realized losses on sale of investments (reported line, distributable earnings reconciliation) | 53.87 | matches the 8-K; **4.8** of opening common book $1,127.8M; RC does not count |
| Net of tax | 51.94 | 4.6 |
| Allowance roll-forward, charge-offs and sales | 32.43 | Bridge 24.36, Construction 1.94, SBA 7(a) 6.14; 2.9, not the term's line |
| Allowance, opening to ending | 250.73 to 234.49 | provision 12.16, time value 3.99, recoveries 0.05; the roll sums |
| Nine-month charge-offs and sales | 90.19 | equals gross write-offs by vintage |
| Non-accrual carrying value | 1,035.1 | $1,327.1M at 12/31; UPB $1,165.0M; allowance $117.0M; all loan types |

**Leg 2 stays 2 of 10. `CREED-T-08b` NOT FIRED stands.** Book $6.44 confirmed, so `PRED-011` stays NO-VERDICT. The $28.72M charge-off in the supplement and the $32.43M table line are not reconciled; the table line includes sales. RC's book is not CRE only. `KB-CREED-113`.


## Addendum 2026-11-30 — NREF, ACRE and ACR 10-Qs read (the items owed since 11/06)

**Source, PRIMARY-READ by CREED 2026-11-30 at sec.gov:** NREF 10-Q acc 0001193125-26-455345 (filed 11/10) · ACRE 10-Q acc 0001628280-26-072306 (filed 11/09) · ACR 10-Q acc 0001193125-26-453824 (filed 11/09).

| Name | Realized write-off, Q3 | Opening common book | Share | Note |
|---|---|---|---|---|
| NREF | $10.9M (previously reserved preferred investment, charged against the allowance) | ~$350.0M at 6/30/26, DERIVED from the equity statement | **3.1%** | Corrects "no write-off disclosed" above (that read covered the 8-K exhibits only). Ridgeview Place's $6.1M consolidation charge was 5/13, Q2 |
| ACRE | $0 on loans (9M: $3.34M, Q2) | — | **0.0%** confirmed | Q3 realized gain on REO sale $7.08M |

**Leg 2 after the 10-Qs: 2 of 10, unchanged** (KREF 26.4, GPMT 9.2; RC 4.8, NREF 3.1). The 11/06 `CREED-T-08b` NOT FIRED grade holds.

**ACR (outside the cohort, KB-117):** covenant compliance stated at 9/30; the EBITDA-to-interest ratio is not disclosed. Morgan Stanley line $68.8M (2 assets) vs $417.4M (12) at 12/31/25; total term and warehouse financing $672.6M vs $1,343.9M. Cause of the drop not traced.
