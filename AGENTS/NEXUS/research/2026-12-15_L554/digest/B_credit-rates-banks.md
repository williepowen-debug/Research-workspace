# Digest reader B_credit-rates-banks (Opus, read-only), final message unedited

# Digest reader B: 12 briefs read whole, diffed against d17deb4050

"L" is a line in that desk's `NEXUS_BRIEF.md`. "Unscored" is the desk's own label.

## LIQUID
- **HEADER:** 12/14 17:22 ET, pin 7a31b6881f (its current STATUS).
- **VIEW:** Credit is repricing with equities, quality-led and spread-led. The weak-name tail is not leading and funding did not follow (L8). Cause UNKNOWN.
- **MOVED:**
  - HY 380 [12/11], a 2026 high; BB 230, B 421, CCC 1,380, IG 99. Since 11/27: HY +12, CCC −29 (L8).
  - SOFR99−IORB +7 [12/11]; Standing Repo $0.001B twice [12/14] (L8). Reserves $2,992.3B [12/09] (L12).
  - GATE-LIQ-076 window closed NOT MET, 1 of 3. 069 L1/L4 NOT FIRED on the 12/11 cell (L8). 079 NOT ARMED; re-kill 0 of 2 (L12).
  - Desk reserve purchases restart: about $10B, 12/14 to 1/14. LIQUID's "none again, about 85%" was wrong (L12).
  - CoreWeave 5Y: 1,192 clean [12/10] (L12); 1,192 to 1,237 [12/11] (L8).
- **CALIBRATION (L44):** LIQ-08 10% (fresh 15%), LIQ-09 38% (fresh 5%), LIQ-12 40% (fresh 25%).
- **Internal conflict (L12):** year-end facility ≥$25B reads "about 45% (was about 50%)" and, later in the same line, "about 50%". LIQ-11 is registered at 30% (L44).
- **FORWARD:** TIC 12/15 16:00 ET; 12/16 reviews of 069, 076 and 079, plus LIQ-12; Hertz condition 12/31 (L70).
- **NEXUS-NAMED:** "These are separate events from RED-27 and NEXUS PRED-51, not a disagreement with them." (L44)

## BOND
- **HEADER:** 12/14 10:29 ET, no STATUS hash.
- **VIEW:** Friday was a policy-path rally. The long end did not hedge 12/10. Two weeks out (unscored): 10Y 4.80–5.00 about 55%, above 5.00 about 30%, credit-led rally about 15% (L5).
- **MOVED:**
  - 2Y/10Y/30Y 4.74/4.88/5.26 [12/11] (L5).
  - VX-BND-02 stays 4 on six closes above 350. HY +4bp with the S&P +0.28% on 12/11 is "one day of the credit-leads shape" (L7).
  - VX-BND-17 moved 1 → 2: mortgage spread 231bp (L13).
  - Dealer long end $148.9B [12/02], −4.9; upgrade leg NOT MET (L9). 30Y-R 12/10 clean (L11).
  - Custody $2,522.420B [12/09] (L15).
