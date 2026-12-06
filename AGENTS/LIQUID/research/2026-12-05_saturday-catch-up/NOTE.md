# LIQUID Saturday catch-up, 2026-12-05: CoreWeave swap re-widened on 12/04; gates; funding; inbox

**Written:** 2026-12-05 21:44 ET onward (`date`), LIQUID, PROME prome-ba catch-up wake (brief `PROME/reports/2026-12-05_saturday-catch-up/BRIEF.md`; DOCKET L1441, L1434, L825; awareness L1400, L1282, L1168). Desktop, Claude Code / Opus 5.5. $0. Nothing here moves a position, card, threshold or gate letter. US cash markets last traded Fri 12/04; every price below is the 12/04 regular-session vendor daily bar (`fetch.py`, yfinance, not an exchange settle) unless stated.

## 1. CoreWeave 5-year swap, DTCC 12/04 file (trigger leg (b) of GATE-TERRY-CRWV-AIFIN-01; GATE-LIQ-069 L2)

**Source:** DTCC PPD SEC-regime cumulative credits files 11/30, 12/01, 12/02, 12/03, 12/04, 12/05 (rows 2,407 / 3,535 / 1,576 / 1,773 / 1,306 / 45), fetched 21:40 ET 12/05, read as one set by `scripts/crwv_cds_grade.py` (cancels and corrections applied across all six files). Clean column = the card's basis; dirty beside it. Every print PROVISIONAL (cancels have arrived up to three business days late).

**Answer: on 12/04 the CoreWeave 5-year re-widened above 1,200 clean. Latest 5-year executed before 16:00 ET = 1,211 clean / 1,259 dirty (15:06 ET, $2M, unflagged). Day high before 16:00 ET = 1,251 clean / 1,300 dirty (10:30 ET, $1M, unflagged). Five of the seven 12/04 5-year prints before 16:00 ET are at or above 1,200 clean.**

| Executed 12/04 (ET) | Maturity | Notional | Upfront | Clean bp | Dirty bp | Flag | Before 16:00? |
|---|---|---|---|---|---|---|---|
| 09:25 | 2031-12-20 (5Y) | 5,000,000+ | 20.46 pt | 1,194 | 1,242 | CAPPED, NONSTD | yes |
| 09:25 | 2031-12-20 | 3,000,000 | 20.83 pt | 1,211 | 1,259 | NONSTD | yes |
| 10:09 | 2031-12-20 | 3,000,000 | 20.83 pt | 1,211 | 1,259 | unflagged | yes |
| 10:23 | 2031-12-20 | 2,000,000 | 21.33 pt | 1,234 | 1,282 | unflagged | yes |
| **10:30 (day high)** | 2031-12-20 | 1,000,000 | 21.71 pt | **1,251** | 1,300 | unflagged | yes |
| 11:59 | 2031-12-20 | 1,000,000 | 20.96 pt | 1,217 | 1,265 | unflagged | yes |
| **15:06 (latest by 16:00)** | 2031-12-20 | 2,000,000 | 20.83 pt | **1,211** | 1,259 | unflagged | yes |

Trade ids in order: 6735030231000000201, 6735116185000000101, 6735624375000000101, 6735633250000000201, 6735665922000000101, 6736140148000000101, 6739040869000000101. Other 12/04 CoreWeave tenors: 4.5-year (2031-06-20) 1,234 / 1,194 / 1,270; 4-year (2030-12-20) 1,146 to 1,158; 3-year (2029-12-20) 1,106. The 12/05 file holds no CoreWeave print.

