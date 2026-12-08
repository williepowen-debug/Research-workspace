# NEXUS digest: 12 briefs (LIQUID, BOND, HENRY, RED, REGINALD, GIBBS, FLG, WAL, SHADE, VIOLET, HOMER, CORAL)

Baseline is f465f8f412 (11/30 23:42 ET); I read the HEAD versions on 12/08. Every brief was read whole and diffed against the baseline. All 12 moved since the baseline.

**Pin check** (`scripts/brief_pin_check.py`, my 12 desks; rc=1 because of VIOLET; a PASS proves the pin only, not the content):
- **OK:** OK-PINNED: HENRY, REGINALD, GIBBS, FLG, WAL, SHADE. OK-SAME-COMMIT: BOND, CORAL.
- **LIQUID — STALE-PIN** (advisory). The pin is 5 STATUS commits behind. LIQUID's STATUS HEAD is acc42ddc67, 12/07 13:42, subject "D:L1441 wake 12/07: 069 12/04 cell, 079 +8 bp, CoreWeave raise read". None of that is in the brief, so a trigger (a) raw read is warranted.
- **RED — UNPINNED.** RED's STATUS moved after the brief: c6167a10c5, 12/08 09:18, "S79 boot, CHG-RED-057 not met under WQ-841 A, ML-RED-354 test not met".
- **VIOLET — PIN-UNRESOLVED.** Pin 9f88f1fc84 has the same subject as STATUS HEAD 5e6dbe61e. It looks like a rebased hash.
- **HOMER — UNPINNED.** HOMER's STATUS moved after the brief: efeb93a600, 12/05 23:43, "encode WQ-853 B on GATE-HOMER-THESIS-KILL".

---

### LIQUID
- **HEADER:** "As of: 2026-12-05 (December 5 update line, Saturday catch-up); earlier: 2026-12-03T17:07:40-05:00 … STATUS commit `9a651e2193ea7a821b385e957ed9c81b05495822`".
- **VIEW:** CoreWeave's widening is "single-name repricing of CoreWeave's own risk, not transmission". Funding is calm; the month-end draw on the Standing Repo Facility (the Fed's repo backstop, "SRF" below) was calendar plumbing. Freeze test: no freeze. Non-AI deals price, while weaker-backed AI loans stall (ZanKore, STT GDC) and investment-grade-backed paper tightens.
- **MOVED SINCE 11/30:**
  - **Standing Repo Facility:**
    - 12/01: $34.009B at 08:15.
    - 12/02: $2.600B at 08:15 (Treasury $2.500B, MBS $0.100B) and $4M at 13:30, a $2.604B day. This is under the desk's $5B 'calendar' line.
    - 12/03: $1.010B (Treasury collateral $0.003B).
    - 12/04: $0.001B.
  - **SOFR:**
    - 4.02, 99th percentile 4.09 [12/01]
    - 3.99, 99th 4.07 [12/02]
    - 3.93 [12/03]
  - **Funding read:** "calendar plumbing about 85%" (12/02), then "about 90%" (12/03). Both are unscored and run through 12/04. Reopen lines: a draw of $5B or more on 12/03 or 12/04, or SOFR at or above 4.03 with the 99th above 4.10. Neither happened, judging by the 12/03 and 12/04 cells.
  - **H.4.1 [Wed 12/02]:** primary credit $9.125B; reserves $2,905.4B (week average).
  - **HY index (all ICE BofA option-adjusted spreads, bp):**
    - HY 360 [11/30] (in the table)
    - HY 348, CCC 1,346 [12/02, latest-revised]
    - HY 348, BB 204, CCC 1,350 [12/03, first-published]
    - HYG +0.03% on 12/04
  - **XCCC composition [12/02]:** AI builders 0%, cable/telecom/media 18.27%, software 6.30%.
  - **CoreWeave 5Y CDS** (all DTCC, all PROVISIONAL):
    - 1,196 clean [15:34 ET 12/01]
    - 1,184 clean / 1,230 dirty [15:56 ET 12/02]
    - 1,080 [12/03]
    - 1,211 clean / 1,259 dirty [12/04], day high 1,251 clean
    - On 12/04 the stock fell 12.23% to $47.94.
  - **Other CDS:** Oracle 5Y about 355 to 362 [12/02]; Amazon 5Y 90 to 92 [12/02].
  - **CoreWeave/Meta loan:** "REPORTED SOFR+300 at 98.75", orders above $10B. This is "one translated Bloomberg relay, NOT CONFIRMED at a primary". There was no CoreWeave 8-K at 21:41 ET 12/05.
  - **Gates and tests:**
    - TERRY's card leg (b) was NOT MET on 12/02; the card did not fire on 12/04 (red close).
    - 076: W3 MET 12/01 (MOVE 90.55, "yfinance only, uncorroborated"; VIX 19.26 FRED); W1 as-of 12/01 NOT MET (−2,452,730); 1 of 3 legs.
    - 069: no new leg (12/03 cell); the 11/30 cell graded 12/01: L1 NOT FIRED (BB 213), L4 NOT FIRED.
    - 079: NOT ARMED, +12 bp [12/03].
    - Test C: CLOSED UNGRADED 12/02, OVERTAKEN.
    - HY >320 run: 11 observations through 360 [11/30].
  - **Not in the brief:** the 12/04 ICE cell (HY 355) and the 12/07 STATUS moves (see the pin note above).
