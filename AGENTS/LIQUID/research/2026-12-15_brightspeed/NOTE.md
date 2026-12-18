# NOTE: Brightspeed's chapter 11 — one company's default, or a sign of wider funding stress?

> **Superseded in part, 2026-12-18:** the index-exit sizes in this note (CCC −8 to −24 bp, HY −2 to −4) are withdrawn. CCC is about 7.1% of HY, not 11%, and CSC Holdings leaves at the same rebalance. Current sizing: `../2026-12-18_due-row/NOTE.md` section 5.

**Written:** 2026-12-15 20:25 EST · LIQUID, one bounded session that PROME (prome-737, laptop) started on Will's word of 20:16 ET 12/15. It brings the Brightspeed read forward from the Wed 12/16 wake. It moves no level, operator, instrument, consequence, forecast or card term. LIQ-12 is NOT graded here; it waits for the 13:30 ET operation on 12/16 (DOCKET line 1534).
**Sources:** read at the primary source tonight unless marked. Extracts are in `SOURCES.txt` beside this file. Basis: FRED ICE figures are latest-revised, pulled through the API at 20:2x ET 12/15, with 12/14 as the last observation. HY revisions have been 0 since 6/25 (KB-LIQ-137). Prices are vendor closes for 12/15 from `fetch.py` (yfinance) and are final for the day.

## 0. Answer first

**Brightspeed is a credit event at one named company. It is not evidence of a general funding freeze.** A named borrower defaulted on 12/15, so my own named-borrower test (gate-069 note §3) now returns **YES for a credit event**. My 14:28 ET answer of NO was wrong: that search covered a limited set of sources and missed the filing. I correct it here. **On funding, the answer stays NO.** The company raised **$2.5B** of new committed money from its senior lenders, fronted by Barclays. Its banker contacted 22 outside lenders and received **six written financing proposals**. A lender market that writes six proposals for a bankrupt telecom company is open, even if the price is high. The company's own explanation of the default is about its business: copper revenue is shrinking faster than fiber revenue grows, the build cost more than planned, and grant rules changed. It ran a deficit for years.

## 1. The filing, read at source (Kroll, case 26-90841, Docket 5 first-day declaration and Docket 6 DIP motion, both filed 12/15/26)

| Item | Figure | Where |
|---|---|---|
| Funded debt | **$11,987M**: first-out revolver $205M, first-out term loans $2,973M, **first-out 10.50% secured notes due 2031 $2,225M**, second-out loans $2,905M, third-out $594M, fourth-out $1,870M (secured total $10,772M); **Embarq 7.995% unsecured notes due 2036 $1,215M** | Docket 5 p.22, p.30 |
| Bonds among those layers | Two issues. The rest are loans, so they are not in a bond index | Docket 5 pp.22–30 |
| Cash at filing | $116M unrestricted; total liquidity $126M | Docket 5 p.31 |
| Cash interest paid, 12 months to 11/30/26 | about $730M | Docket 5 p.41 |
| 2025 | adjusted revenue about $1.6B (from $1.7B in 2024); unlevered free cash flow about −$1.9B | Docket 5 p.38 |
| 12/1 event | **CHII ended its guarantee of the Embarq notes by notice on 12/1/26** | Docket 5 p.30 |
| Payment missed 12/1 | Not stated in what I read. The reported missed "junior notes" coupon (KB-BRK-561, a single relay) fits the Embarq notes' 6/1 and 12/1 schedule. That is my INFERENCE; the declaration does not say it | — |
| Restructuring support agreement (RSA) | signed 12/14 with holders of about 83% of the first-out debt plus the consenting equity holders. Sale process; if the lenders' credit bid wins or no sale closes, the first-out holders take ownership | Docket 5 p.6, p.44 |
| Securitization alternative | could not be done, "principally because of constraints imposed by the Company's existing capital structure ... as well as evolving market conditions" | Docket 5 p.42 |

**The $2.5B of new financing (debtor-in-possession, or DIP, loans) (Docket 6, Rule 4001 summary pp.8–10; marketing history pp.38–40):**

