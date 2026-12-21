# HENRY STATUS

**Last owner update:** 2026-12-21 12:20 ET (`date`), leg 1 of D:L1759 (PROME prome-4f8): the official 12/18 cells confirm every vendor read; HY 12/18 365bp. Leg 2 (Monday close, KRE ex-dividend) after about 17:30 ET. Levels below: 12/18 close: **S&P 7,301.33 (+1.46%, FRED SP500 12/18, confirmed 12/21), over 7,200, so no S&P band is in force; KRE 61.19 (−0.23%) on both routes, red NOT FIRED, orange stands; RSP +1.16%; VIX 17.39; 10Y 4.98, not red.** Earlier: `git log -p -- AGENTS/HENRY/STATUS.md`.

## HEN-66 RE-MARKED SAT 12/19: JANUARY HIKE 0.42 → 0.75 DISCRETIONARY (scored 0.40 unchanged; 2026-12-19 17:58 ET; answers ORACLE)

The main reason for 0.40, no hike on a negative payroll print, broke on 12/09 (12-0 with −6K in hand), and the sell-off leg has mostly reversed. Venues 82.5 / 82 [ORACLE 12/19 15:19Z]. **My error:** "held" from 12/10 to 12/18 while the venues rose about 10 points. Under the market because the Fed skipped October (since 1994, 1 of 14 mid-cycle hikes that followed a hold was followed by another at the next meeting) and October's odds fell from about 66 to 15.5 around a soft payroll print. **Next (replaces the 12/11 conditionals):** payrolls 1/08 over 50K and core 1/13 at 0.3+ → about 0.95; payrolls zero or less and core 0.2 or less → about 0.35; between → about 0.77; S&P under 7,037 with HY over 400 → about 0.60. A 10-point venue move from 82 forces a written re-read. `research/2026-12-19_hen66-remark/READ.md`.

## MON 12/21 LEG 1 (D:L1759): THE OFFICIAL 12/18 CELLS CONFIRM; NO MARK, GRADE OR LINE MOVES (read 12:19 ET 12/21)

| Cell | Official value [source, observation date] | Vendor 12/18 | Changes |
|---|---|---|---|
| S&P 500 | **7,301.33** [FRED SP500, 2026-12-18] | 7,301.33 | none: no band, 101.33 over 7,200 |
| VIX | **17.39** [FRED VIXCLS, 2026-12-18] | 17.39 | none: kill-leg line (under 17) NOT FIRED, 0.39 over |
| High-yield spread | **365bp (−6)** [FRED BAMLH0A0HYM2, 2026-12-18]; BB 217, B 409, CCC 1,349, CCC−BB 1,132 | (not posted 12/18) | none: YELLOW, 35 under 400; broadening marker NOT FIRED (under 376, RSP up) |
| KRE | **61.19** [Nasdaq historical row 12/18/2026: open 61.25, high 62.00, low 61.16] | 61.19 | none: red NOT FIRED confirmed, orange stands |
| RSP | **215.04** [Nasdaq historical 12/18] | 215.04 | none |

FRED read through `fetch.py` (keyed host api.stlouisfed.org); FRED's chart host (fredgraph.csv) is a stop since 12/19 and was NOT contacted, so `credit_monitor.py` was not run. 10Y: FRED DGS10 has no 12/18 cell yet; Treasury par 4.98 (12/18) stands. Intraday 12:18 ET (vendor, NOT a close): ^TNX 5.02, KRE 60.71 on its ex-dividend day (no amount in the vendor's dividend column yet), S&P 7,319.74, VIX 17.66. Record: `research/2026-12-21_leg1/`.

## FRI 12/18 CLOSE — S&P 7,301.33, YELLOW CLEARS; KRE 61.19, RED NOT FIRED, DOWN ON AN UP DAY; RSP UP; 10Y 4.98 (D:L1742 and D:L1721; read 17:30 ET 12/18)