- **Trend, latest 5Y by 16:00 ET, clean:** 1,235 [11/30] → 1,196 [12/01] → 1,184 [12/02] → 1,080 [12/03] → **1,211 [12/04]**: +131 bp in one session, the day the stock fell 12.23% ($54.62 → $47.94) and the day after the loan's commitments were due.
- **12/03 re-read with the 12/04 and 12/05 files:** unchanged, the same six prints, no late 12/03 5Y and no cancel or correction. Leg (b) 12/03 NOT MET stands.
- **11/30 09:59 ET print (id 6629419946000000101, 1,235 clean):** no cancel or correction through the 12/04 file (four business days). WQ-784 A exit not triggered (and no fill exists).
- **Card consequence (TERRY grades, not me):** TERRY graded the 12/04 close NOT FIRED on leg (a) alone (red, $47.94, card §8l). So the re-widen fires nothing. Leg (b) on its own letter would have been met at the 12/04 close. Will's WQ-831 C (12/04 19:44 ET) bars any entry until a source says the loan priced, was allocated or was filed.
- **Void line (under 1,000 clean):** not touched (lowest 12/04 5Y 1,194).
- **My unscored 12/04 view was wrong-way:** I put a 12/04 5Y print at or above 1,200 clean before 16:00 ET at about 25% (D:L1441). It happened, five times. Unscored, so not graded; recorded so it is not forgotten.

**GATE-LIQ-069 L2:** the 12/03 to 12/04 move is a second re-widen of more than 100 bp (1,080 → 1,211 latest, 1,251 high). The leg is counted once and already stands (from 11/24), so no new leg and no new consequence. Legs fired still 3 (L2, L5, L4 of 11/20).

## 2. CoreWeave loan: is there a primary source that it priced, was allocated or was filed? (D:L1434, WQ-831 C)