- **CROSS-DOMAIN / CALIBRATION:**
  - Nvidia filed an NT 10-Q after the 12/04 close.
  - December Fed pricing is ORACLE's (WQ-671 A).
  - BROCK owns Cable One financing before grace ends about 12/16, and owns the X1 relative half.
  - Uncertain or limited: a calm measured repo market "does not clear the incomplete fourteen-family map". Cross-currency basis, swap spreads, prime-brokerage margin, repo haircuts and Treasury bid-ask are not reachable. CoreWeave cancels have arrived 3 business days late. The 069 `--since` tool's independent read is STILL UNRESOLVED.
- **FORWARD:**
  - Scored predictions registered 11/05: LIQ-08 HY ≥400 by 12/30, 10%. LIQ-09 HY ≤320 on 12/30, 38%. LIQ-10 SOFR99−IORB ≥+30 twice by 12/28, 5%. LIQ-11 SRF ≥$25.0B on 12/31, 30%.
  - 076 owes one write-up if one more leg fires by 12/14.
  - Cable One grace ~12/16; Hertz Class B condition by 12/31.
- **NEXUS-NAMED:** none.
- **Inconsistency:** the Scope line, the "Next:" list and the closing line are still the 12/01 fold, and the table rows end at the 11/30 cell, under a 12/05 header.

### BOND
- **HEADER:** "Last refresh: 2026-12-07 13:41 ET Monday due-row session (PROME wave, D:L1321)". No hash in the header (OK-SAME-COMMIT cc8feba40).
- **VIEW:** The 12/04 payroll-day rally was near-parallel, closest in direction to "soft-jobs steepening" but small. Credit widened with equities, not ahead of them. Sleeve FLAT, NO-ADD, TERRY NO CARD. Matrix 18/35.
- **MOVED SINCE 11/30:**
  - **Treasury par yields:**
    - 12/04: 2Y/10Y/30Y 4.79/5.01/5.37 (−7/−7/−5bp after payrolls −6K); real 10Y 2.90 (−5).
    - Real 10Y 2.95 [12/03] equals the 2026 high.
    - 2s10s 22; 5s30s 52.
    - ACM term-premium model 0.6295 [12/04]; 12/01 ACM TP +3.0 of the +6.5 move (10Y +13).
  - **Credit:** "HY 355 [12/04] (first published, +7; read 13:37 ET 12/07)"; CCC 1358, IG 94 [12/04]. VX-BND-02 stepped 4→3 on 348 [12/02] and 348 [12/03] (WQ-832 B, graded 12/05), then 3→4 on the 355 (WQ-761 A). Matrix 17→18.
  - **VIX:** 21.67 [12/04] ("VIOLET's close"). VX-BND-07 NOT MET.
  - **Dealer positions (FR2004):** long end $153.8B [as-of 11/25], +13.8. BND-36 is $3.0B short. The WQ-291 dealer leg is **NOT MET**: 3–6Y $49.050B vs +$8.6B needed. The 5Y kill-window funding leg is UNGRADED permanently.
  - **Auctions:**
    - **3Y `91282CSB8` 12/7 REGISTERED CLEAN:** indirect 70.21 vs I′ 56.92; cover 2.74, highest of the trailing 12. Counter 1→2.
    - 10Y-R 12/8 $39B and 30Y-R 12/10 $22B bars frozen.
  - **Standing Repo Facility, Treasury collateral:** $22.353B [12/1], about $2.5B [12/2]. BOND's 12/3 reopening test: the long-end-build leg is "met by its letter"; the non-month-end Treasury draw above $10B leg is "not read". BOND flags this as a question for LIQUID's funding verdict, not a BOND verdict.
  - **Mortgage spread:** PMMS 7.21 [12/3] − 10Y 5.06 [12/1] = 215bp.
  - **Treasury buyback 12/2:** offered $75.775B, 12.63x the $6B cap, the largest of 142 operations.
  - **Fed custody holdings for foreign official accounts:** $2,528.067B [12/02], −$15.474B w/w.
- **CROSS-DOMAIN / CALIBRATION:**
  - "HENRY and LIQUID read the same 355." LIQUID's brief does not carry 355.
  - LIQUID owns tier verdicts; SAM owns the yen; HANS owns France.
  - GAP: offers by CUSIP unpublished; no pulled deal named.
  - Treasury's old yield-curve CSV is "unreliable, not retired".
- **FORWARD:**
  - 10Y-R 12/8, 30Y-R 12/10.
  - FR2004 as-of 12/2 (about 12/10): a second build fires VX-BND-04's upgrade leg.
  - H.4.1 12/10; buybacks 12/8 and 12/22.
  - VX-BND-13 steps down about 12/24 if the December auctions bring no below-MIN print.
  - BND-35 to 37 resolve 12/17–12/31.
  - Fed: ORACLE 12/04 post-payroll read, "total December hike about 98, January +25 55 to 58; futures December +25.4bp".
  - BOND registered no 12/9 curve-shape prediction.
- **NEXUS-NAMED:** none.

