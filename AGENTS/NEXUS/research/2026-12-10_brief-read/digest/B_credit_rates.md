## NEXUS digest, reader 1 of 3: twelve briefs, read whole on 2026-12-10 (evening ET)

**Baseline:** c136b57163 (2026-12-08 10:29 ET). For each brief, `git diff c136b57163..HEAD` shows what moved. I also checked that each brief's STATUS pin matches the desk's latest STATUS commit (git log only; I did not run the brief_pin_check script, because my instructions forbid running scripts):
- **Pin matches the latest STATUS commit:** LIQUID 4fe041d719 · HENRY 5318ca1ce1 · REGINALD f3b5f6c815 · GIBBS c486dbd9e5 · FLG 28bdcf6d20 · WAL bba1d966e8 · SHADE a6cd768ca0 · VIOLET 8201acbe9a.
- **No hash pin in the header:** BOND, RED, HOMER. Each brief shares its commit with the latest STATUS commit (5d59acffcb, 3cfdc6ad6f, 3bb0191cb4).
- **CORAL:** says "see git log" and names a prior pin of 1733e792e1. The latest STATUS commit is 14e9f4ed83, the same commit as the brief.

**Which briefs include the 12/09 Fed hike, the 12/10 CPI print and the 12/10 selloff:**

| Brief | Fed 12/09 | CPI 12/10 | Selloff 12/10 |
|---|---|---|---|
| VIOLET (18:00 ET 12/10) | not mentioned | yes | yes |
| REGINALD (16:42 ET 12/10) | yes | no result stated | yes |
| BOND (13:3x ET 12/10) | yes | not mentioned | no |
| RED (11:2x ET 12/10) | yes | yes | no |
| GIBBS (10:19 ET 12/10) | yes | no | no |
| CORAL (09:3x ET 12/10) | no | no | no |
| LIQUID (09:10 ET 12/10) | yes | yes | no |
| HENRY (09:09 ET 12/10) | yes | yes | no (pre-open only) |
| FLG (12/09) | no | no | no |
| WAL (12/09 evening) | says "not read" | no | no |
| SHADE (12/09 17:29) | no | no | no |
| HOMER (12/09 10:06) | no | no | no |

---

### LIQUID
- **HEADER:** "**As of:** 2026-12-10 09:10 ET (December 10 line, due-row wake D:L1497) | STATUS commit: `4fe041d719e67e10b2b570cac87b0aa386660b86`; earlier: 2026-12-09 14:01 ET (… FOMC read; its STATUS commit 11ac991e59); earlier: 2026-12-09 (… D:L1527; 93995feb68) …"
- **VIEW:**
  - CoreWeave credit eased into the hike.
  - Funding is quiet; the Fed hike changed nothing in the plumbing ("J3 NO").
  - Credit is following the S&P, not the chips. Banks are falling without credit following.
  - HY forward view (unscored) is centred on 345 to 380.
- **MOVED SINCE 12/08:**
  - **CoreWeave 5Y CDS:**
    - 1,211 clean [12/04], then 1,128 [12/07], 1,117 [12/08], and 1,112 clean / 1,159 dirty [12/09, 09:10 ET]. Source: DTCC 12/04 to 12/09 files, PROVISIONAL.
    - TERRY card leg (b) (1,200 clean) NOT MET 12/07 to 12/09. The 1,000 kill is not met.
    - The 12/10 prints post about 20:15 ET 12/10.
  - **Oracle 5Y:** about 398 [12/09]; 395 to 411 [12/08], consistent with Bloomberg 404.9 [12/08]; about +90 since 11/06. Ratings NOT re-verified.
  - **NVIDIA 5Y:** about 124 [12/01] to about 137 [12/09] (approximations, sign-uncertain upfronts).
  - **Funding:**
    - SOFR 3.91, 99th 3.99, +9 over IORB 3.90 [12/09].
    - Standing repo facility $0.009B [12/09]; $0.002B at 08:15 on 12/10 at the new 4.25 rate.
    - Earlier: SOFR 3.91, 99th 3.99 [12/08]; standing repo $0.106B [12/08]; 4-week bill 4.10 [12/08] and 4.17 bond-equivalent [12/09 close].
  - **Baa − 10Y:** 1.56 [12/04] (20-observation change +4). BKX −18.7% from 8/14.
  - **Credit:**
    - HY 360 (−3), BB 214 (−3), CCC 1,359 (−5) [12/08, first-published]. 12/07: HY 363, BB 217. 2026 high HY 377 [11/25].
    - On 12/08 the S&P rose 0.48% and the chip index (^SOX) fell 0.65%.
  - **Gates:**
    - 069 L1 NOT FIRED (BB 6 bp under 220); legs fired still 3.
    - RED's decoupling test NOT MET. REKILL 0 of 2.
    - 076: 1 of 3 (W3 not met; VIX 21.83 [12/08], 20.73 [12/09 close]).
    - 079 NOT ARMED (+9 bp [12/08]).
    - 069 L4 cannot fire on 12/09 (all four names rose; CoreWeave +4.61%).
  - **FOMC read (14:00 ET 12/09):**
    - Hike of 25 bp to 4.00 to 4.25. From 12/10: IORB 4.15, standing repo 4.25, reverse repo 4.00, primary credit 4.25.
    - No reserve-purchase restart; no standing repo change. LIQ-12 stays 40%.
  - **Treasury delivery fails:** $73.5B [as-of 11/25, NY Fed primary dealer data], 21st percentile since 7/2024.
  - **Nvidia 10-Q** (filed 16:41 ET 12/09): says neocloud partners have had capital-raising delays; $118.0B of guarantees booked as credit derivatives, of which $3.5B is for neoclouds.
  - **12/09 close:** STRC $93.86.
  - **New forward view (unscored):** HY 345 to 380 to year-end about 60%, above 377 about 20%, under 340 about 20%. "the soft November core (+0.245% m/m) trims January-hike risk, but HY has been pricing equities, not rates (KB-LIQ-172)."
  - The November 30 and November 29 lines were rotated (crc32 e5953a46, 18c597cf).
- **CROSS-DOMAIN / CALIBRATION:**
  - Nscale headline (build paused, Nvidia backstop talks stalled) is held at "headline-level".
  - BROCK owns the X1 relative half and Cable One's financing before about 12/16.
  - December Fed pricing is ORACLE's.
  - Limits: cross-currency basis, swap spreads, prime-brokerage margin, repo haircuts and Treasury bid-ask are not reachable. "A clean sweep means no stress in what is visible, not no stress."
  - Registered predictions (made before 11/05): LIQ-08 HY ≥400 by 12/30, 10%. LIQ-09 HY ≤320 on 12/30, 38%. LIQ-10, 5%. LIQ-11 standing repo ≥$25.0B on 12/31, 30%.
