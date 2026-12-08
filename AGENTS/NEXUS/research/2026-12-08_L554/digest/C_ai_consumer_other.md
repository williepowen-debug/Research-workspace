# Digest: 9 briefs (VULCAN, BROCK, ZHAO, SAM, CYPHER, LABOR, CARL, OTTO, MARCO), baseline f465f8f412 (11/30)

All 9 briefs were read whole and diffed against the baseline. I edited nothing. I ran `scripts/brief_pin_check.py`, which is read-only and changed nothing. Its results for my set:
- **OK:** BROCK, MARCO, SAM and ZHAO (brief and STATUS in the same commit); CARL and CYPHER (pinned to STATUS HEAD).
- **STALE-PIN:**
  - VULCAN: 2 behind (HEAD 9ffd0bca5).
  - LABOR: 3 behind (HEAD 86ecdbec0).
  - OTTO: 2 behind (HEAD 249e5827c).
- **STATUS moved after three briefs (trigger (a) candidates; I did not read these STATUS files):**
  - VULCAN 9ffd0bca5c, 12/07 13:42, subject: "Nvidia FARA report graded (no move), CoreWeave $3.0B equity raise read".
  - OTTO 6000599c78, 12/07: "THESIS v1.7, break condition encoded (WQ-808 A)". The brief still says v1.6.
  - LABOR 86ecdbec05, 12/05: "12/5 catch-up: STATUS reconciled".

---

