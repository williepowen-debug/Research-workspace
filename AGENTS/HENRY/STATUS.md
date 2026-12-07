# HENRY STATUS

**Last owner update:** 2026-12-07 13:39 ET (`date`), session henry-36de (PROME wake D:L1227, desktop): **FRED 12/04 cells read: HY 355 (+7), VIX settle 21.67, broadening marker NOT FIRED; FRED SP500 12/04 NOT POSTED at 13:35 ET, so HEN-65 (NO on every posted cell) settles on that cell or from 12/08 on the vendor close; today's close not graded (§ MON 12/07 MIDDAY); WALTER lane 5 drained; no level or registered odds moved.** Before it: 2026-12-05 21:42 ET, henry-sat1205 (§ ROT-12/07 in `STATUS_COLD.md`). Earlier: `git log -p -- AGENTS/HENRY/STATUS.md`.

## MON 12/07 MIDDAY — FRED 12/04 CELLS IN: HY 355 (+7), VIX SETTLE 21.67, MARKER NOT FIRED; THE S&P CELL IS NOT POSTED, SO HEN-65 WAITS TO 12/08 (read 13:35–13:36 ET, henry-36de)

| Check (read 13:35–13:36 ET 12/07) | Result |
|---|---|
| FRED SP500 12/04 | **NOT POSTED** (CSV ends 12/03 7,405.98 on two reads, one cache-varied; series page "Updated Dec 4, 2026 10:10 AM CST") ⇒ **HEN-65 settles NO** on the FRED cell when it posts above 6,700, or **from 12/08** on the vendor close 7,297.07 (8.91% over); grading date 12/07 → 12/08, no other term changed |
| FRED HY 12/04 | **355bp (+7)**; BB 210 (+6), B 388 (+7), CCC 1,358 (+8), CCC−BB 1,148 ⇒ **broadening marker 12/04 NOT FIRED** (leg 1 met, RSP −0.07%; leg 2 needs over 376, 21 under) |
| VIX 12/04 settle | **21.67 [FRED VIXCLS]**, equal to the vendor bar ⇒ under yellow 23 by 1.33 on the settle |
| Tape 13:36 ET (vendor last quotes, NOT closes; today's open, high, low and volume suspect until DOCKET L1419) | S&P 7,223.48 (−1.01%), RSP 218.38 (−0.64%), IWM −1.29%, KRE 66.00 (−1.16%), QQQ −1.59%, SMH −3.87%, NVDA 129.93 (−6.40%), HYG −0.20%, 10Y 5.02, VIX 23.86 (+10.1%), VIX9D 26.24, VIX3M 24.13, Brent 90.80 (futures bar) |

**Correction to my 12/04 read ('credit flat'):** the junk funds were flat; the index spread was not. HY widened 7bp across every rating tier on the AI selloff day and is back over REG-T-04's 350 line (REGINALD grades). Credit followed the equity break by a little, as H4 expects; not a credit-led break. TERRY told by packet. KB ML-HEN-298.

**Today so far (NOT graded; the 16:00 ET close decides, re-pull after about 17:30 ET):** the weakness is wider than Friday's. Equal weight, small caps and banks are down with the AI names, on a second Nvidia governance headline (CBS: the FBI is examining a former Megaspeed executive under FARA, not charged; the AG says no evidence against Nvidia; Huang's one classified House Intelligence hearing is Thu 12/10), with oil and yields flat (KB ML-HEN-299, -300). **Armed for this close:** under 7,200 with RSP down ⇒ the break buckets go up; over 7,367 with SMH up ⇒ repair back toward 30. At 13:36 ET spot was 23 over 7,200 with RSP down. VIX 23.86 is inside the vol-control zone (23–24) intraday. Gamma (boot fast-pull 13:35 ET, vendor chain, NOT PUBLISHED): flip about 7,379, spot about 161 under, net negative ⇒ dealers amplify moves. Volatility surfaces are VIOLET's (12/09 NVDA implied ±6.42%; VIX9D/VIX 1.106 intraday) and Fed odds ORACLE's (+25 at 97.15, 10:25 ET).

