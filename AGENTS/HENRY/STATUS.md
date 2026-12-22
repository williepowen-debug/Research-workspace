# HENRY STATUS

**Last owner update:** 2026-12-22 08:16 ET (`date`), leg 2 of D:L1759 (PROME prome-fc5, laptop). Levels below: 12/21 close: **10Y 5.02 [Treasury par], RED FIRED; KRE 60.70, red NOT FIRED (dividend-only, sum 61.17), orange stands; S&P 7,349.16 (+0.66%, vendor, PROVISIONAL), no band; VIX 17.00 (vendor, PROVISIONAL), not under 17; HY 12/21 not posted (365 on 12/18).** Earlier: `git log -p -- AGENTS/HENRY/STATUS.md`.

## HEN-66 RE-MARKED SAT 12/19: JANUARY HIKE 0.42 → 0.75 DISCRETIONARY (scored 0.40 unchanged; 2026-12-19 17:58 ET; answers ORACLE)

The main reason for 0.40, no hike on a negative payroll print, broke on 12/09 (12-0 with −6K in hand), and the sell-off leg has mostly reversed. Venues 82.5 / 82 [ORACLE 12/19 15:19Z]. **My error:** "held" from 12/10 to 12/18 while the venues rose about 10 points. Under the market because the Fed skipped October (since 1994, 1 of 14 mid-cycle hikes that followed a hold was followed by another at the next meeting) and October's odds fell from about 66 to 15.5 around a soft payroll print. **Next (replaces the 12/11 conditionals):** payrolls 1/08 over 50K and core 1/13 at 0.3+ → about 0.95; payrolls zero or less and core 0.2 or less → about 0.35; between → about 0.77; S&P under 7,037 with HY over 400 → about 0.60. A 10-point venue move from 82 forces a written re-read. `research/2026-12-19_hen66-remark/READ.md`.

## MON 12/21 CLOSE: 10-YEAR 5.02, RED FIRED BY 2BP; KRE 60.70, RED NOT FIRED, THE DROP IS THE DIVIDEND; S&P NO BAND; VIX 17.00, NOT UNDER 17 (D:L1759 leg 2; read 08:08 to 08:15 ET 12/22)

| Line | 12/21 close [source] | Grade |
|---|---|---|
| **10-year** | **5.02 (+4bp) [Treasury par CSV, 12/21/2026 row, official]** | **RED FIRED (over 5.0; red starts at 5.01).** First close over 5.0 since 12/08; the 36th of 2026 and the seventh cross. The row has no hold clause: this is a cross, not a regime |
| 2Y / 5Y / 20Y / 30Y | 4.86 (+5) / 4.86 (+4) / 5.44 (+3) / 5.41 (+4) [same] | 2Y red; 30Y orange, 9bp under 5.50 |
| **KRE (ex-dividend)** | **60.70 (−0.80%) [vendor daily bar = Nasdaq 4:00 PM display = Nasdaq historical row 12/21/2026]**; low 60.03 | **RED NOT FIRED, 0.70 over.** Dividend **0.472** (0.471904, State Street, read by REGINALD); **close plus dividend 61.17** against 61.19: **dividend-only.** Orange stands |
| **S&P 500** | **7,349.16 (+0.66%) [vendor daily bar], PROVISIONAL:** FRED SP500 had no 12/21 cell at 08:14 ET | **No band:** 149.16 over 7,200; −6.01% from 7,818.93; under the 50-day (7,430) and 200-day (7,382) |
| **VIX** | **17.00 [vendor daily bar; last minute bar 17.01], PROVISIONAL:** FRED VIXCLS had no 12/21 cell at 08:14 ET | **NOT FIRED: under 17 means 16.99 or lower.** No margin, so the FRED cell decides |
| High-yield spread | **NOT POSTED for 12/21** at 08:14 ET (latest 365, 12/18) | not graded |
| RSP | 214.79 (−0.12%); with its 0.807 dividend +0.26% [vendor = Nasdaq] | price down, holders up: the marker's RSP leg is an ex-dividend artifact on this cell |

**Read:** yields rose about 4bp along the whole curve while stocks rose. FRED's 10-year breakeven went 2.14 to 2.15, so about 3 of the 4bp is real yield (own subtraction; the official real-yield cell is not posted). Banks did not weaken: KRE, KBE and KBWB were −0.03%, +0.03% and +0.13% with dividends. They still trailed the S&P. Cause of the yield rise not established.

