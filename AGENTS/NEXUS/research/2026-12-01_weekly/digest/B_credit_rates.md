# NEXUS digest: five desk briefs, changes since 2026-11-29 23:21 ET

I read all five briefs to the end and none was cut off. Sizes: LIQUID 26,808 B, BOND 3,832 B, HENRY 2,265 B, RED 11,397 B, REGINALD 28,476 B. "Moved since" comes from `git log --since="2026-11-29 23:20" -p`. Each desk made one brief commit in the window, except RED, which made two.

---

## LIQUID (`AGENTS/LIQUID/NEXUS_BRIEF.md`, commit cd12f8a5ac, 11/30 15:39)

**HEADER:** `**As of:** 2026-11-30T15:39:18-05:00 | STATUS commit: \`998896d1d7c52cef96411377bfdc41c23fd43188\``
- The **Scope** line (line 4) still describes the 11/25 sessions.
- The last line still reads "final STATUS fold of the November 27 evening session".
- In the gate table, the 069 row still shows the 11/27 review on the 11/25 cell. The 11/30 paragraph supersedes it.

**VIEW:**
- Funding is **PLUMBING**, meaning ordinary month-end mechanics rather than stress.
- Credit tightened on the 11/27 half-day.
- AI credit priced tighter after CoreWeave launched its loan. The issuance freeze is not shown on day 1 of the test week.

**MOVED SINCE:**
- **SOFR 3.98, 99th percentile 4.08 [11/27, NY Fed].** SOFR−IORB +8, SOFR99−IORB +18. 11/27 is month-end-excluded, so it does not count toward GATE-LIQ-079.
  - The 079 row now says: "First countable date December 3. Review_by December 4."
- **Standing Repo Facility (SRF) 11/30:** $24.75B at 08:15 plus $16.92B at 13:30, a **$41.67B day**.
  - 80% was against mortgage bonds (MBS). It is the third-largest day since 2021, after 12/31/2025 and 10/31/2025.
  - The "both-operations-above-$25B line was not met". Borrowers are unknown.
  - Detail from the LIQUID STATUS file: 08:15 was Treasury $4.75B and MBS $20.00B; 13:30 was 79.5% MBS.
- **ICE 11/27 cells, FRED first-published, posted 10:21–10:26 ET 11/30:** HY **368** (−9), IG 97, BB **219**, B 404, CCC **1,409**.
  - The >320 run is now 10 observations. Re-kill is 0 of 2 through 11/27.
- **Decoupling test: NOT MET.**
- **GATE-LIQ-069:** L1 and L4 "cannot fire on 11/27".
  - **Correction:** "L1's letter is BB ABOVE 220 while CCC flat; my 11/29 wording had it backwards."
- **CoreWeave 5Y CDS: 1,281 dirty [1,235 clean] at 09:59 ET 11/30, PROVISIONAL.** That is −91 clean versus 11/24. The 4Y tightened to 1,197 clean by 13:37 ET.
  - The same morning CoreWeave launched a "$4.3B six-year loan through an SPV (DDTL IV-V; SOFR+325, OID 98.50 to 99.00; commitments 12/3)".
  - "My CoreWeave reader no longer labels any print final (independent read 3 accepted)."
  - STATUS adds that the 11/30 full DTCC file (~20:15 ET) and the 12/01 file are still to be read, either for a late 5Y print or a cancel of the 09:59 trade. TERRY is to be told either way (WQ-745 leg b).
- **Freeze test:** "no named deal priced, widened or pulled on 11/30; ADT syndication reported for Q1 2027 (secondary)."
- Nothing fired or cleared, and no grade changed.

**CROSS-DOMAIN / CALIBRATION:**
- Sent to TERRY: the SOFR/SRF plumbing packet (STATUS).
- BROCK owns the relative half of X1 and Cable One.
- December Fed pricing is ORACLE's (WQ-671 A).
- Uncertain or unreachable: cross-currency basis, swap spreads, margin and haircuts, the EUR/USD basis, and US HY weekly issuance volume (paywalled). In its words, "A clean sweep means no stress in what is visible, not no stress."
- The independent read of the `--since` tool is "STILL UNRESOLVED".