**Forward view to Fri 12/11 (DISCRETIONARY, unscored; the 70 / 5 / 10 / 15 odds stand until the close grades the tests):** I expect a range of about 7,000 to 7,400 through CPI on 12/10, about 65%: the hike is priced, the 10-Q is due Wednesday, and the index sits under its flip and its 200-day with volatility bid. **Alternatives:** a clean 10-Q with no revenue change plus a hike as priced lifts the S&P back toward the flip and the 200-day, about 7,370 (about 20%); a 10-Q that slips or changes revenue on the Taiwan review takes it under 7,000 without credit leading (about 15%). Three closes to the 12/9 grading date: a close under 7,000 needs about −3.1% from 7,223, roughly 15–20% on VIX 24 (own normal approximation, before any governance tail); repair needs about +3.1% plus RSP over 218.59 plus HY back to 350 or under, about 5%. If today closes near 7,220 I expect the next session to move the break buckets up and repair down. **What would change my mind:** a FRED HY cell over 376 on a day RSP falls (credit-led); a VIX settle over 28; an S&P close back over 7,367 with SMH up.

## FRI 12/04 CLOSE — PAYROLLS COLD, YIELDS DOWN, AI LED THE INDEX DOWN WHILE THE AVERAGE STOCK HELD; CELL C; NO BREAK (read 19:15–19:18 ET, henry-579b)

**12/04 cells, grades and narrative** (the close table, cell C ⇒ graded view 50 / 5 / 10 / 35, payroll COLD ⇒ HEN-63 re-marked 0.55 with 0.70 scored and the venues the other way, red line not fired, marker 12/04 NOT FIRED as since graded, HEN-65 8 of 9 NO, what the day was): rotated verbatim to `STATUS_COLD.md` § ROT-12/07b.

**DISCRETIONARY re-mark (unscored; not derived from the cells; the cells left out the S&P level, which is the leg that moved): range 70 / credit-led break 5 / break without credit leading 10 / repair 15** (was 50 / 5 / 10 / 35). Why: repair now needs +2.10% in three sessions to a 12/9 close that also carries the FOMC and Nvidia's 10-Q deadline; on VIX 21.67 a three-session move that size is about 19% before the RSP and HY legs (own calc, normal approximation), so 35 is stale. A close under 7,000 needs −4.07% (about 8% on the same approximation, fatter on a governance tail), so the break buckets stay. **Alternative:** the 10-Q lands clean and early with no revenue change and the Fed hikes as priced; a +2% three-day squeeze is then plausible from a flip-level start. **What would change my mind:** a Monday close back over 7,367 (the 200-day) with SMH up ⇒ repair back toward 30; a close under 7,200 with RSP also down ⇒ the break buckets up.

**Nvidia NT 10-Q read (12/04, EDGAR, KB ML-HEN-292):** rotated verbatim to `STATUS_COLD.md` § ROT-12/07b; the 10-Q is due Wed 12/9.

**THU 12/03 CLOSE and BOOT blocks** (no 12/03 cell; KRE $67.02; 12/02 cell A ⇒ 50 / 5 / 10 / 35; boundary notes: QUBE runs its own QQQ read and never `--publish`, NYSE Arca 23x5 from Sun 12/6 21:00 ET, KREW rerun FYI): rotated verbatim to `STATUS_COLD.md` § ROT-12/04; 12/02 cell A detail § ROT-12/03b.

## WED 12/02 MIDDAY — VIEW RE-CUT WITH A RATES-LED BUCKET: 55 / 5 / 10 / 30, ⛔ odds moved to 50 / 5 / 10 / 35 at the 12/02 close, § WED 12/02 CLOSE; grading order below stays live (FRED read 11:56 ET; written 11:58 ET, Will's question)

**Grading order (written 12:07 ET 12/02; mutually exclusive and exhaustive; S&P = FRED SP500 first published, vendor close if FRED has not posted by 12/11; HY = FRED BAMLH0A0HYM2 first published for the same session):**
1. **Any close under 7,000.00 from 12/2 to 12/9 ⇒ a BREAK, and the break WINS:** a later recovery, even a 12/9 close over 7,450, does not move it out (recorded as 'break, recovered'). Classified once, at the FIRST such close, by that session's HY cell: **over 376 ⇒ credit-led (5)**; **at or under 376 ⇒ break without credit leading (10)**, labelled rates-led if that session's 10Y par close is over 5.06, equity-led otherwise. HY cell unpublished by 12/11 ⇒ break, cause UNKNOWN.
2. **No break, and the 12/9 close over 7,450.00, RSP 12/9 close over 218.59 and the 12/9 HY cell at or under 350 ⇒ REPAIR (30).** If the 12/9 HY cell is unpublished by 12/11, use the latest published cell and say so.
3. **Anything else ⇒ RANGE (55)**, including a close of exactly 7,000.00 or 7,450.00.
Why the break wins: the buckets ask whether the 7,000 floor failed and what drove it; a drop through it that bounces still happened, and it is the event a position would have paid on. ⚠️ 7,000 and 7,450 are the 11/25 range edges, not tested levels. Odds unchanged by the ordering (the break buckets were already path tests); unscored.