- **CROSS-DOMAIN:** January hike odds (ORACLE's) 66/67.5 → 80/80.5, timed to equity rallies; cause CANDIDATE (L16). Matrix 18/35 (L19).
- **FORWARD:** 12/17 announcement, H.4.1, FR2004 (BND-36 is $7.9B short); 20Y-R and buyback 12/22; 5Y TIPS-R 12/23 (L9, L11, L15, L17).
- **NEXUS-NAMED:** none.

## HENRY
- **HEADER:** 12/14 17:25 ET, pin efe4c6b81a. STATUS was amended at 17:27.
- **VIEW:** TWO STORIES (unscored): banks falling alone, cause UNKNOWN, plus an ordinary equity risk-off (L7).
- **MOVED:**
  - S&P 6,984.58 [12/14, vendor], 52.46 under red. **Red FIRED, PROVISIONAL**; yellow and orange fired 12/10 (L7, L10).
  - **HEN-KRE-O FIRED** at 61.55; red (60) not fired (L9).
  - 10Y 4.86 [12/14] (L14); VIX 24.61 [12/14], provisional (L13).
- **CALIBRATION:** HEN-66 scored 0.40, discretionary 0.42. Falls to about 0.30 if HY exceeds 400 with the S&P under red; half met (L11).
- **FORWARD:** 12/15 PPI 08:30 and FRED confirmation; 12/18 BoJ, quarterly expiry, H.8 (L16).
- **NEXUS-NAMED:** none.

## REGINALD
- **HEADER:** 12/14 16:20 ET, pin 15ac3de8d6 (current).
- **VIEW:** Severity concentrated, not tier-wide (L3). December bank fall: cause UNKNOWN, no credit leg (L23).
- **MOVED:**
  - KRE $61.53 [12/14], eleventh straight down close, $1.53 above REG-T-01 (L12).
  - **REG-38 RESOLVED FALSE.** REG-39 (10%, to 12/31) window 1 −0.79% (L11, L22).
  - HBANL −3.03%, a candidate signal (L11).
  - 2027 EPS estimates not cut; median +0.06% over 30 days (L13).
  - CFR index lead CONTRADICTED (L17).
- **CALIBRATION:** to 12/31 (L23): REG-T-01 about 25% (was 8%), equity-only about 75%.
- **Stale in brief:** L3 still shows HY 360; L77 still lists REG-38 as open.
- **FORWARD:** H.4.1 12/17, H.8 12/18, KRE holdings 12/21, FDIC bid summary ~12/22 (L17, L77).
- **NEXUS-NAMED:**
  - "2027 estimates (GIBBS, TERRY, NEXUS)" (L13)
  - "December fall cause read (TERRY, NEXUS, KREW, GIBBS)" (L23)
  - "Rates (BOND, TERRY, NEXUS)" (L29)

## GIBBS
- **HEADER:** 12/13 00:06 ET, pin 24c896a769. **Behind its own STATUS (12/14 17:17).**
- **VIEW:** Q3 read unchanged. The bank fall hits deposit lenders of every size (L3).
- **MOVED:**
  - USB/PNC/TFC/FITB −11.74% vs KRE −11.10% vs GS −2.50%, 11/27–12/11 (L3).
  - Final capital rules adopted 4-3 (L3).
- **In STATUS, not the brief:** the fall to 12/14 is REGIONAL-LED by under 1 pp; heavier non-bank lenders fell less (rho +0.50, p 0.01). The brief says +0.19, p 0.34 (L3).
- **CALIBRATION:** GIB-01 70%, GIB-02 20% (L53). PNC lean about 25%, unscored (L23).
- **FORWARD:** vendor-comment file 12/18; prints from 1/14 (L70–71).
- **NEXUS-NAMED:** none.

## WAL
- **HEADER:** 12/13 00:06 ET, pin 7a0b8ed6ea (current).
- **VIEW:** v2.5 unchanged, EV $76.60, composite 11/25. The fall reads as sector beta (L3, L5).
- **MOVED:**
  - $61.65 [12/11], 19.52% below EV, 0.991× tangible book (L5).
  - $400M buyback, 8-K 12/10 (L5).
- **CALIBRATION:** Q4 repurchases ≥$50M about 65%, unscored (L5).
- **FORWARD:** 12/16 Plaza order and Stupin reads (L3). The brief says the 12/09 Stupin outcome was not read (L5). A DEWEY packet dated 12/13 in WAL's inbox says it was not heard and is continued to 1/14/2027.
- **NEXUS-NAMED:** none as recipient.

## FLG
- **HEADER:** 12/13, pin 65b802593f (current).
- **VIEW:** $2.8B non-accrual carries a 5.5% specific reserve; the Q3 cure jump is unexplained (L3).
- **MOVED:** $9.13 [12/11], −9.6% on the week vs KRE −6.3%. About 3.4 points are Flagstar-only, cause NOT ESTABLISHED (L9).
- **CALIBRATION:** FLG-04 45%, graded ~2/14 (L59). Kill leg K-3 UNSET (L53).
- **FORWARD:** rent-freeze appeal window ~12/31 (L69).
- **NEXUS-NAMED:** "M-05 / R10 inputs: FLG RED [10/23]. Coverage 30.85% (10-Q) is a series low; specific reserve 5.5% of non-accrual" (L22)

## BROCK
- **HEADER:** 12/13 21:03 ET, unpinned (L6 cites "the 2026-12-12 BROCK commit"); STATUS is 12/14 16:06.
- **VIEW:** Stage 2→3, bank transmission unconfirmed, X1 NOT MET (L3). 58/70 unchanged (L6).
- **MOVED:**
  - Cable One: special payment funded 12/11 (L16); TRO dissolved 12/11 (L15). To 12/31, unscored: deal 35 / talks 55 / default 10 (L15).
  - **BRK-32 RESOLVED TRUE**, Brier 0.3025 (L16).
  - Octus Q3 non-accruals 2.01% reported, 3.36% adjusted (L6, L53).
  - BDC discount median 31.88% [12/11], from 32.53% [12/10] (L47).
- **CALIBRATION:** BRK-37 25%, BRK-38 55% (L15).
- **FORWARD:** Cable One 12/15–12/16; Car-Mart bids 12/17, auction 12/22; NYSE plan ~12/28 (L35–36).
- **NEXUS-NAMED:** addressed on L14–L23 and L27. New since 12/10:
  - "sponsor-owned insurers in the December fall, no score moved (KB-BRK-622)" (L14)
  - The two Cable One rows (L15, L16)

## SHADE
- **HEADER:** 12/13 20:48 ET, pin c9f46a41d9 (current).
- **VIEW:** Structural, latent stress; evidence partial; composite 20/30 (L3, L33).
- **MOVED:**
  - 14 life writers −16.8 log vs SPY −3.2, 11/27–12/11. Hidden loss as main driver ~10%, unscored (L10).
  - **T-SHADE-01 MET again at the 12/11 close** (L14).
  - Fitch cut Delaware Life to BBB+ 12/9 (L16). **SHD-05 registered at 20%** (L11).
  - Brighthouse −39.95% since 12/01; Moody's Ba1 (L15).
  - Principal 8-K: contained, not material (L12).
  - AMAPS floor $17,013M [9/30] (L25).
- **CALIBRATION:** SHD-04 registered 20%, own view ~30% (L15).
- **Absent:** Athene's 12/14 cyber 8-K (in SHADE's inbox from CYPHER).
- **FORWARD:** NAIC offshore-charge comments 12/15 (L10); Delaware Life year-end share 12/31 (L11).
- **NEXUS-NAMED:** every row L10–L31 names NEXUS. New since 12/10:
  - "Life insurers fell twice as hard as banks; the private-capital arrangements are real, but no loss has surfaced." (L10)
  - "Delaware Life will probably miss its own year-end target for cutting owner-linked assets; its owner is reported short of cash." (L11)
  - "Principal Financial: its own 8-K says contained and not material; the insurer's capital is not in question." (L12)