**No, as of 21:41 ET 12/05.** Read: EDGAR submissions index for CoreWeave, Inc. (CIK 1769628), `data.sec.gov`, with the fleet's SEC contact string (`scripts/sec_contact.py`): filings since 11/25 are a Form 4 (accepted 19:06 ET 12/03) and a Form 144 (12/01). No 8-K. My nine inbox items (12/04 to 12/05) carry no pricing, allocation or filing notice; the last loan item I hold is Bloomberg's 12/3 16:42 ET headline "CoreWeave Seals $4.3 Billion Loan at Lower Cost on Strong Demand" (SIG-W-20261204-003; final terms not read). No web search was made (Will's 12/03 17:05 ET stop on looking). The void test stays UNGRADED; nothing changes on the card.

## 3. Gate reviews (my own letters; no level, operator, instrument or consequence changed)

### GATE-LIQ-069 (FRED first-published cells, `gate069_legs.py --since 2026-12-01`, run 21:41 ET 12/05)

| Session | L1 (BB >220 while CCC flat) | L4 (one cohort name −15% with HY +5 bp) |
|---|---|---|
| 12/03 | NOT FIRED: BB 204; CCC 5-session −67 | NOT FIRED: HY +0; worst IREN +0.25% |
| 12/04 | UNGRADEABLE-PENDING-PUBLICATION (cell posts about 12/07) | **Cannot fire on the equity half:** worst close CRWV −12.23% (IREN −11.17%, NBIS −11.49%, APLD −10.39%), none at −15%. The cell grade with HY follows on publication. |

RED decoupling test: NOT MET on the 12/03 cell (BB 204, flat). Credit beside the cohort fall on 12/04: HYG $76.35 +0.03%, JNK $91.53 −0.01% (closes). The single-name swap widened; the index did not.

### GATE-LIQ-076 (window 12/01 → 12/14)

| Leg | Reading | Grade |
|---|---|---|
| W1 CFTC SOFR-3M leveraged net, as-of Tue 12/01 (published Fri 12/04) | net −2,452,730 contracts (long 1,009,677, short 3,462,407; spreading 2,867,571); w/w −65,449 (more short, not a cover). CFTC raw files via `scripts/cftc_tff_rates.py`, 21:42 ET 12/05 | **NOT MET** (not at or below −2,950,000; no single-week cover over 300,000) |
| W2 | as-of 11/25 NOT MET (12/04 review); as-of 12/02 publishes Thu 12/10 | unchanged |
| W3 MOVE >85 while VIX <20 (VIOLET's recorded MOVE, KB-VIO-423) | 12/02 MOVE 89.43, VIX 18.38: MET (was UNGRADED for want of VIOLET's record). 12/03 MOVE **92.72** (VIOLET corrects the 91.90 I carried; the vendor bar changed), VIX 18.46: MET on either figure. 12/04 MOVE 90.43, VIX 21.67: NOT MET | leg MET (12/01, 12/02, 12/03); one leg |

**State: 1 of 3, NOT MET.** Next chances inside the window: W2 as-of 12/02 (Thu 12/10), W1 as-of 12/08 (Fri 12/11).

### GATE-LIQ-079

No new SOFR: the 12/04 rate publishes Mon 12/07 08:00 ET. Latest +12 bp [12/03]. **NOT ARMED** stands. Review 12/16.

## 4. Funding and credit (dated)

- **Credit, first-published 12/03 cell:** HY 348 (+0), BB 204 (+0), CCC 1,350 (+4); latest-revised ladder 12/03: IG 93, BBB 117, B 381 (`transmission_check.py`, 21:41 ET 12/05). The >320 persistence count runs to 14 observations through 12/03.
- **Facility (NY Fed repo results API, 21:42 ET 12/05):** 12/04 $0.001B at 08:15, $0 at 13:30. Overnight reverse repo 12/04 $0.504B. No draw of $5B or more.
- **SOFR:** 3.93 [12/03] (1st 3.86, 99th 4.02, $3,298B), unchanged from the 12/04 read; EFFR 3.89 [12/03].
- **Credit beside KRE (D:L1437 read, low weight; FRED latest-revised and raw closes):** KRE $66.77 [12/04] vs $72.31 [11/05], −7.7% over 20 sessions. Baa spread to 10Y 1.52 [12/03] vs 1.54 [11/03], −2 bp (peak 1.63 [11/25]). HY 3.48 [12/03] vs 3.48 [11/05], +0. KREW's pattern (weak KRE plus Baa +20 bp) NOT present.
- **Japan:** USD/JPY 160.93 [12/04, yfinance] (SAM owns the read). No new H.4.1 until Thu 12/10.

## 5. Forward view (material finding: the CoreWeave swap, unscored)

- **Expect:** the 5-year stays at or above 1,200 clean on its latest print by 16:00 ET on Mon 12/07, **about 60%**. Why: the re-widen came with a 12% equity fall, Nvidia's NT 10-Q landed after the close (material weaknesses, prior control opinions withdrawn), and the after-hours tape was lower again; nothing since the close points to relief.
- **Meaningful alternative (about 40%):** a confirmed loan close or a clean Nvidia 10-Q by 12/09 pulls it back toward 1,100, as it did into the commitment date.
- **Horizon:** through the card's last triggering close Thu 12/10.
- **What would change my mind:** an 8-K with the loan's terms; Nvidia's 10-Q without new findings; HY index widening with the name (then it is the market, not the name).
- **What it does not mean:** credit did not follow (HYG flat). This is single-name repricing of CoreWeave's own risk, not transmission.

## 6. Inbox (9 files at 21:37 ET by `inbox_census.py`; dispositions in `board_log.tsv`)

| Item | Disposition | Where it went |
|---|---|---|
| PROME 12/04: are WALTER's action cards useful (WQ-757 A) | acted | answered in the PROME memo |
| VIOLET 12/04: MOVE record 12/02 to 12/04 | acted | §3 W3; STATUS 076 row corrected (92.72) |
| ISHM 12/04: November Class 8 orders, J2 input | info-only | no LIQUID leg |
| SIG-W-20261204-008 BCRED Q4 about 55% filled (BROCK's R2 fire) | noted | X1 wrapper half is BROCK's; evidence for re-adjudication, not a re-arm |
| SIG-W-20261204-010 small items | noted | row 6 (AI-financing commentary) to KB-LIQ-153; row 9 CYPHER |
| SIG-W-20261204-011 Nvidia 10-Q late; OpenAI loss | noted | KB-LIQ-153 |
| SIG-W-20261204-012 Nvidia NT 10-Q | noted | KB-LIQ-153; §5 |
| SIG-W-20261205-002 Cliffwater; CRED iQ apartments | info-only | BROCK, REGINALD, CREED own |
| SIG-W-20261205-004 small items | noted | row 2 (CCC yields 18%) consistent with CCC 1,350 [12/03]; row 3 (reserves thread) to KB-LIQ-169 |