**Earlier blocks (WED 12/02 MORNING, TUE 12/01 CLOSE, MON 11/30 CLOSE) and older VOL, credit, release and cross-desk rows:** pointers and rows in `STATUS_COLD.md` § ROT-12/04b.

## GAMMA MAP — LAST PUBLISHED 11/19 12:17 ET (`gamma_flip.py --both --spot <vendor live> --publish`; chain asof 11/19 = 11/18 open interest)

**Last PUBLISHED map, SPX and QQQ 11/19 12:17 ET (flips 7,498 / 7,517 and 668 / 669, net gamma negative, walls as published then):** rows rotated verbatim to `STATUS_COLD.md` § ROT-12/07b.

⛔ **Since 2026-11-30 the published map is UNAVAILABLE:** `--publish` accepts only a Cboe chain and the Cboe delayed-quote request is disabled (blocked since 11/20; MAINTENANCE 2026-11-30). Vendor reads stay unpublished. **So what (12/04 19:15 ET boot fast-pull, vendor chain after the close, 14-day, NOT PUBLISHED):** spot 7,297 sits at a flip of about 7,294, net about 0 per 1%: at the crossing, not a regime (12/03 13:50 ET read the same, flip about 7,392). Compare flips, not $B, across days. The 11/19 rows remain the last PUBLISHED map. Earlier unpublished rows: `STATUS_COLD.md` § ROT-11/25.

**Levels (SPX, 12/04 vendor basis, own calc):** 200-day 7,367.26 · 50-day 7,560.99 · yellow 7,200 · orange 7,100 · red 7,037.04 (−10% from the 10/6 peak 7,818.93, WQ-609 A).

## VOL REGIME / TAPE INPUTS — THROUGH THE 12/04 CLOSE (VIX = FRED VIXCLS where posted, else Cboe VIX_History.csv, else vendor; the delayed-quote JSON is disabled in HENRY's scripts since 11/30; VIX9D and VIX3M vendor closes; VIOLET grades the broadcast)

| Session | SPX close | VIX settle | VIX9D | VIX3M | Term structure |
|---|---:|---:|---:|---:|---|
| 11/20 – 12/01 | rotated verbatim to `STATUS_COLD.md` § ROT-12/03 and § ROT-12/04b (11/20 close 6,910.39, VIX 35.89; 12/01 VIX 19.26) | | | | |
| **12/02 close (FRED SP500 and Cboe read 13:51 ET 12/03)** | **7,401.26 (−0.04%; FRED SP500 = vendor)** | **18.38 SETTLE (−4.6%; Cboe VIX_History.csv and FRED VIXCLS agree)**, high 19.93, low 18.19 | — | — | not read |
| **12/03 close (FRED SP500 and Cboe read 19:15 ET 12/04)** | **7,405.98 (+0.06%; FRED SP500 = vendor)** | **18.46 SETTLE (Cboe VIX_History.csv = FRED VIXCLS; the 18.59 vendor bar was pre-settle)**, high 21.87, low 18.06 | 17.99 | 20.31 | contango (1.10) |
| **12/04 close (vendor bars, read 19:15 ET; VIX settle from FRED VIXCLS read 12/07; FRED SP500 not posted at 13:35 ET 12/07)** | **7,297.07 (−1.47%)**, high 7,372.14, low 7,269.20 | **21.67 SETTLE (+17.4%; FRED VIXCLS = vendor bar)**, high 22.42 | 22.55 | 22.54 | contango (1.04, VIX3M/VIX) but **VIX9D over VIX: the front end bid** |

