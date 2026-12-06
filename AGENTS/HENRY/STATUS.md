# HENRY STATUS

**Last owner update:** 2026-12-05 21:42 ET (`date`), session henry-sat1205 (PROME Saturday catch-up, desktop): **no new print in any HENRY instrument since the 12/04 write (markets shut; FRED 12/04 cells not posted at 21:40 ET); HEN-65 stays PENDING; WALTER lane 5 drained; no level, odds or prediction moved.** Before it: 2026-12-04 19:2x ET, henry-579b (§ FRI 12/04 CLOSE). Earlier: `git log -p -- AGENTS/HENRY/STATUS.md`.

## SAT 12/05 CATCH-UP — NOTHING OF MINE PRINTED; WEEKEND GULF NEWS IS THE MONDAY RISK (read 21:40–21:42 ET, henry-sat1205)

| Check (read 21:40–21:42 ET 12/05) | Result |
|---|---|
| FRED SP500 / BAMLH0A0HYM2 / VIXCLS / DGS10 | **all end at 12/03** (7,405.98 · 3.48 · 18.46 · 5.08); the 12/04 cells are not posted ⇒ HEN-65, broadening-marker leg 2 and the VIX 12/04 settle stay PENDING |
| Cboe VIX_History.csv | **returned a Cloudflare HTML page, not the CSV** (one request, 21:40 ET); treated as a possible stop under WQ-847 B, not re-contacted; FRED VIXCLS is the settle source on Monday |
| Vendor 12/04 bars (fetch.py 21:41 ET) | unchanged from the 12/04 write: S&P 7,297.07, RSP 219.78, KRE 66.77, VIX 21.67 (bar), QQQ 654.41, SMH 440.79, NVDA 138.81, HYG 76.35, JNK 91.53, LQD 103.24 |
| Nvidia at EDGAR (submissions JSON 21:41 ET) | **no 10-Q yet**; last filings the NT 10-Q (0001045810-26-000095) and a Form 4, both 12/4; due by Wed 12/9 |

