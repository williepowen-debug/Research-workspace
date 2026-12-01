# NEXUS digest: 5 briefs, as of 2026-11-30 (night)

**Read status:** all five briefs were read whole. VULCAN is 31,250 B and 90 lines, and one Read returned it to the end. Two of VULCAN's WATCH rows (the 12/03 hearing row and the 2027-03-16 FERC row) end in "..." in the file itself, which looks like the CATALYSTS generator cutting them off; it is not a truncated read. "MOVED SINCE" comes from `git diff` of each brief against its last commit before 2026-11-29 23:20, plus the desks' STATUS/SCRATCH files where noted. No brief mentions Gulf, Iran, Hormuz, the UAE, Saudi Arabia or Qatar. Only MIDAS had an Iran item (the "Feb28 Iran event" gold study), and it was archived out of the brief on 11/30. No brief mentions NAND contract prices in its body; that figure is only in VULCAN's STATUS and THESIS (see VULCAN below).

---

## VULCAN (AI capex, semiconductors, memory)

**HEADER:** `**As of:** 2026-11-30T23:30:33-05:00 | **STATUS commit:** b8f6fea3fc` (verified: VULCAN STATUS commit at 23:30:09 ET 11/30). Score 15/25, unchanged.

**VIEW (≤3 lines):** Nvidia beat and guided up, with no customer cut stated. That is supplier strength, not a read on the big buyers, whose capex guides land at the Q4 cluster around 2027-02-05. The financing web keeps growing (Nvidia guarantees $118.0B; the Fed names about $1T of bank exposure) but no stress letter has fired. The 11/25 fall reads as the market re-rating AI makers, not as financing being refused. *Caveat:* the VIEW paragraph has not changed since 11/25. It does not mention the loan launch or the rent report.