**Cascade conditions:** vol-control (VIX over 23–24) met on every settle 11/17–11/25 (28.29), not since (21.67 vendor 12/04 is under); short-term CTA (SPX under its 50-day, 7,560.99 on 12/04) met; S&P under its 200-day on every close 11/17–11/30, over on 12/01–12/03, **back under on 12/04 (7,297.07 vs 7,367.26)**; medium and long triggers have no sourced level and the dollar sizes are unsourced; GEX at the crossing (§ GAMMA MAP, unpublished). VVIX 101.44 (vendor 12/04); SKEW 155.07 [Cboe 12/03], 152.23 vendor 12/04.

## CREDIT EARLY-WARNING MONITOR — FRED THROUGH 12/04 (read 13:35 ET 12/07; 11/20 column dropped, in git history)

| Series | 11/23 | 11/24 | 11/25 | 11/27 | 11/30 | 12/01 | 12/02 | 12/03 | 12/04 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HY OAS | 363bp | 372bp | 377bp | 368bp | 360bp | 351bp | 348bp | 348bp | **355bp** |
| BB OAS | 219bp | 225bp | 228bp | 219bp | 213bp | 206bp | 204bp | 204bp | **210bp** |
| B OAS | 393bp | 405bp | 413bp | 404bp | 395bp | 386bp | 381bp | 381bp | **388bp** |
| CCC OAS | 1,387bp | 1,405bp | 1,417bp | 1,409bp | 1,371bp | 1,353bp | 1,346bp | 1,350bp | **1,358bp** |
| CCC−BB | 1,168bp | 1,180bp | 1,189bp | 1,190bp | 1,158bp | 1,147bp | 1,142bp | 1,146bp | **1,148bp** |

**12/04 cell (first published, read 13:35 ET 12/07): HY 355 (+7), every tier wider (BB +6, B +7, CCC +8) on the AI selloff day, while the junk funds were flat (HYG +0.03%, JNK −0.01%, vendor; neither went ex) and LQD rose 0.26% with yields: my 12/04 'credit flat' held for the funds, not the index spread (KB ML-HEN-298). Back over REG-T-04's 350 line (REGINALD grades). 12/07 intraday HYG −0.20% (vendor 13:36 ET, not a close).** Older notes (12/02 back to 11/25, D:L1272, REG-T-04): § ROT-12/04b. H4: a quiet credit tape is no all-clear.

## RELEASES SINCE 11/2

| Release | Actual | Consensus | Prior | Market reaction | Read |
|---|---:|---:|---:|---|---|
| Payrolls Nov (BLS 12/04 08:30 ET; API series read by HENRY 19:16 ET, release PDF read by LABOR) | **−6K**; U-3 4.0% (participation 61.8); AHE +0.21% m/m ($38.10), +3.0% y/y | about +86K to +92K (secondary) | Oct revised +144K (was +165K), Sep +3K (was +60K): −78K; 3-month average 47K | 10Y par 5.08 → 5.01, 2Y 4.86 → 4.79; S&P −0.95% by 09:53 (WALTER 001), −1.47% at the close on the AI selloff | **COLD by PREREG §1 ⇒ HEN-63 0.70 → 0.55 (re-mark)**; venues moved toward the hike instead (ORACLE: +25 at 96); LABOR grades the labor card (KB ML-HEN-291) |
| UMich Dec prelim (12/04 10:00 ET, WALTER 007) | sentiment 55.7; 1-year inflation 3.5%, long-run 3.2% | | 51.5; 3.7%, 3.3% | | CARL's read; 60%+ expect higher rates, a fourth month |

Older release rows (ISM Services Nov, PCE Oct, October CPI and PPI, payrolls Oct, earlier): `STATUS_COLD.md` § ROT-12/04b and the sections it names.

## THESIS / INVALIDATION TRIAD