**FORWARD:**
- **12/01 08:00 ET:** SOFR for 11/30.
- **12/2:** reviews of 069 and 076 on the 11/27 and 11/30 cells. 076 re-arms at the end of 11/30 if no leg meets.
- **12/3:** the first date that counts for 079; CoreWeave loan commitments are due.
- **12/4:** 079 review_by.
- **Freeze test 11/30–12/04 (D:L1257).**
- **~12/16:** Cable One's grace period ends (BROCK).
- **12/31:** the Hertz Class B condition is due.
- **Unscored (11/24):** ~70% another named deal pulled by 12/11; ~20% broad freeze; ~35% echo.
- **Scored (WQ-596):**
  - LIQ-08: HY ≥400 by 12/30, 10%.
  - LIQ-09: HY ≤320 on 12/30, 38%.
  - LIQ-10: SOFR99−IORB ≥+30 twice by 12/28, 5%.
  - LIQ-11: Standing Repo ≥$25.0B on December 31, 30%.
- No stated expectation for 12/01 ISM or JOLTS.

**NEXUS-NAMED:** "**GATE-LIQ-072 leg 2 FIRED on IG 98 [11/20]** (first since 7/9; basis 266 not met): re-assessment = AI credit repricing inside an open IG market; HENRY + NEXUS routed via WALTER." This is the 11/24 paragraph, not new.

## BOND (commit d5e9700d45, 11/30 17:53)

**HEADER:** `**Last refresh:** 2026-11-30 17:5x ET, PROME prome-62 evening wake (desktop).`
- **No STATUS pin hash in the brief.** It carries a state comment instead: `thesis=v1.2.13; ... posture=FLAT@2026-10-30`.

**VIEW:**
- The 11/27 rise was a haven unwind plus a hike-path repricing. 11/30 was bear flattening, also driven by the policy path.
- "Not long-end deterioration."
- BOND agrees with LIQUID that funding is plumbing. The sleeve is FLAT.

**MOVED SINCE:**
- **Treasury 2Y/10Y/30Y:** 4.74/4.93/5.31 [11/30]; 4.69/4.94/5.33 [11/27 half day]; 4.61/4.85/5.24 [11/25].
  - 2s10s is 19 and 5s30s is 55.
  - **Real 10Y 2.78**, run 55 at ≥2.50. 30Y run 101 at ≥5.00.
  - Term premium is unmeasured after ACM 0.6110 [11/25].
- **Credit:** HY 368 [11/27], above 350 for six sessions; CCC 1409; IG 97. HY function stays at 4.
- **Funding:**
  - SOFR 3.98, 99th 4.08 [11/27].
  - SRF $41.668B [11/30], with Treasury collateral $8.216B and mortgage bonds 80.3%.
  - **WITHDRAWAL:** "the Treasury share fell on the $218B settlement day, so BOND withdrew its 11/29 settlement link". LIQUID and TERRY were told 11/30.
  - The 11/29 trigger set was replaced by new triggers: Treasury-collateral draws above $10B on a non-month-end date from 12/3, or a long-end build in FR2004 as-of 11/25.
- **December Fed:**
  - Vendor-bar conversion is "+26.8bp in-month on 11/30, more than one 25bp step". It was "about 99% of +25bp" on 11/29.
  - "Sep-2027 4.665".
  - No 12/9 curve-shape prediction (re-checked 11/30).

**CROSS-DOMAIN:**
- LIQUID owns the tier and funding verdicts. ORACLE owns Fed pricing. HANS owns OATs and France. SAM owns the Japan intervention read.
- TERRY was told no card (11/30 curve packet).
- Uncertain: term premium, and the 11/25 FR2004 long-end figure.

**FORWARD:**
- **~12/3 WQ-291 5Y kill window:** MET if FR2004 3–6Y as-of 11/25 ≥ $54.531B (last read $45.931B [11/18]). "BOND expects NOT MET (about 75%)".
- **Auctions:** 3Y on 12/7 (bars frozen, I′ 56.92); 10Y-R on 12/8 and 30Y-R on 12/10 freeze after the 12/3 announcement.
- **Treasury buybacks:** 12/2 (10–20Y) and 12/8 (20–30Y).
- **~12/24:** VX-BND-13 steps from 3 to 2 if December auctions bring no below-MIN print.
- **12/17–12/31:** BND-35 to BND-37 resolve (scored).
- **Mortgage spread:** PMMS 7.21 [11/25] − 10Y 4.91 [11/24] = 230bp, on the high edge of its 180–230 range.
- **Bund 10Y** 3.36 [11/27].