- **FORWARD:**
  - 12/09 FRED ICE cells (not posted at 09:10 ET 12/10).
  - 076 W2 as-of 12/02 ("this afternoon").
  - First post-hike SOFR Fri 12/11 08:00 ET.
  - DTCC 12/10 prints about 20:15 ET 12/10, with an added Nvidia probe.
  - Reserve-purchase restart timing about 12/11.
  - Hertz Class B funding condition by 12/31.
- **NEXUS-NAMED:** none (only rotated-archive filenames).
- **FLAGS:**
  - The Scope line is still "Tuesday December 1".
  - The test table rows (069/076/079) carry November dates and "Next review December 2".
  - The closing "Next:" paragraph lists 12/01 to 12/04 tasks as future. These are superseded by the dated lines above them but still read as live.
  - LIQ-09 (HY ≤320 on 12/30, 38%, registered) sits beside the new unscored view "under 340 about 20%". These are inconsistent unless the 38% is read as frozen history.
  - Pre-dates the 12/10 selloff and the 12/09 HY cell (365, which VIOLET and REGINALD report).

### BOND
- **HEADER:** "**Last refresh:** 2026-12-10 13:3x ET Thursday, PROME due-row wake (D:L1500). Rewritten because a figure changed: the 12/10 30Y-R graded clean, counter 4. Prior refresh 12/09 19:0x ET …" No STATUS commit hash.
- **VIEW:**
  - Rates: the Fed hike day was a bull flattener, mostly real yield.
  - Credit is not leading.
  - Auctions are clean (counter 4). Sleeve FLAT, NO-ADD.