### HENRY
- **HEADER:** "As of: 2026-12-08 09:28 ET | STATUS commit: `bfcb612653`".
- **VIEW:** "Pre-open 12/08; no break so far." Odds to the 12/9 close for range / credit-led break / break without credit leading / repair: DISCRETIONARY 80/5/10/5 (graded view 50/5/10/35).
- **MOVED SINCE 11/30:**
  - **S&P 500 (FRED):** 12/04 7,297.07; 12/07 7,222.54.
  - **Credit:** HY 355bp [12/04], CCC 1,358. FRED HY and VIXCLS for 12/07 were not posted at 09:25 ET.
  - **VIX:** 12/07 23.26, "stays provisional".
  - **Gates and predictions:**
    - HEN-65 (≤6,700 by 12/4, p 0.40): RESOLVED-MISS, Brier 0.16.
    - HEN-63 (hike 12/9): 0.70 scored, "re-marked 0.55 by the payroll rule"; discretionary about 90.
    - Broadening marker NOT FIRED on 12/04 (355). On 12/07 RSP fell and the HY cell is pending.
  - **Gamma:** vendor flip about 7,339 vs spot 7,222.54, "negative"; 14-day put wall 7,000; unpublished. Cboe delayed-quote access is disabled.
  - **KRE:** $65.72 close 12/07; no line fired (lines $65 / $62 / $60).
  - **Levels:** yellow 7,200 · orange 7,100 · red 7,037.04 · 200-day 7,368.83.
- **CROSS-DOMAIN / CALIBRATION:**
  - Federal funding lapse read (see Q6).
  - Nvidia 10-Q due Wed 12/9 17:30 ET: "about 55% on time (DISCRETIONARY)". VULCAN grades.
  - Classified House Intelligence hearing Thu 12/10.
  - Fed market +25 at 97 (ORACLE 12/07).
  - No calibration section in the brief.
- **FORWARD:**
  - To Fri 12/11, unscored: under 7,000 about 25%; over the 200-day about 20%; range about 55%.
  - FOMC 12/9; CPI 12/10; funding expiry 12/11.
- **NEXUS-NAMED:** none.

### RED
- **HEADER:** "vS78 (2026-12-05 22:0x ET). HOLD 72 · net-bear 68". No STATUS hash.
- **VIEW:**
  - The selloff spread beyond AI paper, with BB moving most in proportion.
  - The bear holds levels.
  - The bull's best leg is inflation expectations.
  - "AI funding: pickier, not failing."
- **MOVED SINCE 11/30:**
  - **Net-bear 69→68:** S76-b, discretionary payrolls re-derivation; Stag 34→33, Managed 24→25.
  - **CHG-RED-057 MODERATE, unchanged:**
    - S76: Nvidia guarantee book $118.0B at 10/25, plus a $9.5B line.
    - S77: Nvidia NT 10-Q filed 16:45:13 ET 12/04 (acc 0001045810-26-000095). It discloses a board investigation of the CEO, four material weaknesses and ICFR (internal controls) no longer relied upon. It names no guarantee or vendor-financing accounting, so the route to STRONG is NOT MET.
    - S78: the STRONG list was widened (WQ-841 A, Will 12/04 19:44 ET); NOT MET 12/05.
  - **RED-32 registered at 10%.**
  - **ML-RED-354 challenge** to the 12/04 'one name' read: CoreWeave 5Y 1,211 clean [12/04, LIQUID]; HYG +0.03% was "rate-masked"; Blue Owl −4.06% and Apollo −3.03% vs QQQ −2.64% [12/04 vendor].
  - **CHG-RED-059 STRONG (S75):** OTTO's "57 of 57" is mostly loan aging.
  - **Dispositions:** CHG-058 RESOLVED-CONVERGED; CHG-044 converged on its leg; CHG-054 November legs out of the money (KRE 70.35 [11/27] vs 67).
  - **Tape (FRED 12/03 unless noted):**
    - HY 348; BB 204 (LIQUID); CCC 1,350; IG STALE 96 [11/30]
    - VIXCLS 18.46; ^VIX 21.67 [vendor 12/04]
    - 5y5y 2.10 [12/04]; claims 181K [w/e 11/28]
    - SKEW 152.23 [Cboe 12/04]; 10Y 5.02 [vendor 12/04]
  - **Watch lists [vendor 12/04]:** USD/JPY 160.93; KRE 66.77 (WL-08 under 67); Brent 91.63.
  - **Logged:** SRF $34.0B morning and $1M afternoon [12/01]; SOFR 4.03 vs IORB 3.90 [11/30].
- **CROSS-DOMAIN / CALIBRATION:**
  - Diverges from the fleet: (1) the widening is broad, not AI-concentrated; (2) the HY retracement does not un-fire FT-02 until <300 ×3; (3) a hiking Fed is not a rescue.
  - Uncertain about: credit fading with the VIX vs decoupling; whether the 2-year's fall means flight to quality or cuts priced further out; the BB move by issuer.
  - RED reads Nvidia 10-Q "on time about 80%".
  - Waits on LIQUID for the 12/04 ICE cell: "HY +10bp or more with BB leading breaks the 'one name' read". By the 355 figure the move was +7. RED's 12/08 STATUS subject says "ML-RED-354 test not met"; that is not in the brief.
- **FORWARD:**
  - Nvidia 10-Q Wed 12/09 17:30 ET (O1–O7; RED-32).
  - FOMC 12/9.
  - CPI Thu 12/10: FT-08 exit only on core ≤0.0 (RED-28).
  - Oracle Q2 about 12/15 (RED-31).
  - OTTO V4 12/16.
  - CORAL flood input 12/31: "~15% toward ~30%".
  - Scorecard 14 CORRECT · 11 WRONG · 7 ACTIVE.