**NEXUS-NAMED:** the title only: "# BOND → NEXUS — current owner pointers".

## HENRY (commit b1a084135f, 11/30 16:22)

**HEADER:** `**As of:** 2026-11-30 16:22 ET | STATUS commit: \`5011e1cffa\``

**VIEW:** "The index rose on chips while the average stock fell: leg 1 of my broadening marker is MET; credit decides it Tuesday."

**MOVED SINCE:**
- **S&P 500 7,344.73** (+0.65%, vendor close 11/30). That is 12.10 under its 200-day of 7,356.83 (own calculation).
- **RSP 217.51** (−0.40%), under 218.38 [11/27].
- SMH +2.08%. KRE −1.32% (−1.77 points versus SPY). HYG +0.01%.
- **VIX 22.08** (vendor, PROVISIONAL).
- FRED confirms 11/27: S&P 7,297.49, VIX 23.81, HY 368, CCC 1,409.
- **D:L1305 leg 1 MET.**
- **Odds** for range / credit-led broadening / V repair, to 12/4–12/9: **60/15/25**, from 55/20/25.
- Treasury par [11/30]: 2Y 4.74% RED, 10Y 4.93% ORANGE, 30Y 5.31% ORANGE.
- **Gamma:** "Cboe's delayed-quote service refuses this machine and HENRY's request to it is disabled (11/30)". The last published flip is 7,498/7,517 [11/19]. The unpublished vendor flip is ~7,357/~7,399 [11/25].
- Nothing fired: no level, band, trade, card or gate changed.

**CROSS-DOMAIN:**
- Logged, not scored: Dallas Fed new orders −1.0 (ISHM); MOF intervention ¥0 for Oct 29–Nov 26 (SAM); "CoreWeave $4.3B Meta-tied loan, CRWV +8.6% (VULCAN, LIQUID, TERRY)"; the MSTR MSCI deletion.
- Handoff to TERRY: `AGENTS/TERRY/inbox/2026-11-30_from-HENRY_l1305-leg1-met.md`.

**FORWARD:**
- **Tue 12/01:** the FRED HY 11/30 cell (recently posted 10:20–12:40 ET). Above 376 it fires credit-led broadening. "From 368 with junk funds flat: about 5%, unscored". ISM is also Tuesday.
- **12/4:** payrolls; HEN-65 at 6,700 closes (8.8% under).
- **12/9:** FOMC. "December hike: HEN-63 letter 0.70, own ~85%" (under the "Odds (unscored)" bullet).
- **12/10:** CPI.
- Levels: yellow 7,200, orange 7,100, red 7,037.04.

**NEXUS-NAMED:** title only.

## RED (commits 719934d231, 11/30 01:08 and 2e0de5acfe, 11/30 17:55)

**HEADER:** **No As-of line and no STATUS pin hash.** The status line reads "🟠 **vS74 (2026-11-30 evening). HOLD 72 · net-bear 69, UNCHANGED; no hypothesis weight moved since vS68.**" Weights: Stag 34 · Managed 24 · Acute 20 · War 15 · Soft 4 · Rescue 3.

**VIEW:**
- The selloff spread beyond AI paper.
- The bear holds its levels.
- The bull's best leg is inflation expectations: 5y5y 2.11–2.14.
- AI funding is "pickier, not failing".

**MOVED SINCE:**
- **S74 (new):** challenges "Monday's four comfortable conclusions", with unscored odds that each holds:
  - SRF draws are month-end plumbing: ~65% to 12/04. "the cited 2025 precedents are the Fed's reserve-scarcity episode; MODERATE".
  - "'wait on the CRWV card' ~65% costless, but the card's void and kill key on ANY loan pricing, so a flex voids it (CHG-RED-058 STRONG, wording)". This is a **new challenge**.
  - The bank failure does not spread: ~80% to 12/02.
  - Credit followed stocks: ~80%. "direction right, size overstated: HY OAS −9 vs yield −3, 5Y +9 [11/25→11/27], KB-RED-120; RED's OAS-keyed decoupling test is rate-contaminated".