- **MOVED SINCE 12/08:**
  - **FOMC 12/09:** +25 bp to 4.00 to 4.25%, 2027 median dot 4.625 (source: "HENRY via WALTER").
  - **Treasury par 12/09:**
    - 2Y/10Y/30Y 4.78/4.92/5.31 (−5/−9/−7 bp).
    - 2s10s 14 (−4, a bull flattener); 5s30s 53 (0).
    - Real 10Y 2.81 (−7). ACM 0.6150 [12/08]. 30Y run 107 days ≥5.00 [DGS30 through 12/08].
  - **Fed path:** strip peak Sep-2027 4.730, +84 bp vs EFFR 3.89 (vendor bars after the evening reopen, not settlement). "2027 dots about as priced."
  - **Credit:**
    - HY 360 [12/08], after 363 [12/07] and 355 [12/04]; VX-BND-02 stays 4. CCC 1359, IG 95 [12/08].
    - VIX 21.83 [12/08] (VIOLET's close).
    - Issuance $6.4B in the week to 12/4. VX-BND-07 NOT MET.
  - **Auctions:**
    - 30Y-R `912810UY2` 12/10 REGISTERED CLEAN: indirect 70.78 vs I′ 63.89, dealers 8.13%, cover 2.57, high yield 5.300%.
    - 10Y-R 12/08 clean. Counter 4.
  - **Buyback 12/8 (20–30Y):** offered $15.971B, accepted $0.910B of the $6B cap.
  - **Japan:** SAM graded Japan's 30Y auction 12/08 AMBIGUOUS (cover 4.432, tail 1.3 bp).
  - **Oracle 2045/2049 bonds** (new row KB-BND-664): Treasury leg 0.46 to 1.02 points; spread 1.45 to 1.75; long end since 9/30 about −33 bp, about +3.3 to +3.9 points.
  - **New funding-lapse row:** if no law by 12/11, a lapse from 12/12. CONDITIONAL items: the 12/17 announcement, the 12/22–12/29 auctions, the 12/22 buyback, Treasury's daily curve, and BND-35.
- **CROSS-DOMAIN / CALIBRATION:**
  - "LIQUID owns tier verdicts"; funding is "a question for LIQUID's funding verdict (PLUMBING)".
  - HANS owns OAT/France. SAM owns the yen. VULCAN owns Oracle credit. Odds are ORACLE's.
  - "2027 dots about as priced (BOND to QUBE)."
  - Gaps: no pulled deal named; FR2004 as-of 12/02 and H.4.1 custody as-of 12/09 not posted at 13:19 ET 12/10.
- **FORWARD:**
  - FR2004 as-of 12/02. A second long-end build fires VX-BND-04's upgrade leg. BND-36 needs ≥$156.8B on as-of 12/9 ($3.0B short).
  - 12/17 Treasury announcement; 20Y-R 12/22 and 5Y TIPS-R 12/23 (CONDITIONAL on a lapse).
  - VX-BND-13 steps down to 2 about 12/24.
  - MOF month-end about 12/30.
  - BND-35 to 37 resolve 12/17 to 12/31. BND-37: PMMS ≤6.97 by 12/31, not met.
  - Next NBIM review 1/25/27.
- **NEXUS-NAMED:** none.
- **FLAGS:**
  - No mention of the 12/10 CPI or the selloff.
  - The Japan row still says "next H.4.1 12/10" with custody at $2,528.067B [12/02]. REGINALD reports H.4.1 primary credit $8.859B [12/09] at 16:42 ET, so H.4.1 has since posted.
  - The Capital row still lists "a registered I′ fire at 12/10" as a live condition, while the Auctions row grades 12/10 clean.
  - PMMS is 7.21 [12/3]; no 12/10 PMMS.

### HENRY
- **HEADER:** "**As of:** 2026-12-10 09:09 ET | STATUS commit: `5318ca1ce1`"
- **VIEW:** "November core CPI +0.245% m/m (0.2), the third deceleration (0.335, 0.296, 0.245); headline −0.083% on gasoline (−8.6%); shelter +0.41 and food at home +0.65 stayed firm." Pre-open ES −0.6% after the print and about −1.5% overnight "on the Nscale AI-financing pause (timing match, INFERRED)". "the bond market prices less than the dots."
- **MOVED SINCE 12/08:**
  - **CPI:** as above [api.bls.gov, 09:03 ET 12/10]. Claims 193,000 (FRED). 10Y steady at 4.94 pre-open.
  - **HEN-66 (January hike):** scored 0.40; DISCRETIONARY 0.42 (was 0.55 before CPI). TERRY's cancellation leg (a) NOT MET.
  - **Futures:** about 76% (Feb − Jan = 16.5 bp ÷ 21.77 bp; vendor 08:56 ET).
  - **Correction:** "my 12/09 '60%' and '68%' double-subtracted … correct figures are about 69% and 78% (ORACLE had 78)".
  - **Venue odds (ORACLE's):** Kalshi 69, Polymarket 64.5 at 12/09 14:08 ET.
  - **12/02 grading order:** RANGE (12/09 close).
  - **Credit (FRED 12/08):** HY 360, CCC 1,359, CCC−BB 1,145.
  - **Gamma:** vendor flip about 7,388, about 130 over the 12/09 close, negative. Cboe "stopped for good".
  - **Levels:** 200-day 7,372.76 (was 7,368.83), 50-day 7,533.78 [vendor 12/09].
  - **KRE:** $65.15 (12/9), "15 cents over yellow". Bank index 1.6% above its 20% drawdown line (WALTER).
  - **Removed since 12/08:** HEN-65 RESOLVED-MISS (Brier 0.16); HEN-63; the 80/5/10/5 odds; the "to Fri 12/11 under 7,000 about 25%" odds; the Nvidia-on-time 55%.
- **CROSS-DOMAIN / CALIBRATION:** venue odds are ORACLE's. Bank-index figure via WALTER. One TERRY packet 12/10 (92fae9ad0a). "No threshold level, band, trade, card or gate changed."
- **FORWARD:**
  - 30Y reopening 13:00 ET 12/10. View: quiet, 10Y 4.88–5.00; alternative, a weak auction lifts the 30Y over 5.35.
  - Funding ends Fri 12/11: a lapse stops PPI 12/15 and PCE/GDP 12/23, and "can blank payrolls 1/8 and CPI 1/13 before the 1/27 FOMC".
  - BoJ 12/18.
- **NEXUS-NAMED:** none.
- **FLAGS:**
  - Pre-dates the 12/10 cash session and selloff.
  - KRE $63.75 [12/10] (REGINALD) is below HENRY's $65 yellow line; HENRY does not record it.
  - No 12/10 S&P close against the yellow 7,200 / orange 7,100 / red 7,037.04 lines.
  - The 30Y-R outcome is not in the brief (BOND graded it clean, 5.300%).

### RED
- **HEADER:** "**Status:** 🟠 **vS80-b (2026-12-10 11:2x ET). HOLD 72 · net-bear 68, unchanged … CHG-RED-057 now STRONG (was MODERATE).**" No STATUS hash; the commit is 3cfdc6ad6f, timed 11:19:32.
- **VIEW:**
  - The bear holds levels; HOLD 72 / net-bear 68 unchanged.
  - The AI-funding challenge CHG-RED-057 went STRONG on Nscale Monarch under Will's WQ-883 B. "Mechanism read: rationing reaching contracted tenants through weak sponsors, not AI funding failing." It "Moves no weight, tripwire or trade."
  - The weights after CPI are unchanged.
- **MOVED SINCE 12/08:**
  - **S80-b (12/10 11:1x):** CHG-RED-057 MODERATE → STRONG under Revision 2.
    - Will: "I think we SHOULD count this a borrower losing funding. It seems significant to me."
    - Nscale Monarch (West Virginia; Anthropic agreements up to about $44.6B). Issuer statement read at Lootpress ("as we address project financing", close expected Q1 2027). The S-1/A says there are no binding commitments.
    - Bloomberg legs unread and unweighted.
    - Disclosure: "Anthropic is the named tenant; the fleet runs on Anthropic models."
  - **S80 (12/10):**
    - CPI core +0.2 (+0.245), headline −0.1; 3-month rate 3.25 Table A, 3.56 index.
    - FT-08 HOLDS. RED-28 resolved EVENT FALSE, CORRECT (modal 82%). The January print exits only on December core ≤0.1.
    - FOMC branch A (2027 dot 4.625).
    - Nvidia 10-Q: CHG-057 MODERATE at that time. O3 SPLIT: a new guarantee-accounting policy (credit derivatives, $450M asset). O7 open to 12/31. RED-32 not met.
    - WQ-871 A encoded (Revision 1).
  - **S79-e (12/08):**
    - Oracle Q2 results Mon 12/14 after the close; the O7 route is HELD pending WILL_QUEUE row 871.
    - Recession estimate re-derived 4–12% → 2–8%.
  - **Scorecard:** 15 CORRECT, 11 WRONG, 6 ACTIVE (was 14/11/7).
  - **Thesis:** "Next re-derivation … after any registered fire or the January CPI."
  - **FT-08 exit** moves to the January CPI (December core ≤0.1).
- **CROSS-DOMAIN / CALIBRATION:**
  - Sends: TERRY (CHG-057 STRONG, 🟠); PROME (WQ-883 encode, 🟠); LIQUID/BROCK/TERRY (12/04 'one name' challenges ML-RED-354); VULCAN, OTTO.
  - Waits [2026-12-05]:
    - TERRY/VULCAN: CoreWeave loan final terms.
    - LIQUID: ICE 12/04 cell (by Mon 12/07).
    - VULCAN: Nvidia 10-Q O1–O7 (by 12/09).
    - OTTO: V4 (12/16).
    - CORAL: FEMA household aid for Seminole/Volusia/Lake plus NFIP reload (12/31; reload about 12/15). "no aid plus claims well above 2022 … moves the flood-transmission alternative from ~15% toward ~30%".
  - Uncertain about:
    - whether credit fades with the VIX (VIOLET's base case) or decouples;
    - the 2-year's fall beside a priced hike;
    - the BB move by issuer.
  - Diverges from the fleet: widening is broad, not AI-concentrated; HY retracement does not un-fire FT-02 until <300 ×3; "a hiking Fed is not a rescue".
- **FORWARD:**
  - Oracle Q2 Mon 12/14 after close / RED-31 Tue 12/15; CHG-057 re-review 12/15; 055 FT-11 classifier 12/15.
  - OTTO V4 Wed 12/16; 054 bank-put book 12/21.
  - RED-25, 26, 27, 30, 32 resolve 12/31. RED-27: HY peak <3.95 to 12/30, 68%. RED-32: 10%.
- **NEXUS-NAMED:** "*Brief format follows the NEXUS_BRIEF schema (R3 + amendment 7). Rewritten at closeout only when a figure, threshold, or cross-desk send or wait in it changed (NEXUS schema section 4.1, WQ-719 A). Kept under the 32,550 B read budget by whole-file rotation to `reports/`.*"
- **FLAGS:**
  - The Open challenges line still reads "057 AI funding 12/15, 10-Q interim read S80 MODERATE", while the header says STRONG.
  - The Forward table keeps the Nvidia 10-Q (12/09) and FOMC (12/9) as open 🟠 rows although S80 graded both.
  - The WAITING FOR table is dated 12/05 and lists past-due items (ICE 12/04 cell by 12/07; Nvidia 10-Q 12/09) with no resolution.
    - BOND reports HY 355 [12/04] (+7). RED's break test was "+10bp or more with BB leading", so on BOND's figure it appears unmet, but RED has not graded it.
    - CORAL's 12/07 Seminole/Volusia aid answers part of RED's CORAL wait; RED has not taken it in.
  - VIEW cites HY 360 [11/30] and CCC 1,371 [11/30]. Tape and daily monitors are 12/03 to 12/05 (KRE 66.77 [12/04], USD/JPY 160.93).
  - NEXT DECISION POINT still says "none discretionary before 12/04 payrolls".
  - Header stamp is "11:2x ET"; the commit is 11:19.
  - Pre-dates the 12/10 selloff.

### REGINALD
- **HEADER:** "**As of:** 2026-12-10 16:42 ET, D:L1501 and D:L1476 after-close grades (PROME prome-82 wake): REG-38 window ending 12/10 −0.75%, NOT TRUE (PFF −1.31%); H.4.1 primary credit $8.859B; final capital rules = relief; HY 365 [12/09]; KRE $63.75 | STATUS commit: `f3b5f6c815`"
- **VIEW:** severity concentrated, not tier-wide. The 12/10 broad selloff had "no credit leg". The rate level is in KRE's price. Final capital rules are relief for regionals.
- **MOVED SINCE 12/08:**
  - **12/10:**
    - REG-38 window 5 NOT TRUE: basket −0.75% (12/07 → 12/10), PFF −1.31%.
    - 12/10 alone: basket −0.59%, PFF −1.39%, KRE −2.15% ($63.75), SPY −2.93%, HYG −0.51%, 10-year flat, VIX 26.23.
    - Window 6 (to 12/11) at −0.09%; needs about −1.9%.
    - WAL $63.02; REG-T-02 run 0. WAL $400M buyback 8-K 12/10.
    - H.4.1 primary credit $8.859B [Wed 12/09] (from $9.125B); "my mind-changer NOT met".
    - Final capital rules (11:45 ET 12/10, effective 1/1/2028): Category III/IV −3.6%, under $100B −7.9%, AOCI five-year phase-in; "my AOCI bear row closed".
    - HY 365 [12/09], CCC/HY 3.75×, SOFR−IORB +1 [12/09].
    - Will's 5% question answered: 10-year +76 bp over the year, KRE −6.1 points vs SPY, fit −5.4 to −8.5; since the 10/05 yield peak a 38 bp fall gave no relief. "BOND's 12/09 bull flattener withdraws my curve inference for the 12/09 lag."
    - "Stooq stopped (bot challenge)."
  - **12/09:**
    - REG-38 window 4 NOT TRUE: −0.55%, PFF −0.44%, HYG −0.01%.
    - Unscored: a window fires by 12/11 about 3% (was 10%); the registered 10% stands.
    - KRE −0.73% to $65.15 vs SPY +0.05%; bank preferreds +0.50%, PFF +0.55%, HYG +0.17%: "equity-only, no credit leg".
    - KRE ≥ $68.32 by 12/11 about 10%. FOMC 12-0.
    - HY 360 [12/08], CCC/HY 3.78×. FDIC list 7 failures. KeyBank about $41.3M on American Healthcare Systems (logged).
  - **12/08:**
    - Window 3 NOT TRUE: −1.39%, PFF −1.69%.
    - KRE $65.63; KRE ≥$68.32 about 20%.
    - Data-center CRE lines [9/30]: FCNCA $3,023M, CFG $1,544M, RF $934M, KEY $918M, WAL $308M. "no regional stress case through 12/31."
  - **Rotated out:** the 12/07 to 12/01 blocks, including the 12/04 line "REG-T-01 by 12/31 about 4%" (removed since baseline).
- **CROSS-DOMAIN / CALIBRATION:**
  - Packets to TERRY (rate question), GIBBS (capital rules) and PROME.
  - Uncertain about: "whether the bank-equity leg is now running AHEAD of credit"; CFG's FHLB draw; the persistence of the borrowing reversal.
  - LIQUID's HY figures are cited as the same; "BOND owns the curve".
- **FORWARD:**
  - 12/11 settled close: REG-38 window 6, KRE vs $68.32, WAL row, SOFR 12/10 (first against IORB 4.15).
  - H.8 Fri 12/11 and Fri 12/18 ("the first to see the selloff"). REG-38 resolves by 12/14.
  - Vendor-guidance comment close 12/16 (read from 12/17). FDIC bid summary about 12/22. EGBN maturities 12/21 to 12/30.
- **NEXUS-NAMED:** "**Rates (BOND, TERRY, NEXUS):** Will's 5% question: the rate level is in KRE's price over the year (10-year +76bp, KRE −6.1 pts vs SPY, fit −5.4 to −8.5); since the 10/05 yield peak a 38bp fall gave no relief. Deposit cost bites first in reported numbers, CRE refinancing first in prices, securities marks last. BOND's 12/09 bull flattener withdraws my curve inference for the 12/09 lag. Stooq stopped (bot challenge)."
- **FLAGS:**
  - The Status line still says "HY OAS 360bp [12/08] … run 0 through 12/08 (360)", while As-of says HY 365 [12/09].
  - The Calibration vintage line is still October-dated ("credit observations stillOctober19").
  - The 12/10 CPI result is not stated.

### GIBBS
- **HEADER:** "**As of:** 2026-12-10 10:19 ET | STATUS commit: `c486dbd9e5`"
- **VIEW:**
  - Large banks: Q3 read unchanged.
  - Q4 deal-fee guides are mostly base effects.
  - On 12/09 the deposit lenders among the 16 "fell with KRE, a sector rate move".
  - Final capital rules give more relief than proposed.
- **MOVED SINCE 12/08:**
  - **Fee guides:** Citi and Bank of America Q4 deal-fee cuts (about −10%) and JPMorgan's 'up low teens' are mostly year-ago base effects; sequentially, Q4 fees fall from Q3 everywhere. Correction 12/09: the 'JPMorgan and Goldman take share' reading was mostly base effect (KB-GIB-114).
  - **Final capital rules** (Board documents 12/10, PRIMARY):
    - Category I-II net −3.5% of the CET1 requirement vs −2.4% proposed (trading leg +0.4% vs +1.4%).
    - G-SIB surcharge −40 bp average, −$23B. Effective 1/1/2028.
    - Vote not published at 10:18 ET.
    - 9/30 headroom thinnest at BAC 0.9 pp, GS 1.0 pp, C 1.2 pp.
    - Category III-IV net −3.6% including AOCI +3.2%; −5.2% with stress tests.
  - **New prediction GIB-02** (12/09): 20% that at least one of the 16 attributes an incurred loss or mark to AI-infrastructure borrowers; Resolve_By 2027-03-15.
- **CROSS-DOMAIN / CALIBRATION:**
  - Sends TERRY (capital rules, tradeability asked) and REGINALD (capital rules; "AOCI leg stays REGINALD's").
  - Waits: REGINALD Q4 cohort (mid-January 2027); CYPHER JPMorgan vendor names.
  - Uncertain: GS provision sector; PNC 60-89 day CRE; call-only NII guides; late PHP2Shell victim.
  - GIB-01 stays at 70%.
  - "market structure is HENRY's".
- **FORWARD:**
  - 12/11 capital-rule vote record and FDIC/OCC approvals.
  - 12/18 vendor-guidance comment file.
  - 2027-01-14 Q4 cluster (JPM, C, MS 1/14; GS 1/19).
  - 10-K deadline 2027-03-01.
- **NEXUS-NAMED:** none.
- **FLAGS:**
  - "Sector rate move" on 12/09 contrasts with REGINALD's statement that long-rate beta does not explain the 12/09 lag (see CROSS-BRIEF).
  - VIEW tape is 12/03 to 12/04.
  - Pre-dates CPI and the selloff.

### FLG
- **HEADER:** "**As of:** 2026-12-09 | STATUS commit: `28bdcf6d20` — event-driven desk; this brief stands until the next print or owner session."
- **VIEW:** Flagstar's $2.8B non-accrual book carries a 5.5% specific reserve. Q3 cures jumped to 56.3% of outflow ($144M), cause undisclosed. The 2027 wall is the risk. Conviction: direction-H, timing-L.
- **MOVED SINCE 12/08:** only the "Recent change" line.
  - "12/09 owner boot: nothing moved."
  - The 12/9 'judge upholds rent freeze' headline is the 11/25 ruling; no appeal found by search (KB-139).
  - WSJ's "Flagstar 42% apartment debt" ties to FLG's 9/30 primaries (KB-140).
  - No figure changed.
- **CROSS-DOMAIN / CALIBRATION:**
  - Sends REGINALD the roll-forward and SR 07-1 322.11% [9/30].
  - Sends NEXUS the M-05/R10 inputs.
  - Sends CREED the 2027 MF reset $8.4B including $2.9B ≥50% rent-regulated.
  - Waits: 10-K about 2027-03-01; FFIEC Q4 about 2027-02-14; the Kenilworth appeal; REGINALD's ex-United Fidelity, ex-Flagstar breadth.
  - Uncertain: the $144M cure; who finances exit buyers; par-basis loss; the appeal.
  - FLG-04: 45% that MF non-accrual > $2,124,743K at 12/31.
- **FORWARD:** rent-freeze appeal window about 2026-12-31 [EST].
- **NEXUS-NAMED:** "| NEXUS | M-05 / R10 inputs: FLG RED [10/23]. Coverage 30.85% (10-Q) is a series low; specific reserve 5.5% of non-accrual | 🔴 | Named-regional CRE level fire stays lit; recognition row = reserve, not provision |"
- **FLAGS:**
  - FLG-04 is written as "$2,125M" in Recent change and "$2,124,743K" in Next decision (same threshold, rounded).
  - Pre-dates FOMC, CPI and the selloff. As an event-driven desk it carries no market figures to go stale.

### WAL
- **HEADER:** "**As of:** December 9 2026 evening, pinned to **STATUS commit `bba1d966e8`** (Will-launched WAL boot, laptop; Claude Code, Opus 5.5)."
- **VIEW:** no thesis-state change. v2.5, weights 2/12/49/30/7, EV $76.60, PT $52–77, composite 11/25 (12/08). The price fall reads as sector beta.
- **MOVED SINCE 12/08:**
  - WAL $64.25 at the 12/09 close (−0.57%, KRE −0.73%), 16.12% below EV.
  - FINRA 11/30 short interest 4,938,329 shares (−5.55% vs 11/13), 4.59% of shares.
  - Western Alliance is agent and lender on Chicago Atlantic BDC's $100M revolver, extended to 3/31/29 (8-K 12/07, KB-308), logged on a new NDFI fund-finance combination watch.
  - The 12/08 vector review (V1b magnitude 4 → 3, V4 3 → 2, composite 13 → 11/25) was already in the baseline.
- **CROSS-DOMAIN / CALIBRATION:** "Funding/cohort/severity and the price guards are REGINALD's; structure and position management are TERRY's and Will's." "**Not read this session:** the Stupin §523 hearing (12/9) and the FOMC decision (12/9)."
- **FORWARD:**
  - Plaza Continental re-check Thu 12/10 (V2 only).
  - Q4 print date (re-pin WAL-03/06); the $99M appraisal at the Q4 call.
  - Open Q4 predictions: WAL-03 20%, WAL-04 35%, WAL-05 50%, WAL-06 55%, WAL-07 25%.
- **NEXUS-NAMED:** "No new queue, checker or cadence; THESIS/POSITIONS/NEXUS ownership, frozen grades and required delivery are unchanged."
- **FLAGS:**
  - Pre-dates the FOMC (explicitly unread), CPI and the selloff.
  - Not in the brief: REGINALD's WAL $63.02 [12/10] and the "WAL $400M buyback 8-K 12/10"; CORAL's finding that Western Alliance holds 2 of 24 condo-association UCC filings, one an assessment-backed loan (11/2025).
  - The "Next carriers" list still shows past dates (12/1 → 12/7 Plaza hearings, 12/9 hearing, 11/30 Makhijani).

### SHADE
- **HEADER:** "**As of:** 2026-12-09T17:29-05:00 | **STATUS commit:** `a6cd768ca0` (PROME prome-e4 one-touch session, D:L1570, WQ-875 B)."
- **VIEW:** "Structural/latent insurer-wrapper stress; evidence remains partial." No score moves; composite 20/30.
- **MOVED SINCE 12/08:**
  - **12/9, Nvidia 10-Q (10/25/2026) guarantees:**
    - $105.0B SB Energy PORTS (live only as leases start; FY2029), $9.5B two unnamed GPU/power SPEs, $3.5B neocloud lessors; nothing paid.
    - Athene's AAIA: xAI/Valor VCI 1–3 loans ≈ $2,074.5M par at 9/30 (INFERRED) ≈ 45% of surplus. Nvidia is anchor equity LP, not guarantor.
    - AAIA data-center ABS $206.8M.
    - AGL (Corebridge) YE2025: 41 data-center lines $2,075.0M = 16.6% of surplus, including a CoreWeave term loan of $31.8M.
    - "A supplier guarantee is wrong-way protection (INFERRED)."
    - Unscored: ≈12% that any AAIA/AGL AI or data-center holding is NAIC 4+ in the FY2026 annuals; ≈35% that a PE-owned insurer is named in PORTS financing by 2027-12-31.
  - **12/8, T-SHADE-01 dig:**
    - AAIA holds $526.6M par of Apollo Debt Solutions senior notes (BACV $528.9M = 12.83% of surplus); no ADS shares by name.
    - AGL $110.2M = 0.88%.
    - ADS NAV/share $24.40 → $23.78; coverage 255.2% → 201.8%.
    - "Double jeopardy NOT established; no loss shown." Grade MET at 12/07 stands.
  - **12/8 pm, Brighthouse/Aquarian:** the deal died on a clock, not a refusal. "⛔ Never relay as 'regulators blocked the deal'." SHD-04: 20%.
- **CROSS-DOMAIN / CALIBRATION:**
  - Rows addressed to VULCAN, BROCK, TERRY (packet a7c1114899, no card), LIQUID, REGINALD, CREED.
  - "CoreWeave TL $31.8M at 3.A = BROCK's gap inside an insurer."
  - The HY >320 run is "LIQUID's/RED's/REGINALD's instrument, not a SHADE trigger".
- **FORWARD:** Nvidia 10-K about 2/26; insurer annuals 2027-03-01; Fitch on Delaware Life (unscored ~60% cut by ~1/22/2027); SHD-04 by 2027-03-31.
- **NEXUS-NAMED:** every top-table row is addressed to NEXUS. The 12/8–12/9 headlines verbatim:
  - "**Nvidia's $118.0B guarantees do not stand behind the AI debt insurers hold; Athene's xAI GPU loans are the big line.**"
  - "**`T-SHADE-01` dig done: Athene's flagship insurer is Apollo Debt Solutions' LENDER, not its owner.**"
  - "**Brighthouse's sale to Aquarian died on a clock, not a refusal (12/7).**"
  - Older NEXUS-addressed rows: Delaware Life BBB+; DLIC Q3; hiking Fed squeezing Athene funding links; Athene AI-linked buys; AI funding sized at Athene; secured substitution; ACRA Level 3; Apollo GAAP loss; AHL guarantee; AMAPS map; DLIC illiquidity; funding aggregate; Group1001; Rosner; AG55; system totals.
- **FLAGS:**
  - The lower paragraph says "Read 12/08: MET at the 12/07 close (top row); dig owed", while the top row says "dig done". Its HY cells are 348 [12/02] and 351 [12/01].
  - $2,074.5M (AAIA xAI) and $2,075.0M (AGL data center) are near-identical figures for two different holdings: worth a source check.
  - Two overlapping unscored odds: ≈12% (AAIA/AGL AI or data-center at NAIC 4+) and ≈10% (named AI-compute holding at NAIC 4+ or non-accruing).
  - The hiking-Fed row still uses 2Y 4.73 [11/10].
  - Pre-dates the actual FOMC outcome, CPI and the selloff.

### VIOLET
- **HEADER:** "**As of:** 2026-12-10 18:00 ET (from `date`) | **STATUS commit:** `8201acbe9a`." "12/10 figures are vendor TICK (VX settle same-day) until Cboe History posts the VIX row (not up at 18:00 ET)."
- **VIEW:** "🟠 **RISING_VOL** on Cboe History 12/04 to 12/09 (12/09 VIX **20.73**). **12/10: VIX +27% to 26.3-26.39 (vendor TICK close), curve inverted, a correlation shock with rates and credit calm; cause NOT ESTABLISHED.**"
- **MOVED SINCE 12/08:**
  - **VIX 12/10:** low 19.89 (09:41, after CPI), high 26.53 (13:40), 26.3 TICK close. VIX3M/VIX 0.98 (inverted). VIX9D/VIX 1.085 (VIX9D 28.34).
  - **VX futures:** Z6 24.79 vs F7 23.41 settle (backwardation −5.59%).
  - **Convergence:** 28 → 31/50 PROVISIONAL.
  - **"VIX +30% in 5 sessions with credit flat":** ON TRACK on TICK (26.3 vs 18.46 [12/03] = +42%; HY 348 [12/03] → 365 [12/09] = +17 bp, inside +25 bp).
  - **Correlation:** COR1M 15.19 → 26.58 high, 26.19 close. SKEW 137.02 [12/09].
  - **Rates:** MOVE 86.07 (−3%, yfinance only); 10-year down about 2 bp; TLT up.
  - **NVDA:** 125.51 (−5.5%). 12/11 put skew 10.8 → 3.9; ATM vol 89.7.
  - **Predictions:**
    - VIO-PRED-12 (VIX <20 on 12/10, 40%): PENDING on History; the vendor close says FALSE.
    - VIO-PRED-13 (any close ≥25 12/07-12/11, 25%): "very likely TRUE".
    - New unscored view to 12/16: fade to 21-23 about 45%, hold 23-28 about 40%, 30+ about 15%.
  - **Sources:** investing.com, cftc.gov and Cboe's quote service "stopped for good"; MOVE is single-source.
- **CROSS-DOMAIN / CALIBRATION:**
  - To LIQUID: "HY 365 [12/09] is 5bp from my 370 second-leg line"; GATE-LIQ-076 W3: VIX over 20 on every History close 12/04 to 12/09.
  - To RED: WL-01/WL-02 lines read 26.3 TICK.
  - To VULCAN/WALTER: cause candidates are theirs (SIG-W-20261210-009: "chip-led slide, no new event after 10:40").
  - TERRY: two packets, no card.
  - CPI "did not start the move".
- **FORWARD:**
  - Fri 12/11: VIO-PRED-12/13 on History; the +30% and inversion lines on History plus FRED HY 12/10; NVDA 12/11 expiry; funding lapses 00:00 12/12.
  - 12/16: December SOQ vs Z6 24.79; VIO-PRED-11 (close over 35.89 by 12/16, frozen 50%, desk view about 5%); L441.
- **NEXUS-NAMED:** none.
- **FLAGS:** the most current brief of the twelve. Its VIX close (26.3–26.39) differs slightly from REGINALD's 26.23 (both vendor). The FOMC outcome is not mentioned.

### HOMER
- **HEADER:** "**As of:** 2026-12-09 10:06 ET (`date`): NAR EHS November row (3.49M, HOM-09 HIT), MBA wk 12/04, waits re-checked 09:56–09:58 ET, calibration record; 2026-12-08 21:23 ET: Trepp MF special-servicing row (Nov 9.31%); ~12:30 ET (PROME wake, Toll cards): builder-orders row NEW …" No STATUS hash; the brief commit equals the STATUS commit 3bb0191cb4.
- **VIEW:** 🔴 holds (0 of 5 legs killed at the 11/20 grade; next 2027-02-20). Builder orders broke at every price tier. Turnover is at a 16-year low.
- **MOVED SINCE 12/08:**
  - **NAR existing-home sales November:** 3.49M (−6.2% MoM, −14.7% YoY; NAR 12/09 10:00 ET). October revised 3.75 → 3.72M. Median $409,400 (−0.1% YoY). "lowest since July 2010 (first print)". HOM-09 HIT (at 88%).
  - **Builders (12/08):**
    - Toll contracts −14.7% homes / −16.4% dollars (DERIVED); adjusted GM 25.3%; impairments ~$120M.
    - HOV −12.7%, DHI −7%, LEN −9%. Cancellations: Toll 8.4%, HOV 19%, DHI 23%.
    - HOM-12 registered: LEN FQ4 orders <20,018, 65%.
  - **Trepp CMBS multifamily special servicing:** November 9.31% (+9 bp; +116 bp YoY).
  - **MBA:** week to 12/04 purchase −4% SA, −18% YoY; MBA 30Y 7.35%.
  - **Record:** running Brier ~0.273 over seven calls (was 1 of 4, Brier 0.358).
- **CROSS-DOMAIN / CALIBRATION:**
  - Sends CARL/LABOR/REGINALD/CORAL (builders) and HENRY/CARL/REGINALD (EHS); TERRY packet 12/09.
  - "Florida statewide stays CORAL's."
  - Uncertain: Blackjack in Trepp delinquency; the spread move; ICE cure printing; the cause of the Fannie/Freddie share selloff (secondary).
- **FORWARD:**
  - ICE First Look October by 12/12/12/15 (C1 UNGRADED from 12/12; HOM-07/08 NO-VERDICT after 12/15).
  - PMMS 12/10. NAHB December about 12/15–17. LEN 12/16 after close.
  - NAR pending November 12/17: unscored ~70% that December closings land below 3.65M.
  - Funding lapse from 12/12 (Census, BEA, BLS CONDITIONAL).
  - Arbor preferred about 12/28–30; Case-Shiller about 12/29 (HOM-10 60%).
  - 🔴 at 2027-02-20 ~90%; ICE October FC sales YoY > 0 ~85%; FHA starts lift ~60%.
- **NEXUS-NAMED:** none (archive filenames only).
- **FLAGS:**
  - The Status line still carries "PMMS 7.21% [11/25]" (body: [12/03]) and "Trepp MF DQ 8.09% / SS 9.22% (Oct)" (body: November DQ 8.25%, SS 9.31%).
  - "Open registered calls: HOM-07 to HOM-12" includes HOM-09, which is HIT.
  - NEXT DECISION lists 12/01 reads as pending items.
  - Pre-dates FOMC, CPI, the selloff and the 12/10 PMMS.

### CORAL
- **HEADER:** "**As of:** 2026-12-10 09:3x ET (coral-1210 due-row wake; CHANGED: 12/10 block added — association lenders, MSI #18, flood re-size 1; 11/23 block rotated) · prior 2026-12-08 20:1x ET … | STATUS commit: see `git log -1 -- AGENTS/CORAL/STATUS.md` (prior: 1733e792e1)"
- **VIEW:** "household/condo stress confirmed; bank-loss transmission NOT confirmed". Bank rail NOT met, NOT armed. The MSI (months of supply) fall is national, not Florida.
- **MOVED SINCE 12/08:**
  - **12/10 condo-association lenders** (UCC sample, 80 Miami-Dade and Broward associations, data to 12/07):
    - Listed banks hold 23 of 24 filings: Popular 9 (38%), Truist 4, Valley 3, Western Alliance 2.
    - Popular U.S. C&I $2.62B, "mostly community association loans", nonaccrual 0.32% [9/30]. First test is Popular Q4, late January 2027.
    - County records bot-challenged (stops).
  - **MSI #18 (data 12/09):** Tampa 6.80, Lakeland 6.09, North Port 5.90, Punta Gorda 5.84, Cape Coral 5.63. 2-of-5; re-fire fails. 89.5% of 927 US metros fell.
  - **Flood re-size 1:** ~6,400 homes (3,300–10,700), ~$0.4B ($0.13–1.1B). IHP 12/10: 19,233 registrations, 2,751 flood-damaged of 9,779 inspected, $16.9M. Cocoa 17.21.
  - **12/08:**
    - Citizens 12/09 papers have no 2027 rate item; CORAL's decrease-by-12/31 forecast cut 65% → ~20%.
    - IH declared for Seminole and Volusia (DR-4957, 12/07), resolving CORAL's ~45% YES.
    - Amendment 3 certified ~62.0%.
    - OIR: ten private rate decreases, ~177,100 policyholders.
    - Governor Byron Donalds; reserve-fund Amendment 1 FAILED 40.9%.
- **CROSS-DOMAIN / CALIBRATION:**
  - To REGINALD/TERRY: the bank half "has an address … exposure, not loss".
  - To AEOLUS/HOMER: one flood figure.
  - "NFIP lapses with federal funding at midnight 12/11 unless the stopgap carries it (not established)" → REGINALD, HOMER.
  - CARL: bankruptcy 225.9/100k, +21.3%.
  - Waits: REGINALD 12/31 Call Report; MARCO; CREED.
- **FORWARD:**
  - Sanford to 12/13; Cocoa ≈12/11 to 12/12; NFIP 12/11.
  - FL Realtors November 12/16; MSI #19 12/17; DR-4956/4957 amendment watch to 12/22.
  - 12/31 SIRS deadline and BKU Call Report; 1/15 FEMA FR notice; Citizens board 3/31/2027.
- **NEXUS-NAMED:**
  - "| NEXUS | Geography read: statewide firming vs SW/Central-FL MSI, two of five metros above 6.00 at #17 (data 12/01; four of five through #16) — the stress is localized, not statewide; #18 by 12/10 | 🟠 | Synthesis should not treat FL as uniformly improving or uniformly breaking |"
  - Header: "CHANGED: VIEW and CROSS-DOMAIN NEXUS row corrected from four of five to two of five MSI metros above 6.00 at #17".
  - Footer: "*Brief follows NEXUS schema R3+amendment 7. CORAL is a geography-convergence agent …*"
- **FLAGS:**
  - The Status line says "Next: MSI #18 by 12/10" although #18 is reported in the same brief.
  - VIEW, the NEXUS row and the WATCH row ("by 12/10 MSI-01 reading #18 … Cape Coral 5.67") still describe #17.
  - WATCH "by 12/09 REGINALD + DEWEY answers" and NEXT DECISION "12/09 (Citizens) → 12/09–12/16 (re-size 1)" are past or done.
  - Cocoa: WATCH says back to 17.2 "≈12/11"; the 12/10 row says forecast under the line 12/12.
  - No FOMC, CPI or selloff.

---

### CROSS-BRIEF

**1. Instruments and figures cited by two or more briefs**

- **HY OAS:**
  - 360 [12/08]: LIQUID, BOND, HENRY, REGINALD.
  - 365 [12/09]: REGINALD, VIOLET. LIQUID's 09:10 brief says the 12/09 cell was not yet posted.
  - Stale citations: RED 360 [11/30], 348 [12/03]; SHADE 348 [12/02].
  - CCC 1,359 [12/08]: LIQUID, BOND, HENRY. CCC/HY 3.78× [12/08] and 3.75× [12/09]: REGINALD.
- **VIX:**
  - 21.83 [12/08]: LIQUID, BOND (VIOLET's close). 20.73 [12/09]: LIQUID, VIOLET.
  - 12/10: VIOLET 26.3–26.39 TICK vs REGINALD 26.23 (both vendor).
- **KRE:**
  - HENRY $65.15 (12/9), yellow line $65.
  - REGINALD $65.63 [12/08], $65.15 [12/09], $63.75 [12/10]; KREW support $68.32.
  - RED WL-08 66.77 [12/04] under 67.
  - **No current brief states KRE-under-$60 odds.** REGINALD's removed 12/04 block had "REG-T-01 by 12/31 about 4%", and its 12/08 block notes "$5.63 above $60".
- **10Y:**
  - BOND par 4.92 [12/09].
  - HENRY 4.94 (pre-open 12/10).
  - REGINALD "10-year flat" on 12/10; vendor about −7 bp on 12/09.
  - VIOLET "down about 2bp" on 12/10.
  - HOMER 5.01% [12/04].
- **SOFR:** LIQUID SOFR 3.91, 99th 3.99, 99th +9 over IORB [12/09]. REGINALD SOFR−IORB +1 [12/09]. These agree; they are different measures.
- **FOMC (4.00–4.25, 2027 dot 4.625):** LIQUID, BOND, HENRY, RED, REGINALD.
- **CPI core +0.245:** HENRY, RED, LIQUID, VIOLET.
- **Nvidia $118.0B guarantees:** LIQUID, RED, SHADE.
- **Nscale:** HENRY, LIQUID, RED.
- **CoreWeave:** LIQUID 1,112 clean [12/09]; RED 1,211 [12/04, LIQUID]; SHADE (AGL term loan $31.8M).
- **Oracle:**
  - LIQUID 5Y about 398 [12/09].
  - BOND 2045/2049 bonds.
  - Q2 results Mon 12/14 after the close (RED).
- **Final capital rules:** GIBBS and REGINALD (Category III/IV −3.6%).
- **Funding lapse:** HENRY, BOND, HOMER, CORAL (NFIP), VIOLET.
- **PMMS 7.21 [12/3]:** BOND (spread 215 bp on 10Y 5.06 [12/1]) vs HOMER (~214 bp on 10Y 5.07% [12/02]).
- **United Fidelity share of the multifamily rise:** FLG 88.3% of the rise in bank multifamily noncurrent vs HOMER ~90% (86–90%) of the FDIC Q3 multifamily past-due rise. These are different measures.
- **WAL:** WAL $64.25 [12/09]; REGINALD $64.25 [12/09] and $63.02 [12/10].
- **Bank index:** LIQUID "BKX −18.7% from 8/14" (date of the reading UNCLEAR) vs HENRY "1.6% above its 20% drawdown line (WALTER)".

**2. Disagreements**

- **Year-end HY tail:**
  - RED-27 gives 68% that the HY peak stays under 395 to 12/30, which implies about 32% for a print at 395 or above.
  - LIQUID's LIQ-08 gives 10% for HY ≥400 by 12/30, and its new unscored view gives above 377 about 20%.
  - Within LIQUID, LIQ-09 (≤320 on 12/30, 38%) conflicts with "under 340 about 20%".
- **What caused the 12/10 selloff:**
  - HENRY: the Nscale pause (timing match, INFERRED).
  - VIOLET: "cause NOT ESTABLISHED"; the WALTER card says "chip-led slide, no new event after 10:40".
  - RED: graded Nscale STRONG but "Moves no weight".
- **The 12/09 bank lag:** GIBBS calls it "a sector rate move". REGINALD says long-rate beta does not explain it and withdrew its curve inference after BOND's bull flattener.
- **The Fed path vs the dots:** BOND says "2027 dots about as priced"; HENRY says "the bond market prices less than the dots".
- **January hike odds:** HENRY 0.42 (DISCRETIONARY) vs futures about 76% (HENRY's vendor computation) vs Kalshi 69 / Polymarket 64.5 (ORACLE, 12/09).

**3. Threads hinted at in two or more briefs but named by none**

- **Banks lending to private-credit and BDC vehicles:**
  - WAL: Chicago Atlantic BDC revolver; earlier the First Eagle $100M.
  - REGINALD: Truist as agent on Blue Owl Capital Corp; "fund finance by manager NOT DISCLOSED".
  - SHADE: "ADS secured lenders all banks".
  - GIBBS: GIB-01 fund counterparty.
  - RED: Blue Owl and Apollo fell more than QQQ on 12/04.
  - None ties the bank lender side to SHADE's insurer-held ADS notes.
- **Who holds AI-campus credit:** SHADE (insurers: AAIA xAI about $2.07B, AGL data center $2.075B), REGINALD (regional data-center CRE lines, $308M at WAL), GIBBS (GIB-02 at the 16), RED (Nscale STRONG). None names the lenders to Nscale or links a holder to the first STRONG case.
- **Western Alliance:** CORAL's association-loan filings and REGINALD's $400M buyback (12/10) are both absent from WAL's own brief.
- **Bank vs non-bank multifamily:** FLG and REGINALD read bank multifamily stress as two names (0.84% excluding both). HOMER reads CMBS multifamily DQ 8.25% as "spread out" and GSE multifamily rising. No brief reconciles the bank and non-bank books.
- **Funding lapse and NFIP:** the lapse stalls NFIP-dependent Florida closings (CORAL). HOMER lists only the data blackout.

**4. Repeated claims from one source (one observation, not several)**

| Claim | Briefs repeating it | Single source |
|---|---|---|
| HY 360 [12/08] and 365 [12/09] | four and two briefs | FRED ICE |
| CPI +0.245 | four briefs | api.bls.gov (VIOLET via PROME) |
| FOMC dot 4.625 | BOND explicitly "HENRY via WALTER" | the Fed statement |
| Nvidia $118.0B | three briefs | one 10-Q (plus the 11/17 8-K) |
| Nscale | HENRY and LIQUID at headline level; RED at the issuer page and S-1/A | one event |
| Capital rules | REGINALD (via GIBBS's packet) | the Board documents |
| United Fidelity's share of the multifamily rise | FLG, HOMER, CORAL | the FDIC API |
| VIX 21.83 / 20.73 | BOND, LIQUID | VIOLET's closes |