**Weekend news (WALTER 001, 006; FALCON, BRENT and VIOLET own the grades):** a US F-16 lost near Hormuz on 12/4 (cause under investigation; Iran's standing account is friendly fire, Mehr withdrew its shoot-down claim), four UKMTO tanker reports off Fujairah and Dibba on 12/4–12/5, and the IRGC repeating that no country's oil leaves while the US blockade stands. **So what for my tape:** it reaches stocks through Brent at the Sunday 18:00 ET futures open. **Forward view (DISCRETIONARY, unscored):** odds stay 70 / 5 / 10 / 15. Friday's Brent bar fell 1.41% after the first tanker report, and the Treasury bid was already there (10Y 5.01), so I expect a modest risk-off open, not a break. **Alternative:** Brent gaps +5% or more on Sunday and the S&P opens under 7,200 with RSP also down; then the break buckets go up at Monday's close test. **What would change my mind:** the Monday close tests in § FRI 12/04 (over 7,367 ⇒ repair toward 30; under 7,200 with RSP down ⇒ break buckets up). KB ML-HEN-294 to -297.

## FRI 12/04 CLOSE — PAYROLLS COLD, YIELDS DOWN, AI LED THE INDEX DOWN WHILE THE AVERAGE STOCK HELD; CELL C; NO BREAK (read 19:15–19:18 ET, henry-579b)

| Item | 12/04 close [source] | Against the line |
|---|---|---|
| S&P 500 | **7,297.07 (−1.47%)** [vendor daily bar, read 19:15 ET; FRED SP500 12/04 not posted at 19:15 ET]; 12/03 **7,405.98** [FRED SP500, = vendor] | no break (297.07 over 7,000.00, −4.07% away); 152.93 under the 7,450 repair line (+2.10% away); **back under its 200-day 7,367.26 (own calc, vendor closes; 70.19 under)**; yellow 7,200 clear by 97.07 |
| RSP | **219.78 (−0.07%)** vs 219.94 | cell leg **FLAT**; 1.19 over the 218.59 repair line |
| 10Y | **5.01% Treasury par 12/04 (−7bp)**; 2Y 4.79 (−7), 20Y 5.42, 30Y 5.37 [current-month CSV, read 19:15 ET] | cell leg **NOT CLEAR** (≤ 5.11); still RED (1bp over 5.0) |
| HY OAS | **348bp [FRED 12/03]** (BB 204, B 381, CCC 1,350, CCC−BB 1,146); 12/04 cell posts about Mon 12/07 | 2 under 350; HYG +0.03%, JNK −0.01%, LQD +0.26% on 12/04 [vendor] |
| VIX | **21.67 (+17.4%) vendor bar; settle PENDING** (Cboe history ends 12/03); **12/03 settle 18.46** [Cboe = FRED VIXCLS; the 18.59 vendor bar was not the settle] | under yellow 23 by 1.33 on the vendor bar |
| Leaders down [vendor closes] | SMH −6.05%, NVDA −7.81% ($138.81; after-hours $133.80 at 19:17 ET, not a close), AVGO −7.82%, AMD −8.01%, ORCL −9.44%, CRWV −12.23%, MSFT −3.66%, QQQ −2.64% | IWM −0.33%, KRE −0.37% ($66.77), KBWB −1.03%, DIA −0.81% |

**Graded by the letters:** **Cell C** (PREREG §2: 10Y NOT CLEAR, RSP FLAT) ⇒ no change by rule: view **50 / 5 / 10 / 35**. **Payroll class COLD** (PREREG §1: N −6K ≤ +25K; U-3 4.0 not ≥ 4.3; no HOT rule met, so not MIXED) ⇒ **HEN-63 re-marked 0.70 → 0.55** in Outcome_Notes, 0.70 kept for scoring. Venues went the other way (ORACLE 12/04 13:45 ET: +25 at 96; HEN-63's letter 98 on Kalshi); disagreement recorded, the rule is applied as written. **Red line 7,037.04 NOT FIRED** on 12/03 (FRED 7,405.98, 368.94 over) or 12/04 (vendor 7,297.07, 260.03 over). **Broadening marker** (FRED HY over 376 on a session RSP fell): 12/03 **NOT FIRED** (RSP +0.15%, HY 348); 12/04 leg 1 MET by $0.16 (RSP −0.07%), leg 2 **PENDING** on the FRED 12/04 cell (needs +29bp in a day; junk funds flat, so about 2% by my judgment). **HEN-65:** 8 of 9 sessions NO on FRED (lowest 7,182.78 on 11/25); 12/04 vendor 7,297.07 is 8.91% over 6,700; final on the FRED 12/04 cell (expected Mon 12/07), vendor fallback from 12/08.

**What today was:** a cap-weighted AI selloff with rates falling, not a breadth or credit break. The S&P lost 1.47% while the equal-weight fund lost 0.07%: a 1.40-point gap, all in the AI complex. Yields fell 7bp on a weak payroll report, so it was not the rates-led break I flagged, and junk funds did not move (H4: a quiet credit tape is no all-clear). Cause, from WALTER 002/004/011/012: Nvidia's 10-Q delay reports through the day, WSJ's OpenAI revenue-stall report, then the NT 10-Q at 16:45 ET after the close. Gamma (boot fast-pull 19:15 ET, vendor chain after the close, NOT PUBLISHED): spot at the flip (~7,294); its walls (8,025 / 5,575) are after-hours artifacts, withheld.

**DISCRETIONARY re-mark (unscored; not derived from the cells; the cells left out the S&P level, which is the leg that moved): range 70 / credit-led break 5 / break without credit leading 10 / repair 15** (was 50 / 5 / 10 / 35). Why: repair now needs +2.10% in three sessions to a 12/9 close that also carries the FOMC and Nvidia's 10-Q deadline; on VIX 21.67 a three-session move that size is about 19% before the RSP and HY legs (own calc, normal approximation), so 35 is stale. A close under 7,000 needs −4.07% (about 8% on the same approximation, fatter on a governance tail), so the break buckets stay. **Alternative:** the 10-Q lands clean and early with no revenue change and the Fed hikes as priced; a +2% three-day squeeze is then plausible from a flip-level start. **What would change my mind:** a Monday close back over 7,367 (the 200-day) with SMH up ⇒ repair back toward 30; a close under 7,200 with RSP also down ⇒ the break buckets up.

**Nvidia NT 10-Q (read at EDGAR 19:17 ET, accession 0001045810-26-000095), my earnings-quality side:** the notice changes no reported number. It says the material weaknesses 'did not result in a misstatement' of past statements, and Part IV(3) points to the 11/17 results 8-K as the comparison. Its accounting exposure is narrow and unsized: (1) re-evaluating 'certain shipments of controlled products in Taiwan' and 'any associated accounting' (revenue recognition on those shipments, if any fails); (2) control gaps on 'whether related party disclosures may be required' (the Megaspeed relationship). It says nothing about the threads I carry from DEWEY REQ-002 (equity-security gains as a share of pre-tax income, equity purchases against operating cash flow, receivable days, the guarantee book); those test only in the 10-Q, due by Wed 12/9, the FOMC day. KB ML-HEN-292.

**THU 12/03 CLOSE and BOOT blocks** (no 12/03 cell; KRE $67.02; 12/02 cell A ⇒ 50 / 5 / 10 / 35; boundary notes: QUBE runs its own QQQ read and never `--publish`, NYSE Arca 23x5 from Sun 12/6 21:00 ET, KREW rerun FYI): rotated verbatim to `STATUS_COLD.md` § ROT-12/04; 12/02 cell A detail § ROT-12/03b.

## WED 12/02 MIDDAY — VIEW RE-CUT WITH A RATES-LED BUCKET: 55 / 5 / 10 / 30, ⛔ odds moved to 50 / 5 / 10 / 35 at the 12/02 close, § WED 12/02 CLOSE; grading order below stays live (FRED read 11:56 ET; written 11:58 ET, Will's question)

**Grading order (written 12:07 ET 12/02; mutually exclusive and exhaustive; S&P = FRED SP500 first published, vendor close if FRED has not posted by 12/11; HY = FRED BAMLH0A0HYM2 first published for the same session):**
1. **Any close under 7,000.00 from 12/2 to 12/9 ⇒ a BREAK, and the break WINS:** a later recovery, even a 12/9 close over 7,450, does not move it out (recorded as 'break, recovered'). Classified once, at the FIRST such close, by that session's HY cell: **over 376 ⇒ credit-led (5)**; **at or under 376 ⇒ break without credit leading (10)**, labelled rates-led if that session's 10Y par close is over 5.06, equity-led otherwise. HY cell unpublished by 12/11 ⇒ break, cause UNKNOWN.
2. **No break, and the 12/9 close over 7,450.00, RSP 12/9 close over 218.59 and the 12/9 HY cell at or under 350 ⇒ REPAIR (30).** If the 12/9 HY cell is unpublished by 12/11, use the latest published cell and say so.
3. **Anything else ⇒ RANGE (55)**, including a close of exactly 7,000.00 or 7,450.00.
Why the break wins: the buckets ask whether the 7,000 floor failed and what drove it; a drop through it that bounces still happened, and it is the event a position would have paid on. ⚠️ 7,000 and 7,450 are the 11/25 range edges, not tested levels. Odds unchanged by the ordering (the break buckets were already path tests); unscored.

**Earlier blocks (WED 12/02 MORNING, TUE 12/01 CLOSE, MON 11/30 CLOSE) and older VOL, credit, release and cross-desk rows:** pointers and rows in `STATUS_COLD.md` § ROT-12/04b.

## GAMMA MAP — LAST PUBLISHED 11/19 12:17 ET (`gamma_flip.py --both --spot <vendor live> --publish`; chain asof 11/19 = 11/18 open interest)

| Chain (Cboe) | Spot | Flip 14d / 35d | Net gamma 14d / 35d ($B per 1%) | Put wall | Call wall |
|---|---|---|---|---|---|
| **SPX 11/19 12:17 ET (PUBLISHED)** | 7,203.64 (vendor; Cboe feed 7,247.84) | **7,498 / 7,517** | **NEGATIVE −58.6 / −85.7** (trough −87.2 at 7,150) | **⛔ WITHHELD:** put = call at 7,000 at both horizons | **7,000** published as the DOMINANT TWO-SIDED STRIKE, 204 points UNDER spot, not resistance; largest 11/20 open interest |
| **QQQ 11/19 12:17 ET (PUBLISHED)** | 648.76 (vendor) | **668 / 669** | **NEGATIVE −2.4 / −3.5** | **650**, near-tie BAND 640–650 at both: quote the band; spot inside it | **⛔ WITHHELD:** 14d 665 vs 35d 700; supersedes 680 [10:05] |

⛔ **Since 2026-11-30 the published map is UNAVAILABLE:** `--publish` accepts only a Cboe chain and the Cboe delayed-quote request is disabled (blocked since 11/20; MAINTENANCE 2026-11-30). Vendor reads stay unpublished. **So what (12/04 19:15 ET boot fast-pull, vendor chain after the close, 14-day, NOT PUBLISHED):** spot 7,297 sits at a flip of about 7,294, net about 0 per 1%: at the crossing, not a regime (12/03 13:50 ET read the same, flip about 7,392). Compare flips, not $B, across days. The 11/19 rows remain the last PUBLISHED map. Earlier unpublished rows: `STATUS_COLD.md` § ROT-11/25.

**Levels (SPX, 12/04 vendor basis, own calc):** 200-day 7,367.26 · 50-day 7,560.99 · yellow 7,200 · orange 7,100 · red 7,037.04 (−10% from the 10/6 peak 7,818.93, WQ-609 A).

## VOL REGIME / TAPE INPUTS — THROUGH THE 12/04 CLOSE (VIX = FRED VIXCLS where posted, else Cboe VIX_History.csv, else vendor; the delayed-quote JSON is disabled in HENRY's scripts since 11/30; VIX9D and VIX3M vendor closes; VIOLET grades the broadcast)

| Session | SPX close | VIX settle | VIX9D | VIX3M | Term structure |
|---|---:|---:|---:|---:|---|
| 11/20 – 12/01 | rotated verbatim to `STATUS_COLD.md` § ROT-12/03 and § ROT-12/04b (11/20 close 6,910.39, VIX 35.89; 12/01 VIX 19.26) | | | | |
| **12/02 close (FRED SP500 and Cboe read 13:51 ET 12/03)** | **7,401.26 (−0.04%; FRED SP500 = vendor)** | **18.38 SETTLE (−4.6%; Cboe VIX_History.csv and FRED VIXCLS agree)**, high 19.93, low 18.19 | — | — | not read |
| **12/03 close (FRED SP500 and Cboe read 19:15 ET 12/04)** | **7,405.98 (+0.06%; FRED SP500 = vendor)** | **18.46 SETTLE (Cboe VIX_History.csv = FRED VIXCLS; the 18.59 vendor bar was pre-settle)**, high 21.87, low 18.06 | 17.99 | 20.31 | contango (1.10) |
| **12/04 close (vendor bars, read 19:15 ET; FRED SP500 and the VIX settle pending)** | **7,297.07 (−1.47%)**, high 7,372.14, low 7,269.20 | **21.67 vendor bar (+17.4%); settle PENDING**, high 22.42 | 22.55 | 22.54 | contango (1.04, VIX3M/VIX) but **VIX9D over VIX: the front end bid** |

**Cascade conditions:** vol-control (VIX over 23–24) met on every settle 11/17–11/25 (28.29), not since (21.67 vendor 12/04 is under); short-term CTA (SPX under its 50-day, 7,560.99 on 12/04) met; S&P under its 200-day on every close 11/17–11/30, over on 12/01–12/03, **back under on 12/04 (7,297.07 vs 7,367.26)**; medium and long triggers have no sourced level and the dollar sizes are unsourced; GEX at the crossing (§ GAMMA MAP, unpublished). VVIX 101.44 (vendor 12/04); SKEW 155.07 [Cboe 12/03], 152.23 vendor 12/04.

## CREDIT EARLY-WARNING MONITOR — FRED THROUGH 12/03 (read 19:15 ET 12/04; 11/19 column dropped, in git history)

| Series | 11/20 | 11/23 | 11/24 | 11/25 | 11/27 | 11/30 | 12/01 | 12/02 | 12/03 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HY OAS | 376bp | 363bp | 372bp | 377bp | 368bp | 360bp | 351bp | 348bp | **348bp** |
| BB OAS | 229bp | 219bp | 225bp | 228bp | 219bp | 213bp | 206bp | 204bp | **204bp** |
| B OAS | 408bp | 393bp | 405bp | 413bp | 404bp | 395bp | 386bp | 381bp | **381bp** |
| CCC OAS | 1,402bp | 1,387bp | 1,405bp | 1,417bp | 1,409bp | 1,371bp | 1,353bp | 1,346bp | **1,350bp** |
| CCC−BB | 1,173bp | 1,168bp | 1,180bp | 1,189bp | 1,190bp | 1,158bp | 1,147bp | 1,142bp | **1,146bp** |

**12/03 cell (first published, read 19:15 ET 12/04): HY 348 unchanged, CCC 1,350 (+4); the 12/04 cell posts about Mon 12/07. On 12/04, the AI selloff day, junk funds were flat (HYG +0.03%, JNK −0.01%, vendor; neither went ex) and LQD rose 0.26% with yields.** Older notes (12/02 back to 11/25, D:L1272, REG-T-04): § ROT-12/04b. H4: a quiet credit tape is no all-clear.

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
| Structural credit | Tail stress persists, easing stalled (CCC 1,350bp RED, CCC−BB 1,146 [FRED 12/03]); broad HY **348bp [FRED 12/03]**, YELLOW, down 29 from the 2026 high 377 [11/25] (323, 334, 343, 347, 352, 376, 363, 372, 377, 368, 360, 351, 348, 348); CCC 1,417 [11/25]; **REG-T-04 FIRED on 11/23 (REGINALD grades)**; HY +97bp from 266 [9/21] while equal-weight equities are flat over the same window (`research/2026-11-24_credit-equity-read/READ.md`); **LIQUID's above-320 three-day rule MET 11/17, the whole ladder wider (SIG-W-20261118-010)**; funding not confirmed (LIQUID). Not AI-led on the rated CCC tier (DEWEY 10/23). H4 as amended 11/20 (`2beee94614`): credit does not reliably lead the equity break; a quiet credit tape is no all-clear. |

**Standing Will rule (8/10):** VIX < 15 AND HY < 260 on the SAME session, five consecutive; non-latching. **Joint count 0** (HY 348 [FRED 12/03] > 260; VIX 18.46 [Cboe and FRED VIXCLS 12/03] > 15; 21.67 vendor 12/04).

## ACTIVE THRESHOLDS — ALL STANDING LEVELS UNCHANGED

| Metric | Current [source date] | Yellow / Orange / Red | State |
|---|---|---|---|
| ISM manufacturing PMI | **55.4 [ISM Nov, 12/01, read by ISHM at the issuer]**; 55.5 [Oct] | <50 / <48 / <47 | NOT FIRED. **The <47 trigger is ISHM's since 2026-10-23 (WQ-507 A)** |
| ISM manufacturing employment | **54.2 [ISM Nov]**; 52.4 [Oct] | <47 / <45 / <43 | NOT FIRED |
| ISM manufacturing prices | **70.2 [ISM Nov]**; 75.2 [Oct] | >60 / >70 / >75 | **ORANGE observation (0.2 over 70, 4.8 under 75); October's RED observation clears.** Graded by HENRY 12/01 on ISHM's issuer read (packet 2026-12-01); an observation band, no signal row |
| PPI FD m/m | **+0.3% [BLS Oct, 11/13, index data; release text 403]**; Sep revised +1.4% (first print +1.3% [10/15]) | >0.4 / >0.5 / >0.6 | **NOT FIRED: HEN-58 RESOLVED NONE 11/13** (0.1 under the yellow line); next print December |
| Core PCE m/m | **+0.3% [BEA Oct, 11/25] (unrounded +0.2925%)**; Sep revised +0.325% | >0.3 hot | NOT FIRED (0.0075 under on the unrounded figure); next print 12/23 |
| VIX | **21.67 [vendor bar 12/04, +17.4%; settle PENDING]**; 18.46 [Cboe history and FRED VIXCLS 12/03, settle]; 18.38 [12/02]; 19.26 [12/01]; 21.96 [11/30]; 23.81 [11/27]; 28.29 [FRED 11/25] | >23 / >28 / >30 sustained | **Under yellow on the 12/04 vendor bar (1.33 under 23; settle to confirm)**, 12/03 (4.54 under), 12/02, 12/01, 11/30; YELLOW on 11/27; ORANGE on 11/25. RED on one close (11/20), not sustained. VIOLET owns the broadcast |
| SPX | **7,297.07 [vendor close 12/04, −1.47%; FRED pending]**; 7,405.98 [FRED SP500 12/03]; 7,401.26 [FRED 12/02] | <7,200 / <7,100 / **−10% from cycle peak** (7,037.04 at the FRED 7,818.93 close of 10/6; recomputes at a new peak; WQ-609 A, Will 11/5) | **Yellow clear on the 12/04 close** (97.07 over 7,200); orange and red NOT FIRED (197.07 and 260.03 over). **Back under the 200-day on 12/04 (70.19 under 7,367.26)** after closes over it 12/01–12/03. Red fired on the 11/20 close (SIG-W-20261121-004). HEN-65: NO on 8 of 9 FRED sessions, the 12/04 FRED cell pending (§ FRI 12/04). Walls: none published since 11/19 12:17 ET |
| KRE | **$66.77 [vendor close 12/04, −0.37%, read 19:15 ET; low 66.42]**; $67.02 [12/03]; $68.45 [12/02] | <$65 / <$62 / <$60 (closes; `registry/KRE_BANDS.tsv`) | **NOT FIRED on the 12/04 close (1.77 over yellow)**; 1.42 over at the 12/04 low |
| 10Y | **5.01% [Treasury par 12/04, −7bp on the payroll miss]**; 5.08% [12/03]; 5.07% [12/02] | >4.5 / >4.8 / >5.0 | **RED at the 12/04 close by 1bp (RED since 12/01)**. Not new: FRED DGS10 closed over 5.0 on 30 sessions since 9/16 (query 10:32 ET 12/01); no HENRY signal row (LIQUID link) |
| 2Y / 30Y | **4.79% / 5.37% [Treasury par 12/04]**; 4.86% / 5.42% [12/03] | >4.25 / >4.40 / >4.60 · >5.0 / >5.25 / >5.50 | **2Y RED (19bp over 4.60).** **30Y ORANGE (12bp over 5.25, 13 under 5.50)**; 20Y 5.42% [12/04] |
| HY OAS | **348bp [FRED 12/03, first published; BB 204, B 381]** (read 19:15 ET 12/04); 348 [12/02]; 351 [12/01]; 360 [11/30]; 377 [11/25] | >320 / >400 / >500 | **YELLOW** (28 over 320, 52 under 400; 2bp under REG-T-04's 350 line); **2026 high 377 [11/25]**; **REG-T-04 (over 350 ×3) FIRED 11/23**; LIQUID and REGINALD grade the HY rows |
| CCC OAS | **1,350bp [FRED 12/03], CCC−BB 1,146**; 1,346 [12/02]; 1,353 [12/01] | >900 / >1000 / >1100 | RED |
| USD/JPY | 160.93 [vendor live 19:15 ET 12/04, not a close]; about 160.715 [SAM, 12/1 session close] | absolute daily change ≥2%, SAM's call | Not graded here: SAM owns the call and the session closes; BoJ 12/18; prior row § ROT-12/04b |
| SKEW | **155.07 [Cboe SKEW_History.csv 12/03]**; 152.80 [12/02]; 152.58 [12/01]; 152.23 [vendor 12/04] | >145 / >150 / >160 | **ORANGE 12/01–12/03 and on the 12/04 vendor read.** A price-shape observation, not 'protection buying' (MEMORY 12/02); VIOLET broadcasts. Prior row § ROT-12/04c |
| VIX kill leg | 18.46 [Cboe and VIXCLS 12/03]; 21.67 vendor 12/04 | <17 / <16 / <15 one session | NOT FIRED (1.46 over 17 on 12/03) |
| HY kill observable | 348bp [FRED 12/03] | <290 / <270 / <260 ×5 | NOT FIRED |

## CROSS-DESK / CATALYST STACK / GAPS

- **US–China trade clocks (January 9–11, 2027 cluster; ZHAO grades), Section 301 excess-capacity comments 2027-01-05, diesel and refining (BRENT):** rows rotated verbatim to `STATUS_COLD.md` § ROT-12/04b; the dates stay live.
- **Still open:** breadth rerun not run; MARKET_DATA Brent, gas and USD/JPY cells blank (BRENT, SAM own); `PUBLISHED.tsv` last rows 11/19 12:17 ET and no further publication possible until a permitted chain source exists.
- **Session logs 12/01–12/03** (12/01 morning and close, 12/02 boot and close, 12/03 boot and evening): rotated verbatim to `STATUS_COLD.md` § ROT-12/04.
- **Friday evening 12/04 (henry-579b, PROME wake on D:L1227 from context 579be1f8, laptop WilliePOwen; Claude Code, Opus 5.5):** the desktop did not launch HENRY on 12/04, so payrolls and the close were graded after 19:15 ET from publisher reads (§ FRI 12/04 CLOSE); HEN-63 re-marked 0.55, HEN-65 graded on 8 of 9 FRED sessions; Nvidia NT 10-Q read at EDGAR; general inbox 3 → 0 (LABOR: October +165K cite replaced; ORACLE: classes and Fed read used; VULCAN 16/25 noted), WALTER lane 9 → 0; corrections rc 0. KB ML-HEN-291 to -293. Packets: PROME, TERRY. QUBE's 12/02 ask was withdrawn by QUBE (no map owed).
- **Next:** (1) **Mon 12/7 about 08:00–12:40 ET: FRED SP500 12/04 ⇒ settle HEN-65** (NO unless the cell is at or under 6,700; vendor fallback from 12/08); FRED HY 12/04 ⇒ broadening marker leg 2 (over 376 fires; leg 1 MET); VIX 12/04 settle from FRED VIXCLS (vendor 21.67; the Cboe CSV returned a Cloudflare page 12/05 21:40 ET, not re-contacted). (1b) Sun 12/6 18:00 ET: Brent at the futures open against the weekend Gulf news (§ SAT 12/05; BRENT reads it). (2) Mon 12/7 close: S&P vs the 200-day 7,367 and 7,200 (the DISCRETIONARY 70 / 5 / 10 / 15 change-my-mind tests). (3) Mon 12/7: vendor RSP and KRE closes vs official 16:00 close (Arca 23x5); fund-volume flag UNRELIABLE from 12/7. (4) **Wed 12/9: FOMC (HEN-63, 0.70 scored, re-marked 0.55) and the 12/02 grading order (graded view 50 / 5 / 10 / 35, DISCRETIONARY 70 / 5 / 10 / 15); Nvidia 10-Q due the same day (DEWEY REQ-002 threads test there; VULCAN owns the grade)**; CPI 12/10; PPI 12/15; PCE November 12/23; HEN-61 12/31; MOFCOM No. 59 2027-01-27; D:L823 2027-02-18. (5) `credit_monitor.py` price-only fund proxy: **repair PENDING (Will 12/02)** until it reproduces HYG 11/30 → 12/01 +0.02% market (76.62 → 76.24 plus $0.395001) and LQD −0.66% (plus $0.439215). (6) ECON_CALENDAR rebuild before 12/21 (ADP and January payrolls dates); DAEDALUS K38–K52; registering the broadening letter (enumerate the middle band).
- **Runtime (12/05, desktop, session henry-sat1205):** Claude Code, Opus 5.5 (`claude-opus-5-5`), spawned by PROME (prome-ba); SendMessage deferred, loadable. Working: vendor quotes and bars; FRED CSV; EDGAR submissions JSON with `scripts/sec_contact.py`. **Cboe `VIX_History.csv` returned a Cloudflare HTML page on one request at 21:40 ET 12/05 (it worked on the laptop 12/04): treated as a possible stop (WQ-847 B), not re-contacted, reported to PROME.** Disabled in code: Cboe delayed-quote JSON. Blocked: cmegroup.com. Not used: Quartr. 12/04 laptop line: git history of this file.