- **S73:** Florida flood counter-case. Unscored: ~85% no nameable flood credit effect by Q1 2027 reports; ~15% visible transmission; ~10% "hiding signature". KB-RED-119.
- The SoftBank wording was refined to "loan-to-value above 30% on S&P's measure vs S&P's 35% threshold for considering a downgrade (not SoftBank's own 15.9% basis; S&P outlook Stable since 7/16)".
- No weight moved.
- **Not updated:**
  - The tape still shows HY 377, BB 228, CCC 1,417 [11/25].
  - The VIEW still shows CoreWeave 1,314 [11/24].
  - Line 7 still calls the 11/27 BB cell "armed for ~11/30". LIQUID graded that test NOT MET.
  - WAITING FOR still lists the BB 11/27 cell and SOFR 11/27, though both posted.
  - Daily monitors are still stamped [2026-11-29].
  - The 11/30 dispositions of CHG-044 and CHG-054 are not stated.

**CROSS-DOMAIN / CALIBRATION:**
- Sent to PROME: the S73 flood memo.
- Sent to TERRY: "flood counter-case: no investment implication; Seacoast Q4 and 12/31 Call Reports are the dated test".
- 11/29 rows to BROCK, TERRY, REGINALD and FALCON are unchanged.
- Waiting on:
  - VULCAN: the Nvidia 10-Q, due 12/04 (12/09 with a 12b-25).
  - BROCK: BRK-32, due end of 11/30.
  - CORAL: FEMA household aid by 12/31; the NFIP reload ~12/15.
  - The SOFR 11/27 row reads "a gap to IORB wider than the 11/25 +5bp would make 'funding untouched' a claim to argue". The print was +8 (LIQUID, REGINALD). The brief records no disposition.
- Uncertain about:
  1. Whether credit fades with the VIX or decouples.
  2. Whether the 2-year falling beside a priced hike is flight to quality or cuts priced further out.
  3. The BB move by issuer.
- Scorecard: 14 CORRECT, 11 WRONG, 6 ACTIVE.

**FORWARD:**
- 12/03–12/04: the first clean reads on S74.
- **12/04:** payrolls, CHG-057, and the discretionary re-derivation.
- **12/9:** FOMC, "hike into wide spreads".
- **12/10:** CPI. RED-28: the FT-08 exit only on core ≤0.0.
- 12/15: RED-31 and CHG-055.
- **12/31:** RED-25, 26, 27, 30. RED-27 is "HY peak <3.95 to 12/30, 68%", scored.
- **Mechanical:** the FT-02 exit needs HY <300 ×3. The FT-10 exit needs SKEW <140 ×4.
- **Watchlist:**
  - WL-07/12: USD/JPY 159.51 [vendor 11/27] against 160/155.
  - WL-11: Brent <95 price leg met at 90.84 [vendor 11/27]. The flow leg is BRENT's.

**NEXUS-NAMED:** "*Brief format follows the NEXUS_BRIEF schema (R3 + amendment 7). Rewritten at closeout only when a figure, threshold, or cross-desk send or wait in it changed (NEXUS schema section 4.1, WQ-719 A).*"

## REGINALD (commit f2f19294ef, 11/30 16:22)

**HEADER:** `**As of:** 2026-11-30 16:22 ET, Monday close wake (PROME prome-62): leg 8 day 1 graded, First Citizens 8-K read, funding and HY cells refreshed | STATUS commit: \`e975f349d9\``
- The **Status** line (line 3) is still stale: HY 377 [11/25], exit run "0 through 11/25".

**VIEW:**
- Severity is concentrated, not tier-wide.
- United Fidelity Bank's failure shows no transmission on day 1.
- "The 10-year, not HY, moves regionals."

**MOVED SINCE:**
- **Leg 8 day 1** (United Fidelity market test, settled 11/30 versus 11/27):
  - T1 not met: KRE −1.32%, SPY +0.46%, gap −1.78 points with no deposit cause.
  - T3 not met: KRE $69.42.
  - T4 not met: no second failure or regulator action.
  - **T2:** the bank preferred basket is +0.18% on day 1 of 3. The verdict comes at the **Wed 12/02 close**.
  - FCNCA +2.93%.