- **NEXUS-NAMED:** none, apart from the schema footnote "NEXUS schema section 4.1".
- **Inconsistency:** the VIEW still cites "HY 360 [11/30]" and "CCC 1,371 [11/30]" against the 12/03 tape line. The NEXT DECISION POINT still reads "none discretionary before 12/04 payrolls", which is stale.

### REGINALD
- **HEADER:** "As of: 2026-12-07 19:24 ET, D:L1457 after-close grades … STATUS commit: `c991a2a356`".
- **VIEW:** Severity is concentrated, not tier-wide. The 11/07 qualifier was RESOLVED 12/03 from the FDIC 9/30 counts and the Q3 QBP (the FDIC's Quarterly Banking Profile); multifamily is the breadth watch. BANK-ABSENT holds: wide HY does not establish bank transmission.
- **MOVED SINCE 11/30:**
  - **HY:** 351 [12/01], 348 [12/02], 348 [12/03], 355 [12/04]. REG-T-04 exit run 0 (exit needs ≤330 ×5).
  - **IG:** 0.94 [12/02], 0.93 [12/03].
  - **SOFR−IORB:**
    - +13bp [11/30]
    - +12 [12/01]
    - +9 [12/02]
    - +3 [12/03]
    - +1 [12/04]
    - REG-T-08 run 0. "About 25% it fires by 12/31, unscored."
  - **KRE break 12/03:** low $66.01 at 09:45; settled $67.02 (−2.09%), under KREW's $68.32 support. Cause INFERRED: the 12/02 NSA alert and the joint tech statement. No bank cause found.
  - **KRE closes:** $68.45 [12/02]; $67.02 [12/03]; $66.77 [12/04]; $65.72 [12/07] (Yahoo; Nasdaq 4:00 PM $65.66).
  - **WAL:** $66.29 [12/03]; $64.52 [12/07]. REG-T-02 run 0.
  - **REG-38** (registered 10%):
    - Window 1: −0.93%, NOT TRUE.
    - Window 2 (12/02→12/07): −1.70%, NOT TRUE; PFF −1.93%, HYG −0.22%.
    - Window 3 starts at −0.74%.
  - **United Fidelity leg 8 CLOSED:** T2 NOT MET [12/02].
  - **Fed data:** primary credit $9.125B [12/02] vs $8.886B [11/25]. H.8 small-bank borrowings $292.2B SA [w/e 11/25], −$8.5B.
  - **Other:** CSC (Optimum) skipped ~$76M of coupons 12/01 (8-K). M&T trustee suit details (see Q5). FDIC still 7 failures. Payrolls −6K.
- **CROSS-DOMAIN / CALIBRATION:**
  - "⚠️ This H.8 and the H.4.1 … predate the 12/03 selloff: funding after it is unobserved until the H.4.1 of Thu 12/10."
  - DEWEY's weak-bank sets fail 91.2% of the time not to fail within 4 quarters.
  - Uncertain: whether the bank-equity leg is running ahead of credit (a non-credit repricing its instruments cannot see).
- **FORWARD:**
  - Unscored: a REG-38 window fires by 12/11 about 15% (was 30%). KRE ≥$68.32 by 12/11 about 25%. Bank credit stays out through 12/11 about 70%. REG-T-01 by 12/31 about 4%.
  - H.4.1 Thu 12/10; FOMC 12/09; REG-38 resolves by 12/14; FDIC bid summary ~12/22; vendor-guidance comments close 12/16.
- **NEXUS-NAMED:** none.

### GIBBS
- **HEADER:** "As of: 2026-12-05 21:52 ET | STATUS commit: `bebb97e504`".
- **VIEW:** The Q3 large-bank read is unchanged. The 12/03 bank fall "hit lenders among the 16 about as much as KRE … so not a regional-only move". Funding access is open; supervisors' attention is rising, not stress.
- **MOVED SINCE 11/30:**
  - **12/03 closes:** USB −2.65%, PNC −2.36%, BAC −2.08% vs KRE −2.09%; GS −0.52%, MS −0.61%.
  - **11/25→12/04:** FITB −4.12%, SCHW −3.81% vs KRE −4.38%, GS +2.91% (vendor closes).
  - No credit 8-K and no Item 1.05 (cyber incident) 8-K at the 16 through 12/05.
  - Wells Fargo online outage 12/02, no cause stated.
  - New KB entries KB-GIB-086..091: the post-quantum alert; FIS outage; Tricolor dismissal; Moody's $1T as BROCK's figure.
  - TERRY packet 12/05: no card.
- **CROSS-DOMAIN / CALIBRATION:**
  - The cause of the 12/03 fall was "asserted by media as the post-quantum alert, no mechanism".
  - Uncertain about: the GS provision sector; PNC's 60–89 day CRE bucket; a late-surfacing PHP2Shell victim.
  - GIB-01 at 70%, resolves by 2027-03-15.
- **FORWARD:** Goldman Sachs Financial Services Conference Dec 8–9 (GS, TFC, SCHW Dec 8; FITB, JPM, BAC Dec 9, before the FOMC decision); vendor-guidance comment file 12/18; Q4 prints from 2027-01-14.
- **NEXUS-NAMED:** none.

### FLG
- **HEADER:** "As of: 2026-12-05 | STATUS commit: `ea8b744721`".
- **VIEW:** 🔴. The $2.8B non-accrual book carries a 5.5% specific reserve. The 2027 rent-regulated wall is the risk. Flagstar is an outlier, not a sector signal.
- **MOVED SINCE 11/30:**
  - "The 'bank apartment delinquency highest since 2013' headline is United Fidelity's RISE on Flagstar's LEVEL" (FDIC API, all banks, 9/30):
    - United Fidelity is 88.3% of the rise (1.09% → 1.44%).
    - Flagstar holds $2,175M = 22.3% of all US bank multifamily noncurrent on 3.8% of loans.
    - Excluding both banks the rate is 0.84%, +3bp.
  - No Flagstar 8-K or 10-Q since 11/06.
  - **FLG-04 registered:** 45% that multifamily non-accrual is above $2,125M (letter: "> $2,124,743K") at 12/31.
  - FDIC API reproduces the SR 07-1 CRE concentration ratio of 322.11%.
- **CROSS-DOMAIN / CALIBRATION:**
  - Asks REGINALD for a breadth watch excluding both United Fidelity and Flagstar.
  - Uncertain: what the $144M Q3 cure was; who finances the buyers of exiting loans; whether landlords appeal the 11/25 rent-freeze ruling. K-3 kill leg UNSET.
- **FORWARD:** rent-freeze appeal window ~12/31 (T-12). Nothing else grades before the ~2027-02-14 Call Report.
- **NEXUS-NAMED:** SENDING row: "NEXUS | M-05 / R10 inputs: FLG RED [10/23]. Coverage 30.85% (10-Q) is a series low; specific reserve 5.5% of non-accrual | 🔴 | Named-regional CRE level fire stays lit; recognition row = reserve, not provision".

### WAL
- **HEADER:** "As of: December 8 2026 morning, pinned to STATUS commit `488ae64c2b`".
- **VIEW:** The composite fell 13/25 → 11/25 on an evidence review. Weights 2/12/49/30/7, expected value (EV) $76.60 and price target (PT) $52–77 are unchanged. Recent price weakness reads as sector beta.
- **MOVED SINCE 11/30:**
  - **Score changes:**
    - V1b magnitude 4→3: Q3 charge-offs $32.0M→$25.7M; non-performing loans $781M→$672M; accruing restructured $164M→$129M.
    - V4 leadership 3→2 (KB-306/307).
  - **WAL closes:**
    - $66.10 [12/04], 13.71% below EV
    - $64.52 [12/07], 15.77% below EV
    - Residual vs KRE −1.06 points; preferred +4.04% (11/27→12/07).
  - **Plaza Continental:** #133, Sunwest Bank replaces the FDIC receiver on Nano's second lien; #132 is WAL's own objection to the debtor's cash-collateral motion; on 12/07 only a continuance entry.
  - No WAL filing 11/28–12/05.
- **CROSS-DOMAIN / CALIBRATION:** The $99M life-science loan stays NO-VERDICT, with Bear-medium kill leg (b) open. Funding, cohort and price guards are REGINALD's.
- **FORWARD:**
  - Stupin §523 hearing 12/09; FOMC 12/09.
  - DEWEY re-checks Plaza 12/10.
  - Q4 print, date not announced (WAL-03 to 07 open).
- **NEXUS-NAMED:** none.
- **Inconsistency:** "Next carriers" item 3 still lists 12/1→12/7 Plaza and the 11/30 Makhijani conference, both stale.

### SHADE
- **HEADER:** "As of: 2026-12-05T21:50-05:00 | STATUS commit: `977b9b636b`".
- **VIEW:** 🟠. Stress in PE-owned insurers is structural and latent; the evidence is partial. Vector #1 (single-name DLIC) is firing; composite 20/30 unchanged.
- **MOVED SINCE 11/30:**
  - **Delaware Life:** S&P cut it to "BBB+, CreditWatch Negative (12/2)", VERIFIED at the issuer's own ratings table on 12/5; S&P's page refused the request.
    - FABN issue ratings were also lowered (search excerpt).
    - SHD-03 HIT (registered 30%); escalation rung (2) MET.
  - **T-SHADE-01 NOT MET at the 12/04 close:** RAW wrappers −0.37% vs managers +7.27%; dividend-adjusted wrappers +1.68%. The level leg cites HY 348 [12/02] and 351 [12/01].
- **CROSS-DOMAIN / CALIBRATION:**
  - "Single private name, no realized loss, no listed read-through evidenced"; TERRY: no card.
  - A hiking Fed squeezes Athene's FHLB collateral (inferred).
  - AI-linked buys at Athene; SoftBank CDS 516–535 [11/26] (relayed).
- **FORWARD:** Fitch, "my unscored ~60% cut by ~1/22/2027". The FY2026 statutory annual (~2027-03-01) is the next holdings view.
- **NEXUS-NAMED:** every SENDING row lists NEXUS as a recipient. The key rows:
  - "NEXUS / BROCK / TERRY / PROME | Delaware Life lost its A- at S&P: BBB+, CreditWatch Negative (12/2)."
  - "NEXUS / BROCK / LIQUID / REGINALD | Delaware Life Q3: new business collapsed, no run visible…"
  - "NEXUS / LIQUID / REGINALD / BROCK | A hiking Fed squeezes Athene's thinnest funding links…"
  - "NEXUS / VULCAN / BROCK / TERRY | Athene kept buying AI-linked credit in Q3…"
  - Rows 5–16 also name NEXUS; none of those changed since 11/30.

### VIOLET
- **HEADER:** "As of: 2026-12-07 10:25 ET (from `date`) | STATUS commit: `9f88f1fc84`".
- **VIEW:** "RISING_VOL, CONFIRMED on Cboe History: VIX 21.67 [12/04], +17.4%". It was an AI and chip day, single-name first.
- **MOVED SINCE 11/30:**
  - **VIX on Cboe History:**
    - 12/01: 19.26
    - 12/02: 18.38
    - 12/03: 18.46
    - 12/04: 21.67
  - **12/04 term structure:** VIX9D/VIX 1.0406; VIX3M/VIX 1.0401; VX Z6 settled 20.69.
  - **Mon 12/07, 10:05 ET (vendor TICK, not closes):**
    - VIX 22.84
    - VIX9D/VIX 1.106, "over my 1.05 line intraday; tonight's close decides"
    - VVIX 104.92; COR1M 17.33
  - **Convergence:** 29/50 (was 33).
  - **Nvidia 12/09 straddle:** ±6.42% vs ±7.33% at Friday's close.
  - **MOVE (two sources again, investing.com under WQ-847 B):**
    - 89.43 [12/02]
    - 92.72 [12/03]
    - 90.43 [12/04]
    - Leg not met because VIX was over 20.
  - **SKEW:** 152.23 [12/04], 155.07 [12/03].
  - **Oil vol:** OVX 41.45 [12/04].
  - VIOLET thesis prediction 2′ FAILED on 11/27; that is pre-baseline context.
- **CROSS-DOMAIN / CALIBRATION:**
  - A dealer gamma post (−$14.66B) is HENRY's, unverified.
  - The weekend's six tanker attacks added no oil vol.
  - If Nvidia's 10-Q lands after 16:00 on 12/09, the 12/10 VIX close carries it together with CPI.
- **FORWARD:**
  - Registered: VIO-PRED-12 (VIX close under 20.00 on 12/10) 40%; VIO-PRED-13 (any close ≥25.00, 12/07–12/11) 25%; VIO-PRED-11 (>35.89 by 12/16) frozen 50%, own view ~5%.
  - Unscored: about 30% on -12; about 30% on -13; coiled spring 12/16–12/22 about 40%.
  - December SOQ 12/16.
- **NEXUS-NAMED:** none.

### HOMER
- **HEADER:** "As of: 2026-12-05 evening ET (catch-up session for PROME)…". No hash.
- **VIEW:** 🔴 holds (0 of 5 legs killed 11/20). Housing credit stress is "building and converting at once". Older FHA distress is converting into foreclosure; new 90-day defaults are rotating to GSE and VA loans.
- **MOVED SINCE 11/30:**
  - **Arbor (NEW 12/05):**
    - Services $24.55B of Fannie DUS loans, 4.09% 60+ days late (~$1.0B); Freddie SBL $7.66B at 3.53% (Arbor Q3 10-Q, read at EDGAR).
    - That puts Arbor at "a quarter to a third" of Fannie's multifamily lateness (DERIVED, rough; dates mixed).
    - Common stock 0.92 (12/04), its first three closes under $1.
  - **PMMS 7.21% [12/03], unchanged;** spread ~214bp (10Y 5.07% [Wed 12/02]); 10Y 5.01% [12/04].
  - **Trepp CMBS multifamily delinquency 8.25% for November,** +16bp (read 12/01); +127bp YoY; HOM-05 MISSED.
  - **FMHPI (Freddie Mac house price index):** +1.52% YoY October. The HENRY HPI direction trigger FIRED 12/01, "mostly revision, one month new".
  - **Rent-decline breadth:** 30/100 for November; HOM-06 HIT.
  - **Residential construction jobs:** November −3.7K; October revised to about −9.0K.
  - ICE First Look for October is still not out at 12/05 21:44 ET. C1 goes UNGRADED from 12/12; HOM-07/08 become NO-VERDICT if nothing appears by 12/15.
- **CROSS-DOMAIN / CALIBRATION:**
  - No bank lender to Arbor is named anywhere public (DEWEY, PROME). TERRY packet 12/05.
  - Uncertain: whether the +9bp spread move is timing or real; Fannie/Freddie share-selloff cause rests on secondary sources.
  - Record by own odds: 1 of 4, Brier 0.358.
- **FORWARD:**
  - Toll FQ4 12/07; NAR existing-home sales November 12/09 (HOM-09 <3.65M); PMMS 12/10.
  - Trepp November special servicing ~12/08–14; ICE Monitor ~12/07–14.
  - Fannie/Freddie multifamily November ~12/22–30.
  - Arbor preferred declaration ~12/28–30.
  - Case-Shiller October ~12/29 (HOM-10, 60%).
  - Unscored: 🔴 holds at 2/20 ~90%.
- **NEXUS-NAMED:** none.
- **Inconsistencies:**
  - Status line and VIEW still quote "Trepp MF DQ 8.09%" (October) against the 8.25% November row.
  - The PMMS row says "the 10Y rose 16bp and mortgages did not move" in one cell and "the 10Y fell 16bp, mortgages 7bp" in the next.
  - The catalyst table still lists "~12/01–05 Trepp Nov DQ", which was already read.

### CORAL
- **HEADER:** "As of: 2026-12-05 late (coral-e705 ruling encode…) | STATUS commit: see `git log -1 -- AGENTS/CORAL/STATUS.md` (prior: 1733e792e1)" (same-commit 15fed49ea).
- **VIEW:** 🟠. Household and condo stress is confirmed; bank-loss transmission is NOT confirmed, and the bank rail is NOT met or armed. The stress is localized, not statewide.
- **MOVED SINCE 11/30:**
  - **MSI (months-supply index) #17 (data 12/01): two of five metros above 6.00** (Cape Coral 5.67), the narrowest of 17 readings. The 12/05 correction fixed a "four of five" carried forward in error.
  - **St. Johns crests all in:** Sanford 9.24, DeLand 6.51, Astor 4.47, Cocoa 18.77. None reached a building line.
  - **OpenFEMA 02:56Z 12/06:** 14,721 registrations; $391,971 paid; 335 inspections back, 107 flood-damaged (32%); no household aid for Seminole, Volusia or Lake.
  - **DR-4955 (Isaias) public assistance at exactly 75.00% federal:** $146.0M project.
  - **Bank loss rates, one basis (REGINALD 12/05, Q3, bp):** SSB 9.5 · SBCF 16.1 · VLY 28.1 · AMTB 11.7 · BKU 10.6.
  - Palm Beach approved $4.5M of its own flood aid; Volusia ~$40.5M preliminary damage.
  - Flood damage ESTIMATE ~$0.4B ($0.15–1.3B).
  - Citizens board meets Wed 12/09; the 12/07 date was WALTER's relay.
- **CROSS-DOMAIN / CALIBRATION:** "Florida real estate is stressed" still does not equal "Florida banks are breaking." VLY is the one bank whose loss rate is rising (REGINALD's to read). Florida bankruptcy runs at 1.256× the US rate.
- **FORWARD:**
  - Citizens 12/09: unscored ~65% a statewide average rate decrease by 12/31.
  - MSI #18 by 12/10; association-lender session 12/10; re-size 12/09–12/16.
  - NFIP authorization Dec 11; FL Realtors 12/16; DR-4956/4957 amendment watch to 12/22.
  - BKU 12/31 Call Report; rating-action call ~35% by 6/30/2027.
- **NEXUS-NAMED:** "NEXUS | Geography read: statewide firming vs SW/Central-FL MSI, two of five metros above 6.00 at #17 (data 12/01; four of five through #16) — the stress is localized, not statewide; #18 by 12/10 | 🟠 | Synthesis should not treat FL as uniformly improving or uniformly breaking".

---

## CROSS-BRIEF
(a) **Shared instruments:**
- **HY 355 [12/04]:** BOND, HENRY and REGINALD agree (FRED first-published). LIQUID and RED stop at 348 [12/03]. BOND says LIQUID "read the same 355", but LIQUID's brief does not show it.
- **CCC [12/04] 1,358:** BOND and HENRY agree.
- **IG:** BOND has 94 [12/04]; REGINALD 0.93 [12/03]; RED "STALE 96 [11/30]".
- **VIX 21.67 [12/04]:** VIOLET (Cboe History), BOND ("VIOLET's close") and RED (vendor ^VIX). For 12/07 there are two different readings: HENRY 23.26 "provisional" vs VIOLET 22.84 (10:05 TICK).
- **KRE:** 66.77 [12/04] in REGINALD and RED; 65.72 [12/07] in HENRY and REGINALD.
- **10Y:**
  - 12/04: BOND 5.01 (Treasury par) vs RED 5.02 (vendor), with HOMER also at 5.01.
  - 12/01–12/02: BOND uses 5.06 [12/1], HOMER uses 5.07 [12/02] for the same mortgage-spread calculation, so 215bp vs ~214bp.
- **Standing Repo Facility 12/01:** LIQUID $34.009B (08:15); RED "$34.0B morning and $1M afternoon"; REGINALD $34.0B (via WALTER); BOND Treasury collateral $22.353B.

(b) **Disagreements:**
- **Nvidia 10-Q on time by 12/09:** HENRY "about 55%" vs RED "about 80%".
- **Whether 12/04 was "one name":** LIQUID calls it CoreWeave-only, not transmission. RED (ML-RED-354) calls that read rate-masked: managers fell more than QQQ. BOND says credit widened with equities, not ahead. RED's own test (+10bp with BB leading) looks unmet at +7, per its 12/08 STATUS subject, which is not in the brief.
- **Hike odds:** BOND cites ORACLE 12/04 at about 98; HENRY cites ORACLE 12/07 at 97. Same source, different dates. HENRY's own scored HEN-63 is 0.55.

(c) **One source on several surfaces:**
- **CoreWeave 1,211 clean [12/04]:** RED cites LIQUID's DTCC read, so it is one observation.
- **United Fidelity's share of the bank multifamily delinquency rise:** FLG 88.3%, REGINALD ~89%, HOMER ~90% (86–90%). All three come from FDIC API data with different methods, so the three figures should not be added or treated as independent.
- **12/03 KRE break cause** (the NSA post-quantum alert): REGINALD and GIBBS give the same inferred or media-asserted cause. Both say no bank mechanism.
- **Funding:** REGINALD's SOFR−IORB cells and RED's SRF line are LIQUID or WALTER relays.

---

## Neutral questions

**Q1: HY and tiers, latest cells**
- **12/04:**
  - HY 355, CCC 1,358, IG 94 (BOND, 12/07 read)
  - HY 355, CCC 1,358 (HENRY)
  - HY 355 (REGINALD)
  - BB for 12/04 is not in my briefs; B is not given.
- **12/03:**
  - HY 348, BB 204, CCC 1,350 (LIQUID first-published; RED)
  - IG 0.93 (REGINALD)
- **12/02:** HY 348, CCC 1,346, latest-revised (LIQUID).
- **12/07:** not posted at 09:25 ET 12/08 (HENRY).
- **Did BB or CCC lead the 12/04 widening?** Not in my briefs. BOND says only that credit "widened with equities on payroll day, not ahead of them". RED's BB-led test awaited the cell; its outcome is in RED's 12/08 STATUS subject only ("not met").

**Q2: Funding**
- **SOFR:**
  - 4.02, 99th 4.09 [12/01]
  - 3.99, 99th 4.07 [12/02]
  - 3.93 [12/03]
  - (all LIQUID)
- **SOFR−IORB:**
  - +13 [11/30]
  - +12 [12/01]
  - +9 [12/02]
  - +3 [12/03]
  - +1 [12/04]
  - (REGINALD)
- **Standing Repo Facility:**
  - $34.009B at 08:15 [12/01]
  - $2.604B [12/02]
  - $1.010B [12/03]
  - $0.001B [12/04]
  - (LIQUID)
- **Gates:**
  - GATE-LIQ-079: NOT ARMED at +12 bp [12/03]. LIQUID's STATUS on 12/07 says +8 bp; that is not in the brief.
  - REG-T-08: run 0.
  - BOND's reopening test: the long-end-build leg is "met by its letter"; the Treasury-draw leg is "not read". BOND calls this a question for LIQUID, not a BOND verdict.
- **Not yet observed:** funding after 12/03 is unobserved until the H.4.1 on 12/10 (REGINALD).

**Q3: Equity levels**
- **S&P 500:** 7,297.07 [12/04]; 7,222.54 [12/07] (HENRY, FRED).
- **RSP:** no level given; it fell on 12/07 (HENRY).
- **VIX:**
  - 21.67 [12/04, Cboe History] (VIOLET)
  - 23.26 [12/07, provisional] (HENRY)
  - 22.84 [12/07 10:05 TICK] (VIOLET)
- **KRE:**
  - $65.72 [12/07] (HENRY, REGINALD)
  - $66.77 [12/04]
  - $67.02 [12/03], when KREW's $68.32 support broke
- **Tests:**
  - HENRY broadening marker NOT FIRED 12/04; the 12/07 cell is pending.
  - HEN-65 RESOLVED-MISS.
  - KRE lines $65/$62/$60: none fired.
  - REG-38 window 2: NOT TRUE.
  - RED WL-08: KRE under 67.

**Q4: Rates and the 12/09 FOMC**
- **Treasury par 12/04:** 2Y/10Y/30Y 4.79/5.01/5.37; real 10Y 2.90 (BOND).
- **FRED 12/01:** 10Y 5.06, 30Y 5.41, 2Y 4.84 (REGINALD).
- **Hike odds:**
  - BOND citing ORACLE 12/04: "total December hike about 98, January +25 55 to 58; futures December +25.4bp".
  - HENRY citing ORACLE 12/07: +25 at 97.
  - HENRY's own HEN-63: 0.55 scored, about 90 discretionary.

**Q5: Credit events since 11/30**
- **Delaware Life:** S&P cut to BBB+, CreditWatch Negative on 12/2 (SHADE, issuer-verified).
- **CSC (Optimum):** skipped ~$76M of coupons on 12/01 (8-K, grace ~12/31) (REGINALD).
- **Arbor:**
  - Fannie DUS book 4.09% 60+ days late (Q3 10-Q, read 12/05)
  - Common stock 0.92 on 12/04, under $1 for three closes
  - (HOMER)
- **Nvidia:** NT 10-Q filed 12/04 (RED).
- **CoreWeave/Meta $4.3B loan:** reported at SOFR+300 / 98.75, an unconfirmed relay (LIQUID). ZanKore and STT GDC loans stalled (LIQUID).
- **Trepp:** multifamily CMBS delinquency 8.25% for November (HOMER).
- **M&T / Wilmington Trust:** Tricolor noteholders' suit (N.Y. Sup. Ct. 650228/2026; allegations only). Rakoff dismissed the suit against JPM, Barclays and Fifth Third (REGINALD, GIBBS).
- **Plaza Continental:** Sunwest Bank replaces the FDIC receiver on Nano's second lien (WAL).
- **No new bank failure:** FDIC still at 7 (REGINALD).
- **No sale price:** none given for any loan or asset since 11/30.

**Q6: Federal funding deadline**
- **HENRY:** "P.L. 119-103 Div. A Sec. 106(3) ends December 11, 2026, all twelve bills". A lapse from Sat 12/12 stops BLS, BEA and Census releases: PPI 12/15, GDP and core PCE 12/23, Census 12/28. FOMC 12/9 and CPI 12/10 come first. Treasury auctions continue (31 U.S.C. 3129). Record: `research/2026-12-08_funding-lapse/READ.md`.
- **CORAL:** "Dec 11 | NFIP authorization | Lapse = FEMA stops writing".
- No other brief of mine mentions it.