| Term | Reading |
|---|---|
| Lenders | holders of the first-out loans and notes. The commitment is **backstopped by the first-out ad hoc group's steering committee**; **Barclays Bank PLC funds as Fronting Lender**; Wilmington Savings Fund Society is agent |
| Structure | multi-draw term loan with four draws: **$600M on the interim order**, $200M on the final order, $500M after the deadline for indications of interest (sale letter; first indications are due by 3/31/27 per WALTER 028), and $1.2B on the confirmation or sale order or on 7/1/27. A further $500M incremental facility is not committed |
| Price | Term SOFR + **7.390%**; commitment premium 4.00% (added to principal); **backstop premium 9.00%** (in cash); ticking fee 4.50% a year on the undrawn amount; exit premium 4.00%; extension fee 0.75% |
| Maturity | 364 days after the interim order, with extensions available; no roll-up of old debt (the lenders dropped their roll-up proposal, cut the backstop premium from 10% to 9%, and added $500M) |
| Outside market test | PJT contacted **21 third-party sources, plus 1 who came in unasked**: direct lenders, alternative managers and distressed funds. **9 signed NDAs and 6 submitted written proposals.** All were junior to the first-out lenders, who refused to be primed. The second-out group and the Embarq holders declined |
| **First draw approved?** | **UNVERIFIED.** Kroll's First Day Orders page, read at 20:20 ET 12/15, lists 11 signed orders (Docket 20–22, 84–91). **No interim DIP order is among them**, and that list skips docket numbers 23 to 83. The RSA deadline for the interim DIP order is 5 days after the petition date, so **12/20**. Yahoo's report of a Tuesday approval comes only through WALTER's relay, and one web search tonight found nothing. Status: SEARCH-NOT-FOUND at Kroll, not proof that no order exists |

## 2. My tests, applied

**(a) Named-borrower test (gate-069 note §3: a named borrower, lender, facility or market that failed to fund, defaulted or was refused): YES, a named borrower defaulted on 12/15.** On the **funding half, NO**: the borrower was not refused financing. It obtained $2.5B, committed and backstopped. That money costs about 11.5% in cash interest (SOFR 4.14 [12/14] + 7.39) before 17% of fees and premiums on the commitment, which is expensive. My standing question is whether falling prices have turned into a financing constraint, and this case does not establish that. The distress has run since 2023: a "substantial funding need by mid-2024", the 2024 liability-management deal, the October 2026 creditor NDAs and the 12/1 guarantee termination. It did not start with December's widening.

**(b) Parallel test and relative test (FRAME.md, 12/14).** CATO's RC15-3 is answered here because the same tests have to run anyway. **Both labels are reported whenever both qualify (CATO's first option).** The frame's rows are not exclusive: the parallel row is in basis points, the other rows are in percent, and CCC is about 5.8 times BB in level.

| Window (FRED, latest-revised) | ΔBB bp (%) | ΔCCC bp (%) | abs(ΔCCC − ΔBB) | %ΔBB − %ΔCCC | Labels |
|---|---|---|---|---|---|
| 11/27 → 12/14 | +17 (+7.8%) | −35 (−2.5%) | 52 | +10.3 pp | QUALITY-LED (BB-led) only |
| 12/03 → 12/14 | +32 (+15.7%) | +24 (+1.8%) | 8 | +13.9 pp | **PARALLEL and QUALITY-LED** |
| 12/07 → 12/14 | +19 (+8.8%) | +10 (+0.7%) | 9 | +8.0 pp | **PARALLEL and QUALITY-LED** |

(12/03 base: BB 204 and CCC 1,350 on the API pull tonight. CATO quoted BB +26 and CCC +30 to 12/11; my end date is one cell later.) The two labels describe different units and do not conflict. **What matters for Brightspeed: no window reads DECOMPRESSION**, so the weakest tier is not leading. If defaults in the weakest names were driving the selloff, it would show up as DECOMPRESSION. Up to the 12/14 cell, the move is led by the better tiers or moves in parallel, not by CCC. The filing came after that cell.

**(c) Sector test (FRAME A3).** There is no ICE sector OAS for cable or telecom. As a proxy, in XCCC (a Bloomberg-index ETF) the cable, telecom and media group is 18.27% of net assets [12/02]. The broadband names under strain are already in my files: Cable One (coupon grace ends about 12/16; trustee payment funded 12/11, BROCK), Optimum/CSC, and now Brightspeed. It is a sector story, logged as a combination watch (KB-LIQ-184). It is not scored.

## 3. Index membership and the mechanical effect on the HY and CCC cells

**Rules, read at source.** FRED's notes for BAMLH0A0HYM2 (read 20:2x ET 12/15): USD, below investment grade, more than 1 year to maturity, **fixed coupon, at least $100M outstanding, 144A qualifies**, "defaulted securities are excluded". The index OAS is **weighted by market capitalization**. The CCC series is the CCC-and-below subset. ICE Bond Index Methodologies (dated 30 April 2025), p.7: securities are in default "based on their individual legal terms". A "D" rating does not decide it. Standstill or forbearance agreements, and cases where a court-appointed administration prevents acceleration, are not treated as default. The index is rebalanced on the last calendar day of the month, using information up to the lock-out date (the third business day before the last business day). pp.10–11: "Securities in legal default are removed at the next month-end rebalancing ... at the market price on the date of removal."