- **First Citizens 8-K 11/30:** asset discount exactly $2.565B; 0% deposit premium; no loss-share; ~$3.1B of loans taken, Pedcor included. OCC NR 2026-106 (11/27) gives the grounds.
- **Funding:** SOFR−IORB **+8bp [11/27]** (+5 [11/25]). REG-T-08 NOT FIRED, run 0.
- **Credit:** HY 368 [11/27], BB 219, B 404, CCC 1,409, logged. **REG-T-04 has neither cleared nor re-fired.** Its exit count is "graded Tue 12/01 after the CSC grace-period and rebalance checks" (exit needs ≤330 ×5).
- **WAL** $70.23 [11/30]. The REG-T-02 exit run is 0 of 3.
- **Florida, Seacoast deposits** (SOD 6/30/2026, $16.80B): 39.3% in counties with federal household aid; 10.2% in public-aid-only Orange, Seminole and Volusia; 5.1% in undesignated Lake.
- The 11/06–11/11 blocks were rotated out verbatim (crc32 `6a9b974d`).

**CROSS-DOMAIN:**
- Routed to PROME, TERRY, HENRY, CORAL, HOMER, RED and LIQUID.
- RED's 2022 reads confirmed: the $2.1M Ian overlay, and $101.17M of owner aid in 2022 with none so far this time.

**FORWARD:**
- **12/01:** REG-T-04 exit count.
- **12/02:** T2.
- **~12/16:** CSC grace period ends.
- **12/16–12/17:** vendor-guidance comment file closes and is read.
- **~12/22:** FDIC bid summary.
- Unscored projections:
  - ~85% the United Fidelity window ends with no transmission.
  - ~85% no flood credit effect at Q4 and 12/31.
  - ~40% Seacoast names a storm overlay or deferral programme.
  - From 11/27: ~65% no HY close ≤330 by 12/11; ~70% the bank leg stays absent through 12/11.

**NEXUS-NAMED:** title and archive pointers only.

---

## Cross-brief

1. **HY 368, BB 219, CCC 1,409, IG 97 [11/27]** agree across LIQUID, BOND, HENRY and REGINALD. **RED and REGINALD's header still show HY 377 [11/25].** RED still treats the BB decoupling test as pending; LIQUID graded it **NOT MET**.
2. **SOFR 3.98, 99th 4.08, SOFR−IORB +8 [11/27]:** LIQUID, BOND and REGINALD agree. **SRF $41.67B / $41.668B, about 80% MBS:** LIQUID and BOND agree. RED's own +5bp condition was crossed (+8), and its brief does not address it. RED gives the plumbing reading only ~65%.
3. **Treasury 2Y/10Y/30Y 4.74/4.93/5.31 [11/30]:** BOND and HENRY agree.
4. **SPY versus S&P on 11/30:**
   - HENRY has S&P 500 +0.65% and KRE −1.32%, "−1.77 points vs SPY", which implies SPY about +0.45%.
   - REGINALD has SPY +0.46% and a gap of −1.78.
   - The 0.19-point SPY/SPX gap and the 1.77 vs 1.78 mismatch are not explained in either brief. **Check this.**
5. **CoreWeave:**
   - LIQUID: 5Y 1,235 clean, PROVISIONAL [11/30], loan through an SPV.
   - HENRY: "Meta-tied loan, CRWV +8.6%". LIQUID does not say Meta.
   - RED: VIEW still cites 1,314 [11/24], and CHG-058 flags that the CoreWeave card voids on any loan flex.
6. **December FOMC:** HENRY has the HEN-63 letter at 0.70 and its own ~85%. BOND has +26.8bp in-month. ORACLE owns the pricing, so no brief carries ORACLE's current odds.
7. **Hinted but unnamed thread, mortgage collateral:**
   - The SRF draws were 80% MBS, borrowers unknown (LIQUID, BOND).
   - REGINALD's 11/25 work: banks lend $393.7B to nonbank mortgage companies, and UWM/Rocket MSR lines shifted.
   - LIQUID's 11/25 note: Freedom servicer spread +95bp.
   - No brief connects these.
8. **Florida floods:** RED and REGINALD agree, both at ~85% no nameable credit effect.
9. **Oil and the Gulf:** no brief connects oil or the Gulf to rates or credit. The only oil lines are RED's WL-11 Brent at 90.84 [vendor 11/27] and its gas-plant question to FALCON. LIQUID notes "Vendor Brent is not ICE settle."
10. **The dollar:** only USD/JPY 159.51 (RED) and Japan intervention items (BOND, HENRY). No dollar-index figure appears in any brief.
11. **Tuesday 12/01:**
    - No desk states an expectation for SOFR 11/30 beyond LIQUID's "next".
    - HENRY gives ~5% that the HY 11/30 cell prints above 376, and names ISM.
    - **No brief mentions JOLTS.**