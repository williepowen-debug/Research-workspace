# HENRY STATUS

**Last owner update:** 2026-12-09 12:39 ET (`date`), HENRY boot (Will's window, desk-launched, desktop): **FRED confirms the 12/07 VIX settle 23.26 (YELLOW) and posts 12/08: S&P 7,257.08, VIX 21.83, HY 363 (12/07) and 360 (12/08), both under 376, so the broadening marker did not fire either day; the 12/02 grading order has no break through 12/08; ORACLE 10:15 ET 12/09 reads the hike at 98, so my mind-changer did not fire; HEN-63 grades at the 14:00 ET statement.** Before it: 2026-12-08 15:39 ET, PROME forward look 4 of 4 (D:L1531, context d963e778, prome-92, desktop): **branch table for the 12/09 FOMC written before the decision (hawkish hike 45 / pause-signal hike 33 / reserves-led hike 12 / hold 8 / 50bp 2, DISCRETIONARY); HEN-66 registered (January 2027 hike, 0.40; crowd 53.5–56, base rate 61%); no hike since 1982 with the latest payroll print negative (revised data); no level, threshold or HEN-63 odds moved.** Before it: 2026-12-08 09:26 ET, PROME due-row wake (context ca0249d1): HEN-65 RESOLVED-MISS; funding ends 12/11 by law. Earlier: `git log -p -- AGENTS/HENRY/STATUS.md`.

## WED 12/09 BOOT — FRED CATCH-UP BEFORE THE FOMC (read 12:37–12:39 ET; FRED fredgraph.csv; vendor tape 12:37 ET)

| Item | Value [source] | So what |
|---|---|---|
| S&P 12/08 close | **7,257.08 (+0.48%)** [FRED SP500 12/08] | No close under 7,000 from 12/02 through 12/08 (low close 7,222.54 on 12/07): the 12/02 grading order stays out of the break buckets; 12/9 close settles range vs repair (repair needs over 7,450, RSP over 218.59, HY cell at or under 350) |
| VIX settles | **12/07 23.26 = the provisional figure** (YELLOW confirmed, 0.26 over 23); **12/08 21.83** (under 23) [FRED VIXCLS] | Vol-control leg back under on 12/08 |
| HY OAS | **12/07 363 (+8), 12/08 360**; BB 217 / 214, B 399 / 397, CCC 1,364 / 1,359, CCC−BB 1,147 / 1,145 [FRED, first published] | Broadening marker (HY over 376 on an RSP-down day): **NOT FIRED 12/07 (RSP fell, HY 363) and NOT FIRED 12/08 (HY 360)**. YELLOW, 17 under the 2026 high 377 [11/25] |
| Tape 12:37 ET (vendor, intraday, not closes) | S&P 7,239.62 (−0.24%), VIX 21.54, VIX9D 23.61 over VIX3M 22.57 (front end bid into the decision), 10Y 4.97, KRE 65.28, USD/JPY 161.18, RSP 217.84, SMH +1.54% | Context only |
| Gamma, boot fast-pull (vendor chain, 14-day, NOT PUBLISHED, non-primary) | flip about 7,355, spot about 110 under, net about −29B per 1%; put wall 7,000, call wall 7,400 (`--both` not run) | Negative gamma, same as 12/08 (flip about 7,339) |
| FOMC 14:00 ET (HEN-63) | ORACLE 10:15 ET: Polymarket +25 **98.05**, Kalshi H25 **98**; January hike 54.5 / 56 mid (ORACLE owns the figures, `PROME/inbox/processed/2026-12-09_from-ORACLE_1015-read-12-09.md`) | My stated mind-changer (10:15 read well off 97) **did not fire**; DISCRETIONARY about 90 and branch table 45 / 33 / 12 / 8 / 2 unchanged. HEN-63 **DUE today, not gradable before 14:00 ET**: graded at the statement |
| Harp email (WALTER 20261209-002; CNBC, two unnamed sources, pages unread) | A White House aide reportedly emailed governors demanding cuts during blackout | Fed-independence data point; read at the statement (a dissent for a hold, or "independence" language in the press conference, would show it); no branch odds moved |
| ⛔ **Own correction (PROME packet 12/09 item 3)** | My 12/08 memo § 5 said HEN-66 is proved wrong early by "a 2027 dot above **4.375**"; the branch table (A) and the TERRY packet say **above 4.125**. **The one figure is: 2027 median dot above 4.125** (after a hike to 4.00–4.25, 4.125 = no further hike; above it = 4.375 or higher = at least one more). § 5's 4.375 was a slip that made my own kill test harder to trigger. TERRY's card uses 4.125: unchanged | Correction to be carried in the post-statement packets to PROME and TERRY |
| HEN-66 repo leg (PROME item 4, NEXUS J2) | I cited the 11/30 standing-repo draw $41.67B as stress; LIQUID owns the figure and grades it a calendar jam (about 80%), facility $106M on 12/08 | **Leg withdrawn** from my HEN-66 reasons; the 0.40 is re-marked after the statement, not on this |
| Intake | WALTER lane 6 → 0 (018, 025, 027, 029, 20261209-002, -006); general inbox 1 → 0 (ORACLE CPI basis: Kalshi settles on the NSA one-decimal 12-month change; above 3.7 means 3.8 or more; crowd 15 on 3.8+, my flat-SA arithmetic lands near 3.8); corrections check rc 0 | |

## TUE 12/08 AFTERNOON FORWARD LOOK AND TUE 12/08 PRE-OPEN — rotated verbatim to `STATUS_COLD.md` § ROT-12/09a (read-cap rotation, 12/09 boot)

Still live from them: **12/09 branch table (DISCRETIONARY, unscored): hawkish hike 45 / hike with pause signal 33 / reserves-led hike 12 / hold 8 / 50bp 2** (memo `PROME/inbox/2026-12-08_from-HENRY_forward-look-12-08.md` § 3); **HEN-63 scored 0.70, re-marked 0.55 on 12/04, DISCRETIONARY about 90**; **HEN-66 January hike 0.40** (resolves 2027-01-27); CPI 12/10 above / at / below the priced centre 30 / 45 / 25; Nvidia 10-Q by 17:30 ET 12/9 on time about 55% (VULCAN grades); funding ends 12/11 (P.L. 119-103 Sec. 106(3)), lapse-exposed PPI 12/15, GDP and PCE 12/23 (KB ML-HEN-302); 12/07 odds 80 / 5 / 10 / 5 and the 12/11 view 25 / 20 / 55.

## MON 12/07 CLOSE AND MIDDAY — rotated verbatim to `STATUS_COLD.md` § ROT-12/08a (read-cap rotation, 12/08)

Still live from them: **DISCRETIONARY odds to the 12/02 grading order 80 / 5 / 10 / 5 (range / credit-led break / break without credit leading / repair); forward view to Fri 12/11: a close under 7,000 about 25%, a 12/11 close over the 200-day about 20%, range about 55% (both unscored).** Mind-changers: a FRED HY cell over 376 on an RSP-down day; a VIX settle over 28; an S&P close over 7,367 with SMH up; a close under 7,200 with RSP down. FRED HY 12/04 355 (+7, every tier wider); 12/07 close tests NOT MET (FRED SP500 12/07 7,222.54).

## FRI 12/04 CLOSE — PAYROLLS COLD, YIELDS DOWN, AI LED THE INDEX DOWN WHILE THE AVERAGE STOCK HELD; CELL C; NO BREAK (read 19:15–19:18 ET, henry-579b)

**12/04 close detail, the Nvidia NT 10-Q read and the THU 12/03 blocks:** their pointer lines rotated verbatim to `STATUS_COLD.md` § ROT-12/07g, which names where each body lives (§ ROT-12/07b, § ROT-12/04, § ROT-12/03b). 12/04 cell C ⇒ graded view 50 / 5 / 10 / 35; the 10-Q is due Wed 12/9.

**DISCRETIONARY re-mark 70 / 5 / 10 / 15 (12/04) and its mind-changers:** superseded by the 12/07 close re-mark (80 / 5 / 10 / 5); rotated verbatim to `STATUS_COLD.md` § ROT-12/07c.

## WED 12/02 MIDDAY — VIEW RE-CUT WITH A RATES-LED BUCKET: 55 / 5 / 10 / 30, ⛔ odds moved to 50 / 5 / 10 / 35 at the 12/02 close, § WED 12/02 CLOSE; grading order below stays live (FRED read 11:56 ET; written 11:58 ET, Will's question)

**Grading order (written 12:07 ET 12/02; mutually exclusive and exhaustive; S&P = FRED SP500 first published, vendor close if FRED has not posted by 12/11; HY = FRED BAMLH0A0HYM2 first published for the same session):**
1. **Any close under 7,000.00 from 12/2 to 12/9 ⇒ a BREAK, and the break WINS:** a later recovery, even a 12/9 close over 7,450, does not move it out (recorded as 'break, recovered'). Classified once, at the FIRST such close, by that session's HY cell: **over 376 ⇒ credit-led (5)**; **at or under 376 ⇒ break without credit leading (10)**, labelled rates-led if that session's 10Y par close is over 5.06, equity-led otherwise. HY cell unpublished by 12/11 ⇒ break, cause UNKNOWN.
2. **No break, and the 12/9 close over 7,450.00, RSP 12/9 close over 218.59 and the 12/9 HY cell at or under 350 ⇒ REPAIR (30).** If the 12/9 HY cell is unpublished by 12/11, use the latest published cell and say so.
3. **Anything else ⇒ RANGE (55)**, including a close of exactly 7,000.00 or 7,450.00.
Why the break wins: the buckets ask whether the 7,000 floor failed and what drove it; a drop through it that bounces still happened, and it is the event a position would have paid on. ⚠️ 7,000 and 7,450 are the 11/25 range edges, not tested levels. Odds unchanged by the ordering (the break buckets were already path tests); unscored.

**Earlier blocks (WED 12/02 MORNING, TUE 12/01 CLOSE, MON 11/30 CLOSE) and older VOL, credit, release and cross-desk rows:** pointers and rows in `STATUS_COLD.md` § ROT-12/04b.

## GAMMA MAP — LAST PUBLISHED 11/19 12:17 ET (`gamma_flip.py --both --spot <vendor live> --publish`; chain asof 11/19 = 11/18 open interest)

**Last PUBLISHED map, SPX and QQQ 11/19 12:17 ET (flips 7,498 / 7,517 and 668 / 669, net gamma negative, walls as published then):** rows rotated verbatim to `STATUS_COLD.md` § ROT-12/07b.

⛔ **Since 2026-11-30 the published map is UNAVAILABLE:** `--publish` accepts only a Cboe chain and the Cboe delayed-quote request is disabled (blocked since 11/20; MAINTENANCE 2026-11-30). Vendor reads stay unpublished. **So what (12/04 19:15 ET boot fast-pull, vendor chain after the close, 14-day, NOT PUBLISHED):** spot 7,297 sits at a flip of about 7,294, net about 0 per 1%: at the crossing, not a regime (12/03 13:50 ET read the same, flip about 7,392). ⚠️ **Superseded as the current read by the 12/08 09:20 ET boot fast-pull (same basis, unpublished): spot 7,222.54 is 117 under a flip of about 7,339, negative gamma** (`STATUS_COLD.md` § ROT-12/09a); the 12/09 12:37 ET boot fast-pull reads the same (flip about 7,355, spot about 110 under; § WED 12/09 BOOT). Compare flips, not $B, across days. The 11/19 rows remain the last PUBLISHED map. Earlier unpublished rows: `STATUS_COLD.md` § ROT-11/25.

**Levels (SPX, 12/07 vendor basis, own calc):** 200-day 7,368.83 · 50-day 7,550.57 · yellow 7,200 · orange 7,100 · red 7,037.04 (−10% from the 10/6 peak 7,818.93, WQ-609 A).

## VOL REGIME / TAPE INPUTS — THROUGH THE 12/04 CLOSE (VIX = FRED VIXCLS where posted, else Cboe VIX_History.csv, else vendor; the delayed-quote JSON is disabled in HENRY's scripts since 11/30; VIX9D and VIX3M vendor closes; VIOLET grades the broadcast)

| Session | SPX close | VIX settle | VIX9D | VIX3M | Term structure |
|---|---:|---:|---:|---:|---|
| 11/20 – 12/01 | rotated verbatim to `STATUS_COLD.md` § ROT-12/03 and § ROT-12/04b (11/20 close 6,910.39, VIX 35.89; 12/01 VIX 19.26) | | | | |
| 12/02 – 12/03 | rotated verbatim to `STATUS_COLD.md` § ROT-12/07e (12/02 7,401.26, VIX 18.38; 12/03 7,405.98, VIX 18.46, both FRED/Cboe settled) | | | | |
| **12/04 close (vendor bars, read 19:15 ET; VIX settle from FRED VIXCLS read 12/07; FRED SP500 not posted at 13:35 ET 12/07)** | **7,297.07 (−1.47%)**, high 7,372.14, low 7,269.20 | **21.67 SETTLE (+17.4%; FRED VIXCLS = vendor bar)**, high 22.42 | 22.55 | 22.54 | contango (1.04, VIX3M/VIX) but **VIX9D over VIX: the front end bid** |
| **12/07 close (vendor bars, read 17:27 ET; FRED SP500 and VIXCLS 12/07 not yet posted)** | **7,222.54 (−1.02%)**, high 7,265.63, low 7,200.67 | **23.26 PROVISIONAL (+7.3%; vendor 16:15 bar = daily bar; PROME 16:17 ET read 23.46)**, high 24.71 | 25.38 | 23.80 | VIX3M/VIX 1.02, **VIX9D over VIX (1.09): front end bid** |

**Cascade conditions:** vol-control (VIX over 23–24) met on every settle 11/17–11/25 (28.29), not since 11/25 on a settle, **back over 23 on the 12/07 provisional settle 23.26** (21.67 on 12/04 was under); short-term CTA (SPX under its 50-day, 7,550.57 on 12/07) met; S&P under its 200-day on every close 11/17–11/30, over on 12/01–12/03, **back under on 12/04 (7,297.07 vs 7,367.26) and 12/07 (7,222.54 vs 7,368.83)**; medium and long triggers have no sourced level and the dollar sizes are unsourced; GEX at the crossing (§ GAMMA MAP, unpublished). VVIX 101.44 (vendor 12/04); SKEW 155.07 [Cboe 12/03], 152.23 vendor 12/04.

## CREDIT EARLY-WARNING MONITOR — FRED THROUGH 12/04 (read 13:35 ET 12/07; 11/20, 11/23 and 11/24 columns dropped, in git history)

| Series | 11/25 | 11/27 | 11/30 | 12/01 | 12/02 | 12/03 | 12/04 |
|---|---:|---:|---:|---:|---:|---:|---:|
| HY OAS | 377bp | 368bp | 360bp | 351bp | 348bp | 348bp | **355bp** |
| BB OAS | 228bp | 219bp | 213bp | 206bp | 204bp | 204bp | **210bp** |
| B OAS | 413bp | 404bp | 395bp | 386bp | 381bp | 381bp | **388bp** |
| CCC OAS | 1,417bp | 1,409bp | 1,371bp | 1,353bp | 1,346bp | 1,350bp | **1,358bp** |
| CCC−BB | 1,189bp | 1,190bp | 1,158bp | 1,147bp | 1,142bp | 1,146bp | **1,148bp** |

**12/04 cell:** HY 355 (+7), every tier wider on the AI selloff day while the junk funds were flat; back over REG-T-04's 350 line (REGINALD grades). 12/07 cell not posted at 09:25 ET 12/08 (HYG −0.25%, JNK −0.25% vendor 12/07). Full note rotated verbatim to `STATUS_COLD.md` § ROT-12/07f. H4: a quiet credit tape is no all-clear.

## RELEASES SINCE 11/2

| Release | Actual | Consensus | Prior | Market reaction | Read |
|---|---:|---:|---:|---|---|
| Payrolls Nov (BLS 12/04), UMich Dec prelim (12/04) | −6K, U-3 4.0%, AHE +0.21% m/m; UMich 55.7 | | | | **COLD ⇒ HEN-63 0.70 → 0.55 (re-mark)**; rows rotated verbatim to `STATUS_COLD.md` § ROT-12/07e |

Older release rows (ISM Services Nov, PCE Oct, October CPI and PPI, payrolls Oct, earlier): `STATUS_COLD.md` § ROT-12/04b and the sections it names.

## THESIS / INVALIDATION TRIAD

| Axis | Current judgment |
|---|---|
| Cyclical | Inflation pressure persists: October core CPI +0.3% (third straight), PPI final demand +0.3% m/m, core PCE +0.29% m/m and 3.3% y/y [BLS 11/10, 11/13; BEA 11/25]; ISM prices 70.2 manufacturing [Nov], 68.5 services [Nov]. **Labor is softening through hiring: November payrolls −6K, Sep and Oct revised −78K, three-month average 47K; U-3 4.0% on lower participation; AHE +0.2% m/m, 3.0% y/y [BLS 12/04, LABOR read the release].** Inflation now carries the hike case alone; the Fed market did not flinch (ORACLE 12/04 13:45 ET: Polymarket +25bp 96.0; Kalshi above 4.00 98 at 18:39Z; ORACLE owns the figure, WQ-671 A). Treasury par 12/04: 2Y 4.79, 10Y 5.01, 30Y 5.37. FOMC minutes 11/18: 'almost all' see further hikes likely (KB ML-HEN-234). Earlier cell: § ROT-12/04d. |
| AI-capex | HEN-36 mechanism RESOLVED-CONFIRMED; class-wide de-rate expression FALSIFIED (VULCAN owns the capex grade; composite **16/25** since 12/04, S2 2 → 3). Repeated pattern since 10/29: chips and AI names sold without a capex cut (10/29–10/30, 11/4–11/5), each time with equal weight holding better. **12/04 adds a governance event:** Nvidia's NT 10-Q (material weaknesses, prior control conclusions withdrawn, no restatement, 10-Q by 12/9) and the OpenAI revenue-stall report (WSJ, relayed); SMH −6.05%, NVDA −7.81% vs RSP −0.07% (vendor). History: `STATUS_COLD.md` § ROT-12/04c. |
| Structural credit | Tail stress persists, easing stalled (CCC 1,358bp RED, CCC−BB 1,148 [FRED 12/04]); broad HY **355bp [FRED 12/04, +7 on the AI selloff day]**, YELLOW, 22 under the 2026 high 377 [11/25] (323, 334, 343, 347, 352, 376, 363, 372, 377, 368, 360, 351, 348, 348, 355); CCC 1,417 [11/25]; **REG-T-04 FIRED on 11/23 (REGINALD grades)**; HY +97bp from 266 [9/21] while equal-weight equities are flat over the same window (`research/2026-11-24_credit-equity-read/READ.md`); **LIQUID's above-320 three-day rule MET 11/17, the whole ladder wider (SIG-W-20261118-010)**; funding not confirmed (LIQUID). Not AI-led on the rated CCC tier (DEWEY 10/23). H4 as amended 11/20 (`2beee94614`): credit does not reliably lead the equity break; a quiet credit tape is no all-clear. |

**Standing Will rule (8/10):** VIX < 15 AND HY < 260 on the SAME session, five consecutive; non-latching. **Joint count 0** (HY 360 [FRED 12/08] > 260; VIX 21.83 [FRED VIXCLS 12/08] > 15).

## ACTIVE THRESHOLDS — ALL STANDING LEVELS UNCHANGED

| Metric | Current [source date] | Yellow / Orange / Red | State |
|---|---|---|---|
| ISM manufacturing PMI | **55.4 [ISM Nov, 12/01, read by ISHM at the issuer]**; 55.5 [Oct] | <50 / <48 / <47 | NOT FIRED. **The <47 trigger is ISHM's since 2026-10-23 (WQ-507 A)** |
| ISM manufacturing employment | **54.2 [ISM Nov]**; 52.4 [Oct] | <47 / <45 / <43 | NOT FIRED |
| ISM manufacturing prices | **70.2 [ISM Nov]**; 75.2 [Oct] | >60 / >70 / >75 | **ORANGE observation (0.2 over 70, 4.8 under 75); October's RED observation clears.** Graded by HENRY 12/01 on ISHM's issuer read (packet 2026-12-01); an observation band, no signal row |
| PPI FD m/m | **+0.3% [BLS Oct, 11/13, index data; release text 403]**; Sep revised +1.4% (first print +1.3% [10/15]) | >0.4 / >0.5 / >0.6 | **NOT FIRED: HEN-58 RESOLVED NONE 11/13** (0.1 under the yellow line); next print **Tue 12/15, lost while any funding lapse from 12/12 lasts** (P.L. 119-103 Sec. 106(3); KB ML-HEN-302) |
| Core PCE m/m | **+0.3% [BEA Oct, 11/25] (unrounded +0.2925%)**; Sep revised +0.325% | >0.3 hot | NOT FIRED (0.0075 under on the unrounded figure); next print **12/23, lost while any funding lapse from 12/12 lasts** |
| VIX | **21.83 [FRED VIXCLS 12/08, settle]**; **23.26 [FRED VIXCLS 12/07, settle = the vendor provisional]**; 21.67 [FRED VIXCLS 12/04, settle]; 18.46 [Cboe history and FRED VIXCLS 12/03, settle]; 18.38 [12/02]; 19.26 [12/01]; 21.96 [11/30]; 23.81 [11/27]; 28.29 [FRED 11/25] | >23 / >28 / >30 sustained | **Under yellow on the 12/08 settle (1.17 under 23)**; YELLOW on the 12/07 settle (0.26 over 23, 4.74 under 28); under yellow on the 12/04 settle (1.33 under 23), 12/03, 12/02, 12/01, 11/30; YELLOW on 11/27; ORANGE on 11/25. RED on one close (11/20), not sustained. VIOLET owns the broadcast |
| SPX | **7,257.08 [FRED SP500 12/08, first published, read 12:38 ET 12/09; +0.48%]**; 7,222.54 [FRED SP500 12/07 = vendor close; −1.02%; low 7,200.67]; 7,297.07 [FRED SP500 12/04, read 09:20 ET 12/08 = vendor close]; 7,405.98 [FRED SP500 12/03]; 7,401.26 [FRED 12/02] | <7,200 / <7,100 / **−10% from cycle peak** (7,037.04 at the FRED 7,818.93 close of 10/6; recomputes at a new peak; WQ-609 A, Will 11/5) | **Yellow NOT FIRED on the 12/08 close (57.08 over 7,200)** nor 12/07 (22.54 over; the low held by 0.67); orange and red NOT FIRED (157.08 and 220.04 over on 12/08). **Under the 200-day on 12/04, 12/07 and 12/08 (12/07: 146.29 under 7,368.83; 12/08 200-day not recomputed)** after closes over it 12/01–12/03. Red fired on the 11/20 close (SIG-W-20261121-004). **HEN-65 RESOLVED-MISS 12/08** (all nine FRED window closes over 6,700; Brier 0.16). Walls: none published since 11/19 12:17 ET |
| KRE | **$65.72 [vendor close 12/07, −1.57%, read 17:27 ET; last session one-minute bar 65.66; low 65.555]**; $66.77 [12/04]; $67.02 [12/03] | <$65 / <$62 / <$60 (closes; `registry/KRE_BANDS.tsv`) | **NOT FIRED on the 12/07 close (0.72 over yellow; 0.66 over on 65.66)**; 0.555 over at the 12/07 low. Official Arca closing-auction price not read at the exchange |
| 10Y | **5.01% [Treasury par 12/08, flat]**; 5.01% [12/07]; 5.01% [12/04]; 5.08% [12/03] | >4.5 / >4.8 / >5.0 | **RED at the 12/08 close by 1bp (RED since 12/01)**. Not new: FRED DGS10 closed over 5.0 on 30 sessions since 9/16 (query 10:32 ET 12/01); no HENRY signal row (LIQUID link) |
| 2Y / 30Y | **4.83% / 5.38% [Treasury par 12/08; 2Y +4bp into the FOMC]**; 4.79% / 5.37% [12/07] | >4.25 / >4.40 / >4.60 · >5.0 / >5.25 / >5.50 | **2Y RED (23bp over 4.60).** **30Y ORANGE (13bp over 5.25, 12 under 5.50)**; 20Y 5.42% [12/08] |
| HY OAS | **360bp [FRED 12/08, first published; BB 214, B 397]** (read 12:38 ET 12/09); 363 [12/07]; 355 [12/04]; 348 [12/03]; 348 [12/02]; 351 [12/01]; 377 [11/25] | >320 / >400 / >500 | **YELLOW** (40 over 320, 40 under 400; 10bp over REG-T-04's 350 line, REGINALD grades); **2026 high 377 [11/25]**; **REG-T-04 (over 350 ×3) FIRED 11/23**; LIQUID and REGINALD grade the HY rows |
| CCC OAS | **1,358bp [FRED 12/04], CCC−BB 1,148**; 1,350 [12/03]; 1,346 [12/02] | >900 / >1000 / >1100 | RED |
| USD/JPY | 160.93 [vendor live 19:15 ET 12/04, not a close]; about 160.715 [SAM, 12/1 session close] | absolute daily change ≥2%, SAM's call | Not graded here: SAM owns the call and the session closes; BoJ 12/18; prior row § ROT-12/04b |
| SKEW | **155.07 [Cboe SKEW_History.csv 12/03]**; 152.80 [12/02]; 152.58 [12/01]; 152.23 [vendor 12/04] | >145 / >150 / >160 | **ORANGE 12/01–12/03 and on the 12/04 vendor read.** A price-shape observation, not 'protection buying' (MEMORY 12/02); VIOLET broadcasts. Prior row § ROT-12/04c |
| VIX kill leg | 21.83 [FRED VIXCLS 12/08]; 23.26 [FRED VIXCLS 12/07]; 18.46 [Cboe and VIXCLS 12/03] | <17 / <16 / <15 one session | NOT FIRED (1.46 over 17 on 12/03) |
| HY kill observable | 360bp [FRED 12/08] | <290 / <270 / <260 ×5 | NOT FIRED |

## CROSS-DESK / CATALYST STACK / GAPS

- **US–China trade clocks (January 9–11, 2027 cluster; ZHAO grades), Section 301 excess-capacity comments 2027-01-05, diesel and refining (BRENT):** rows rotated verbatim to `STATUS_COLD.md` § ROT-12/04b; the dates stay live.
- **Closed 12/09 (housekeeping):** the 'breadth rerun' carry (since 11/06) is RETIRED, not run: L616 was delivered 10/31, no desk or Will asked for a rerun, and the RSP and SMH legs of the 12/02 grading order carry the breadth read now; a rerun is a fresh ask. The 'register the broadening letter' carry (since 11/25) is RETIRED: the 12/02 grading order enumerates the outcome space for this window, and the marker stays a dated observation, not a scored letter. MSTR rebalance-flow card (11/29 sweep row 4) closed unrevisited (board_log). **Still open:** MARKET_DATA Brent, gas and USD/JPY cells blank (BRENT, SAM own); `PUBLISHED.tsv` last rows 11/19 12:17 ET and no further publication possible until a permitted chain source exists.
- **Session logs 12/01–12/03** (12/01 morning and close, 12/02 boot and close, 12/03 boot and evening): rotated verbatim to `STATUS_COLD.md` § ROT-12/04.
- **Forward look 12/08 15:30 ET (PROME context d963e778, prome-92, desktop; Claude Code, Opus 5.5):** D:L1531 answered; inbox 2 + 3 → 0 + 0 (CYPHER ×2, WALTER 012, 016, 017); KB ML-HEN-305 to 307; HEN-66 registered; packets to TERRY and ORACLE.
- **Due-row wake 12/08 (PROME context ca0249d1, prome-92, desktop; Claude Code, Opus 5.5):** HEN-65 resolved; D:L1507 step 1 answered (`STATUS_COLD.md` § ROT-12/09a); inbox 0 + 4 → 0 + 0 (cards 014, 015, 018, 20261208-001); corrections check rc 0; KB ML-HEN-302 to 304; packet to TERRY.
- **Next:** (1) **Tue 12/08 close (not read this session):** the close vs 7,200 with RSP and vs 7,367 with SMH; FRED HY 12/07 cell for the broadening marker (over 376 fires it; RSP fell 12/07); FRED VIXCLS 12/07 against the provisional 23.26. (2) **Wed 12/9: FOMC 14:00 ET (HEN-63, 0.70 scored, re-marked 0.55; DISCRETIONARY about 90) and the 12/02 grading order (DISCRETIONARY 80 / 5 / 10 / 5), graded after the 12/9 close with the HY cells by 12/11; Nvidia 10-Q due 17:30 ET (VULCAN grades)**; Thu 12/10 CPI and Huang's classified House Intelligence hearing; **Fri 12/11 funding expiry (P.L. 119-103), lapse from Sat 12/12 stops PPI 12/15 and PCE 12/23 (PROME re-dates D:L1507)**; HEN-61 12/31; **HEN-66 2027-01-27 (January FOMC hike, 0.40)**; MOFCOM No. 59 2027-01-27; D:L823 2027-02-18. (3) `credit_monitor.py` fund proxy **repaired to total return 12/09** (issuer distributions first, fails closed across an unknown ex-date; reproduces HYG +0.02% and LQD −0.65% on 12/01; MAINTENANCE 2026-12-09); independent reader offered to PROME. (4) ECON_CALENDAR **rebuilt 12/09** (window to 1/29/2027, rebuild before 1/22; ⛔ www.bls.gov STOPPED 12/09, refused the browser-style name); DAEDALUS K38–K52 **applied 12/09** (MAINTENANCE); registering the broadening letter (enumerate the middle band).
- **Runtime (12/09 12:37 ET, desktop):** Claude Code, Opus 5.5 (`claude-opus-5-5`), launched by Will from `AGENTS/HENRY/` (not a PROME spawn); root `CLAUDE.md` and the desk charter taken as read under WQ-822 A (both in context at launch); `AGENTS.md` and `USER.md` read explicitly; no `AGENTS/HENRY/AGENTS.md` exists. Tools: Bash, Read/Edit/Write, Agent; SendMessage, WebSearch and Monitor are deferred (loadable, not loaded). Working: vendor bars (fetch.py), FRED CSV, yfinance chain (gamma). Not available: Cboe delayed-quote JSON (blocked since 11/20, so no published gamma map). Blocked by rule: cmegroup.com. Not used: Quartr (no subscription). MCP servers failed to connect: definite, mtnewswire (endpoint not found), Indeed (rate limit); none is a HENRY dependency. Prior runtime line (12/08): `git log -p -- AGENTS/HENRY/STATUS.md`.