**Membership.**
| Bond | In the ICE HY and CCC indexes? | Size |
|---|---|---|
| Connect Holding II 10.50% 4/3/2031, CUSIP 20753PAD3, $2,225M, 144A | **Meets every criterion I read (VERIFIED against the rule text); actual membership INFERRED**, with no ICE list of holdings. Supporting evidence: it is XCCC's #3 holding, 1.65% of net assets, priced **60.48** [as of 12/14, BondBloxx page read 20:21 ET 12/15]. XCCC's rated-CCC rule places it at CCC. It was priced 97.98 on 7/31 (N-PORT) | par $2,225M; market value about **$1,346M** at 60.48 |
| Embarq 7.995% 2036, $1,215M | **UNKNOWN.** It is not in XCCC, perhaps because its rating is below XCCC's CCC band, which would still be "CCC and below" for ICE. I have neither its price nor its rating | par $1,215M |

**When it leaves.** A chapter 11 filing normally accelerates an indenture automatically. That makes 12/15 the legal-default date (INFERRED from standard indenture terms; I did not read the indenture). The December lock-out date is **Mon 12/28**, and 12/15 falls before it, so **removal comes at the 12/31 rebalance**. **The bond stays in every cell from 12/15 to 12/30 at its market price.** It is gone from the 12/31 cell or the first January cell; which of the two, the pages I read do not say (UNKNOWN). **A narrowing on 12/16 cannot come from removal** (agreeing with CATO).

**Size of the effect.** The bond's ICE weight is UNKNOWN. I bound it at **1.0% to 1.65% of CCC**, taking the upper end from the XCCC proxy, a different index. In the HY index it is about one-ninth of that (CCC is roughly 11% of HY by value, an ASSUMPTION, not read). The bond's spread to the 5-year Treasury (4.70 [12/14]) follows from its price: 60.48 → about 2,170 bp; 50 → about 2,830; 70 → about 1,680; 40 → about 3,670 (yield to maturity on a semiannual assumption, not ICE OAS).

| Effect | CCC cell | HY cell |
|---|---|---|
| 12/15 price move, 60.48 → 50 (filing priced as worse) | **+7 to +11 bp** | about +1 |
| 12/15 price move, 60.48 → 70 (filing priced as a relief: the RSA hands this layer the company) | **−5 to −8 bp** | about −1 |
| **Removal at the 12/31 rebalance** (bond at 50 to 60) | **−8 to −24 bp, one time** | **−2 to −4 bp** |
| Embarq notes, if they are members | adds to both lines; size UNKNOWN | small |

**What to expect, so neither direction is misread.** The 12/15 to 12/30 CCC cells carry Brightspeed noise of up to about ±10 bp. The HY cells barely move. **The first cell after the month-end rebalance will show a one-time CCC drop that is not relief.** An analogy, with no attribution of cause: the 11/30 cell (the last rebalance) moved CCC 1,409 → 1,371 (−38) and HY 368 → 360. One partial pointer for 12/15: the XCCC fund's market price was **+0.03%** on 12/15 (27,586 shares, thin trading). That is weak evidence that the bond did not collapse on the filing; the fund's NAV is not yet published. **Tomorrow's XCCC holdings (as of 12/15) give the bond's filing-day price directly.**

## 4. Does it connect to 12/15's fall in managers and lending funds?

**It is a candidate cause, not an explanation.** The comparisons below are evidence; none of them tests the claim (Will 12/12).

