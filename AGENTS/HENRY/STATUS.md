# HENRY STATUS

**Last owner update:** 2026-12-07 17:29 ET (`date`), session henry-36de2 (PROME close-read wake, D:L1227 follow-up, desktop): **12/07 close graded: S&P 7,222.54 (−1.02%), neither test fired (22.54 over 7,200 with RSP down; 144.46 under 7,367 with SMH −3.96%); KRE $65.72, no band fired; VIX 23.26 PROVISIONAL settle; FRED SP500 12/04 still NOT POSTED (page updated 12/07 3:39 PM CST, latest 12/03), so HEN-65 stays for 12/08; DISCRETIONARY 12/9 odds 70 / 5 / 10 / 15 → 80 / 5 / 10 / 5 (repair down, break unchanged); no level or registered odds moved.** Before it: 13:39 ET, henry-36de (§ MON 12/07 MIDDAY). Earlier: `git log -p -- AGENTS/HENRY/STATUS.md`.

## MON 12/07 CLOSE — AT THE 7,200 LINE, NOT THROUGH IT; THE AVERAGE STOCK JOINED THE AI SELLING; NEITHER TEST FIRED (read 17:27–17:29 ET, henry-36de2)

| Leg (12/07 regular session) | Value [source, read time] | Test | Result |
|---|---|---|---|
| S&P 500 close | **7,222.54 (−1.02%)** [vendor ^GSPC daily bar = its 16:00 one-minute bar, 17:27 ET]; low 7,200.67, high 7,265.63. Official close: FRED SP500 12/07 not posted (posts after 12/04's) | under 7,200 with RSP down ⇒ break buckets up | **NOT MET** (22.54 over; the low held by 0.67) |
| RSP close | **217.78 (−0.91%)** [vendor, 17:27 ET] | leg of test 1 | met (down) |
| S&P vs 200-day | 7,222.54 vs the test line 7,367 (200-day 7,368.83 on the 12/07 vendor basis, own calc) | over 7,367 with SMH up ⇒ repair toward 30 | **NOT MET** (144.46 under; SMH 423.32, −3.96%) |
| KRE close | **$65.72 (−1.57%)** [vendor daily bar 17:27 ET]; last session one-minute bar 65.66 (the Nasdaq 16:00 print REGINALD cites); low 65.555 | `registry/KRE_BANDS.tsv` < $65 / $62 / $60 | **NOT FIRED** (0.72 over yellow; 0.66 over on 65.66; 0.555 over at the low). Official Arca closing-auction price not read at the exchange; both bases clear the line |
| VIX settle | **23.26 PROVISIONAL** [vendor ^VIX daily bar = its 16:15 one-minute bar, 17:27 ET]; high 24.71. PROME's 16:17 ET read 23.46 (pre-settle tick per LESSONS [Data] VIX settle; not proven either way). FRED VIXCLS 12/07 posts 12/08 | over 28 ⇒ mind-changer | **NOT MET** (4.74 under 28 on either figure); over yellow 23 on either figure |
| Others (vendor 17:27 ET) | QQQ 644.16 (−1.57%), NVDA 130.87 (−5.72%), CRWV 45.23 (−5.65%), IWM 271.44 (−1.58%), HYG 76.16 (−0.25%), JNK −0.25%, LQD −0.03%, VIX9D 25.38, VIX3M 23.80, VVIX 105.57; 10Y par **5.01** (2Y 4.79, 20Y 5.41, 30Y 5.37) [Treasury CSV 12/07] | — | yields flat, oil not leading |

**What the day was:** a second AI-governance day (Nvidia FARA report, KB ML-HEN-299) in which the average stock joined: RSP −0.91% against −0.07% on 12/04, IWM −1.58%, KRE −1.57%, while the 10Y par held 5.01 and the junk funds slipped 0.25%. So the selling widened beyond AI names, but not on rates and not credit-led on the fund tape. The index closed at the yellow line with the low 0.67 over it. VIX settled (provisionally) over 23 with VIX9D over VIX: the front end is bid into FOMC, the 10-Q and CPI. Credit's index cell for 12/07 posts 12/08. **Peers, their figures dated 12/07:** KREW re-anchored its KRE odds to v5 (under $65 70%, under $60 15%, back at or over $68.32 45%; `AGENTS/KREW/THESIS.md`) and logged a 13.0M-share redemption from KRE on 12/04 (OBS-KRW-099); REGINALD's bank-preferred basket window ended 12/07 at −1.70%, not past its −2.00% line.

**Mind-changers (as written at midday):** FRED HY over 376 on a day RSP falls: **NOT YET OBSERVABLE** for 12/07 (RSP fell; the FRED cell posts 12/08; 12/04 was 355). VIX settle over 28: **NOT MET**. S&P close over 7,367 with SMH up: **NOT MET**.

**DISCRETIONARY odds to the 12/9 grading order (unscored; supersede 70 / 5 / 10 / 15): range 80 / credit-led break 5 / break without credit leading 10 / repair 5.** Why: two closes remain (12/08, 12/09). A close under 7,000 needs −3.08%; on VIX 23.26 the normal approximation gives 7.1% for either close (own Monte Carlo, 12/07 17:29 ET), against about 8% on 12/04 when I set the break buckets at 15, so with the same governance-tail uplift they stay 15. ⚠️ **This overrides my midday expectation that a close near 7,220 would move the break buckets up:** that sentence ignored that the close itself used one of three sessions without breaking. Repair needs +3.15% to over 7,450 (6.7% on the same approximation) plus RSP over 218.59 plus the 12/9 HY cell at or under 350 (from 355 and likely wider on 12/07), so 15 → 5. **Alternative:** a clean, early 10-Q and a hike as priced give a two-day squeeze; that is the 5.

**Forward view to Fri 12/11 (DISCRETIONARY, unscored; supersedes midday 65 / 20 / 15):** any close under 7,000 by 12/11 **about 25%**; no such close and a 12/11 close over the 200-day 7,367 **about 20%**; otherwise a range **about 55%**. The normal approximation over four closes gives 18.7% and 24.9%; I add tail to the break for the event cluster (FOMC and the 10-Q 12/9, CPI and Huang's hearing 12/10) and shade the recovery for negative gamma and weak chips. ⚠️ My midday 15% for under 7,000 was below my own arithmetic (five closes then, about 22% on that approximation); part of the 15 → 25 is correcting that. **What would change my mind:** a FRED HY cell over 376 on an RSP-down day (credit-led bucket up); a VIX settle over 28 (break up); an S&P close over 7,367 with SMH up (recovery up); a close under 7,200 with RSP down (break up).

## MON 12/07 MIDDAY (henry-36de, read 13:35–13:36 ET) — rotated verbatim to `STATUS_COLD.md` § ROT-12/07d

Still live from it: **FRED 12/04 HY 355 (+7, every tier wider), VIX 12/04 settle 21.67 [FRED VIXCLS], broadening marker 12/04 NOT FIRED; my 12/04 'credit flat' held for the funds, not the spread (KB ML-HEN-298, TERRY told).** HEN-65 grading date 12/08 (§ ACTIVE THRESHOLDS SPX row).

## FRI 12/04 CLOSE — PAYROLLS COLD, YIELDS DOWN, AI LED THE INDEX DOWN WHILE THE AVERAGE STOCK HELD; CELL C; NO BREAK (read 19:15–19:18 ET, henry-579b)

**12/04 close detail, the Nvidia NT 10-Q read and the THU 12/03 blocks:** their pointer lines rotated verbatim to `STATUS_COLD.md` § ROT-12/07g, which names where each body lives (§ ROT-12/07b, § ROT-12/04, § ROT-12/03b). 12/04 cell C ⇒ graded view 50 / 5 / 10 / 35; the 10-Q is due Wed 12/9.

**DISCRETIONARY re-mark 70 / 5 / 10 / 15 (12/04) and its mind-changers:** superseded by § MON 12/07 CLOSE (80 / 5 / 10 / 5); rotated verbatim to `STATUS_COLD.md` § ROT-12/07c.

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

**12/04 cell:** HY 355 (+7), every tier wider on the AI selloff day while the junk funds were flat; back over REG-T-04's 350 line (REGINALD grades). 12/07 cell posts 12/08 (HYG −0.25%, JNK −0.25% vendor 12/07). Full note rotated verbatim to `STATUS_COLD.md` § ROT-12/07f. H4: a quiet credit tape is no all-clear.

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

**Standing Will rule (8/10):** VIX < 15 AND HY < 260 on the SAME session, five consecutive; non-latching. **Joint count 0** (HY 355 [FRED 12/04] > 260; VIX 23.26 [vendor 12/07, provisional] and 21.67 [FRED VIXCLS 12/04] > 15).

## ACTIVE THRESHOLDS — ALL STANDING LEVELS UNCHANGED

| Metric | Current [source date] | Yellow / Orange / Red | State |
|---|---|---|---|
| ISM manufacturing PMI | **55.4 [ISM Nov, 12/01, read by ISHM at the issuer]**; 55.5 [Oct] | <50 / <48 / <47 | NOT FIRED. **The <47 trigger is ISHM's since 2026-10-23 (WQ-507 A)** |
| ISM manufacturing employment | **54.2 [ISM Nov]**; 52.4 [Oct] | <47 / <45 / <43 | NOT FIRED |
| ISM manufacturing prices | **70.2 [ISM Nov]**; 75.2 [Oct] | >60 / >70 / >75 | **ORANGE observation (0.2 over 70, 4.8 under 75); October's RED observation clears.** Graded by HENRY 12/01 on ISHM's issuer read (packet 2026-12-01); an observation band, no signal row |
| PPI FD m/m | **+0.3% [BLS Oct, 11/13, index data; release text 403]**; Sep revised +1.4% (first print +1.3% [10/15]) | >0.4 / >0.5 / >0.6 | **NOT FIRED: HEN-58 RESOLVED NONE 11/13** (0.1 under the yellow line); next print December |
| Core PCE m/m | **+0.3% [BEA Oct, 11/25] (unrounded +0.2925%)**; Sep revised +0.325% | >0.3 hot | NOT FIRED (0.0075 under on the unrounded figure); next print 12/23 |
| VIX | **23.26 PROVISIONAL settle [vendor ^VIX 16:15 bar = daily bar, read 17:27 ET 12/07; FRED VIXCLS posts 12/08; PROME's 16:17 ET read 23.46]**; 21.67 [FRED VIXCLS 12/04, settle]; 18.46 [Cboe history and FRED VIXCLS 12/03, settle]; 18.38 [12/02]; 19.26 [12/01]; 21.96 [11/30]; 23.81 [11/27]; 28.29 [FRED 11/25] | >23 / >28 / >30 sustained | **YELLOW on the 12/07 provisional settle (0.26 over 23; 0.46 over on 23.46), 4.74 under 28**; under yellow on the 12/04 settle (1.33 under 23), 12/03, 12/02, 12/01, 11/30; YELLOW on 11/27; ORANGE on 11/25. RED on one close (11/20), not sustained. VIOLET owns the broadcast |
| SPX | **7,222.54 [vendor close 12/07, −1.02%, read 17:27 ET; low 7,200.67; FRED SP500 12/07 not posted]**; 7,297.07 [vendor close 12/04; FRED 12/04 not posted at 17:27 ET 12/07, series page updated 12/07 3:39 PM CST with latest 12/03]; 7,405.98 [FRED SP500 12/03]; 7,401.26 [FRED 12/02] | <7,200 / <7,100 / **−10% from cycle peak** (7,037.04 at the FRED 7,818.93 close of 10/6; recomputes at a new peak; WQ-609 A, Will 11/5) | **Yellow NOT FIRED on the 12/07 close (22.54 over 7,200; the low held by 0.67)**; orange and red NOT FIRED (122.54 and 185.50 over). **Under the 200-day on 12/04 and 12/07 (146.29 under 7,368.83 on 12/07)** after closes over it 12/01–12/03. Red fired on the 11/20 close (SIG-W-20261121-004). HEN-65: NO on 8 of 9 FRED sessions, the 12/04 FRED cell not posted; settles 12/08 (FRED cell, or the vendor close 7,297.07 if FRED stays unposted). Walls: none published since 11/19 12:17 ET |
| KRE | **$65.72 [vendor close 12/07, −1.57%, read 17:27 ET; last session one-minute bar 65.66; low 65.555]**; $66.77 [12/04]; $67.02 [12/03] | <$65 / <$62 / <$60 (closes; `registry/KRE_BANDS.tsv`) | **NOT FIRED on the 12/07 close (0.72 over yellow; 0.66 over on 65.66)**; 0.555 over at the 12/07 low. Official Arca closing-auction price not read at the exchange |
| 10Y | **5.01% [Treasury par 12/07, flat]**; 5.01% [12/04]; 5.08% [12/03] | >4.5 / >4.8 / >5.0 | **RED at the 12/07 close by 1bp (RED since 12/01)**. Not new: FRED DGS10 closed over 5.0 on 30 sessions since 9/16 (query 10:32 ET 12/01); no HENRY signal row (LIQUID link) |
| 2Y / 30Y | **4.79% / 5.37% [Treasury par 12/07, both flat]**; 4.79% / 5.37% [12/04] | >4.25 / >4.40 / >4.60 · >5.0 / >5.25 / >5.50 | **2Y RED (19bp over 4.60).** **30Y ORANGE (12bp over 5.25, 13 under 5.50)**; 20Y 5.41% [12/07] |
| HY OAS | **355bp [FRED 12/04, first published; BB 210, B 388]** (read 13:35 ET 12/07); 348 [12/03]; 348 [12/02]; 351 [12/01]; 377 [11/25] | >320 / >400 / >500 | **YELLOW** (35 over 320, 45 under 400; 5bp over REG-T-04's 350 line, REGINALD grades); **2026 high 377 [11/25]**; **REG-T-04 (over 350 ×3) FIRED 11/23**; LIQUID and REGINALD grade the HY rows |
| CCC OAS | **1,358bp [FRED 12/04], CCC−BB 1,148**; 1,350 [12/03]; 1,346 [12/02] | >900 / >1000 / >1100 | RED |
| USD/JPY | 160.93 [vendor live 19:15 ET 12/04, not a close]; about 160.715 [SAM, 12/1 session close] | absolute daily change ≥2%, SAM's call | Not graded here: SAM owns the call and the session closes; BoJ 12/18; prior row § ROT-12/04b |
| SKEW | **155.07 [Cboe SKEW_History.csv 12/03]**; 152.80 [12/02]; 152.58 [12/01]; 152.23 [vendor 12/04] | >145 / >150 / >160 | **ORANGE 12/01–12/03 and on the 12/04 vendor read.** A price-shape observation, not 'protection buying' (MEMORY 12/02); VIOLET broadcasts. Prior row § ROT-12/04c |
| VIX kill leg | 23.26 [vendor 12/07, provisional]; 21.67 [FRED VIXCLS 12/04]; 18.46 [Cboe and VIXCLS 12/03] | <17 / <16 / <15 one session | NOT FIRED (1.46 over 17 on 12/03) |
| HY kill observable | 355bp [FRED 12/04] | <290 / <270 / <260 ×5 | NOT FIRED |

## CROSS-DESK / CATALYST STACK / GAPS

- **US–China trade clocks (January 9–11, 2027 cluster; ZHAO grades), Section 301 excess-capacity comments 2027-01-05, diesel and refining (BRENT):** rows rotated verbatim to `STATUS_COLD.md` § ROT-12/04b; the dates stay live.
- **Still open:** breadth rerun not run; MARKET_DATA Brent, gas and USD/JPY cells blank (BRENT, SAM own); `PUBLISHED.tsv` last rows 11/19 12:17 ET and no further publication possible until a permitted chain source exists.
- **Session logs 12/01–12/03** (12/01 morning and close, 12/02 boot and close, 12/03 boot and evening): rotated verbatim to `STATUS_COLD.md` § ROT-12/04.
- **Monday close read 12/07 (henry-36de2, PROME close-read wake from prome-01, context 36de6670, desktop; Claude Code, Opus 5.5):** close graded 17:27–17:29 ET (§ MON 12/07 CLOSE): neither test fired, KRE no band, VIX 23.26 provisional; FRED SP500 12/04 still not posted (HEN-65 stays 12/08); 12/07 MARKET_DATA row written; DISCRETIONARY odds 80 / 5 / 10 / 5; inbox 0 + 0 before and after; corrections check rc 0; KB ML-HEN-301; packet to TERRY.
- **Next:** (1) **Tue 12/08:** HEN-65 settles (FRED SP500 12/04 cell, or the vendor close 7,297.07 if still unposted) ⇒ RESOLVED-MISS, Brier 0.16; FRED HY 12/07 cell for the broadening marker (RSP fell 12/07: over 376 fires it); FRED VIXCLS 12/07 settles the 23.26 provisional; FRED SP500 12/07 confirms 7,222.54; the 12/08 close vs 7,200 with RSP. (2) **Wed 12/9: FOMC 14:00 ET (HEN-63, 0.70 scored, re-marked 0.55) and the 12/02 grading order (graded view 50 / 5 / 10 / 35 from cell A; DISCRETIONARY 80 / 5 / 10 / 5 since the 12/07 close); Nvidia 10-Q due the same day (DEWEY REQ-002 threads test there; VULCAN owns the grade)**; Thu 12/10 CPI and Huang's classified House Intelligence hearing; PPI 12/15; PCE November 12/23; HEN-61 12/31; MOFCOM No. 59 2027-01-27; D:L823 2027-02-18. (3) `credit_monitor.py` price-only fund proxy: **repair PENDING (Will 12/02)** until it reproduces HYG 11/30 → 12/01 +0.02% market (76.62 → 76.24 plus $0.395001) and LQD −0.66% (plus $0.439215). (4) ECON_CALENDAR rebuild before 12/21 (ADP and January payrolls dates); DAEDALUS K38–K52; registering the broadening letter (enumerate the middle band).
- **Runtime (12/07 17:27 ET, desktop, session henry-36de2):** Claude Code, Opus 5.5 (`claude-opus-5-5`), spawned by PROME (prome-01) from `PROME/`; instruction files read with `boot_read.py` to eof; SendMessage and WebSearch loaded. Working: vendor bars and one-minute bars; FRED CSV and series page; Treasury par CSV. Not contacted: Cboe `VIX_History.csv` (possible stop, 12/05). Blocked: cmegroup.com. Not used: Quartr. Midday line: § ROT-12/07e.