## HOMER
- **HEADER:** 12/13 20:59 ET, no STATUS hash.
- **VIEW:** 0 of 5 legs killed, red holds (L3). Older FHA distress is converting; fresh distress is not shown accelerating (L49).
- **MOVED:**
  - PMMS 7.23% [12/10], spread ~231bp (L24).
  - ICE HPI Nov +0.25% YoY, slowest since April 2012 (L22).
  - FHA October starts 10,712, +10.5% YoY; new 90+ −16.6% (L26).
  - Las Vegas median −2.7% YoY, secondary (L25).
- **CALIBRATION:** HOM-12 65% (L51); Brier ~0.273 over seven calls (L64).
- **Stale in brief:** L41 says the ICE December Monitor is not out; L22 cites it.
- **FORWARD:** HOM-07/08 go NO-VERDICT if no First Look by end of 12/15 (L26); NAHB ~12/15–17; Lennar 12/16; pending sales and PMMS 12/17; Case-Shiller ~12/29.
- **NEXUS-NAMED:** none.

## MIDAS (all L3)
- **HEADER:** 12/11 17:04 ET; only the Waits sentence updated 12/13; no hash.
- **VIEW:** 11/20 unchanged (M1 2, M2 4, I1 1, I2 4).
- **MOVED:**
  - Gold rail 11/20→12/11 passed on a 2bp sign, but gold at $3,754.20 is under $4,050, so M1 stays 2. WQ-902 A: the pass does not carry.
  - GSR 85.73, first yellow. Copper $5.49, ORANGE.
- **CROSS-DOMAIN:** GLD fell 4.1% on 12/10; gold did not hedge the equity fall.
- **FORWARD:** 12/18 rail, COT, MIDAS-22.
- **NEXUS-NAMED:** none.