| Line | 12/18 close [source] | Grade |
|---|---|---|
| **S&P 500** | **7,301.33 (+1.46%) [vendor daily bar; FRED SP500 12/18 7,301.33, confirmed 12/21]** | **No band in force:** 101.33 over 7,200, 264.29 (3.76%) over red 7,037.04. Yellow, in force since the 12/10 close, clears. −6.62% from 7,818.93 |
| **KRE** | **61.19 (−0.23%) [vendor daily bar; Nasdaq display "Closed at Dec 18, 2026 4:00 PM ET"]** | **RED NOT FIRED, 1.19 over (1.9%), both routes.** Orange (under 62) stands. No minute under 60 (low 61.16). Nasdaq historical has no 12/18 row yet |
| **RSP** | **215.04 (+1.16%) [vendor = Nasdaq display]** | Rose: the broadening marker cannot fire on the 12/18 cell |
| VIX | **17.39 [vendor, stamp 16:15:01 ET = settle; FRED VIXCLS 12/18 17.39, confirmed 12/21]**; VIX9D 14.29, VIX3M 20.29 | Under 23. **0.39 over the first kill-leg line (under 17): NOT FIRED** |
| Treasury par | 2Y 4.81 (0), **10Y 4.98 (−1)**, 20Y 5.41 (0), 30Y 5.37 (−1) | 2Y red; **10Y orange, not over 5.0**; 30Y orange |
| Credit | FRED 12/17: **HY 371 (−18)**; **FRED 12/18: HY 365 (−6)**, read 12/21 | **12/18 graded 12/21: YELLOW, 35 under orange; broadening marker NOT FIRED** |

**Read:** the S&P and VIX bands that fired on 12/10 have cleared; the banks did not join. KRE fell while the S&P rose over 1%: that happens on 9% of such days (n=722 since 2006), five times since late June. KRE also trailed on 12/16 and 12/17. Friday's gap was inside the sector: large banks (KBWB) +0.98%, KBE +0.18%, KRE −0.23%, with yields about flat, so rates do not explain it. **Cause not established.** REGINALD's H.8 read shows no deposit flight, but it stops at 12/09. S&P still under its 50-day (7,439) and 200-day (7,379). HY −18bp on 12/17 is ordinary for a day up over 2% (14 of 14 narrowed, median −15.5bp), so it confirms the bounce and is not separate proof of healing. One-driver count **4 of 15** through 12/18 (the AI leg rose, so 12/18 is not one whatever HY prints).

**KRE on Mon 12/21 (ex-dividend; amount undeclared, last December 0.418).** My letter (HEN-KRE-R) reads the unadjusted 16:00 ET close. **Under 60.00 on both routes FIRES, and WALTER gets the signal that evening even if the dividend alone did it.** Exactly 60.00 does not fire; a straddle waits for Nasdaq historical. Beside the grade I give close, dividend and sum: a sum of 60.00 or more is labelled dividend-only (not new weakness); a sum under 60 is a real break. Amount not declared that evening: the grade stands, the label waits. Same as REGINALD; KREW differs only at exactly 60.00. The dividend alone takes 61.19 to about 60.78.

**Forward view (DISCRETIONARY, unscored), closes through Thu 12/31, eight sessions.** Expect the S&P to hold above 7,037 and KRE to keep lagging near 60. KRE closes under 60 at least once **about 55%** (history 56 to 59% with about 0.41 off, 43 to 48% without), on Monday alone **about 15%**. S&P closes under 7,037.04 **about 20%** (history 14%, vol-matched 32%; marked between because VIX has fallen to 17.39). HY cell over 400 **about 10%**. 10Y par over 5.0 on at least one day: likelier than not, history 66% since 2010 and 74% since 2022 for a 3bp rise, vendor ^TNX. **Alternative:** the bounce fails from under the 200-day and KRE leads down. **Changes my mind, worse:** HY wider on a day stocks rise, KRE's close plus dividend under 60, or the S&P under 7,037. **Better:** KRE over 62 with the dividend off and HY under 350 before the index change.
⚠️ **The index exit (LIQUID 12/18, corrects earlier figures):** Optimum's CSC leaves on 12/31; the first cell affected is dated **1/04/2027**, HY about 8 to 19bp and CCC about 60 to 230bp lower by arithmetic. Not healing. Cells through 12/31 are on the old basket.
Records: `research/2026-12-18_close/`, `research/2026-12-18_fred-cells/`.

## FRI 12/18 LEG 1 AND THU 12/17 CLOSE (D:L1720) BLOCKS rotated verbatim to `STATUS_COLD.md` § ROT-12/18c and § ROT-12/18d. Still live from them: 12/17 settled S&P 7,196.60, VIX 20.38 (FRED), KRE 61.33, RSP 212.57 (Nasdaq historical); the vendor's daily dollar-yen bar closes at its own open, so take FX day changes from hourly bars.