**What the red line means for stocks:** not a sell signal by itself. The S&P set its 10/06 record with the 10-year at 5.27. After a 2026 close over 5.0 the S&P's next session averaged −0.27% (n=35) against +0.09% on other days, t about −1.9: suggestive, not established, and the days cluster in a few episodes.

**Forward view (DISCRETIONARY, unscored), closes through Thu 12/31, seven sessions.**

| Event | My odds | History |
|---|---:|---|
| 10-year closes over 5.0 again on Tue 12/22 | about 57% | 61% (vendor ^TNX, since 2010 and since 2022); 3 of this year's 6 earlier crosses failed the next day |
| 10-year has at least one close at 5.00 or lower | about 70% | 70 to 72% |
| 10-year closes over 5.0 on 12/31 | about 53% | 54 to 59% |
| 10-year reaches a 5.10 close | about 35% | 42 to 53%, marked down for a thin holiday week |
| KRE closes under 60 at least once (needs −1.15%, no dividend left in the window) | about 55% | 55 to 61% |
| S&P closes under 7,037.04 | about 15% (was 20%) | 8 to 9%, 19% at like volatility |

Expect the 10-year to stay within about 10bp of 5.0, not to break away. **Why:** it has sat 4.98 to 5.02 for three closes, and a 1 to 2bp margin is inside a normal day. **Alternative:** a weak 20-year sale today (13:00 ET, $13B; BOND grades) or core PCE over 0.3 Wed 12/23 carries it to 5.10 and up, and stocks and KRE feel it. **Worse:** two more closes over 5.0 with the S&P down, or KRE falling with no dividend. **Better:** a close at 4.90 or lower with stocks up. My 12/18 call "over 5.0 on at least one day, likelier than not" came in on the first session.
⚠️ **Index exit (LIQUID 12/18):** the HY and CCC cell dated 1/04/2027 drops by arithmetic; not healing (§ CREDIT).
Record: `research/2026-12-22_1221-close/`.

## MON 12/21 LEG 1 AND FRI 12/18 CLOSE BLOCKS rotated verbatim to `STATUS_COLD.md` § ROT-12/22a and § ROT-12/22b. Still live from them: 12/18 settled S&P 7,301.33, VIX 17.39, HY 365 (FRED), KRE 61.19, RSP 215.04 (Nasdaq historical); KRE trailed on 12/16, 12/17 and 12/18, cause not established; one-driver count 4 of 15 through 12/18.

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

**Levels (SPX, 12/21 vendor basis, own calc):** 200-day 7,382.46 · 50-day 7,429.77 · yellow 7,200 · orange 7,100 · red 7,037.04 (−10% from the 10/6 peak 7,818.93, WQ-609 A).

## VOL REGIME / TAPE INPUTS — THROUGH THE 12/21 CLOSE (VIX = FRED VIXCLS where posted, else vendor; VIX9D, VIX3M vendor closes; VIOLET grades the broadcast)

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
| **12/21** | **7,349.16 (+0.66%)** [vendor, PROVISIONAL] | **17.00** [vendor, PROVISIONAL] | 14.83 | 19.89 | contango (VIX3M/VIX 1.17) |

**Cascade conditions (12/21 close, vendor):** vol-control (VIX over 23–24) **off** (17.00); short-term CTA (S&P under its 50-day 7,430) **still met**; S&P under its 200-day (7,382); 6.01% under the 10/06 peak. No gamma read since the 12/18 expiry.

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

**Standing Will rule (8/10):** VIX < 15 AND HY < 260 on the SAME session, five consecutive; non-latching. **Joint count 0** (HY 365 [FRED 12/18] > 260; VIX 17.39 [FRED VIXCLS 12/18], 17.00 [vendor 12/21] > 15).

## ACTIVE THRESHOLDS — ALL STANDING LEVELS UNCHANGED