### VULCAN
- **HEADER:** As of 2026-12-04T18:32:30-05:00. STATUS commit d7a122fd78. Stale-pin: STATUS has moved twice since (12/05 and 12/07). The brief has nothing after the 12/04 close.
- **VIEW:** The 12/04 fall followed OpenAI exposure and stayed contained. Nvidia's late-filing notice turns the delayed 10-Q into a governance and controls problem at the chain's largest supplier: "not yet a capex cut or a financing refusal". Composite 16/25.
- **MOVED SINCE 11/30:**
  - **Score:** S2 memory 2 → 3, composite 15 → **16/25** (12/04). Basis: TrendForce cut its 4Q26 NAND contract forecast on 11/19, from +15–20% to +8–13% QoQ, with 1Q27 at 0 to −5%. That met VULCAN's 10/15 pre-stated rule; the rule was missed at the time and graded late. Band NOT FIRED [KB-536].
  - **Nvidia NT 10-Q, 12/04 16:45:13 ET** (accession 0001045810-26-000095, read). Contents:
    - board investigation since 11/08 of Huang's relationship with a former Megaspeed executive and "whether there have been violations of export control rules";
    - ICFR material weaknesses;
    - FY2026 ICFR conclusion, PwC's ICFR opinion and three periods' disclosure-controls conclusions "should no longer be relied upon" (determined 12/03);
    - prior statements not misstated;
    - re-evaluating "certain shipments of controlled products in Taiwan";
    - 10-Q by 12/09; no auditor letter.
    - VULCAN grades it GOVERNANCE-LED, ADVERSE (pre-stated 12/03), with no score, band or letter [KB-535].
  - **12/04 close grade:** CONTAINED, TENANT-WEIGHTED [KB-530/531/534].
    - SMH −6.05% vs payer mean −1.61% (−4.44pp).
    - RSP −0.07% vs SPY −1.50% (+1.43pp).
    - Duration-adjusted HYG −0.22% (line −0.5%). HY OAS leg ungraded until FRED posts.
    - ORCL −9.44%, CRWV −12.23%, NBIS −11.49%, IREN −11.17%.
  - **Slot 13 (holdings 12/03):** Mag-7 31.8450% (slot 12 32.4779%), NVDA 5.6950%, breadth +4.68pp (96.6 pctile). Below yellow, NOT FIRED, S1 stays 3.
  - **CoreWeave loan, 12/03 17:05 ET (Will, DOCKET L1434):** status STANDING with no date and no scheduled looks. It is graded only on a primary, on the WQ-778 A method: all-in yield vs 7.619%, orange from 8.119%, red from 9.119% or pulled.
    - Unread and NOT graded: the Bloomberg title "Seals $4.3 Billion Loan at Lower Cost" and SOFR+300 talk.
    - The 11/30-night row also says "Loan at or inside talk about 0.65 (from 0.70), unscored".
  - **GPU reading 13 (12/04)** [KB-533]: list and transacted prices diverge.
    - List prices up: CoreWeave node $64.56/hr from $49.24 (+31.1%, change date not shown); Crusoe $4.50 from $3.90 (Dec 1 price); matched mean $5.415 (+13.1%).
    - Transacted prices down: OCPI $2.92 [12/03] from $3.19; Vast.ai $2.1622 from $2.2689.
    - SDH100RT $3.19 [12/04], +3.9%.
  - **GPU rents (11/30 night):** "30–40% in two weeks" is ONE unnamed source (paywalled, unread). Public indices [KB-500/501/502]:
    - SD B200 $7.21 [11/30].
    - OCPI B200 $9.49, B300 $10.72, H200 $7.15, H100 $3.20 [11/29].
  - **Calibration:** NT 10-Q happened (VULCAN's 12/04 odds 0.55). Its 12/03 reading of Part IV(3) was a misread; the letter was applied and the disagreement recorded (L-143).
  - **Removed since 11/30:** the LIQUID line "CRWV 5Y CDS ~1,065bp [11/12]" and the Senate hearing row. Outcome per S4: "smuggling acknowledged, Lutnick subpoena if he skips 12/17".
- **CROSS-DOMAIN / CALIBRATION:**
  - Tariff incidence is CARL's and ZHAO's; policy is ZHAO's; tariffs are HENRY's. The Nvidia finding is "Company export-compliance finding, not an enacted control: no S4 band (ZHAO owns policy)".
  - CoreWeave falsifiers 0 of 5 met: F1, F2 (CDS below ~840bp) and F3 OPEN to 2027-01-15. A Meta-loan clearing under ~10% would meet F1 by its letter.
  - Record: 24 registered, 17 resolved, 1 VOID, six OPEN.
- **FORWARD:**
  - Mon 12/07: market reaction to the NT 10-Q.
  - By Wed 12/09: the Nvidia 10-Q, read for:
    - T1–T6 and the guarantee notes in millions;
    - the VULCAN-17 re-read and VULCAN-18 registration;
    - Item 4 controls, export-control and Taiwan disclosure;
    - any change to the 11/17 Q3 figures.
    - No 10-Q by end of 12/09 counts as a missed extended deadline, reported the same session.
  - 12/10: TSMC November 6-K. 12/11: mag7 slot 14, GPU reading 14, Nasdaq-100 reconstitution (CRWV and NBIS). ~12/15: Oracle 10-Q. 12/17: Micron FQ1 (confirmed by Micron) and the Lutnick hearing.
  - Odds, unscored: 10-Q by 12/09 ~0.75; misses again ~0.25; an Item 4.02-type disclosure by 12/31 ~0.15.
- **NEXUS-NAMED:** none in the current text. A WQ-689 row addressed to "PROME / LIQUID / BROCK / VIOLET / NEXUS" was removed since 11/30.

### BROCK
- **HEADER:** "As of: 2026-12-07 13:40 ET (BROCK due-row wake D:L1141 …)". STATUS commit: "the 2026-12-07 BROCK commit". Convergence 58/70, last rescore 9/25.
- **VIEW:** STAGE 2→3. Substance is firming; bank transmission is unconfirmed. X1 NOT MET, wrapper NOT ARMED. Car-Mart and Cable One are case evidence, not automatic vector movers.
- **MOVED SINCE 11/30:**
  - **GATE-BRK-R2 (a) FIRED ×3.** The third vehicle is **BCRED 12/4**: the Q4 letter says satisfaction is "estimated to be 55%", on requests of $3.7B, −13% QoQ [KB-BRK-565]. One redemption wave, scored once.
  - **BRK-34 RESOLVED TRUE 12/4** on the letter's 55% (Brier 0.49).
  - Monroe Q4 filled in full 12/3; run reset [KB-BRK-566].
  - R2 review HELD 12/07; next review 2027-01-11.
  - **HY 355 [12/4, FRED, +7]** (LIQUID's series, PROME dashboard pull 12/07). It was 368 [11/27]. Year's high 377 on 11/25.
  - **CCC/BB 6.618 [12/3]**. It was 6.434 [11/27].
  - **12/4 closes (vendor):** BIZD $12.27 −0.41%, BKLN −0.10%, HYG +0.03%, CRWV −12.23%. Alt managers −1.7% to −4.1% while SPY fell −1.50% [KB-BRK-575/578].
  - **Cable One:** hearing held 12/4 with no ruling (press). The judge set Wed 12/9 for a Cable One–CoBank deal, then rules on the TRO [KB-BRK-582]. The special payment date is Tue 12/15 (issuer-stated, 8-K 12/7); unpaid means default [KB-BRK-581]. The 30-close average falls under the $2.64 prompt-delisting line ~12/16–12/22 at a flat price [KB-BRK-583].
  - **Car-Mart:** the 12/3 rollover deadline passed with no termination on the record [KB-BRK-567].
  - **Cliffwater:** Q3 ~16% requested per press 12/3 (no filing) [KB-BRK-576].
  - **Inconsistency:** the WAITING-FOR rows (CRMT "12/3") and the catalyst rows ("12/3 CRMT rollover"; "~12/03–12/07 BCRED Q4 letter") are still worded as pending. NEXT DECISION already records both as resolved.
- **CROSS-DOMAIN / CALIBRATION:**
  - Insurer exposure is SHADE's; the EU seam is HANS's.
  - Conviction: direction HIGH, timing LOW, bank recognition LOW.
  - Uncertain about: the OTF 13%-vs-25% denominator; HTGC and GBDC funding squeeze not established; per-name draw amounts UNKNOWN.
  - TERRY: "my view no card" on the managers (11/25).
- **FORWARD:**
  - Wed 12/9, read Thu 12/10: Cable One deal deadline. A deal or a lifted or narrowed TRO means a financing path; neither means Chapter 11 risk before 12/15.
  - Tue 12/15: Cable One special payment and the delisting clock.
  - Car-Mart: bidding-procedures order ~12/15; sale order ~12/29.
  - 12/31: BRK-25, 26, 35 and 37, and the end of IREN facility draws.
  - No odds stated.
- **NEXUS-NAMED:** SENDING rows addressed "NEXUS / TERRY / OTTO / PROME" (11/26) and "NEXUS / PROME / TERRY" (11/29) are all dated before the baseline. Footer: "NEXUS consumption remains unverified."

### ZHAO
- **HEADER:** "As of: 2026-12-08 09:28 ET (by `date`) — due-row wake (PROME, D:L1473) …". STATUS commit: "NONE (folded in the same commit as STATUS)". Score 🟠 29/60, unchanged since 11/06.
- **VIEW:** China credit stress is easing. China is not the near-term shock source. Policy is "more proactive" fiscal, but there is still no RMB figure.
- **MOVED SINCE 11/30:**
  - **Vanke:** the MTN004 vote closes Thu 12/10 17:00 Beijing, not 12/08 (Vanke notice 2026-102, primary; 12/08 was the meeting open) [KB-341]. Nothing graded. A second note, MTN005 (RMB 2.2B due 12/28), votes by 12/23 [KB-342]. ZHA-27 (default by 12/31) is at 12%.
  - **LGFV AA(2) 3Y spread (ChinaBond):**

    | Date | Spread |
    |---|---|
    | 10/23 | 37.8bp |
    | 12/02 | 93.1bp |
    | 12/04 | 89.3bp |
    | 12/08 | 87.1bp (YELLOW) |

  - **CGB 10Y:** 1.5509 (12/02, ChinaBond; TradingEconomics 1.5624); 1.5580% (12/04); 1.5461% (12/08).
  - **Politburo 12/07 (Xinhua):** "appropriately accommodative" monetary policy, no RMB figure [KB-343].
  - **November trade (secondaries):** exports +30.2%, imports +41.8%. Jan–Nov surplus $1.16T. Reserves $3,384.1B (−$21.0B, valuation) [KB-344].
  - **Nvidia:** 10-Q not filed at 09:22 ET 12/08. The August 10-Q already disclosed China's 9/2025 Mellanox finding [KB-345]. 12/05 read of Nvidia's notice: "diversion to China is NOT established and no agency has acted" [KB-335].
  - **s.301:** MOFCOM's 12/01 Q&A names no measure; the answer watch is closed NOT FIRED [KB-321].
  - **PBOC:** fix vs market +0.665% weaker (20-fix mean 12/08). It was +0.68% on 11/06. Overnight rate 1.25%.
  - **Month-start cash** fell from RMB 1,397B to 223B (12/01 → 12/04). Late-November materials: 41 of 50 down, copper −10.3%, so November PPI m/m is likely negative (unscored) [KB-336 to 338].
  - **HK:** USD/HKD 7.8341, 1M HIBOR 3.53%, HIBOR–SOFR −40bp GREEN (12/04).
  - **China–US 10Y gap** ~345bp (12/08). It was ~327bp.
  - **RatingDog** November 51.6.
  - **Inconsistency:** the FORWARD table header still says "refreshed 2026-11-25" but contains 12/08 rows.
- **CROSS-DOMAIN / CALIBRATION:**
  - The Nvidia company read is VULCAN's.
  - The Japan official-seller risk near 160 is "SAM's call" (11/11 line).
  - Uncertain about:
    1. the 1/9–1/11/2027 cluster (a third extension or a deal);
    2. the cause of the August residual;
    3. whether HK carry forces HKMA in;
    4. leg F's hit rate in a regime change.
- **FORWARD:**
  - Wed 12/09 09:30 Beijing: November CPI/PPI.
  - Wed 12/09: Nvidia 10-Q. Quantified exposure or a BIS self-disclosure puts it on the enforcement branch, with packets to VULCAN and TERRY.
  - Thu 12/10: Vanke vote. Branch C (both rejected) means V4 2→3.
  - ~12/10 (modeled): Central Economic Work Conference. An RMB figure is unscored ~15%.
  - ~12/17: October TIC.
  - 12/23: Vanke MTN005.
  - 1/5 and 1/25: s.301 comments and hearing.
- **NEXUS-NAMED:** "★ **12/08 — for NEXUS: the Vanke vote closes Thu 12/10 17:00 Beijing, not 12/08 …**". "★ **12/05 — for NEXUS: Nvidia's own late-filing notice (12/04, EDGAR primary) says its board is reviewing "whether there have been violations of export control rules" … diversion to China is NOT established and no agency has acted.**". "★ **12/02 (deeper pass) — for NEXUS: China's onshore credit is widening fast with a flight to government bonds.**". "★ **12/02 — for NEXUS: Beijing did not answer the US s.301 proposal (watch closed NOT FIRED), and China's 10Y is at a record low …**". Older "for NEXUS" lines (11/29 back to 10/9) are unchanged.

### SAM
- **HEADER:** "As of: 2026-12-08T14:28Z (09:28 EST Tue 12/8; `date`), PROME prome-92 due-row wake (desktop, DOCKET line 1400)". Brief and STATUS were committed together; no hash is written.
- **VIEW:** The MOF intervention leg is LIVE, not FIRED. The 12/8 30Y auction found buyers. BOJ December: SAM about 85% vs Totan 96%.
- **MOVED SINCE 11/30:**
  - **USD/JPY completed closes (SAM's own hourly bars):** 12/1 160.715 · 12/2 160.627 · 12/3 160.930 · 12/4 160.706 · 12/7 160.339. Five above 160; each close since 12/3 lower; no session ranged 2 yen.
  - **Official words:** Takaichi 12/7, "will coordinate closely" (Reuters syndication). The 12/3 US Treasury readout (primary) "discussed Japan's yen outlook". No rate check, no operation.
  - **Reserves:** end-November deposits $151.6B (MOF 12/7, primary). Total −$10.7B, mostly gold and valuation.
  - **CFTC 12/1:** speculators net long yen +90,615. The prior was +139,718 (11/24).
  - **30Y auction 12/8:** bid-to-cover 4.432×, tail 1.3bp, AMBIGUOUS. This breaks November's SOFT pair.
  - **BOJ:** SAM-43 registered at 85%. It was "~75% (H2, unscored)" vs a market 87% on 11/30. Totan 96% (12/8 15:15 JST).
  - **Q3 GDP revision** to −0.8% annualized (relays).
  - **Record:** 36 validated rows: 16 CONFIRMED / 16 FAILED / 1 special / 1 qualified / 2 OPEN [SAM-33 72%; SAM-43 85%].
- **CROSS-DOMAIN / CALIBRATION:**
  - TERRY: "no new investment implication; … NO CARD acceptable". BOND: 30Y AMBIGUOUS.
  - SoftBank 23.1% / 23.4% / 23.6% on SoftBank's own LTV basis at Arm $171.55 (11/27). S&P's measure is above 30% (RELAYED).
  - The 160 grades, the auction grade and the paths are unscored.
  - There is no explicit "uncertain about" line. Waiting on an offshore basis instrument, "still absent".
- **FORWARD:**
  - Unscored paths to 12/18: hike with no operation first ~70%; operation before 12/18 ~15%; hold ~15% (then an operation within two weeks ~65%).
  - 20Y auction 12/17: no SOFT ~65% (unscored).
  - FOMC 12/9; US CPI and JGB 5Y 12/10; Diet end 12/12; Tankan 12/14; BOJ 12/18; FY2027 budget ~12/25 (date not announced); MOF total ~12/30.
- **NEXUS-NAMED:** "Schema owner NEXUS (`AGENTS/NEXUS/templates/NEXUS_BRIEF_SCHEMA.md` §4.1)."

### CYPHER
- **HEADER:** "As of: 2026-12-08 09:32 EST, written at closeout (PROME prome-92 due-row wake, DOCKET L1472 …)". STATUS commit `61dae451915495d2fc2563cd8010b36963669311`.
- **VIEW:** WAVE-2026-10 stays MECHANICAL: 1 FIRED (row 2), 8 NOT-FIRED. "The quiet is about names." The post-quantum alert is a migration push, not a declared break.
- **MOVED SINCE 11/30:**
  - **Principal Financial (107):** now a stated security incident. Suspicious activity late 12/02, systems taken offline, mitigated, no customer-data impact found, no 8-K. PFG 107.19 −2.31% on 12/07 (vendor); +0.26% on 12/04.
  - **Standard Chartered (108):** Asia/Africa digital banking down about 45 hours from 12/05; the bank cites attempted cyberattacks; no PHP tie. Row 8 NOT-FIRED.
  - **Three multi-day financial-firm outages with a security framing in two weeks** (Allstate 099, 107, 108). No shared vendor known [KB-CYP-164].
  - **LG Energy Solution (109):** global plant halt 12/06; 13 of 15 back 12/08 KST; 373220.KS +7.95% 12/08. Also AGCO 8-K 1.05 (111) and Transnet (114).
  - **Post-quantum (102), 12/02 ONCD/NSA/CISA statement** (verified, cisa.gov): "do not present an immediate and widespread threat". The only public result (Anthropic, 11/30) is theoretical and aimed at ML-KEM/ML-DSA.
    - 12/03 10:35 ET: KRE −2.95%, FISV −4.18%, JKHY −4.66% (vendors below KRE, unsourced).
    - Tail risk: a named practical classical break, ~5%/30d (unscored).
    - TERRY NO CARD (1a99ec697c). BTC-USD 43,772 (vendor 12/06 UTC bar).
  - **BRED (BPCE) attack 12/01:** data leak CONFIRMED (104). Does not meet the Arkéa second-institution trigger.
  - **Fiserv:** a bank's 11/30 complaint alleges a MOVEit transfer exposed folders for 649 other FIs ~10/23 (106). Fiserv silent.
  - **VSoft:** outage 11/30 (094).
  - **Bank-vendor cluster:** count 0 at 12/03 (Finzly and Abrigo are now out of the 30-day window).
  - **Composite:** the old "25/40 raw, 16/40 adjusted" text was removed; no score is stated now.
  - **Stale rows:** the N-able/JPMorgan wait is still "11/24"; the 12/04 Allstate catalyst row is still listed.
- **CROSS-DOMAIN / CALIBRATION:**
  - Money judgments belong to SHADE, TERRY, HENRY, REGINALD and OTTO. OTTO gets "OEM battery supply if the halt lasts".
  - Uncertain about: whether any bank or credit union names N-central or ScreenConnect; Arkéa's provider; named PHP2Shell victims; Finzly's keys; Abrigo data.
  - "Diverge from market by: not measured this session."
- **FORWARD:**
  - 12/10: post-quantum follow-up; Arkéa and BRED; Fiserv and VSoft.
  - 12/10–12/11: Treasury's reported 12/10 regulator meeting on cyber and AI; FSOC readout 12/11.
  - 12/15: Ghana and Radware.
  - 12/17: R0 premise review (DEWEY).
  - 12/30: Abrigo notices; CYP-07 grades 12/31.
- **NEXUS-NAMED:** SENDING rows addressed "SHADE / TERRY / HENRY / REGINALD / OTTO / PROME / NEXUS" (12/08), "TERRY / SHADE / HENRY / PROME / NEXUS" (12/05) and "TERRY / REGINALD / VULCAN / PROME / NEXUS" (12/03), plus older rows.

### LABOR
- **HEADER:** "As of: 2026-12-04 10:08 ET — NFP November graded from the BLS PDF (USDL-26-1747 …)". STATUS commit `2dd277f077`. Stale-pin: 3 STATUS commits behind.
- **VIEW:** Low-hire is back on the revised data; low-fire holds. The freeze thesis stays stood down on its letter. Score 24/80.
- **MOVED SINCE 11/30:**
  - **Payrolls (BLS USDL-26-1747, 12/4):** November **−6K**. September revised +60K → **+3K**; October +165K → **+144K** (net −78K). 3-month average **47.0K** vs a prior 12-month +67K.
  - **Household survey:** U-3 4.1 → 4.0 on falling participation. LF −178K, unemployed −200K, employed +22K, so 89% of the drop is labor-force exit. EPOP 59.3; U-6 7.5; involuntary part-time −384K; long-term unemployed share 28.0%.
  - **AHE** +3.0% YoY, $38.10, +0.2% m/m. October's level revised $38.00 → $38.02. Workweek 34.4.
  - **Claims (DOL 12/3, Thanksgiving week):** **181,000**, the lowest SA week on FRED's vintage since 1969; MA 194,000; CC 1,730,000.
  - **JOLTS October (BLS 12/1):** layoffs 1.0% (1,567K); hires 5,365K; NET +163K (September revised +69K); quits 2.1%.
  - **ISM employment:** manufacturing 54.2 [12/1]; services 48.9 [12/3].
  - **Challenger November:** 75,321 (AI cited 28%).
  - **WARN November:** 34,241 FINAL.
  - **Grades:** LAB-24 ✅, LAB-18 ❌, LAB-21 ✅ 12/1, LAB-20 ✅ 12/3, LAB-22 ✅ 12/3. v17 1 → 3. v8 counter reset to 0 of 2. T-03, T-04, T-06, T-08 and T-13 not fired.
  - **WQ-833 KEPT AS IS 12/4:** v2 stays fired, no un-fire letter.
  - **Brier** 0.290 over 20 rows (was 0.324 over 15).
  - **Inconsistency:** CALIBRATION "Diverge" still says "CC 1,697K"; the SENDING row and VIEW say 1,730K.
- **CROSS-DOMAIN / CALIBRATION:**
  - CARL owns the real-income read. Packets delivered 12/4 to CARL, HENRY, PROME and TERRY.
  - RED's supply counter-frame is supported (as of 11/6). MARCO's supply thesis is contested by the aggregate.
  - Uncertain about: which survey is right (CES stalled vs CPS steady), JOLTS October revision, and seasonal courier and temp jobs.
  - Self-flagged miss: "My unscored 12/3 forward view said about +85K; the print missed it by 91K."
- **FORWARD:**
  - Thu 12/10: claims. Unscored: near 195–201K, MA near 193,000; 215–230K is "roughly 1-in-10".
  - Fri 12/11: CR expires. A lapse halts BLS releases; DOL weekly claims stopped in the 2025 lapse.
  - 12/18: Florida unemployment rate.
  - 2027-01-05/07/08: JOLTS, Challenger and NFP December. Re-ask WQ-833 if October stays under +150K and the 3-month average under 100K.
- **NEXUS-NAMED:** the SENDING row "CARL · HENRY · REGINALD · NEXUS · TERRY" (freeze-thaw v2, its single-month input gone on the 12/4 vintage). Footer: "ratified by NEXUS 8/07 (`AGENTS/NEXUS/BRIEFS_MAP.md`)".

### CARL
- **HEADER:** "As of: 2026-12-08 09:40 ET | STATUS commit: `4507ac7938`". v2.6.8, 52/70.
- **VIEW:** Concentrated household strain; a broad spending collapse is still not established. Jobs weakened while households look steadier.
- **MOVED SINCE 11/30:**
  - **v2.6.8 (no score change):** V5's step to 2 now runs on EIA weekly gasoline under $3.50 for four prints in a row, plus normalized diesel (Will WQ-852 A, 12/05 23:29 ET). Count 1 of 4 at 12/08. The pivot line still says "0 of 4 (11/30 $3.505)", the 12/05 text.
  - **AAA's gas page is a STOP for automation from 12/05** (403, then a Cloudflare challenge on the one WQ-847 B try).
  - **Fuel:** EIA regular $3.464 and diesel $5.286, both w/e 12/07; $3.505 and $5.474 on 11/30. Diesel not normalized.
  - **HY OAS 348bp 12/03** (377 on 11/25).
  - **October trade deficit** $120.3B (BEA/Census 12/08), AI capital goods; consumer-goods imports +1.9% [KB-674].
  - **G.19 October revolving** −2.6% annual rate [KB-675].
  - **November NFP −6K** reset V16's drop-back to 0 of 2 and started escalate-to-5 at 1 of 2 [KB-664].
  - **Real hourly pay** about −0.8 to −1.0pp y/y. Inferred: AHE 3.0% vs CPI about 3.7–4.0% until the 12/10 CPI.
  - **Michigan December** 55.7, up across groups.
  - **Cyber Monday** $15.6B record (Adobe via press).
  - **DG** traffic +1.4%; inflation-adjusted ticket −0.17 to −0.70pp (out-of-sample trade-down, thin margin).
  - **EART October** read 12/01 at SEC: deep 0/4, YoY +1.48 to +2.27pp, record only [KB-660].
  - **Section 301 notices** published 12/03.
- **CROSS-DOMAIN / CALIBRATION:**
  - Funding lapse sourced to "P.L. 119-103, HENRY 12/08".
  - The real risk channel is jobs (LABOR). RED and REGINALD own thresholds.
  - Uncertain about: FY2026 ALLY vintage, saving composition, student-loan cure share.
- **FORWARD:**
  - 12/09: FOMC (V12 un-fire count).
  - 12/10: November CPI (real pay, CRL-10) and Z.1.
  - 12/16: November retail. 12/23: income and outlays; unscored ~60% saving rate ≤3.9%.
  - Mid-December and ~12/30: SDART and EART November.
  - ~2027-01-08: December payrolls (V16 print 2 of 2).
  - A lapse from 12/12 would stop PPI, retail sales, the 12/23 saving rate and possibly payrolls. These rows are CONDITIONAL [KB-679].
- **NEXUS-NAMED:** SENDING rows to NEXUS, all from 11/25 or earlier ("PROME / WALTER / TERRY / NEXUS / RED", among others). No new ones.

### OTTO
- **HEADER:** "As of: 2026-12-05 22:04 ET | STATUS commit: `593d0179b54c10edf9a7f515954c4e61316ba0ae`". Thesis "v1.6 (2026-11-05)". Stale: STATUS encoded THESIS v1.7 on 12/07.
- **VIEW:** Fraud and recovery losses 🔴🔴; both systemic-transmission legs DISCONFIRMED. Convergence 32/50, 21 points of it from one root.
- **MOVED SINCE 11/30:**
  - **Exeter October collections** (10-Ds filed 12/01): recovery 18.17 / 20.71 / 22.22 / 22.88%, mean 21.00 (September 20.60); 4/4 below 25%. Recovery 🟠 → 🔴.
  - **OTTO-36 FALSIFIED** (as-made 65%, Brier 0.4225). Scoreboard 3 of 10, 0.299750.
  - October 60+ delinquency 4/4 worse YoY, but extensions are lower on all four. Down −3.89 YoY on recovery (October-2025 was 24.89).
  - **OTTO-34** moved 85 → 95.
  - **EART 2026-5 on file:** ABS-15G 11/25; Citibank 305B2 12/01; not priced. The halt candidate is retired; OTTO-07 15%.
  - **NY Fed Q3 auto flow into 90+** 3.0232%: "highest since 2010 Q1, **not** a series high (peak 3.48% 2009 Q2; corrected 12/01 … ML-415)".
  - **OTTO-12 25%:** Vroom's Facility Two expired 9/30 by the company's stated choice; CACC $800M (~6.2% all-in) and CPS $768M term deals closed.
  - **OTTO-31 8%:** search run 12/01.
  - **First Brands:** first Chapter 7 operating reports 11/30 (cash $177.3M at 10/31). McHenry has no winner through Dkt 4200; the 12/09 hearing is "likely to move".
  - **Tricolor:** the 11/30 sales deadline passed with no extension motion.
- **CROSS-DOMAIN / CALIBRATION:** OTTO still waits on BROCK's grade of the 12/3 Car-Mart rollover. BROCK has already recorded it (KB-BRK-567).
- **FORWARD:**
  - SDART/BLAST November ~12/15 tests the BROAD turn rule. No lean is given, which was asked in NEXUS item 6.
  - EART 2026-5 pricing ~12/08 (modeled); Manheim November 12/07; Chu FPTC 12/09; Tricolor mediation 12/10; EART November ~12/30 (OTTO-34); Ares 12/30.
- **NEXUS-NAMED:** SENDING rows addressed "WALTER · CARL · RED · BROCK · NEXUS", "CARL · RED · TERRY · NEXUS" and others; "NEXUS · PROME" (L708 NO_INSTRUMENT).
- **SPECIAL CHECK (NEXUS asks of 12/01):**
  - **(3) OTTO-33/34 branches: NOT DONE in the brief.**
    - OTTO-34: the brief shows the ambiguity but not the ruling: "the 12/01 filing is also literally a December 10-D, and under that reading it is FALSIFIED at 28.91" and "EART November ~12/30 resolves OTTO-34 on its pinned reading". STATUS (not the brief) has "Reading RULED (WQ-804 A, Will 22:43 ET): graded on the November-collection filing ~12/30".
    - OTTO-33: the brief says only "OTTO-33 OPEN 70%, as-made 60%". STATUS still says "⚠️ The row's Invalidation text is broader", so it is unruled.
  - **(4) Glued words: NOT DONE on the named lines.** Only the rewritten rows are clean ("OTTO-12 25% OPEN", the OTTO-31 row). Samples still present:
    - "current767M", "original3total", "mean7107 aboveQ2 6884, belowQ1 7183"
    - "EART2026-4 … August28→August31", "closing8-K Item1.01", "October14 relay037"
    - "least72-month", "least$1,000/month", "All8 shelves have2026"
    - "OT1/finalv1.6 staysOctober30", "runAugust14", "STUCK60% because2025"
    - "all20 forecast rows", "appendedOTTO35", "underWQ508", "applied4da79f1ee", "intake10", "at`965d875ae`"
  - **(5) CALIBRATION fields: NOT DONE.**
    - There is no "Conviction" line and no "Uncertain about" line at all.
    - Session-by-session bullets (s040–s051) remain, and s051 appears twice.
    - The scoreboard still appears twice and still disagrees: "scoreboard 3 of 10, 0.299750" vs "strict original-term result 3/9, mean Brier 0.286111".
    - "Diverge from market by" and "Cross-agent tensions" are present.
  - **(6) Header records the rewrite: NOT DONE.** The header line is "As of: 2026-12-05 22:04 ET | STATUS commit: `593d0179…`". There is no rewrite note or review reference.
  - **Done items outside 3–6:** item 1 (NY Fed "series high" corrected, source "HHDC p.26 'all' column"; the 4-decimal figures are kept) and item 7 (Tricolor WAITING row rewritten).

### MARCO
- **HEADER:** "As of: 2026-12-05 22:1x ET (session 49 …)". STATUS "folded in the same commit as this brief". **Inconsistent:** the Status line and a SENDING row describe "12/08 s50" work, but the as-of was not updated.
- **VIEW:** v3.3. The Channel 1 outflow ENDED on both instruments; price transmission is still unproved. Channel 2 (Canada) is the strongest. Florida demand remains unidentified.
- **MOVED SINCE 11/30:**
  - **AZ-01** November +34.6pp CRITICAL; October revised +35.4 (was +35.3) [KB-AZ-05].
  - **Amendment 3** certification statutory date was 11/17 (not ~12/21), still unseen at an artifact; check 12/16 [KB-FLI-15]. The VIEW line still says "NOT CONFIRMED as of 11/25".
  - **MIA's own October count** −2.67% YoY (2-yr −1.36%), third negative month. Domestic −6.12% on seats +1.62%; load factor 85.0→78.5%. CONFOUNDED [KB-APT-54].
  - **November CPS, graded 12/04:** foreign-born labor force 32,778k, +573K YoY, so SDL-01 NORMAL and **MAR-29 HIT**. October was 33,121k; October→November −343K, carried by the population estimate. v3.3 adopted 12/04.
  - **Possible inconsistency:** Channel 1 says "+506K vs Nov-24", but VIEW says "+573K YoY".
  - **Remittances (12/01):** October count −0.32% YoY; Sep→Oct +13.34%; 2-yr −4.55%. **MAR-28 MISS. MAR-30 MISS:** Las Vegas October RevPAR +2.7%, a convention rotation.
  - **Florida flood:**
    - Crests: Sanford 9.24 ft, DeLand 6.51.
    - OpenFEMA 12/06Z (CORAL): 14,721 registrations, $391,971 paid.
    - No MARCO-tracked airport in the basin.
  - **H-2A:** DOL told the court on 10/22 it is "on track" [KB-WFD-34].
- **CROSS-DOMAIN / CALIBRATION:**
  - CORAL owns flood damage and fiscal effects; AEOLUS owns the hazard. Packet to LABOR on the nativity split ("no disagreement with its arithmetic").
  - Uncertain about: LAS filings, January CPS control size (LABOR), Florida migration (CORAL), H-2A rates, and the October remittance jump.
  - CORAL still carries the superseded MIA "clean tell".
- **FORWARD:**
  - From 12/12: funding-lapse risk. BLS state 12/18, NTTO and BTS, Census and the 1/8 CPS become CONDITIONAL.
  - FL Realtors 12/16; Amendment 3 check 12/16; BTS September ~12/10–14; NTTO November ~12/28; Banxico November ~1/4; 2027-01-08 December CPS.
  - Unscored: remittances stay above −5% (~75%); leisure softness Nov–Dec (~65%); no flood effect on statewide visitor counts (~80%).
- **NEXUS-NAMED:** "| NEXUS | Channel-1 re-instrumentation is a **measurement** change, not a direction change — and the s32 `SDL-01` flip is one print, not a reversal | 🟡 | Avoids reading either as a thesis reversal |" (old row, unchanged).

---

## CROSS-BRIEF
- **(a) Shared instruments and events:**
  - **HY OAS:** BROCK 355 [12/4, FRED, +7]; CARL 348bp 12/03. These are consistent (348 + 7 = 355). Both have 377 on 11/25. VULCAN's 12/04 HY OAS leg is "ungraded until FRED posts". Do not confuse CARL's "11/05 HY 348bp", a different date with the same number.
  - **Nvidia NT 10-Q 12/04 and the 10-Q due 12/09:** VULCAN (16:45:13 ET, accession read) and ZHAO (EDGAR primary; still unfiled 09:22 ET 12/08). They agree.
  - **CRWV −12.23% and SPY −1.50% on 12/4:** VULCAN and BROCK. Same vendor closes, one observation.
  - **Federal funding ends 12/11:** LABOR (CR), CARL (P.L. 119-103, via HENRY 12/08) and MARCO. One fact, three relays.
  - **November NFP −6K / AHE 3.0% / U-3 4.0%:** LABOR is primary (BLS 12/4). CARL and MARCO consume it. MARCO's foreign-born series is a separate cut.
  - **FOMC 12/09:** SAM and CARL ("Dec 8–9").
  - **s.301 comments 1/5 and hearing 1/25:** VULCAN, ZHAO and CARL. They agree. CARL adds "published 12/03".
- **(b) Disagreements and staleness:**
  - **Car-Mart:** BROCK says the 12/3 rollover passed "with no termination on the record" (KB-BRK-567). OTTO (as of 12/05) still lists it as awaited, and still lists "12/3 rollover missed with no extension" as a 🔴🔴 path.
  - **LABOR vs MARCO on supply:** LABOR says MARCO's thesis is "contested by the aggregate". MARCO now says the flow ended (v3.3). These converge rather than conflict.
- **(c) Same observation repeated:** the 12/4 AI-complex selloff appears in both VULCAN and BROCK, from vendor closes. Gasoline, payrolls and the funding deadline are each one primary relayed across several desks.

## QUESTIONS
- **Q1 Nvidia:**
  - **12/04 notice:** VULCAN (as of 12/04) gives the details listed above. Graded governance-led and ADVERSE, "a reading, not a trigger".
  - ZHAO (12/05 and 12/08): diversion to China NOT established, no agency action. If violations are found, the likely result is tighter US enforcement on transit hubs. Still unfiled 09:22 ET 12/08.
  - **Monday 12/07 share move: not in my briefs.** VULCAN only lists it as a next decision point. Its STATUS moved 12/07 (FARA report graded), but I did not read it.
  - **Expectations at the 10-Q:**
    - VULCAN, unscored: filed by 12/09 ~0.75, misses again ~0.25, an Item 4.02-type disclosure by 12/31 ~0.15. It will read T1–T6, the guarantee book in millions, Item 4 and the Taiwan disclosure.
    - ZHAO: quantified exposure or a BIS self-disclosure puts it on the enforcement branch.
- **Q2 CoreWeave:**
  - **Loan:** NOT priced on any primary (VULCAN 12/03–12/04). The Bloomberg title "Seals $4.3 Billion Loan at Lower Cost" and SOFR+300 talk are unread and ungraded.
  - **Equity raise: not in my briefs.** VULCAN's STATUS commit 9ffd0bca5c (12/07) says "CoreWeave $3.0B equity raise read", so the brief lags STATUS.
  - **CDS:** BROCK has 5Y 1,314 clean [11/24]; 1,363 [11/25] CANCELLED. VULCAN's falsifier F2 is "below ~840bp".
- **Q3 OpenAI and AI finance:**
  - VULCAN 12/04: WSJ reports revenue of about $50B, flat; FT reports a $13.5B quarterly operating loss. Both unconfirmed. They drove a tenant-weighted, contained selloff.
  - CYPHER: Anthropic's 11/30 post-quantum result is theoretical, not finance.
  - BROCK: BCRED's 55% satisfaction on 12/4 is private-credit liquidity, not AI.
- **Q4 Labor (LABOR):**
  - NFP November −6K; September +3K and October +144K revised; 3-month average 47.0K (BLS 12/4). U-3 4.0%, EPOP 59.3, U-6 7.5.
  - AHE +3.0% YoY, $38.10, +0.2% m/m.
  - Claims 181,000, MA 194,000, CC 1,730,000 (DOL 12/3).
  - JOLTS October layoffs 1.0%, hires 5,365K (BLS 12/1). Challenger November 75,321.
  - Next: claims 12/10, unscored 195–201K.
- **Q5 Subprime auto and consumer credit:**
  - OTTO: Exeter October recovery mean 21.00 (12/01 10-Ds); October 60+ delinquency 4/4 worse YoY; SDART/BLAST October 5/5 worse YoY, BROAD +0.72pp (11/16); NY Fed Q3 auto flow into 90+ 3.0232%, highest since 2010 Q1.
  - CARL: KBRA subprime auto loss 10.28% (+46bp YoY), delinquency flat (11/26 sweep); TransUnion Q3 card 90+ 2.50%, personal loans 4.12%; NY Fed card flow into 90+ 6.87% (Q3); EART October deep 0/4 (12/01); G.19 October revolving −2.6% annualized.
  - BROCK: Car-Mart in Chapter 11 since 11/24.
- **Q6 Funding deadline and FOMC:**
  - **Funding:** LABOR, CARL and MARCO: funding ends Fri 12/11; a lapse from 12/12 halts BLS and other federal releases. CARL cites P.L. 119-103 via HENRY 12/08.
  - **FOMC 12/09:** CARL uses it for the V12 un-fire count (10/28 presser: no easing signal). SAM uses it for the rate-gap leg. My briefs carry no current odds. The only priced figure is ZHAO's stale 11/11 line, sourced to ORACLE: +25bp 85.5.