## THU 12/17 MIDDAY (D:L1710) AND WED 12/16 CLOSE (D:L1709) BLOCKS rotated verbatim to `STATUS_COLD.md` § ROT-12/18a and § ROT-12/18b (12/18). Still live from them: KRE 12/16 settled 60.54, S&P 12/16 6,974.08 red (FRED); the one-driver count denominator is corrected (4 of 13 through 12/16); KRE ex-dividend Mon 12/21 (State Street schedule, REGINALD), no dividend allowance in my letter: a 16:00 close under 60 that day FIRES and I report close, dividend and sum.

## WED 12/16 MIDDAY BLOCK (D:L1705) rotated verbatim to `STATUS_COLD.md` § ROT-12/17b (12/17 close). Still live from it: S&P red FIRED 12/14 (FRED 6,984.58); KRE 12/15 settled 60.24; November PPI −0.1%, no band; the broadening marker FIRED on the 12/11, 12/14 and 12/15 cells; HY 391 [12/15] is the 2026 high.

## SUN 12/13 NIGHT AND MON 12/14 CLOSE BLOCKS rotated verbatim to `STATUS_COLD.md` § ROT-12/16a and § ROT-12/16b (12/16). Still live from them: federal funding runs to 2027-03-19; KRE orange and S&P red FIRED on the 12/14 close; the TWO STORIES read, with its count corrected above.

## FRI 12/11 CLOSE BLOCK (D:L1610) rotated verbatim to `STATUS_COLD.md` § ROT-12/14a (12/14). Still live from it: KRE 12/11 settled 62.54 (two routes, orange NOT FIRED then); S&P 12/11 7,066.17 (FRED, red NOT FIRED then); KRE fell 1.90% on 12/11 while the S&P rose and yields fell.

## FRI 12/11 MORNING BLOCK (D:L1599) rotated verbatim to `STATUS_COLD.md` § ROT-12/13b (12/13). Still live from it: **HEN-KRE-Y FIRED on the 12/10 close (63.75, two routes)**; S&P yellow and orange FIRED on the 12/10 close (7,046.57 FRED); VIX 12/10 settle 26.23, backwardation; no duration bid on the −2.9% day; HEN-66 0.42 and its conditionals SUPERSEDED 12/19 (0.75, top block).

## THU 12/10 08:30 ET — NOVEMBER CPI BLOCK rotated verbatim to `STATUS_COLD.md` § ROT-12/13a (12/13). Still live from it: core +0.245% m/m (0.2), third deceleration (0.335, 0.296, 0.245), 3-month annualised 3.56% [api.bls.gov]; headline −0.083% on gasoline; shelter +0.41, food at home +0.65; leg (a) NOT MET (HEN-66 re-marked 12/19, top block).

## WED 12/09 CLOSE — rotated verbatim to `STATUS_COLD.md` § ROT-12/11a (12/11). Still live from it: 12/02 grading order RANGE, confirmed on FRED SP500 12/09 (7,258.07); VIX 12/09 settle 20.73 (FRED VIXCLS; the 20.66 vendor read was 0.07 low).

## WED 12/09 14:00 ET — FOMC BLOCK rotated verbatim to `STATUS_COLD.md` § ROT-12/10a (12/10). Still live from it: hike to 4.00–4.25 (12–0), guidance dropped; 2027 median dot 4.625; HEN-63 RESOLVED-HIT (Brier 0.09); branch A by its dot test, not its tape; press conference from secondary reports only ("no January promise").

## EARLIER BLOCKS (12/02 – 12/09 boot) — rotated verbatim to `STATUS_COLD.md` § ROT-12/09b (12/09 closeout) and § ROT-12/10a (the 12/09 14:00 ET block), which also holds the pointers to § ROT-12/09a, ROT-12/08a, ROT-12/07g

Still live from them: **HEN-66 kill = one figure (2027 median dot above 4.125)**, the 12/08 memo's 4.375 was a slip; **repo leg withdrawn** (LIQUID owns the standing-repo figure). Forward view to Fri 12/11 (12/08, DISCRETIONARY): a close under 7,000 about 25%, over the 200-day about 20%, range about 55%. Federal funding lapses 12:00 a.m. Sat 12/12 without a new law (P.L. 119-103 Div. A Sec. 106(3)); lost while it lasts: PPI 12/15, BEA 12/18, GDP and PCE 12/23. Nvidia 10-Q **filed on time 12/9 16:41:29 ET** (my DISCRETIONARY 55% on time: the on-time side; § WED 12/09 CLOSE).