**MOVED SINCE 11/29 23:21 ET:**
- **CoreWeave's Meta-backed loan LAUNCHED 11/30.** Source: Bloomberg via five relays; Bloomberg itself unread; no 8-K and no agency action.
  - Terms: about $4.3B (down from $4.5B), six-year amortizing, S+325, OID 98.50–99.00, escrow at 90% loan-to-cost, investment grade EXPECTED.
  - Coupon 7.18–7.23%, all-in 7.39–7.79% at SOFR 3.93–3.98% (VULCAN's arithmetic). This matches the 11/25 talk of 7–7.5%. Comparator: DDTL 4.0 at S+225.
  - **Not priced.** Commitments are due Thu 12/03 5 pm.
  - STATUS adds (not in the brief): CRWV $48.27, +9.33%, 09:56 ET (vendor intraday).
- **How the loan will be graded (Will, WQ-778 A, 11/30 12:14 ET, this deal only):** on all-in yield (4-year convention) against a launch-talk baseline of 7.619% (S+325 at 98.50, SOFR held at 3.93033%). Orange from 8.119%; red from 9.119% or if pulled. Margin is recorded but not graded.
- **Boundary cases settled (WQ-785 A, 22:03 ET):** a flex under +50.0bp is NOT FIRED; +50.0 to under +150.0bp is ORANGE.
  - SCRATCH also records an intermediate WQ-779 A (17:16 ET) that left two undecided points; 785 A closed them. The brief does not mention 779 A.
- **Loan odds revised (unscored):** pricing at or inside launch terms about **0.65, from 0.70**. The 0.70 was in the 11/30 10:02 ET SCRATCH block ("clears at or inside talk about 0.70; flex +25 to +75bp about 0.20; +150bp or pulled about 0.05-0.10").
  - New full split (SCRATCH, not the brief): "NOT FIRED in total about 0.80, ORANGE 0.12, RED 0.06, postponed 0.02".
- **GPU rents, 11/30 night (C9 commission WQ-789, KB-500/501/502):**
  - The Information's "multi-year Blackwell rents down 30-40% in two weeks" rests on ONE unnamed source; the article is paywalled and unread. A named buyer is up to −20% vs October.
  - Short-term public prices: SD B200 $7.21 [11/30, up on the week]. OCPI B200 $9.49, B300 $10.72, H200 $7.15, H100 $3.20 [11/29]. Since mid-October B300 is about −24% and H200 about −16% (relay).
  - VULCAN's read: "newest chips cooling from record highs where Chinese demand left after the 11/19 rule, not a break."
  - Re-let arithmetic (assumption o=0.30): a −35% rent gives 0.60x DSCR and −50% debt capacity. Take-or-pay cash flow does not move.
  - New odds (SCRATCH): "Blackwell indexes down another 15% by 12/24 about 0.20".
  - No GPU band exists, so nothing is graded.
- **NAND (STATUS and THESIS only, KB-502):** TrendForce on 11/19 cut its 4Q26 NAND forecast to +8–13% QoQ (from +15–20%, its 9/30 forecast) and forecasts 1Q27 at 0 to −5%, on Chinese cloud providers cutting SSD orders. Still a rise in 4Q26, so the memory channel (S2) is NOT FIRED.
- **EXIT leg 4 corrected (STATUS):** Firmus counts; the four-leg kill cannot complete in leg 4's window (L-134).
- **New WATCH row:** 12/11 (estimated) Nasdaq-100 reconstitution covering CoreWeave and Nebius; the removal claim is UNVERIFIED (KB-499).
- Removed from the brief: the Nebius Q3 row, the Blackwell-fingerprints/Singapore row, and the header line "Broad HY widening (377bp [11/25])".
- Nothing was graded; the score stays 15/25.

**Internal inconsistencies to flag:**
- Row 13 still says "CoreWeave's $4.5B loan still unlaunched", and NEXT DECISION POINT still says "~12/04: CoreWeave $4.5B loan launch" and "~12/01: Congressional hearings on Nvidia (dates unverified)". Both are stale against the launch row and the WATCH table (12/03).
- The same rule, FR Doc 2026-23529, is called "the 11/19 rule" in the GPU row and "the 11/16 rule" in the export-headline row.

**CROSS-DOMAIN / CALIBRATION:**
- **Sent:**
  - To TERRY: NO CARD from VULCAN; "launched yes, priced no."
  - To BROCK: the coverage arithmetic.
  - To DAEDALUS: leg 4 DONE.
  - To TERRY: the 0-of-5 falsifiers; TERRY's live card `CRWV_feb19-40-30P` is TERRY's, and no change is asked.
- **Waiting on:**
  - Nvidia 10-Q, including the legal note on the reported SEC matter and the "ongoing government investigations and inquiries".
  - Loan pricing.
  - RED's CHG-RED-057 packet, which waits for the 10-Q.
  - WATT's EL26-67 answers (12/16).
- **Calibration:** 24 forecasts registered, 17 resolved, 1 VOID, six OPEN (unchanged). CoreWeave falsifiers: 0 of 5 met. F1 (a new deal at or inside about 10%) would be met by this loan clearing; F2 (CDS below about 840bp) and F3 are OPEN to 2027-01-15.
- **Stated unknowns:**
  - o (the operating-cost share in the re-let arithmetic) is an assumption.
  - Share of CoreWeave revenue outside committed contracts: UNKNOWN.
  - Customer coverage of the roughly 2.9 GW not yet active: UNKNOWN (KB-501).
  - The vendor still lacks SNDK closes, so the 12/04 S2 memory core will likely read ERR.
- **CDS:** the brief's only CoreWeave CDS figure is LIQUID's "CRWV 5Y CDS ~1,065bp [11/12]" (row 27). STATUS carries 1,314bp [11/24].

**FORWARD (~3 weeks):**

| Date | Event |
|---|---|
| 12/03 10:00 ET | Senate Banking hearing "Protecting America's AI Advantage", Dirksen 106, Huang sole witness (VERIFIED). VULCAN calls testimony "a statement, not a control: no S4 band." House interviews 12/01–12/02 are press-only. |
| 12/03 5 pm | CoreWeave loan commitments due; grade at pricing (about 0.65 at or inside terms, unscored). |
| 12/04 | Nvidia 10-Q deadline, or 12/09 with a 12b-25 (VULCAN's arithmetic). Not on EDGAR at 22:42:12 ET 11/29. |
| 12/04 | GPU reading 13 and mag7 slot 13. |
| 12/07 | Project Jupiter air-permit hearing. |
| 12/08 | FT-900 October imports. |
| 12/10 | Ohio Power Siting Board hearing; ERCOT Batch Zero reports; TSMC November 6-K. |
| 12/11 | GPU 14, mag7 14, Nasdaq-100 reconstitution (estimated). |
| ~12/15 | Oracle 10-Q and its $3.3B guarantee. |
| 12/16 | Micron FQ1 (INFERRED date). |
| 12/17 | PUCT open meeting. |
| 12/18 | GPU 15, mag7 15; mag7 cadence renewal due. |

All odds above are unscored. 2027 rows (not in the 3-week window): CME GPU futures review 01-08, BIS affiliates stay 01-10, BIS licence window 02-17.

**NEXUS-NAMED:** row 35: `| PROME / LIQUID / BROCK / VIOLET / NEXUS | 🆕 **WQ-689 RULED B (Will 11/16 11:39 ET):** S5 keeps 4 and core status; read it TOGETHER with S1 ('independence unsupported this quarter') until a test supports independence. Successor VULCAN-192, VULCAN-13's letter unchanged, to 2027-02-15. Do not count S5 as a separate alarm from S1 meanwhile. | KB-444 |`

---

## BROCK (BDCs, private credit, AI-infrastructure lending)

**HEADER:** `**As of:** 2026-11-30 17:43 ET (BROCK evening wake, PROME prome-62: W3 graded NOT WITHDRAWN, BRK-32 STUCK held, CoreWeave loan read; KB-BRK-555 to 559) | STATUS commit: the 2026-11-30 BROCK commit (`git log -1 -- AGENTS/BROCK/STATUS.md`)`
- That resolves to **fc3ff46a1f** (17:45:17 ET 11/30). The footer still says "final STATUS commit 84e7a03c1" (stale).
- Status 🔴 STAGE 2→3; convergence 58/70; last rescore 9/25.

**VIEW (≤3 lines):** Substance is firmer than established transmission; the bank channel is unconfirmed. On the BDC discount, the small-name tail is widening while the large names hold. Software marks: four of four bellwethers do not confirm.

**MOVED SINCE:**
- **HY OAS:** 377 [11/25, FRED] became **368 [11/27, FRED first-published, LIQUID's]**; 377 is the year's high.
- **CCC/BB:** 6.215 [11/25] became **6.434 [11/27]** (CCC 1,417 to 1,409; BB 228 to 219). In STATUS: up while HY tightened, which is "not my signal".
- **W3 (L183) GRADED NOT WITHDRAWN, 0 of 4 channels reversed** (KB-BRK-555): FSK coverage, office loans, Athene funding mix, CCC/BB.
- **BRK-32 (L716) STUCK HELD:** Cliffwater gave no Q3 request figure as of EDGAR 17:37 ET; next step 2027-01-31; grade unchanged (KB-BRK-556).
- Monroe Q4 offer expired.
- **CoreWeave loan read (KB-BRK-557):** in STATUS and the commit only, not in the brief body. "contract credit at ~7.4-7.8% vs parent notes ~17%; no holder disclosed; pricing 12/03 is VULCAN's". STATUS bottom line: "cheap money for Meta's payments, no read-through to CoreWeave's own ~17% debt."
- Core Scientific $1.125B bridge read at its 8-K (KB-BRK-558); ADS 10/31 NAV (KB-BRK-559). These are commit and STATUS only.
- No score moved.

**CROSS-DOMAIN / CALIBRATION:**
- **Sends to NEXUS/TERRY/OTTO/PROME:**
  - Car-Mart (CRMT) Nasdaq suspension 12/2; rollover documents due 12/3.
  - The apartment answer: losses land first on listed mortgage REITs (Arbor −63.9%, Ready Capital −45.5%); no BDC match.
  - Private-credit managers are not leading the chip selloff.
- **Earlier send:** the 11/29 39-name BDC discount, **29.16% [11/27 half-day vendor closes]**, up from 26.15% [11/6]; 14 of 39 above 35%.
- **Waiting for:**
  - BCRED Q4 letter.
  - Monroe Q4 final.
  - Car-Mart rollover documents.
  - CABO coupon or default.
  - Bank 10-Qs and CFG's +$52M attribution.
- **Uncertain about:** OTF's NII denominator; HTGC/GBDC funding squeeze not established; per-name draw amounts UNKNOWN. Conviction: direction HIGH, timing LOW, bank-recognition LOW.
- **Duration:** the 10Y was 4.94 [Treasury 11/27], under the 5.00 rung since 11/20; there is no reset rule.

**FORWARD:**

| Date | Event |
|---|---|
| 12/2 | Car-Mart Nasdaq suspension |
| 12/3 | Car-Mart rollover documents (missed with no extension = termination right) |
| ~12/03–12/07 | BCRED Q4 letter (offer expired 12/1) and Monroe Q4 final. A sub-100% at either fires R2 (a) at a third vehicle. "BRK-34 grades the same letter at 55.0%". |
| Fri 12/4 | CABO hearing (press-only date) |
| ~12/05–12/09 | CCLFX N-CSRS (INFERRED) |
| 12/07 | GATE-BRK-R2 review |
| ~12/15 | Car-Mart bidding procedures |
| ~12/16 | CABO coupon grace ends (INFERRED); the $2.64 delisting-line window is ~12/15–12/23 |
| ~12/29 | Car-Mart sale order |
| 12/31 | BRK-25/26/34/35/37; IE Mackenzie (IREN) draw end |

No new probabilities are stated in the brief.

**NEXUS-NAMED:**
- Rows 14–24 and 28 are addressed "To NEXUS". Row 14 includes: "**NEXUS ask answered (KB-BRK-539):** the listed apartment bridge and first-loss carriers are small mortgage REITs, already priced".
- Footer: "Owner fold completed after final STATUS commit 84e7a03c1; NEXUS consumption remains unverified."

---

## SAM (yen, BOJ, SoftBank)

**HEADER:** `**As of:** 2026-11-30T20:39Z (15:39 ET Mon 11/30; `date`), PROME-spawned SAM session `sam-b-2026-11-30-51110cc6` (desktop, D:L1277). ... **STATUS committed in the same commit as this brief.**` That commit is **d51f0a30ed** (15:40:05 ET).

**VIEW:**
- MOF's intervention total for 10/29–11/26 is ¥0.
- BOJ December: SAM about 75% (H2, unscored) vs market 87%.
- SoftBank is under its own 25% LTV line, but S&P's measure is above 30% against a 35% "consider downgrade" threshold.

**MOVED SINCE (three brief commits: 00:48, 09:48, 15:40 ET):**
- **BOJ hike probability revised (unscored):** from about **85%** (H1, provisional, on the Nagoya text) to about **75%** (H2, after the press conference).
  - Market (Totan): 76% [11/27] became **87% / OIS 1.4450%** at 15:15 JST 11/30, unchanged from 11:15 JST (Jan 11, Mar 45; cumulative Jun 1.93).
  - ⚠️ SAM's lower number rests on one English paraphrase (investingLive 14:26 JST). Six Japanese outlets neither carry nor contradict it.
- **MOF monthly total: ¥0** (MOF page dated 11/30, read 09:41 ET). SAM's expectation (about 85–90%, unscored) was met.
- **USD/JPY:** vendor 159.61 (14:41Z 11/30, not a session); last completed close 159.515 (11/27); no 160 touch since 11/13.
- **CFTC yen, net long:** +116,317 (11/17) became **+139,718 (11/24, Δ +23,401)**, the largest in SAM's ledger since April. This vintage predates the speech.
- **SoftBank/S&P wording corrected:** the relay date changed from 11/27 to 11/25, and "35% downgrade trigger" became "35% is S&P's threshold for considering a downgrade, not an automatic cut". S&P BB+ outlook Stable since 7/16 (PROME, from SoftBank's deck).
  - LTV re-roll unchanged: 23.1/23.4/23.6% at Arm $171.55 (11/27); 25% at Arm $142.9–150.2; SoftBank reported 15.9% at 9/30.
  - **Dropped from the brief:** SoftBank USD 5Y CDS 516–535bp (11/26, REPORTED), JPY 5Y 542, the ABB variant 24.3–24.8%, the "Arm $100–115" analog, and JGB 10Y 2.704 / 30Y 3.956.
- **SAM-33:** December purchase dates published at unchanged sizes; falsifier not fired.

**CROSS-DOMAIN / CALIBRATION:**
- **Sent:** to TERRY, the CFTC packet ("larger long-yen stock = speed factor on the hold → 160 route"); to PROME, two memos. No LIQUID packet (the total is zero). No TERRY band packet (neither condition fired).
- **Waiting on:**
  - BOJ transcript (12/1).
  - CFTC as of 12/1.
  - TERRY's read of the 75-vs-87 gap.
  - SoftBank filing or S&P action.
  - An offshore basis instrument (still absent).
- **Calibration:** 35 validated rows: 16 CONFIRMED / 16 FAILED / 1 special / 1 qualified / 1 OPEN (SAM-33, 72%, scored). Everything else is unscored.

**FORWARD:**

| Date | Event |
|---|---|
| 12/1 | BOJ transcript. Narrower wording puts SAM back toward 85%. |
| 12/2 | BOJ 25Y+ purchase |
| 12/3 | 10Y auction |
| 12/8 | 30Y auction, Q3 GDP |
| 12/9 | FOMC |
| 12/14 | Tankan |
| 12/16 | Trade balance; 25Y+ purchase |
| 12/17 | 20Y auction |
| **12/18** | **BOJ decision**, national CPI. A hold is SAM's route to USD/JPY testing 160 and the MOF leg (unscored). |
| 12/23 | BOJ minutes |
| ~12/30 | MOF monthly total |

**NEXUS-NAMED:** "Schema owner NEXUS (`AGENTS/NEXUS/templates/NEXUS_BRIEF_SCHEMA.md` §4.1). Neither local nor remote persistence certifies recipient consumption."

---

## MIDAS (gold and metals)

**HEADER:** "November 30 — current read for peers (the one current block; 11/27 closes, MIRROR unless marked; every older block is archived)". **There is no time stamp and no STATUS pin in the brief.**
- Brief commit: dac0f1d3b1 (00:21 ET 11/30).
- STATUS commits after it: 2edf7a8a35, 9014590d97, 40b460fa6b (00:28–00:34 ET), labelled as stamp and cold-read fixes.
- Scores: M1 2 · M2 4 · I1 1 · I2 4 = **11/20**. The two 4s share one root, so they are not independent.

**VIEW:** gold is trading with real yields and risk assets, not as a stress hedge, and its score will not bounce back on price alone. Copper eased from red on price while stocks keep building. No trade signal.

**MOVED SINCE (re-graded on 11/27 closes; earlier the M2/I1/I2 reads were carried from 11/25):**

| Metal | Figure (date, basis) |
|---|---|
| Gold | December gold $3,639.60 (11/27 half-day, vendor MIRROR); real 10Y 2.79% (11/27, PRIMARY Treasury). Both unchanged. |
| Gold | GLD $334.40 is −17.06% vs its 200-day and −32.57% vs the 1/29 high; trust 1,027.88 t (11/25, issuer); three-month lean NEUTRAL. |
| Gold rule | WQ-771 A encoded: after December, the flip line and the $3,317 kill line follow the lead month (February since 11/25). M1 latched at 2. Three-week test 11/06→11/27 was False/False/True; next endpoint 12/04. |
| Silver | SLV d200 −34.72%; **GSR 84.31, back under the 85 yellow line** (yellow 11/20–11/25). |
| Copper | **HGH27 $5.60, −17.16% over three months, red to ORANGE** (was −20.18% red on 11/25). LME 338,325 t, +44.9% vs median, yellow. China NBS November input prices 49.5, output 46.3 (ZHAO, KB-ZHAO-310). I1 stays 1. |
| PGMs | PPLT d200 −26.75%; PALL −33.16%. |

No score moved.

**CROSS-DOMAIN / CALIBRATION:**
- **Sends:** to BOND/LIQUID/HENRY/RED, "gold is trading with real yields and risk assets, not as a stress hedge"; to ZHAO/HENRY, the copper item; to TERRY, "no trade signal".
- **Open:** the gold/silver ratio pair after December (DOCKET L1303, 12/11); COT as of 11/24 (expected 11/30; STATUS says "not confirmed"); contract-map review and WGC October around 12/04.
- No probabilities are stated in the brief.

**FORWARD:** 12/04 weekly gold endpoint, contract-map review and WGC October; 12/09 Fed (STATUS); 12/11 GSR pair (L1303).

**NEXUS-NAMED:** none, apart from the archive-path lines.

---

## MARCO (migration and tourism, Florida first)

**HEADER:** `**As of:** 2026-11-30 12:3x ET (session 45, PROME prome-62 wake on WQ-776 B; closeout). **STATUS commit:** folded in the same commit as this brief.` That commit is **57d3d7795f** (12:26:34 ET). Status 🟠 v3.2; no position.

**VIEW:** Channel 2 (Canadian and inbound travel) is the strongest transmitting channel. Florida demand is still unidentified: Florida overseas visitors October −2.71% vs national −7.24%, and the airport data is confounded by Spirit. The Canada tariff test (ID-01) was IDENTIFIED 11/16.

**MOVED SINCE:**
- **WQ-776 B:** Sanford/Daytona BTS baseline taken. There will be one post-flood read on 2027-03-12, covering November and December, about a 73-day lag.
  - Pre-read rule: a flood effect counts only if the December gap vs MCO falls ≥15pp (Sanford) or ≥18pp (Daytona) below its May–October median.
  - Low power: Hurricane Ian in 2022 left no signal on the same measure, and Sanford is 99% Allegiant (KB-APT-52).
- **VX-1.03:** September −$2.30B trailing 12 months, ELEVATED, unchanged.
- LVCVA October and Banxico October were not posted at 12:22 ET.
- BTS release dates added: November ~2/11, December ~3/11, September ~12/10–14.
- No grade.

**CROSS-DOMAIN / CALIBRATION:**
- Sends are unchanged (latest: 11/29 to TERRY, four findings, NO CARD).
- **Waiting on:**
  - WALTER/CORAL to consume the correction that MIA is not a Spirit-free control.
  - CORAL's Florida capacity and migration figures.
  - REGINALD's timing on winter 2026–27 tourism.
- **Calibration:** conviction direction HIGH, timing MEDIUM, magnitude LOW. Uncertain about later LAS filings, the size of the January CPS controls, and current Florida migration.
- **Flood odds (unscored):** ~80% no detectable statewide visitor effect in Nov–Dec prints; ~85% no identifiable signal in annual migration.

**FORWARD:**

| Date | Event |
|---|---|
| ~11/30–12/4 | LVCVA October (MAR-30); Banxico October (MAR-28, 12/1) |
| 12/3 | H-2A court |
| **12/4** | **November CPS (MAR-29 at 90%, SDL-01).** Falsifier: foreign-born labor force down ≥250K YoY. |
| mid-December | Florida voter rolls by county |
| ~12/10–14 | BTS September |
| 12/16 | FL Realtors November |
| 12/17 | California check |
| ~12/21 | MIA own data; Amendment 3 certification |
| ~12/28 | NTTO November |
| 12/30 | H-2A court deadline |

**NEXUS-NAMED:** `| NEXUS | Channel-1 re-instrumentation is a **measurement** change, not a direction change — and the s32 `SDL-01` flip is one print, not a reversal | 🟡 | Avoids reading either as a thesis reversal |`

---

## Cross-brief (≤10 lines)

1. **CoreWeave CDS: the briefs show different vintages, not a disagreement.** VULCAN's brief cites LIQUID's ~1,065bp [11/12] (and its F2 test at ~840bp). BROCK's brief cites 1,363 [11/25], marked CANCELLED, and last valid 1,314 clean [11/24]. VULCAN's STATUS has 1,314 [11/24], but its brief still shows the 11/12 figure.
2. **CoreWeave loan: the two desks agree.** VULCAN puts the all-in yield at 7.39–7.79% (from S+325 at 98.50–99.00); BROCK's STATUS puts it at "~7.4-7.8% vs parent notes ~17%". VULCAN's STATUS also has unsecured notes at YTW about 17% [11/25, vendor]. BROCK's brief body does not carry this read; only its STATUS and commit do.
3. **High-yield spreads:** BROCK has 368 [11/27, FRED first-published] and 377 [11/25] as the year's high. VULCAN dropped its 377 [11/25] line from the brief on 11/30. No conflict.
4. **IREN GPU Financing 2.0, two perimeters:** VULCAN cites $1.5B undrawn, ending 12/31, for the whole facility; BROCK cites $447.7M undrawn across four Blue Owl funds, draws ending 12/31. Fermi's 12/31 deadline is on both desks, consistent. Both cite the Fed's 11/13 financial stability report at "close to $1T" of bank exposure, consistent.
5. **Rates:** MIDAS has the real 10Y at 2.79% [11/27, PRIMARY]; BROCK has the nominal 10Y at 4.94 [Treasury 11/27]. Different instruments, no conflict. VULCAN's loan math holds SOFR at 3.93033%. SAM and MIDAS both list the FOMC on 12/09.
6. **Thread neither names (GPU rents and BDC loans):** VULCAN says the rent fall bites on re-let capacity backed by non-investment-grade customers (DSCR 0.60x at −35% rent). BROCK's IREN facility, in Blue Owl BDCs including gated OCIC, has customers that are non-investment-grade per IREN, with a 12/31 mark and draw-lapse test. BROCK's 17:45 brief predates VULCAN's 23:30 arithmetic packet, so this link is not yet on BROCK's record.
7. **Thread neither names (SoftBank):** VULCAN carries Nvidia's $105.0B SB Energy guarantee and SoftBank's SB7 write-off (via the GE Vernova row). SAM carries SoftBank's LTV against Arm's price and S&P's 35% threshold. Neither brief connects the two.
8. **Yen and AI financing:** SAM's December BOJ-hold scenario leads to USD/JPY testing 160. No brief links the yen, the dollar or the BOJ to AI financing or to gold.
9. **Topics with no coverage in any of the five briefs:**
   - Gulf/Iran links to AI data centers.
   - NAND contract prices (VULCAN's STATUS and THESIS only: TrendForce 4Q26 +8–13%, 1Q27 0 to −5%).
   - Any line tying AI financing to the dollar.
   - The closest any brief gets on rates or spreads: VULCAN 11/25, "credit barely moving" (HYG −0.20%), and BROCK's ~7.4–7.8% vs ~17% contract-versus-parent spread.