| 12/15 close (vendor, `fetch.py`) | Change | 12/14 |
|---|---|---|
| **APO (Brightspeed's sponsor)** | **−0.53%** (smallest of the managers) | −3.93% |
| ARES / BX / KKR / OWL / BLK | −1.40 / −1.85 / −2.47 / −2.20 / −1.04% | −3.93 / −2.18 / −3.23 / −3.36 / −1.37% |
| ARCC / OBDC / BXSL / FSK / BIZD | **−5.07** / −2.77 / −2.11 / −2.09 / −1.93% | +0.49 / +2.75 / +1.92 / +1.48 / +0.93% |
| SPY / QQQ / KRE | −1.27 / −0.83 / −2.13% | −1.11 / −1.37 / −1.58% |
| HYG / JNK / XCCC / LQD | −0.04 / −0.02 / **+0.03** / +0.07% | −0.03 / −0.05 / −0.03 / +0.20% |

- **Against Brightspeed as the driver:** the sponsor fell least. The managers' biggest drop came on **12/14**, before the filing was public, though the RSA was signed that day. On 12/15 the HY bond funds were flat while stocks fell 1.27%.
- **For a lender-side link:** the business-development companies (BDCs, the listed private-credit lending funds) fell on 12/15 after rising on 12/14. ⚠️ **ARCC's −5.07% may include a dividend ex-date** (its usual December ex-date falls mid-month). The vendor's dividend pull returned nothing, which proves nothing. Until checked, the BDC drop is partly UNKNOWN. **No BDC holder of the second-, third- or fourth-out loans is established** (BROCK's work; WALTER 028).
- **Discriminators, by Wed 12/16 or Thu 12/17:**
  1. **The 12/15 FRED cells.** DECOMPRESSION (%ΔCCC − %ΔBB > +5 pp on the day or over 12/14 → 12/16), after removing the ±10 bp Brightspeed term above, would point to a credit tail or default channel. Continued PARALLEL or QUALITY-LED readings point to broad risk-off.
  2. **XCCC holdings as of 12/15:** the bond's filing-day price, plus the other cable and telecom names. If they reprice together, that points to a sector channel.
  3. **DTCC 12/15 and 12/16 files**, CoreWeave and Oracle 5-year CDS (Oracle's 10-Q came out at 16:10 ET 12/15, so 12/16 is the first file that can react, per VULCAN): these test the AI channel, the other named candidate.
  4. **The 12/16 repo operation (LIQ-12)** tests the funding channel. 12/15 was a tax and settlement date, so a draw that day is calendar-driven. My change line remains a ≥ $5B facility draw on a non-calendar day.

## 5. What it changes in my gates (by each gate's own letter; no letter is edited)

| Gate | Effect |
|---|---|
| GATE-HY-REKILL | none: HY 385 [12/14] is 125 above 260; the removal effect is −2 to −4 bp |
| **GATE-LIQ-069** | No state change. L1 is already counted (4 of 5 legs). ⚠️ **Caveat on every L1 read from 12/15 to 12/30:** the "CCC flat within 15 bp" test carries up to about ±10 bp of Brightspeed noise, and the first post-rebalance cell carries a one-time −8 to −24 bp. Brightspeed is not an AI borrower |
| GATE-LIQ-072 | none (the bond is not IG) |
| GATE-LIQ-079 / LIQ-10 | none: a $600M DIP loan funded through a bank's fronting line does not move repo |
| GATE-LIQ-076 | none |
| LIQ-08 / LIQ-09 | Their windows end at the **12/30** observation, before the 12/31 rebalance (letters read tonight), so removal does not reach them. Price noise is about ±1 bp on HY |
| Named-borrower test (note, not a gate) | **YES, a credit event; NO, not a funding event.** The 14:28 ET NO is corrected in STATUS |

## 6. Forward view (unscored; no registered row asks this question)

- **Expected through Tue 12/22:** HY moves with stocks, roughly between 375 and 400. CCC is noisy (±10 bp of Brightspeed price). Funding stays quiet outside calendar dates. Brightspeed adds no funding pressure. My odds that Brightspeed is the main cause of the 12/15 fall in managers and BDCs: **about 10%**. The rest I put on broad risk-off with stocks plus a possible ARCC ex-dividend effect. These odds are UNSCORED.
- **The meaningful alternative (about 20%):** a broadband and telecom cohort repricing becomes a CCC sector leg. Cable One's grace period ends about 12/16, Optimum is already strained, and Brightspeed has now filed. That would read DECOMPRESSION on the 12/15 to 12/17 cells, with the XCCC cable names repricing together.
- **Counterevidence to a macro default wave (ISHM packet, 20:23 ET 12/15, read at Cass):** November freight shipments were +6.9% year on year, and the J2 freight test is NOT-MET. Freight is not leading the HY move. Caveat: part of the volume is restocking ahead of tariff changes.
- **What would change my mind toward funding stress:** a facility draw of $5B or more on a non-calendar day; EFFR at or above IORB; a quiet-day 99th-percentile SOFR at +15 or more over IORB; a second sponsor-backed default inside two weeks; or a DIP or refinancing that is pulled or refused at a named borrower.
- **Through month-end:** the first post-rebalance CCC cell shows a one-time drop of about 8 to 24 bp. ⚠️ Read it as index mechanics, not as healing.

## 7. Stops and limits

No site refused or challenged a request (Kroll, ICE, BondBloxx, FRED API, yfinance; one request each). The XCCC page contains the word "challenge" in its scripts but served full data. Quartr was not called. Not read: the indentures, the interim DIP order (none listed), the Singh and Gray declarations, any ICE list of holdings, the bond's 12/15 price, the Embarq notes' price and rating.