| Axis | Current judgment |
|---|---|
| Cyclical | Inflation pressure persists: October core CPI +0.3% (third straight), PPI final demand +0.3% m/m, core PCE +0.29% m/m and 3.3% y/y [BLS 11/10, 11/13; BEA 11/25]; ISM prices 70.2 manufacturing [Nov], 68.5 services [Nov]. **Labor is softening through hiring: November payrolls −6K, Sep and Oct revised −78K, three-month average 47K; U-3 4.0% on lower participation; AHE +0.2% m/m, 3.0% y/y [BLS 12/04, LABOR read the release].** Inflation now carries the hike case alone; the Fed market did not flinch (ORACLE 12/04 13:45 ET: Polymarket +25bp 96.0; Kalshi above 4.00 98 at 18:39Z; ORACLE owns the figure, WQ-671 A). Treasury par 12/04: 2Y 4.79, 10Y 5.01, 30Y 5.37. FOMC minutes 11/18: 'almost all' see further hikes likely (KB ML-HEN-234). Earlier cell: § ROT-12/04d. |
| AI-capex | HEN-36 mechanism RESOLVED-CONFIRMED; class-wide de-rate expression FALSIFIED (VULCAN owns the capex grade; composite **16/25** since 12/04, S2 2 → 3). Repeated pattern since 10/29: chips and AI names sold without a capex cut (10/29–10/30, 11/4–11/5), each time with equal weight holding better. **12/04 adds a governance event:** Nvidia's NT 10-Q (material weaknesses, prior control conclusions withdrawn, no restatement, 10-Q by 12/9) and the OpenAI revenue-stall report (WSJ, relayed); SMH −6.05%, NVDA −7.81% vs RSP −0.07% (vendor). History: `STATUS_COLD.md` § ROT-12/04c. |
| Structural credit | Tail stress persists, easing stalled (CCC 1,358bp RED, CCC−BB 1,148 [FRED 12/04]); broad HY **355bp [FRED 12/04, +7 on the AI selloff day]**, YELLOW, 22 under the 2026 high 377 [11/25] (323, 334, 343, 347, 352, 376, 363, 372, 377, 368, 360, 351, 348, 348, 355); CCC 1,417 [11/25]; **REG-T-04 FIRED on 11/23 (REGINALD grades)**; HY +97bp from 266 [9/21] while equal-weight equities are flat over the same window (`research/2026-11-24_credit-equity-read/READ.md`); **LIQUID's above-320 three-day rule MET 11/17, the whole ladder wider (SIG-W-20261118-010)**; funding not confirmed (LIQUID). Not AI-led on the rated CCC tier (DEWEY 10/23). H4 as amended 11/20 (`2beee94614`): credit does not reliably lead the equity break; a quiet credit tape is no all-clear. |

**Standing Will rule (8/10):** VIX < 15 AND HY < 260 on the SAME session, five consecutive; non-latching. **Joint count 0** (HY 355 [FRED 12/04] > 260; VIX 21.67 [FRED VIXCLS 12/04] > 15).

## ACTIVE THRESHOLDS — ALL STANDING LEVELS UNCHANGED