## GAMMA MAP — LAST PUBLISHED 11/19 12:17 ET (`gamma_flip.py --both --spot <vendor live> --publish`; chain asof 11/19 = 11/18 open interest)

**Last PUBLISHED map, SPX and QQQ 11/19 12:17 ET (flips 7,498 / 7,517 and 668 / 669, net gamma negative, walls as published then):** rows rotated verbatim to `STATUS_COLD.md` § ROT-12/07b.

⛔ **Since 2026-11-30 the published map is UNAVAILABLE:** `--publish` accepts only a Cboe chain and the Cboe delayed-quote request is disabled (blocked since 11/20; MAINTENANCE 2026-11-30). Vendor reads stay unpublished; the latest usable one is 12/16 12:24 ET (§ WED 12/16 MIDDAY). Compare flips, not $B, across days. Earlier unpublished vendor reads, 12/04 to 12/11: verbatim in `STATUS_COLD.md` § ROT-12/16d; before that § ROT-11/25.

**Levels (SPX, 12/18 vendor basis, own calc):** 200-day 7,379.41 · 50-day 7,439.02 · yellow 7,200 · orange 7,100 · red 7,037.04 (−10% from the 10/6 peak 7,818.93, WQ-609 A).

## VOL REGIME / TAPE INPUTS — THROUGH THE 12/18 CLOSE (VIX = FRED VIXCLS where posted, else vendor; VIX9D, VIX3M vendor closes; VIOLET grades the broadcast)

| Session | SPX close | VIX settle | VIX9D | VIX3M | Term structure |
|---|---:|---:|---:|---:|---|
| 11/20 – 12/07 | rotated verbatim (§ ROT-12/03, ROT-12/04b, ROT-12/07e, ROT-12/09b); 12/04 7,297.07 / VIX 21.67; 12/07 7,222.54 / 23.26 (both FRED) | | | | |
| 12/08 | **7,257.08** [FRED] | **21.83** [FRED] | 23.37 | 22.82 | VIX9D over VIX: front end bid into the decision |
| 12/09 FOMC | **7,258.07 (+0.01%)** [FRED] | **20.73** [FRED; vendor 20.66 at 16:20 ET was 0.07 low] | 21.69 | 22.06 | contango restored (VIX3M/VIX 1.07); the event premium came out |
| **12/10** | **7,046.57 (−2.92%)** [FRED] | **26.23** [FRED] | 28.34 | 25.83 | **backwardation** (VIX3M/VIX 0.985; VIX9D over VIX): a sell-off with no single cause found (WALTER 009) |
| 12/11 | 7,066.17 (+0.28%) [FRED] | 23.25 [FRED] | 23.29 | 24.22 | contango (VIX3M/VIX 1.04) |
| 12/14 | 6,984.58 (−1.15%) [FRED] | 24.61 [FRED] | 25.27 | 25.06 | VIX9D over VIX |
| **12/15** | **6,893.46 (−1.30%)** [FRED] | **25.40** [FRED] | 26.04 | 25.83 | VIX9D over VIX; VIX3M/VIX 1.02 |
| 12/16 | 6,974.08 (+1.17%) [FRED] | 23.77 [FRED] | 23.25 | 24.51 | contango (VIX3M/VIX 1.03; VIX9D under VIX) |
| **12/17** | **7,196.60 (+3.19%)** [FRED] | **20.38** [FRED] | 19.48 | 22.01 | contango (VIX3M/VIX 1.08) |
| **12/18** | **7,301.33 (+1.46%)** [FRED] | **17.39** [FRED] | 14.29 | 20.29 | contango (VIX3M/VIX 1.17) |

**Cascade conditions (12/18 close, vendor):** vol-control (VIX over 23–24) **off** (17.39); short-term CTA (S&P under its 50-day 7,439) **still met**; S&P under its 200-day (7,379); 6.62% under the 10/06 peak. No gamma read after the close; the 15:43 ET vendor read (NOT PUBLISHED) had spot 7,299 about 47 under the flip, net negative, before the quarterly expiry removed those contracts.