| Metric | Current [source date] | Yellow / Orange / Red | State |
|---|---|---|---|
| ISM manufacturing PMI | **55.4 [ISM Nov, 12/01, read by ISHM at the issuer]**; 55.5 [Oct] | <50 / <48 / <47 | NOT FIRED. **The <47 trigger is ISHM's since 2026-10-23 (WQ-507 A)** |
| ISM manufacturing employment | **54.2 [ISM Nov]**; 52.4 [Oct] | <47 / <45 / <43 | NOT FIRED |
| ISM manufacturing prices | **70.2 [ISM Nov]**; 75.2 [Oct] | >60 / >70 / >75 | **ORANGE observation (0.2 over 70, 4.8 under 75); October's RED observation clears.** Graded by HENRY 12/01 on ISHM's issuer read (packet 2026-12-01); an observation band, no signal row |
| PPI FD m/m | **−0.1% [BLS Nov, 12/15, index data; release text not read]**; Oct revised +0.1% (first print +0.3%) | >0.4 / >0.5 / >0.6 | **NOT FIRED** (0.5 under the yellow line); next print Thu 1/14 08:30 ET |
| Core PCE m/m | **+0.3% [BEA Oct, 11/25] (unrounded +0.2925%)**; Sep revised +0.325% | >0.3 hot | NOT FIRED (0.0075 under on the unrounded figure); next print **Wed 12/23 08:30 ET, on schedule** (funding signed 12/12) |
| VIX | **17.00 [vendor 12/21, PROVISIONAL]**; 17.39 [FRED VIXCLS 12/18]; 20.38 [FRED VIXCLS 12/17]; 23.77 [FRED VIXCLS 12/16]; 25.40 [FRED VIXCLS 12/15]; 24.61 [12/14]; 23.25 [12/11]; 26.23 [12/10]; earlier § ROT-12/09b | >23 / >28 / >30 sustained | **NOT FIRED (6.00 under 23) on 12/21**; yellow on every settle 12/10 to 12/16. ORANGE on 11/25; RED on one close (11/20), not sustained. VIOLET owns the broadcast |
| SPX | **7,349.16 [vendor 12/21, PROVISIONAL]**; 7,301.33 [FRED SP500 12/18]; 7,196.60 [FRED SP500 12/17]; 6,974.08 [FRED 12/16]; 6,893.46 [FRED 12/15]; 6,984.58 [FRED 12/14] | <7,200 / <7,100 / **−10% from cycle peak** (7,037.04 at the FRED 7,818.93 close of 10/6; recomputes at a new peak; WQ-609 A, Will 11/5) | **NO BAND IN FORCE on 12/21 (149.16 over 7,200; 312.12 over 7,037.04; −6.01%).** Yellow 12/10 to 12/17; red on the 12/14, 12/15 and 12/16 closes, and 11/20. Under the 200-day and 50-day. Walls: none published since 11/19 12:17 ET |
| KRE | **$60.70 [12/21 settled, ex-dividend 0.472; vendor = Nasdaq historical, −0.80%]**; $61.19 [12/18 settled]; $61.33 [12/17 settled]; $60.54 [12/16 settled]; $60.24 [12/15 settled]; $61.55 [12/14 settled] | <$65 / <$62 / <$60 (closes; `registry/KRE_BANDS.tsv`) | **ORANGE (fired 12/14, stands 12/21, 1.30 under 62); RED NOT FIRED (0.70 over 60)**; yellow fired 12/10. Next ex-dividend March 2027; the unadjusted close grades |
| 10Y | **5.02% [Treasury par 12/21, +4bp]**; 4.98% [12/18]; 4.99% [12/17]; 4.90% [12/16]; 4.84% [12/15] | >4.5 / >4.8 / >5.0 | **RED FIRED on the 12/21 close (2bp over 5.0)**; orange 12/09 to 12/18; red clears at a close of 5.00 or lower. No registered cross-agent row (LIQUID link); WALTER told 12/22 |
| 2Y / 30Y | **4.86% / 5.41% [Treasury par 12/21; +5 and +4bp]**; 4.81% / 5.37% [12/18]; 4.81% / 5.38% [12/17] | >4.25 / >4.40 / >4.60 · >5.0 / >5.25 / >5.50 | **2Y RED (26bp over 4.60).** **30Y ORANGE (16bp over 5.25, 9bp under 5.50)**; 20Y 5.44% [12/21]. No HENRY signal row |
| HY OAS | **365bp [FRED 12/18; BB 217, CCC 1,349]**; 371 [12/17]; 389 [12/16]; 391 [12/15], a 2026 high; 385 [12/14] | >320 / >400 / >500 | **YELLOW** (45 over 320, 35 under 400; REGINALD grades REG-T-04's 350 line); **REG-T-04 (over 350 ×3) FIRED 11/23**; LIQUID and REGINALD grade the HY rows. Wider on five sessions running, 12/09 to 12/15; 2 narrower on 12/16, 18 narrower on 12/17, 6 narrower on 12/18 |
| CCC OAS | **1,349bp [FRED 12/18], CCC−BB 1,132**; 1,354 [12/17]; 1,370 [12/16]; 1,374 [12/14]; 1,380 [12/11] | >900 / >1000 / >1100 | RED |
| USD/JPY | 161.24 [vendor last 11:1x ET 12/11, −0.23%, not a close]; 161.10 [vendor 16:20 ET 12/09] | absolute daily change ≥2%, SAM's call | Not graded here: SAM owns the call and the session closes; BoJ 12/18 |
| SKEW | **150.70 [vendor 12/21]**; 145.27 [vendor 12/08]; 146.93 [vendor 12/07]; 155.07 [Cboe 12/03] | >145 / >150 / >160 | **ORANGE (0.70 over 150)**; closes between 12/08 and 12/21 not read. A price-shape observation (MEMORY 12/02); VIOLET broadcasts |
| VIX kill leg | 17.00 [vendor 12/21, PROVISIONAL] | <17 / <16 / <15 one session | NOT FIRED (at 17, not under; FRED cell decides) |
| HY kill observable | 365bp [FRED 12/18] | <290 / <270 / <260 ×5 | NOT FIRED |

## CROSS-DESK / CATALYST STACK / GAPS

- **US–China trade clocks (January 9–11, 2027 cluster; ZHAO grades), Section 301 excess-capacity comments 2027-01-05, diesel and refining (BRENT):** rows rotated verbatim to `STATUS_COLD.md` § ROT-12/04b; the dates stay live.
- **Still open (from 12/09):** MARKET_DATA Brent, gas and USD/JPY cells blank (BRENT, SAM own); `PUBLISHED.tsv` last rows 11/19 12:17 ET, no publication possible until a permitted chain source exists. Closed housekeeping 12/09 and session logs 12/01–12/08: `STATUS_COLD.md` § ROT-12/10b.
- Session logs 12/18 and 12/19: rotated verbatim to `STATUS_COLD.md` § ROT-12/22c. Session logs 12/09 to 12/14: rotated verbatim to `STATUS_COLD.md` § ROT-12/16d.
- **Session Tue 12/22 morning (prome-fc5, henry-1759-fc5, laptop):** 12/21 closes graded; 10Y red to WALTER and TERRY; WALTER lane 2 → 0; corrections rc 0. Dashboard, gamma and `credit_monitor.py` NOT RUN (bounded session; the monitor uses the stopped chart host).
- **Next:** (1) **FRED SP500, VIXCLS and HY cells for 12/21** (not posted 08:14 ET 12/22): VIX at 16.99 or lower would fire the first all-clear step. (2) **Tue 12/22 Treasury par close:** a second close over 5.0, or red clears; 20-year sale 13:00 ET (BOND). (3) One-driver count: 4 of 15 through 12/18; 12/21 waits for its HY cell. (4) **HY and CCC cell dated 1/04/2027:** take out the index exit before reading it. (5) Cook removal report (no date): a removal bears on HEN-66. (7) PCE Wed 12/23 (over 0.3 hot). (8) HEN-61 12/31; HEN-66 2027-01-27 (DISCRETIONARY 0.75 since 12/19); MOFCOM No. 59 2027-01-27; D:L823 2027-02-18; funding 2027-03-19. (9) PROME's six READS mode questions (MEMORY). (10) Nvidia 10-Q Other income line. (11) Dashboard republish at the next full session (not run since 12/09).
- **Runtime (12/22 08:08 ET, laptop `WilliePOwen`):** Claude Code, Opus 5.6 (`claude-opus-5-6`), PROME spawn from `PROME/`. Working: vendor bars, Treasury par CSV, api.nasdaq.com, FRED keyed host. Not contacted: FRED chart host, Cboe, www.bls.gov (stopped). Not used: Quartr. Prior line (12/19): `git log -p -- AGENTS/HENRY/STATUS.md`.