| Metric | Current [source date] | Yellow / Orange / Red | State |
|---|---|---|---|
| ISM manufacturing PMI | **55.4 [ISM Nov, 12/01, read by ISHM at the issuer]**; 55.5 [Oct] | <50 / <48 / <47 | NOT FIRED. **The <47 trigger is ISHM's since 2026-10-23 (WQ-507 A)** |
| ISM manufacturing employment | **54.2 [ISM Nov]**; 52.4 [Oct] | <47 / <45 / <43 | NOT FIRED |
| ISM manufacturing prices | **70.2 [ISM Nov]**; 75.2 [Oct] | >60 / >70 / >75 | **ORANGE observation (0.2 over 70, 4.8 under 75); October's RED observation clears.** Graded by HENRY 12/01 on ISHM's issuer read (packet 2026-12-01); an observation band, no signal row |
| PPI FD m/m | **+0.3% [BLS Oct, 11/13, index data; release text 403]**; Sep revised +1.4% (first print +1.3% [10/15]) | >0.4 / >0.5 / >0.6 | **NOT FIRED: HEN-58 RESOLVED NONE 11/13** (0.1 under the yellow line); next print December |
| Core PCE m/m | **+0.3% [BEA Oct, 11/25] (unrounded +0.2925%)**; Sep revised +0.325% | >0.3 hot | NOT FIRED (0.0075 under on the unrounded figure); next print 12/23 |
| VIX | **21.67 [FRED VIXCLS 12/04, settle, +17.4%]**; 23.86 [vendor 13:36 ET 12/07, not a close]; 18.46 [Cboe history and FRED VIXCLS 12/03, settle]; 18.38 [12/02]; 19.26 [12/01]; 21.96 [11/30]; 23.81 [11/27]; 28.29 [FRED 11/25] | >23 / >28 / >30 sustained | **Under yellow on the 12/04 settle (1.33 under 23)**; over 23 intraday 12/07 (not graded before the settle), 12/03 (4.54 under), 12/02, 12/01, 11/30; YELLOW on 11/27; ORANGE on 11/25. RED on one close (11/20), not sustained. VIOLET owns the broadcast |
| SPX | **7,297.07 [vendor close 12/04, −1.47%; FRED not posted at 13:35 ET 12/07]**; 7,223.48 [vendor 13:36 ET 12/07, not a close]; 7,405.98 [FRED SP500 12/03]; 7,401.26 [FRED 12/02] | <7,200 / <7,100 / **−10% from cycle peak** (7,037.04 at the FRED 7,818.93 close of 10/6; recomputes at a new peak; WQ-609 A, Will 11/5) | **Yellow clear on the 12/04 close** (97.07 over 7,200); orange and red NOT FIRED (197.07 and 260.03 over). **Back under the 200-day on 12/04 (70.19 under 7,367.26)** after closes over it 12/01–12/03. Red fired on the 11/20 close (SIG-W-20261121-004). HEN-65: NO on 8 of 9 FRED sessions, the 12/04 FRED cell not posted; settles from 12/08 on the vendor close if FRED stays unposted (§ MON 12/07 MIDDAY). Walls: none published since 11/19 12:17 ET |
| KRE | **$66.77 [vendor close 12/04, −0.37%, read 19:15 ET; low 66.42]**; $67.02 [12/03]; $68.45 [12/02] | <$65 / <$62 / <$60 (closes; `registry/KRE_BANDS.tsv`) | **NOT FIRED on the 12/04 close (1.77 over yellow)**; 1.42 over at the 12/04 low |
| 10Y | **5.01% [Treasury par 12/04, −7bp on the payroll miss]**; 5.08% [12/03]; 5.07% [12/02] | >4.5 / >4.8 / >5.0 | **RED at the 12/04 close by 1bp (RED since 12/01)**. Not new: FRED DGS10 closed over 5.0 on 30 sessions since 9/16 (query 10:32 ET 12/01); no HENRY signal row (LIQUID link) |
| 2Y / 30Y | **4.79% / 5.37% [Treasury par 12/04]**; 4.86% / 5.42% [12/03] | >4.25 / >4.40 / >4.60 · >5.0 / >5.25 / >5.50 | **2Y RED (19bp over 4.60).** **30Y ORANGE (12bp over 5.25, 13 under 5.50)**; 20Y 5.42% [12/04] |
| HY OAS | **355bp [FRED 12/04, first published; BB 210, B 388]** (read 13:35 ET 12/07); 348 [12/03]; 348 [12/02]; 351 [12/01]; 377 [11/25] | >320 / >400 / >500 | **YELLOW** (35 over 320, 45 under 400; 5bp over REG-T-04's 350 line, REGINALD grades); **2026 high 377 [11/25]**; **REG-T-04 (over 350 ×3) FIRED 11/23**; LIQUID and REGINALD grade the HY rows |
| CCC OAS | **1,358bp [FRED 12/04], CCC−BB 1,148**; 1,350 [12/03]; 1,346 [12/02] | >900 / >1000 / >1100 | RED |
| USD/JPY | 160.93 [vendor live 19:15 ET 12/04, not a close]; about 160.715 [SAM, 12/1 session close] | absolute daily change ≥2%, SAM's call | Not graded here: SAM owns the call and the session closes; BoJ 12/18; prior row § ROT-12/04b |
| SKEW | **155.07 [Cboe SKEW_History.csv 12/03]**; 152.80 [12/02]; 152.58 [12/01]; 152.23 [vendor 12/04] | >145 / >150 / >160 | **ORANGE 12/01–12/03 and on the 12/04 vendor read.** A price-shape observation, not 'protection buying' (MEMORY 12/02); VIOLET broadcasts. Prior row § ROT-12/04c |
| VIX kill leg | 21.67 [FRED VIXCLS 12/04]; 18.46 [Cboe and VIXCLS 12/03] | <17 / <16 / <15 one session | NOT FIRED (1.46 over 17 on 12/03) |
| HY kill observable | 355bp [FRED 12/04] | <290 / <270 / <260 ×5 | NOT FIRED |

## CROSS-DESK / CATALYST STACK / GAPS

- **US–China trade clocks (January 9–11, 2027 cluster; ZHAO grades), Section 301 excess-capacity comments 2027-01-05, diesel and refining (BRENT):** rows rotated verbatim to `STATUS_COLD.md` § ROT-12/04b; the dates stay live.
- **Still open:** breadth rerun not run; MARKET_DATA Brent, gas and USD/JPY cells blank (BRENT, SAM own); `PUBLISHED.tsv` last rows 11/19 12:17 ET and no further publication possible until a permitted chain source exists.
- **Session logs 12/01–12/03** (12/01 morning and close, 12/02 boot and close, 12/03 boot and evening): rotated verbatim to `STATUS_COLD.md` § ROT-12/04.
- **Monday midday 12/07 (henry-36de, PROME wake on D:L1227 from prome-01, context 36de6670, desktop; Claude Code, Opus 5.5):** FRED 12/04 cells read at FRED 13:35 ET (HY 355, VIXCLS 21.67; SP500 not posted); broadening marker 12/04 NOT FIRED; HEN-65 grading date 12/07 → 12/08 (FRED cell unposted, every posted cell NO); WALTER lane 5 → 0 (Gulf weekend, Nvidia FARA report and its hearing correction, small items); general inbox 0; corrections COR-20261205-08 and COR-20261207-05 receipted NO-OP, check rc 0; KB ML-HEN-298 to -300; KRE_BANDS.tsv levels unchanged (stands for the D:L1452 rebuild); packet to TERRY (my 12/04 'credit flat' corrected). Friday's line: § ROT-12/07 in `STATUS_COLD.md`.
- **Next:** (1) **Mon 12/7 close (16:00 ET; re-pull after about 17:30 ET; vendor vs official close because of Arca 23x5, DOCKET L1419):** S&P vs 7,200 with RSP's direction (break buckets up if under with RSP down) and vs the 200-day 7,367 with SMH (repair toward 30); KRE vs $65; VIX settle vs 23 (FRED VIXCLS or Cboe after 16:30 ET); write the 12/07 MARKET_DATA row and carry in its note the 12/04 SETTLED cells (HY 355, CCC 1,358, VIX 21.67). (2) **HEN-65:** FRED SP500 12/04 when posted ⇒ RESOLVED-MISS (Brier 0.16); from Tue 12/08 the vendor close 7,297.07 settles it if FRED is still unposted; PROME re-dates D:L1227 to 12/08. (3) FRED HY 12/07 (about 12/08) for the marker if RSP falls today. (4) **Wed 12/9: FOMC 14:00 ET (HEN-63, 0.70 scored, re-marked 0.55) and the 12/02 grading order (graded view 50 / 5 / 10 / 35, DISCRETIONARY 70 / 5 / 10 / 15); Nvidia 10-Q due the same day (DEWEY REQ-002 threads test there; VULCAN owns the grade)**; Thu 12/10 CPI and Huang's classified House Intelligence hearing; PPI 12/15; PCE November 12/23; HEN-61 12/31; MOFCOM No. 59 2027-01-27; D:L823 2027-02-18. (5) `credit_monitor.py` price-only fund proxy: **repair PENDING (Will 12/02)** until it reproduces HYG 11/30 → 12/01 +0.02% market (76.62 → 76.24 plus $0.395001) and LQD −0.66% (plus $0.439215). (6) ECON_CALENDAR rebuild before 12/21 (ADP and January payrolls dates); DAEDALUS K38–K52; registering the broadening letter (enumerate the middle band).
- **Runtime (12/07, desktop, session henry-36de):** Claude Code, Opus 5.5 (`claude-opus-5-5`), spawned by PROME (prome-01) from `PROME/`; instruction files read with `boot_read.py` to eof; SendMessage deferred, loadable. Working: vendor quotes and bars; FRED CSV and series page; vendor option chain for the boot gamma fast-pull. Not contacted this session: Cboe `VIX_History.csv` (Cloudflare page 12/05, treated as a possible stop under WQ-847 B; FRED VIXCLS used). Disabled in code: Cboe delayed-quote JSON. Blocked: cmegroup.com. Not used: Quartr. 12/05 line: git history of this file.