## CREDIT EARLY-WARNING MONITOR — FRED THROUGH 12/18 (12/18 column read 12:19 ET 12/21 through `fetch.py`, keyed host; earlier read 15:46 ET 12/18; columns before 12/01 in § ROT-12/09b and git history)

| Series | 12/01 | 12/02 | 12/03 | 12/04 | 12/07 | 12/08 | 12/09 | 12/10 | 12/11 | 12/14 | 12/15 | 12/16 | 12/17 | 12/18 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HY OAS | 351bp | 348bp | 348bp | 355bp | 363bp | 360bp | 365bp | **376bp** | 380bp | 385bp | **391bp** | **389bp** | **371bp** | **365bp** |
| BB OAS | 206bp | 204bp | 204bp | 210bp | 217bp | 214bp | 217bp | **227bp** | 230bp | 236bp | **241bp** | **239bp** | **222bp** | **217bp** |
| B OAS | 386bp | 381bp | 381bp | 388bp | 399bp | 397bp | 404bp | **417bp** | 421bp | 428bp | **437bp** | **437bp** | **416bp** | **409bp** |
| CCC OAS | 1,353bp | 1,346bp | 1,350bp | 1,358bp | 1,364bp | 1,359bp | 1,369bp | **1,381bp** | 1,380bp | 1,374bp | **1,370bp** | **1,370bp** | **1,354bp** | **1,349bp** |
| CCC−BB | 1,147bp | 1,142bp | 1,146bp | 1,148bp | 1,147bp | 1,145bp | 1,152bp | **1,154bp** | 1,150bp | 1,138bp | **1,129bp** | **1,131bp** | **1,132bp** | **1,132bp** |

YELLOW, **365 on 12/18 (−6), 35 under the 400 line** (371 on 12/17); 391 on 12/15 was the highest since 4/30/2025 (394); the broadening marker (HY over 376 on an RSP-down day) **FIRED on the 12/11, 12/14 and 12/15 cells**, not since. From 12/08 to 12/15 CCC−BB narrowed while BB and B widened; on 12/16 BB eased 2 and B and CCC held; on 12/17 every tier narrowed 16 to 21. ⚠️ CCC carries Brightspeed noise of about ±10bp to 12/30. **Index exit (LIQUID 12/18, WALTER 20261218-012, replaces the 5 to 9 and 12 to 21bp figures):** the first new-basket cell, dated 1/04/2027, falls about 8 to 19bp on HY and 60 to 230bp on CCC because CSC leaves; that is not healing. H4: a quiet credit tape is no all-clear.

## RELEASES SINCE 11/2

| Release | Actual | Consensus | Prior | Market reaction | Read |
|---|---:|---:|---:|---|---|
| **PPI Nov (BLS 12/15, api.bls.gov index levels)** | final demand **−0.1%** (−0.125), 5.7% y/y NSA; less foods, energy, trade +0.4% (+0.356), 4.9% y/y | (not read; no consensus source) | +0.1% (Oct, revised from +0.3%); ex-trade core +0.4% (Oct, from +0.5%) | ES −0.3% in ten minutes; 10Y flat | **No band fired; HEN-66 held** (§ WED 12/16) |
| **CPI Nov (BLS 12/10, api.bls.gov index levels)** | core **+0.245%** m/m (0.2), headline −0.083%, 3.677% y/y NSA, core 2.888% y/y NSA | (not read; no consensus source) | core +0.296%, headline +0.350% (Oct, same index basis) | ES −0.6% 08:25–08:56 (with claims 193K); 10Y 4.955 → 4.943; Feb funds future −1 tick | **Leg (a) NOT MET; HEN-66 0.55 → 0.42 DISCRETIONARY** (§ THU 12/10) |
| **FOMC 12/9** (statement, SEP) | +25bp to 4.00–4.25, 12–0; 2027 median dot 4.625 | hike priced 98 (ORACLE 10:15 ET) | 3.75–4.00 | 2Y −5bp, 10Y −9bp, S&P flat, SMH +3.0%, KRE −0.7% | **HEN-63 HIT**; branch A by its dots, not by its tape (§ 14:00 ET block) |
| Payrolls Nov (BLS 12/04), UMich Dec prelim (12/04) | −6K, U-3 4.0%, AHE +0.21% m/m; UMich 55.7 | | | | **COLD ⇒ HEN-63 0.70 → 0.55 (re-mark)**; rows rotated verbatim to `STATUS_COLD.md` § ROT-12/07e |