## VIOLET
- **HEADER:** 12/13 21:13 ET, pin cfb836ddb8 (current).
- **VIEW:** Rising vol, fading: VIX 23.25 [12/11] from 26.23 (L3).
- **MOVED:**
  - Curve inverted one close, 12/10 (0.9848); 1.0417 on 12/11 (L11).
  - VIX +30% with credit flat: NOT MET (L13).
  - **VIO-PRED-12 FALSE, VIO-PRED-13 TRUE** (L26). Convergence 29/50 (L25).
- **CALIBRATION:** VIO-PRED-11 frozen at 50%, own view ~1% (L26).
- **Overtaken:** "380 or more changes my forward view" (L15). HY printed 380.
- **FORWARD:** 12/16 SOQ; 12/17 Micron; 12/18 expiry, index change, BOJ (L35).
- **NEXUS-NAMED:** none.

## CROSS-BRIEF
1. **HY 380 [12/11]:** LIQUID L8, BOND L7, HENRY L12, REGINALD L12 agree. BROCK L6, SHADE L14 and VIOLET L15 still carry 376 [12/10].
2. **12/11 reading differs:** BOND L7 sees one credit-leads day; REGINALD L22 says equity-only (HYG +0.22%). LIQUID's change trigger is "BB or HY wider on a real S&P up day" (L12); its 12/14 line does not address it.
3. **CoreWeave insurer lender:** BROCK L14, "No insurer lender on the record for IREN, APLD or CRWV". SHADE L13: Corebridge's AGL holds a $31.8M CoreWeave term loan (YE2025).
4. **10Y:** BROCK L5 and L52 say under 5.00 since 11/20. Its STATUS has 5.01–5.08 across 12/1–12/8.
5. **January hike:** HENRY 0.42 (L11) vs venue odds about 80 (BOND L16).
6. **KRE 12/14:** 61.55 (HENRY L9) vs 61.53 (REGINALD L12); HENRY notes the vendor difference.
7. **Bank-fall shape:** HENRY L7 "banks alone"; GIBBS L3 "every size", but its STATUS now says REGIONAL-LED. All say cause unknown.
8. **Funding law:** HOMER L102 still conditions on a lapse; BOND L20 has it signed 12/12.
9. **Insurer fall on private credit:** BROCK ~25% (L14); SHADE 30%, wider definition (L10). Not like for like.
10. **12/18:** expiry, BOJ, H.8, index change and gold rail coincide.

## NOTES CHECK
- **LIQUID: FIXED.** L44 sets LIQ-09's frozen 38% beside "my fresh read 12/11 about 5%, unscored: it needs −56 bp"; "under 340" is gone, and L12 now has "under 350 about 20%". The −56 is off the 376 cell; from 380 it is −60 (my arithmetic).
- **SHADE: NOT FIXED in the brief; answered elsewhere.** L13 shows the two at different insurers, dates and bases but never says the match was checked. The answer is in `/home/willi/Research-workspace/AGENTS/SHADE/research/PRINCIPAL_DAY8_AND_INBOX_2026-12-10.md` §7: two holdings, coincidence, the $2,074.5M inferred. L13's AGL components also omit Vantage OH11 ($83.3M), so they do not sum to the total.
- **WAL: buyback FIXED (L5); condo filings NOT FIXED.** No mention of CORAL or condo in the brief. CORAL's own brief L22 has Western Alliance with 2 of the filings.
- **BROCK: NOT FIXED.** Agree: 58/70, discount 31.88%, R2 fired ×3, Cable One odds, BRK-37/38. Disagree with STATUS (S-lines):
  - 10Y: L5/L52 vs S49 (item 4 above).
  - North Haven Q4 prelim ~55.0%, requests −20%: S46, absent.
  - Fitch default rate: L53 stops at 6.3% Aug; S45 has 6.2% Oct.
  - Car-Mart: L35 has bidding order and 10-Q ~12/15; S12 has 12/16. The 12/21 final DIP hearing is absent.
  - BRK-32: L73 "STUCK HELD" vs resolved TRUE (S19; also the brief's own L16).
  - Wait on Will for the VX-BRK-008 index: S21, absent.
  - 12/14 reads absent: Carlyle Tactical, Athene 8-K, APO $106.49, Cable One $4.04 (S13, S67, S108).
  - Nscale 12/09 item and markdown view ~70%: S25, absent.
  - L72 and L74 still list past events as forward.
- **Size (trigger 24,412):** LIQUID 22,381, HOMER 22,782, WAL 20,106: all **FIXED**. **BROCK is now over at 24,702.**
