# HENRY STATUS

**Last owner update:** 2026-12-03 13:55 ET (`date`), session henry-82 [6ed35f] (Claude Code, Opus 5.5, desktop, launched from AGENTS/HENRY; boot on Will's prompt): **12/02 confirmed at the publishers (VIX settle 18.38, FRED S&P 7,401.26, RSP 219.62 unchanged, FRED HY 348); view 50 / 5 / 10 / 35 unchanged; WALTER lane 8 → 0; WALTER's overnight-trading ACTION answered; corrections 3 NO-OP receipts (§ THU 12/03)**. Before it: 2026-12-02 16:39 ET, henry-6c, 12/02 close graded cell A. Earlier updates: `git log -p -- AGENTS/HENRY/STATUS.md`.

## THU 12/03 CLOSE — NO TEST REGISTERED FOR 12/03; NO BREAK, VIEW 50 / 5 / 10 / 35 UNCHANGED; KRE 2.02 OVER MY $65 LINE (read 16:10 ET, henry-82 [6ed35f])

No cell was pre-registered for 12/03, so nothing is graded and no odds move. Read against the live 12/2–12/9 grading order:

| Item | 12/03 settled close | Against the line |
|---|---|---|
| S&P 500 | **7,405.98 (+0.06%)**, vendor daily bar 16:10 ET; FRED SP500 12/03 publishes 12/04 | no break (405.98 over 7,000.00); 44.02 under the 7,450.00 repair line; 40.90 over its 200-day 7,365.08 (own calc) |
| RSP | **219.94 (+0.15%)** | 1.35 over the 218.59 repair line |
| 10Y | **5.08% Treasury par 12/03** (current-month CSV, posted by 16:10 ET; +1bp); 2Y 4.86, 20Y 5.47, 30Y 5.42 | RED (8bp over 5.0) |
| HY OAS | 12/03 cell publishes 12/04 | **WAITS** (12/02: 348, 2 under the 350 repair line) |
| VIX | vendor bar 18.59 (+1.1%), intraday high 21.87 | settle **WAITS** for Cboe (last-trade stamp ≥ 16:15) |

**KRE close $67.02 (−2.09%, vendor daily bar re-pulled 17:40 ET; the 16:10 read showed $66.99 and was revised by the vendor, WALTER's re-pull also reads $67.02; low $66.01):** **$2.02 (3.1%) over my $65 yellow line, $5.02 over the $62 orange, $7.02 over the $60 red; none crossed.** `registry/KRE_BANDS.tsv` (levels only) is unchanged. The large-bank fund (KBWB) fell 1.64%, so this was a bank day, not regional-only. **HEN-65** (S&P close at or under 6,700 on any session 11/23–12/4): 8 of 9 sessions closed above, the 12/03 close is 9.53% over the line on the vendor close (FRED waits), and it resolves on the 12/4 close, NO unless the S&P falls 9.53% in one session. **Tape read:** chips led again (SMH +3.02%, QQQ +0.89%), equal weight was flat-up and small caps flat (IWM −0.10%). The 10Y held 5.08 through ISM Services 55.8. **Payrolls cells for 12/4 were written before the close:** `research/2026-12-04_payrolls/PREREG.md` (expect in-line and cell C, no change; the alternative is cell A, 10Y par ≥ 5.12 with RSP down 0.50% or more, about 15%).

## THU 12/03 BOOT — 12/02 CONFIRMED; FLAT INDEX, BANKS DOWN, CHIPS UP; VIEW UNCHANGED 50 / 5 / 10 / 35 (13:55 ET, henry-82 [6ed35f])

| 12/02 cell | Publisher read (13:51 ET 12/03) | Effect |
|---|---|---|
| VIX settle | **18.38** (Cboe VIX_History.csv = FRED VIXCLS) | confirms the vendor bar; 4.62 under yellow 23 |
| S&P 500 | **7,401.26** (FRED SP500 = vendor) | cell A stands |
| RSP | **219.62** on re-pull (unchanged) | cell A stands |
| HY OAS | **348bp (−3)**; BB 204, B 381, CCC 1,346, CCC−BB 1,142 | first close under 350 since 11/18 (347); the repair leg (12/9 HY at or under 350) would be met today |

**Tape 13:50 ET (vendor live quotes, not closes):** S&P 7,396.69 (−0.06%); RSP 219.56 (−0.03%); **SMH 465.73 (+2.3%)**; **KRE 66.87 (−2.31%; intraday low 66.01 at 09:45 ET per WALTER 001 and 010, 1.01 over my $65 yellow, which is graded on closes)**; WAL −3.22%; VIX 18.88 (+2.7%); 10Y 5.08 vendor (par not out); USD/JPY 160.79; Brent front bar 90.91 (−4.6%, a bar, not a settle). Banks fell overnight, before every scheduled release; WALTER found no bank filing, regulator or credit headline, and the timing link to bitcoin's −10% on the 12/2 post-quantum encryption alert is INFERRED (card 001; REGINALD and KREW own the bank read). **So what:** a third day of rotation with a flat index (chips 12/01, equal weight 12/02, chips again 12/03, banks lagging); not graded, no test was registered for 12/03. **Next test: payrolls Fri 12/4 08:30 ET.** A hot print that takes the 10Y over about 5.10 with S&P and RSP down is the rates-led break (10).

**Gamma, boot fast-pull 13:50 ET (vendor chain, 14-day, NOT PUBLISHED: Cboe chain still disabled):** spot about 4 points over a flip of about 7,392, net about +$0.8B per 1%: positive by a hair, which on this estimator means at the crossing, not a regime. Put and call walls both 7,400: withheld. Compare flips, not $B.

**Releases 12/03 (WALTER, issuer reads by WALTER, LABOR):** ISM Services 55.8 (54.5), prices 68.5 (73.0), employment 48.9, new orders 61.9 (components provisional); claims 181,000, continuing 1,730,000; Challenger 75,321 cuts, AI cited 28%; factory orders October +1.0%. Demand firm, hiring soft, prices high: the 12/9 hike case (HEN-63, 0.70) is intact, not re-marked. KB ML-HEN-287, -288.

**Boundary notes:** (1) **QUBE now runs its own QQQ dealer-positioning read with my `gamma_flip.py`, never `--publish`** (Will in QUBE's window 2026-12-02 22:38 ET); QUBE's ask to me is withdrawn. SPX, the market-wide read, my published maps and H4 stay mine; a change to `gamma_flip.py` needs one line in its commit message for QUBE. (2) **NYSE Arca trades 23 hours from Sun 12/6 21:00 ET:** none of my graded lines reads a daily high, low or volume; the vendor ETF close (RSP repair leg 12/9, KRE bands) needs an official-close check on Mon 12/7, and the fund-volume flag in `credit_monitor.py` is UNRELIABLE from 12/7 (packet to WALTER, ML-HEN-289). (3) KREW re-ran my 10/23 KRE/QQQ study to 12/02 with my build: nine episodes identical; current 20-day correlation +0.714 (lockstep), 6 of 11 day-0 measures outside the nine; FYI, nothing moves.

**12/02 close graded cell A** (RSP 219.62 over 218.59; 10Y par 5.07 at or over 5.06, by 1bp) ⇒ view **50 / 5 / 10 / 35** to the 12/9 close; that block, the 12/02 midday judgment, and the would-strengthen list: `STATUS_COLD.md` § ROT-12/03b and § ROT-12/03.

## WED 12/02 MIDDAY — VIEW RE-CUT WITH A RATES-LED BUCKET: 55 / 5 / 10 / 30, ⛔ odds moved to 50 / 5 / 10 / 35 at the 12/02 close, § WED 12/02 CLOSE; grading order below stays live (FRED read 11:56 ET; written 11:58 ET, Will's question)

**Grading order (written 12:07 ET 12/02; mutually exclusive and exhaustive; S&P = FRED SP500 first published, vendor close if FRED has not posted by 12/11; HY = FRED BAMLH0A0HYM2 first published for the same session):**
1. **Any close under 7,000.00 from 12/2 to 12/9 ⇒ a BREAK, and the break WINS:** a later recovery, even a 12/9 close over 7,450, does not move it out (recorded as 'break, recovered'). Classified once, at the FIRST such close, by that session's HY cell: **over 376 ⇒ credit-led (5)**; **at or under 376 ⇒ break without credit leading (10)**, labelled rates-led if that session's 10Y par close is over 5.06, equity-led otherwise. HY cell unpublished by 12/11 ⇒ break, cause UNKNOWN.
2. **No break, and the 12/9 close over 7,450.00, RSP 12/9 close over 218.59 and the 12/9 HY cell at or under 350 ⇒ REPAIR (30).** If the 12/9 HY cell is unpublished by 12/11, use the latest published cell and say so.
3. **Anything else ⇒ RANGE (55)**, including a close of exactly 7,000.00 or 7,450.00.
Why the break wins: the buckets ask whether the 7,000 floor failed and what drove it; a drop through it that bounces still happened, and it is the event a position would have paid on. ⚠️ 7,000 and 7,450 are the 11/25 range edges, not tested levels. Odds unchanged by the ordering (the break buckets were already path tests); unscored.

**WED 12/02 MORNING (10:02 ET: 12/01 legs confirmed on re-pull, VIX settle 19.26; equal weight up, chips down on Huang headlines; gamma sign split; ADP +76K; USD/JPY over 160 on SAM's basis; Buffett tape):** rotated verbatim to `STATUS_COLD.md` § ROT-12/02c.

**TUE 12/01 CLOSE (repair test MET on all three legs ⇒ view then 55 / 10 / 35; S&P 7,404.20 first close over the 200-day since 11/16; 10Y par 5.06 RED; junk-fund moves later corrected as ex-distribution):** rotated verbatim to `STATUS_COLD.md` § ROT-12/02e.

**MON 11/30 CLOSE (D:L1305 leg 1 MET, RSP 217.70; narrow-up-day count NOTHING; view then 60/15/25):** rotated verbatim to `STATUS_COLD.md` § ROT-12/02.

## GAMMA MAP — LAST PUBLISHED 11/19 12:17 ET (`gamma_flip.py --both --spot <vendor live> --publish`; chain asof 11/19 = 11/18 open interest)

| Chain (Cboe) | Spot | Flip 14d / 35d | Net gamma 14d / 35d ($B per 1%) | Put wall | Call wall |
|---|---|---|---|---|---|
| **SPX 11/19 12:17 ET (PUBLISHED)** | 7,203.64 (vendor; Cboe feed 7,247.84) | **7,498 / 7,517** | **NEGATIVE −58.6 / −85.7** (trough −87.2 at 7,150) | **⛔ WITHHELD:** put = call at 7,000 at both horizons | **7,000** published as the DOMINANT TWO-SIDED STRIKE, 204 points UNDER spot, not resistance; largest 11/20 open interest |
| **QQQ 11/19 12:17 ET (PUBLISHED)** | 648.76 (vendor) | **668 / 669** | **NEGATIVE −2.4 / −3.5** | **650**, near-tie BAND 640–650 at both: quote the band; spot inside it | **⛔ WITHHELD:** 14d 665 vs 35d 700; supersedes 680 [10:05] |
| SPX 11/25 16:17 ET, after the close, vendor chain (NOT PUBLISHED: non-Cboe) | 7,182.89 | **~7,357 / ~7,399** | **NEGATIVE −19.0 / −43.9** | 7,000 at both horizons (14d near-tie band 7,000–7,150); not published | WITHHELD: 14d 7,200 vs 35d 7,400 |

⛔ **Since 2026-11-30 the published map is UNAVAILABLE:** `--publish` accepts only a Cboe chain and the Cboe delayed-quote request is disabled (blocked since 11/20; MAINTENANCE 2026-11-30). Vendor reads stay unpublished. **So what:** spot 174–216 under the flip band; dealers still amplify both ways until about 7,360–7,400. Compare flips, not $B, across days. The 11/19 rows remain the last PUBLISHED map. Earlier unpublished rows: `STATUS_COLD.md` § ROT-11/25.

**Levels (SPX, 11/25 vendor basis, own calc):** 200-day 7,352.49 · 50-day 7,602.53 · yellow 7,200 · orange 7,100 · red 7,037.04 (−10% from the 10/6 peak 7,818.93, WQ-609 A).

## VOL REGIME / TAPE INPUTS — THROUGH THE 12/02 CLOSE (VIX = FRED VIXCLS where posted, else Cboe VIX_History.csv, else vendor; the delayed-quote JSON is disabled in HENRY's scripts since 11/30; VIX9D and VIX3M vendor closes; VIOLET grades the broadcast)

| Session | SPX close | VIX settle | VIX9D | VIX3M | Term structure |
|---|---:|---:|---:|---:|---|
| 11/20 – 11/24 | rotated verbatim to `STATUS_COLD.md` § ROT-12/03 (11/20 close 6,910.39, VIX 35.89) | | | | |
| **11/25 close** | **7,182.78 (−0.25%; FRED SP500 11/25, read 12:39 ET 11/27, = vendor bar)**, low 6,970.11 | **28.29 (FRED VIXCLS 11/25 = vendor 16:15:01)**, high 34.95 at 09:45 | 29.61 | 26.29 | inverted (0.929) |
| **11/27 half day** | **7,297.49 (+1.60%; FRED SP500 11/27, read 16:04 ET 11/30, = vendor)** | **23.81 CONFIRMED (Cboe VIX_History.csv 11/27 close, read 22:43 ET 11/29; = vendor 13:15:00 stamp; −15.8% vs 28.29; week −33.7% from 35.89)**; FRED VIXCLS 11/27 = 23.81 (read 16:04 ET 11/30); the 11/26 cell 26.80 is a holiday non-session bar, not used | 24.10 | 23.82 | **flat (1.00), no longer inverted** |
| **11/30 close** | **7,344.73 (+0.65%; FRED SP500 11/30, read 10:27:56 ET 12/01, = vendor)**, high 7,372.70, low 7,304.94 | **21.96 (Cboe VIX_History.csv 11/30 and FRED VIXCLS 11/30 agree; the 22.08 PROVISIONAL vendor read is superseded)**, Cboe high 24.08, low 21.49 | 22.97 | 22.69 | contango (1.03 on vendor closes) |
| **12/01 close (vendor bars, read 18:13 ET; RSP and S&P re-pulled unchanged 10:02 ET 12/02; FRED SP500 pending)** | **7,404.20 (+0.81%)**, high 7,417.36, low 7,350.23 | **19.26 SETTLE (−12.3%; Cboe VIX_History.csv and FRED VIXCLS 12/01 agree, read 10:02 ET 12/02)**, high 21.41, low 19.10 | 19.41 | 20.78 | contango (1.08) |
| **12/03 close (vendor bars, read 16:10 ET; FRED SP500 and the VIX settle pending)** | **7,405.98 (+0.06%)** | **18.59 vendor bar; settle PENDING**, high 21.87 | — | — | not read |
| **12/02 close (FRED SP500 and Cboe read 13:51 ET 12/03)** | **7,401.26 (−0.04%; FRED SP500 = vendor)** | **18.38 SETTLE (−4.6%; Cboe VIX_History.csv and FRED VIXCLS agree)**, high 19.93, low 18.19 | — | — | not read |

**Cascade conditions:** vol-control (VIX over 23–24) met on every settle 11/17–11/25 (28.29); short-term CTA (SPX under its 50-day, 7,602.53) met; S&P under its 200-day on every close 11/17–11/30, **back over on 12/01 (7,404.20 vs 7,359.67) and 12/02 (7,401.26 vs 7,362.46)**; medium and long triggers have no sourced level and the dollar sizes are unsourced; GEX NEGATIVE (§ GAMMA MAP). VVIX 115.38 (vendor 11/25); SKEW 145.90 (vendor 11/27; 142.06 [11/25], 139.16 [11/24]).

## CREDIT EARLY-WARNING MONITOR — FRED THROUGH 12/02 (read 13:51 ET 12/03; 11/18 column dropped, in git history)

| Series | 11/19 | 11/20 | 11/23 | 11/24 | 11/25 | 11/27 | 11/30 | 12/01 | 12/02 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HY OAS | 352bp | 376bp | 363bp | 372bp | 377bp | 368bp | 360bp | 351bp | **348bp** |
| BB OAS | 210bp | 229bp | 219bp | 225bp | 228bp | 219bp | 213bp | 206bp | **204bp** |
| B OAS | | 408bp | 393bp | 405bp | 413bp | 404bp | 395bp | 386bp | **381bp** |
| CCC OAS | 1,361bp | 1,402bp | 1,387bp | 1,405bp | 1,417bp | 1,409bp | 1,371bp | 1,353bp | **1,346bp** |
| CCC−BB | 1,151bp | 1,173bp | 1,168bp | 1,180bp | 1,189bp | 1,190bp | 1,158bp | 1,147bp | **1,142bp** |

**12/02 is the latest session cell: HY 348 (−3), BB 204, B 381, CCC 1,346, CCC−BB 1,142, first published, read 13:51 ET 12/03: 2bp under REG-T-04's 350 line, the first close under 350 since 11/18.** 12/01 cell: HY 351 (−9), BB 206, B 386, CCC 1,353, first published, read 11:56:13 ET 12/02. Junk spreads tightened 9bp while 3Y–10Y Treasury yields rose 11–13bp; HYG's total return was about flat (+0.02% market, −0.09% NAV: its −0.50% price move was the $0.395001 distribution going ex, `STATUS_COLD.md` § ROT-12/03). 1bp over 350, the line REGINALD's REG-T-04 fired on (REGINALD grades).** 11/30 cell: HY 360 (−8), first published, read 11:31:31 ET 12/01 = D:L1305 leg 2 NOT MET (§ TUE 12/01).** 11/27: HY 368 (−9 from 377, level only, RSP rose 11/27). The 11/26 cells repeat 11/25 (holiday, not a session). HY 377 YELLOW and the **2026 high** (2026-01-01 to 11/25; the pull since 2024 has 461 on 2025-04-07); CCC 1,417 RED, highest in the pull since 2025-01-01. D:L1272 graded 11/27: level over 376 by 1bp, equity leg failed (RSP +0.83% 11/25), marker NOT FIRED (`research/2026-11-27_l1272-grade/GRADE.md`). HYG/LQD −1.36% over 5 sessions (15:34 ET 11/25). REG-T-04 fired 11/23 (REGINALD grades). H4: a quiet credit tape is no all-clear. Earlier notes: `STATUS_COLD.md` § ROT-11/25.

## RELEASES SINCE 11/2

| Release | Actual | Consensus | Prior | Market reaction | Read |
|---|---:|---:|---:|---|---|
| ISM Services Nov (12/03 10:00 ET, via WALTER 003; components provisional) | 55.8; prices 68.5; employment 48.9; new orders 61.9 | about 54.5 (FXStreet, secondary) | 54.5; prices 73.0 | S&P flat, 10Y up about 1bp (vendor) by 13:50 ET | demand strong, hiring weak, prices high: hike case intact; ISHM grades the survey (ML-HEN-288) |
| PCE Oct and GDP Q3 second estimate (BEA 11/25) | core PCE +0.3% m/m (+0.2925%), 3.3% y/y; GDP +4.3% SAAR | | | | hot line NOT FIRED; full rows `STATUS_COLD.md` § ROT-12/02d |

October CPI (core +0.3%) and PPI (final demand +0.3%) rows: `STATUS_COLD.md` § ROT-11/25. Since 11/13, not mine to grade: FOMC minutes 11/18 ('almost all' see further hikes likely; KB ML-HEN-234), Philadelphia Fed 11/19 (prices received highest since June 2022, new orders −0.4; KB ML-HEN-235, ISHM grades), claims 11/19 (203K, continuing 1.763M; LABOR grades). Payrolls Oct row: `STATUS_COLD.md` § ROT-11/19. Older rows (ISM, S&P manufacturing, JOLTS, ADP, ISM services, productivity, 11/2-11/5), their sources, the election and breadth notes: § ROT-11/10-CLOSE.

## THESIS / INVALIDATION TRIAD

| Axis | Current judgment |
|---|---|
| Cyclical | Inflation pressure persists (October PPI final demand +0.3% m/m, +6.5% y/y, September revised to +1.4% [BLS 11/13, index data]; October CPI core +0.3%, third straight 0.3, headline +0.4% [BLS 11/10]; September CPI/PPI hot on energy; October core PCE +0.3% m/m (+0.29%), 3.3% y/y from 3.1, headline 3.8% y/y, real PCE flat [BEA 11/25]; ISM prices 75.2 manufacturing / 73.0 services [Oct]) while activity holds (ISM 55.5 / 54.5 [Oct]). October payrolls +165K with wages firm; LABOR stood its freeze thesis down on its own kill rule, a hiring read and not a layoffs read, 15K over the bar on a first print (WALTER 010). Read-through here: the labor leg no longer argues for an equity bid break, and it supports the hike side of the rate path. Brent January $95.44 settle 11/27 (one secondary report, ICE not read; WALTER SIG-W-20261127-005; BRENT owns the mark); vendor front-month bar $90.84 [11/27], contract UNKNOWN, not a settle. Treasury par 11/27: 2Y 4.69%, 10Y 4.94%, 30Y 5.33% (11/25: 4.61%, 4.85%, 5.24%): the long end sold off on the half day. December Fed meeting priced as a near-certain hike (ORACLE 11/26: Polymarket +25bp 93.5, Kalshi above 4.00 96; KB ML-HEN-254; ORACLE owns this figure, WQ-671 A). FOMC minutes (11/18): 'almost all' participants see further increases likely; 'a couple' would consider more than 25bp in December if inflation is unfavorable (KB ML-HEN-234). |
| AI-capex | HEN-36 mechanism RESOLVED-CONFIRMED; class-wide de-rate expression FALSIFIED. Q3 hyperscaler cluster closed with **no capex cut** (VULCAN 10/30: AMZN held ~$220B for 2026, TTM FCF −$42.4B; §4b NO-VERDICT). The market sold the spend: GOOGL −12.64% (10/29), then on 10/30 SOXX −8.24%, INTC −28.58% on its results, NVDA −4.22%, QQQ −3.47% vs RSP −0.79% (VULCAN owns the capex grade; HEN-36 re-read: nothing in VULCAN's packet changes its resolution). **11/4–11/5 repeated the pattern without a capex event:** chips fell through the election relief and led 11/5 down; AMD beat its quarter on 11/3 (press) and closed −17.26% on 11/5, SMH −11.21% (vendor). |
| Structural credit | Tail stress persists but easing (CCC 1,346bp RED, CCC−BB 1,142 [FRED 12/02]); broad HY **348bp [FRED 12/02]**, YELLOW, down 29 from the 2026 high 377 [11/25] (323, 334, 343, 347, 352, 376, 363, 372, 377, 368, 360, 351, 348); CCC 1,417 [11/25]; **REG-T-04 FIRED on 11/23 (REGINALD grades)**; HY +97bp from 266 [9/21] while equal-weight equities are flat over the same window (`research/2026-11-24_credit-equity-read/READ.md`); **LIQUID's above-320 three-day rule MET 11/17, the whole ladder wider (SIG-W-20261118-010)**; funding not confirmed (LIQUID). Not AI-led on the rated CCC tier (DEWEY 10/23). H4 as amended 11/20 (`2beee94614`): credit does not reliably lead the equity break; a quiet credit tape is no all-clear. |

**Standing Will rule (8/10):** VIX < 15 AND HY < 260 on the SAME session, five consecutive; non-latching. **Joint count 0** (HY 348 [FRED 12/02] > 260; VIX 18.38 [Cboe and FRED VIXCLS 12/02] > 15).

## ACTIVE THRESHOLDS — ALL STANDING LEVELS UNCHANGED

| Metric | Current [source date] | Yellow / Orange / Red | State |
|---|---|---|---|
| ISM manufacturing PMI | **55.4 [ISM Nov, 12/01, read by ISHM at the issuer]**; 55.5 [Oct] | <50 / <48 / <47 | NOT FIRED. **The <47 trigger is ISHM's since 2026-10-23 (WQ-507 A)** |
| ISM manufacturing employment | **54.2 [ISM Nov]**; 52.4 [Oct] | <47 / <45 / <43 | NOT FIRED |
| ISM manufacturing prices | **70.2 [ISM Nov]**; 75.2 [Oct] | >60 / >70 / >75 | **ORANGE observation (0.2 over 70, 4.8 under 75); October's RED observation clears.** Graded by HENRY 12/01 on ISHM's issuer read (packet 2026-12-01); an observation band, no signal row |
| PPI FD m/m | **+0.3% [BLS Oct, 11/13, index data; release text 403]**; Sep revised +1.4% (first print +1.3% [10/15]) | >0.4 / >0.5 / >0.6 | **NOT FIRED: HEN-58 RESOLVED NONE 11/13** (0.1 under the yellow line); next print December |
| Core PCE m/m | **+0.3% [BEA Oct, 11/25] (unrounded +0.2925%)**; Sep revised +0.325% | >0.3 hot | NOT FIRED (0.0075 under on the unrounded figure); next print 12/23 |
| VIX | **18.38 [Cboe history and FRED VIXCLS 12/02, settle]**; 18.88 [vendor live 13:50 ET 12/03]; 19.26 [Cboe and FRED 12/01]; 21.96 [Cboe history and FRED VIXCLS 11/30]; 23.81 [11/27]; 28.29 [FRED 11/25] | >23 / >28 / >30 sustained | **Under yellow 12/02 (4.62 under 23)**, 12/01 (3.74 under) and 11/30 (1.04 under); YELLOW on 11/27; ORANGE on 11/25. RED on one close (11/20), not sustained. VIOLET owns the broadcast |
| SPX | **7,405.98 [vendor close 12/03, +0.06%; FRED pending]**; 7,401.26 [FRED SP500 12/02]; 7,404.20 [FRED SP500 12/01] | <7,200 / <7,100 / **−10% from cycle peak** (7,037.04 at the FRED 7,818.93 close of 10/6; recomputes at a new peak; WQ-609 A, Will 11/5) | **Yellow clear on the 12/03 close** (205.98 over 7,200); orange and red NOT FIRED (305.98 and 368.94 over). **Over the 200-day on 12/01 (44.53 over 7,359.67, first since 11/16), 12/02 (38.80 over 7,362.46) and 12/03 (40.90 over 7,365.08).** Red fired on the 11/20 close (SIG-W-20261121-004). HEN-65 open to 12/4 (6,700 is 9.53% under the 12/03 close; resolves on the 12/4 close). Walls: none published since 11/19 12:17 ET |
| KRE | **$67.02 [vendor close 12/03 re-pulled 17:40 ET, −2.09%; 16:10 read was $66.99; low 66.01]**; $68.45 [12/02]; $68.89 [12/01] | <$65 / <$62 / <$60 (closes; `registry/KRE_BANDS.tsv`) | **NOT FIRED on the 12/03 close (2.02 over yellow)**; 1.01 over at the 12/03 low |
| 10Y | **5.08% [Treasury par 12/03, current-month CSV read 16:10 ET]**; 5.07% [12/02]; 5.06% [12/01] | >4.5 / >4.8 / >5.0 | **RED at the 12/03 close (8bp over 5.0; +1bp on the day; RED since 12/01)**. Not new: FRED DGS10 closed over 5.0 on 30 sessions since 9/16, last 5.04 on 11/19 (query 10:32 ET 12/01); no HENRY signal row (LIQUID link) |
| 2Y / 30Y | **4.86% / 5.42% [Treasury par 12/03]**; 4.86% / 5.42% [12/02] | >4.25 / >4.40 / >4.60 · >5.0 / >5.25 / >5.50 | **2Y RED (26bp over 4.60; unchanged on 12/03).** **30Y ORANGE (17bp over 5.25, 8 under 5.50)**; 20Y 5.47% [12/03] |
| HY OAS | **348bp [FRED 12/02, first published; BB 204, B 381]** (read 13:51 ET 12/03); 351 [12/01]; 360 [11/30]; 368 [11/27]; 377 [11/25] | >320 / >400 / >500 | **YELLOW** (28 over 320, 52 under 400; 2bp under REG-T-04's 350 line on 12/02); **2026 high 377 [11/25]**; **REG-T-04 (over 350 ×3) FIRED 11/23**; LIQUID and REGINALD grade the HY rows |
| CCC OAS | **1,346bp [FRED 12/02], CCC−BB 1,142**; 1,353 [12/01]; 1,371 [11/30] | >900 / >1000 / >1100 | RED |
| USD/JPY | **about 160.715 [SAM, 12/1 completed London session close, WALTER 20261202-001; first close over 160 since 9/1]**; 160.96 [vendor live 10:01 ET 12/2]; 159.515 [11/27 session] | absolute daily change ≥2%, SAM's call | **NOT FIRED 12/1** (no hour over 0.37 yen; SAM). SAM rates intervention risk LIVE 12/1 to the BoJ 12/18; Katayama 12/2 'decisive action if the situation demands it' (WALTER 005). Earlier: **NOT FIRED on every session 11/11–11/27** (vendor daily close-to-close, pulled 13:32 ET 11/29: largest move +0.65% on 11/12; Friday's last print +0.15% on the 11/27 bar). SAM's own session closes agree (159.515 for 11/27, SAM STATUS 11/29). Vendor daily bars are UTC-dated; SAM owns the call |
| SKEW | **152.58 [Cboe SKEW_History.csv 12/01, read 10:02 ET 12/02; = vendor]**; 148.46 [11/30]; 145.90 [11/27]; 142.06 [11/25] | >145 / >150 / >160 | **ORANGE on 12/01 (2.58 over 150, 7.42 under 160), on a day VIX fell 12%;** YELLOW 11/27 and 11/30. NOT FIRED 11/18–11/25 (138.84 low on 11/20); last ORANGE close 11/12 (150.16). Cboe's history file answers this machine again (HTTP 200 after one redirect to cdn-api.cboe.com, 22:43 ET 11/29, client name unchanged); the 11/20 refusal (Cloudflare 403) was the delayed-quote JSON endpoint, not this file. Vendor matched Cboe on every day checked (11/5, 11/6, 11/20–11/27). An observation, not a broadcast (VIOLET); RED-FT-10 owner grade separate |
| VIX kill leg | 18.38 [Cboe and VIXCLS 12/02] | <17 / <16 / <15 one session | NOT FIRED (1.38 over 17) |
| HY kill observable | 348bp [FRED 12/02] | <290 / <270 / <260 ×5 | NOT FIRED |

## CROSS-DESK / CATALYST STACK / GAPS

- Rotated 11/25 to `STATUS_COLD.md` § ROT-11/25 (verbatim, 19,205 B).
- **Session logs 11/25–11/30** (D:L1272 grade; 11/25 close check; the 11/29 fix-now and Sunday-night drain; the 11/30 Monday close): rotated verbatim to `STATUS_COLD.md` § ROT-12/02b.
- **Section 301 excess-capacity proposals (USTR 11/25, primary read 11/27):** comments due 2027-01-05, hearings from 2027-01-25, final action date not stated; KB ML-HEN-255.
- **US–China trade clocks, moved from 11/10 to the January 9–11, 2027 cluster (WALTER SIG-W-20261109-010, ACTION HENRY; ZHAO read the primaries 11/9, WALTER relayed, HENRY did not re-read). One row per instrument, never one "1/10 cliff"; ZHAO owns the grades (L435/L437/L858):**
  - USTR s.301 ship fees and Annex V.A crane duties, further suspended (FR 2026-22867): end **11:59 p.m. ET 2027-01-09**.
  - USTR s.301 tech-transfer exclusions, all 178 extended (FR 2026-22925): end **11:59 p.m. ET 2027-01-09**.
  - BIS Affiliates Rule stay (FR 2026-22793, 91 FR 70789): "until January 10, 2027".
  - MOFCOM–GAC 公告**2026年**第58号 suspends the 2025 export-control package (2025 Nos. 55–58, 61, 62; scope of 公告2025年第70号): end **2027-01-10 Beijing**, first uncovered day 1/11. ⚠️ 公告2026年第58号 is the suspension; 公告2025年第58号 is the battery package it suspends.
  - MOFCOM 令2026年第4号, Hanwha Ocean US-unit countermeasures suspended 2 more months from 11/10: **about 2027-01-10** (a duration, not a date).
  - MoT special port fees on US ships (2025 No. 54) and its investigation (No. 55): **2027-01-10**, Chinese press quoting the text, MoT primary unread.
- **Diesel and refining (BRENT commission, DOCKET 11/20):** my crack estimate is BRENT's input; Russian producer ban through 1/31/2027 (SIG-W-20261031-001).
- **Still open:** breadth rerun not run; MARKET_DATA Brent, gas and USD/JPY cells blank (BRENT, SAM own); `PUBLISHED.tsv` last rows 11/19 12:17 ET and no further publication possible until a permitted chain source exists.
- **Tuesday morning 12/01 (PROME prome-9a, D:L1305; session henry-2026-12-01-285aad5a):** leg 2 armed at 11:15 ET, then graded NOT MET at 11:31 ET (HY 360 first published; marker NOT FIRED; second TERRY packet); VIX 11/30 21.96 and S&P 7,344.73 confirmed at Cboe and FRED; ISM Nov graded on my bands; RED's packet partly accepted; inbox 16 → 0 (RED, ISHM, 14 WALTER cards); COR-20261201-01 NO-OP. KB ML-HEN-267 to -272. Packets: TERRY, PROME. Dashboard not republished (no close-level change).
- **Tuesday close 12/01 (Will's own window, session henry-d2):** close graded (§ TUE 12/01 CLOSE); WALTER 025 noted, 028 info-only; HOMER FMHPI October noted (ML-HEN-274). **TERRY answered NO CARD (18:16 ET, its NOTE.md §7, b25f8b04b6):** CRWV put spread and the VIX add are unchanged; no TERRY card expresses a rates-only break. ⚠️ My TERRY packet (aa16cfb311) is stamped "written 18:2x ET", a typed stamp; the wall clock read 18:16 ET when TERRY read it. The packet is TERRY's filed record and is left as sent; this line corrects it.
- **Wednesday boot 12/02 (Will's own window, 10:01 ET):** 12/01 legs confirmed (§ WED 12/02 MORNING); WALTER lane 9 → 0 (001 acted, 005 noted, 006 acted, 010 acted, 012 noted, 040, 011, 014, 015 info-only); general inbox empty; corrections rc 0; no prediction overdue. KB ML-HEN-276 to -280. 11/30 close block rotated to `STATUS_COLD.md` § ROT-12/02 (read cap).
- **Wednesday afternoon and close 12/02 (session henry-6c, peer-message window, no full boot; desktop, Claude Code, Opus 5.5):** KREW/QUBE levels seam answered to DAEDALUS (3e5820b800: item 1 PARTLY ACCEPT, dealer-gamma levels on either fund stay HENRY's; item 2 ACCEPT scoped), and Will then ruled WQ-816 A (PROME copy filed); WALTER 017–031, 033, 040 consumed (KB ML-HEN-283, -284, -286); **12/02 close graded cell A ⇒ 50 / 5 / 10 / 35** (§ WED 12/02 CLOSE, ML-HEN-285); § TUE 12/01 CLOSE rotated (ROT-12/02e). General inbox opened at closeout, both carried: PROME ADP calendar row (🟡, next session) and VULCAN who-pays legs (asked by Fri 12/04).
- **Thursday boot 12/03 (henry-82 [6ed35f], launched from AGENTS/HENRY, Will's prompt 13:50 ET):** 12/02 cells confirmed (§ THU 12/03); WALTER lane 8 → 0 (002, 003, 005, 007 acted; 043, 008 noted; 015, 016 info-only); WALTER 005 ACTION answered by packet; COR-20261202-03, -04 and COR-20261203-01 receipted NO-OP (rc 0 after); general inbox 5 → 1 (QUBE ask withdrawn by QUBE, QUBE seam note, KREW rerun FYI, PROME ADP ask done: ECON_CALENDAR ADP row added with the next date UNVERIFIED, ADP's schedule unreadable here); VULCAN legs carried to Fri 12/04. KB ML-HEN-287 to -289. Rotated ROT-12/03 for the read cap.
- **Next:** (1) VULCAN who-pays legs 1–4 by **Fri 12/04** ('no read' allowed; HEN-36 FCF owner). (2) **Payrolls Fri 12/4 08:30 ET**, then grade HEN-65 at the 12/4 close (FRED SP500 by 12/8; S&P must close at or under 6,700, 9.4% under 13:50 ET). (3) Mon 12/7: vendor RSP and KRE closes vs official 16:00 close (Arca 23x5); fund-volume flag UNRELIABLE from 12/7. (4) FOMC 12/9 (HEN-63) and the 50/5/10/35 buckets; CPI 12/10; PPI 12/15; PCE November 12/23; HEN-61 12/31; MOFCOM No. 59 2027-01-27; D:L823 2027-02-18. (5) `credit_monitor.py` price-only fund proxy: **repair PENDING (Will 12/02)** until it reproduces HYG 11/30 → 12/01 +0.02% market (76.62 → 76.24 plus $0.395001) and LQD −0.66% (plus $0.439215). (6) ECON_CALENDAR rebuild before 12/21 (ADP and January payrolls dates); DAEDALUS K38–K52; registering the broadening letter (enumerate the middle band).
- **Runtime (11/30, desktop DESKTOP-BC6EF81):** Claude Code, Opus 5.5 (`claude-opus-5-5`); SendMessage deferred, loadable. Working: vendor quotes and bars; FRED CSV; Cboe daily-price history CSV (redirect followed); Treasury par: `…/interest-rates/current-month/par-yield-curve/csv/current-month.csv` (200 on 12/01 18:14 ET); the old `daily-treasury-rates.csv/2026/all?…` URL now returns 404 (BOND's `curve_1201.py` uses the new paths). Disabled in code: Cboe delayed-quote JSON. Blocked: cmegroup.com. Not used: Quartr, web search.