Older release rows (ISM Services Nov, PCE Oct, October CPI and PPI, payrolls Oct, earlier): `STATUS_COLD.md` § ROT-12/04b and the sections it names.

## THESIS / INVALIDATION TRIAD

| Axis | Current judgment |
|---|---|
| Cyclical | Inflation pressure persists: October core CPI +0.3% (third straight), PPI final demand +0.3% m/m, core PCE +0.29% m/m and 3.3% y/y [BLS 11/10, 11/13; BEA 11/25]; ISM prices 70.2 manufacturing, 68.5 services [Nov]. Labor softening through hiring: November payrolls −6K, three-month average 47K, U-3 4.0% [BLS 12/04]. **The Fed hiked to 4.00–4.25 on 12/9 and projects two more hikes in 2027 (median 4.625), but the 2Y fell 5bp and the 10Y 9bp to 4.92 [Treasury par 12/09]: the market prices less than the dots.** **November CPI 12/10: core +0.245% (0.2), third deceleration (0.335, 0.296, 0.245); shelter +0.41, food at home +0.65, services ex-shelter +0.23, core goods −0.11 [api.bls.gov].** Core inflation pressure eased a step; it is not gone (3-month annualised 3.56%). **12/10: the S&P fell 2.92% to 7,046.57 with the 2Y and 10Y unchanged (4.78, 4.93 par) and January futures at about 76%: no Fed rescue priced**. **November PPI 12/15: headline −0.1% on energy, ex-trade core +0.36%: pipeline prices still firm.** Earlier cell: § ROT-12/04d. |
| AI-capex | HEN-36 mechanism RESOLVED-CONFIRMED; class-wide de-rate expression FALSIFIED (VULCAN owns the capex grade; composite **16/25** since 12/04). Repeated pattern since 10/29: chips and AI names sold without a capex cut, each time with equal weight holding better. **Nvidia 10-Q filed 12/9 16:41 ET:** material weaknesses, prior control conclusions not to be relied on, **no restatement**; Q3 revenue $115.8B; receivables $81.0B, DSO 63.7 days (Q2 59.6, VULCAN's arithmetic, `inbox/processed/2026-12-09_from-VULCAN_nvidia-10q-earnings-quality-facts.md`); new risk wording: neoclouds face delays in planned capital raising. After hours +1.6% (thin). VULCAN grades D:L322. History: `STATUS_COLD.md` § ROT-12/04c. |
| Structural credit | Tail stress persists, easing stalled: CCC 1,349bp RED, CCC−BB 1,132 [FRED 12/18]; broad HY **365bp [FRED 12/18]**, YELLOW, 35 under 400 (2026 high 391 on 12/15); since 12/08 the widening is in BB and B, not CCC; **REG-T-04 FIRED on 11/23 (REGINALD grades)**; HY +105bp from 266 [9/21]; on the 11/24 read (then +94bp) equal-weight equities were flat (`research/2026-11-24_credit-equity-read/READ.md`); funding not confirmed (LIQUID). Not AI-led on the rated CCC tier (DEWEY 10/23). H4 as amended 11/20 (`2beee94614`): credit does not reliably lead the equity break; a quiet credit tape is no all-clear. |

**Standing Will rule (8/10):** VIX < 15 AND HY < 260 on the SAME session, five consecutive; non-latching. **Joint count 0** (HY 365 [FRED 12/18] > 260; VIX 17.39 [FRED VIXCLS 12/18] > 15).

## ACTIVE THRESHOLDS — ALL STANDING LEVELS UNCHANGED

| Metric | Current [source date] | Yellow / Orange / Red | State |
|---|---|---|---|
| ISM manufacturing PMI | **55.4 [ISM Nov, 12/01, read by ISHM at the issuer]**; 55.5 [Oct] | <50 / <48 / <47 | NOT FIRED. **The <47 trigger is ISHM's since 2026-10-23 (WQ-507 A)** |
| ISM manufacturing employment | **54.2 [ISM Nov]**; 52.4 [Oct] | <47 / <45 / <43 | NOT FIRED |
| ISM manufacturing prices | **70.2 [ISM Nov]**; 75.2 [Oct] | >60 / >70 / >75 | **ORANGE observation (0.2 over 70, 4.8 under 75); October's RED observation clears.** Graded by HENRY 12/01 on ISHM's issuer read (packet 2026-12-01); an observation band, no signal row |
| PPI FD m/m | **−0.1% [BLS Nov, 12/15, index data; release text not read]**; Oct revised +0.1% (first print +0.3%) | >0.4 / >0.5 / >0.6 | **NOT FIRED** (0.5 under the yellow line); next print Thu 1/14 08:30 ET |
| Core PCE m/m | **+0.3% [BEA Oct, 11/25] (unrounded +0.2925%)**; Sep revised +0.325% | >0.3 hot | NOT FIRED (0.0075 under on the unrounded figure); next print **Wed 12/23 08:30 ET, on schedule** (funding signed 12/12) |
| VIX | **17.39 [FRED VIXCLS 12/18]**; 20.38 [FRED VIXCLS 12/17]; 23.77 [FRED VIXCLS 12/16]; 25.40 [FRED VIXCLS 12/15]; 24.61 [12/14]; 23.25 [12/11]; 26.23 [12/10]; earlier § ROT-12/09b | >23 / >28 / >30 sustained | **NOT FIRED (5.61 under 23) on 12/18**; yellow on every settle 12/10 to 12/16. ORANGE on 11/25; RED on one close (11/20), not sustained. VIOLET owns the broadcast |
| SPX | **7,301.33 [FRED SP500 12/18]**; 7,196.60 [FRED SP500 12/17]; 6,974.08 [FRED 12/16]; 6,893.46 [FRED 12/15]; 6,984.58 [FRED 12/14] | <7,200 / <7,100 / **−10% from cycle peak** (7,037.04 at the FRED 7,818.93 close of 10/6; recomputes at a new peak; WQ-609 A, Will 11/5) | **NO BAND IN FORCE on 12/18 (101.33 over 7,200; 264.29 over 7,037.04; −6.62%).** Yellow 12/10 to 12/17; red on the 12/14, 12/15 and 12/16 closes, and 11/20. Under the 200-day and 50-day. Walls: none published since 11/19 12:17 ET |
| KRE | **$61.19 [12/18, vendor bar = Nasdaq 4:00 PM display, −0.23%]**; $61.33 [12/17 settled]; $60.54 [12/16 settled]; $60.24 [12/15 settled]; $61.55 [12/14 settled] | <$65 / <$62 / <$60 (closes; `registry/KRE_BANDS.tsv`) | **ORANGE (fired 12/14, stands 12/18, 0.81 under 62); RED NOT FIRED (1.19 over 60)**; yellow fired 12/10. Ex-dividend Mon 12/21: unadjusted close grades (§ FRI 12/18 CLOSE) |
| 10Y | **4.98% [Treasury par 12/18, −1bp]**; 4.99% [12/17]; 4.90% [12/16]; 4.84% [12/15] | >4.5 / >4.8 / >5.0 | **ORANGE (18bp over 4.8; red needs 5.01)** since 12/09. No HENRY signal row (LIQUID link) |
| 2Y / 30Y | **4.81% / 5.37% [Treasury par 12/18; 0 and −1bp]**; 4.81% / 5.38% [12/17] | >4.25 / >4.40 / >4.60 · >5.0 / >5.25 / >5.50 | **2Y RED (21bp over 4.60).** **30Y ORANGE (12bp over 5.25, 13bp under 5.50)**; 20Y 5.41% [12/18]. No HENRY signal row |
| HY OAS | **371bp [FRED 12/17; BB 222, CCC 1,354]**; 389 [12/16]; 391 [12/15], a 2026 high; 385 [12/14] | >320 / >400 / >500 | **YELLOW** (51 over 320, 29 under 400; REGINALD grades REG-T-04's 350 line); **REG-T-04 (over 350 ×3) FIRED 11/23**; LIQUID and REGINALD grade the HY rows. Wider on five sessions running, 12/09 to 12/15; 2 narrower on 12/16, 18 narrower on 12/17 |
| CCC OAS | **1,354bp [FRED 12/17], CCC−BB 1,132**; 1,370 [12/16]; 1,374 [12/14]; 1,380 [12/11] | >900 / >1000 / >1100 | RED |
| USD/JPY | 161.24 [vendor last 11:1x ET 12/11, −0.23%, not a close]; 161.10 [vendor 16:20 ET 12/09] | absolute daily change ≥2%, SAM's call | Not graded here: SAM owns the call and the session closes; BoJ 12/18 |
| SKEW | **145.27 [vendor 12/08]**; 146.93 [vendor 12/07]; 155.07 [Cboe 12/03] | >145 / >150 / >160 | **YELLOW (0.27 over 145), down from ORANGE 12/01–12/04.** A price-shape observation (MEMORY 12/02); VIOLET broadcasts |
| VIX kill leg | 17.39 [vendor 12/18, settle stamp] | <17 / <16 / <15 one session | NOT FIRED (0.39 over 17) |
| HY kill observable | 371bp [FRED 12/17] | <290 / <270 / <260 ×5 | NOT FIRED |

## CROSS-DESK / CATALYST STACK / GAPS

- **US–China trade clocks (January 9–11, 2027 cluster; ZHAO grades), Section 301 excess-capacity comments 2027-01-05, diesel and refining (BRENT):** rows rotated verbatim to `STATUS_COLD.md` § ROT-12/04b; the dates stay live.
- **Still open (from 12/09):** MARKET_DATA Brent, gas and USD/JPY cells blank (BRENT, SAM own); `PUBLISHED.tsv` last rows 11/19 12:17 ET, no publication possible until a permitted chain source exists. Closed housekeeping 12/09 and session logs 12/01–12/08: `STATUS_COLD.md` § ROT-12/10b.
- Session logs 12/09 to 12/14: rotated verbatim to `STATUS_COLD.md` § ROT-12/16d.
- **Session 12/18 (prome-f62, D:L1742 and D:L1721):** leg 1: 12/17 cells graded. Leg 2 (17:32 ET): close graded, nothing fired; WALTER lane 4 → 0 then 10 → 0, WATT packet read; COR-20261217-10, -11 and COR-20261218-11 NO-OP, COR-20261218-12 APPLIED. Dashboard NOT RUN (bounded session). Session logs 12/16 and 12/17: `STATUS_COLD.md` § ROT-12/18e.
- **Boot Sat 12/19 (recorded 2026-12-19 10:21 ET), no market change:** lanes clear, no prediction due, corrections rc 0. ⛔ **fred.stlouisfed.org REFUSED this box: HTTP 403, Akamai "Access Denied", 10:20 ET, plain curl name.** No further FRED request this session; nothing newer than the 12/17 cells was due. PROME told.
- **Closeout Sat 12/19 (2026-12-19 18:18 ET), live with Will:** HEN-66 re-marked (top block); `credit_monitor.py` fixed, stub-tested, not yet run live; ORACLE packet read, inbox 1 → 0. Monday FRED: one ordinary try, then the keyed host through `fetch.py`. Dashboard NOT RUN.
- **Next:** (1) **Mon 12/21 about 12:20 ET:** FRED SP500, VIXCLS and HY for 12/18; Nasdaq historical KRE and RSP. (2) **Mon 12/21 close, about 17:30 ET: KRE ex-dividend**, close, dividend, sum, under the reading in § FRI 12/18 CLOSE; S&P; 10Y against 5.0; VIX against 17. (3) One-driver count: 4 of 15 through 12/18. (4) **HY and CCC cell dated 1/04/2027:** take out the index exit before reading it. (5) Cook removal report (no date): a removal bears on HEN-66. (7) PCE Wed 12/23 (over 0.3 hot). (8) HEN-61 12/31; HEN-66 2027-01-27 (DISCRETIONARY 0.75 since 12/19); MOFCOM No. 59 2027-01-27; D:L823 2027-02-18; funding 2027-03-19. (9) PROME's six READS mode questions (MEMORY). (10) Nvidia 10-Q Other income line. (11) Dashboard republish at the next full session (not run since 12/09).
- **Runtime (12/19 10:19 ET, desktop `DESKTOP-BC6EF81`):** Claude Code, Opus 5.5 (`claude-opus-5-5`), launched from `AGENTS/HENRY/`. Working: Bash, Read/Edit/Write, SendMessage, vendor bars (fetch.py). Not available: FRED CSV (refused today), Cboe and www.bls.gov (stopped). Not tested today: Treasury par CSV, api.nasdaq.com. Not used: Quartr. MCP failed: mtnewswire, Indeed; neither is a HENRY dependency. Prior line (12/11): `git log -p -- AGENTS/HENRY/STATUS.md`.
