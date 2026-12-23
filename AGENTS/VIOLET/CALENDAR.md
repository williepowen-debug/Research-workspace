# VIOLET CALENDAR

Updated December 23, 2026. Machine twin: [CATALYSTS](workbook/CATALYSTS.tsv) (canonical). At least one HIGH/MEDIUM row must sit within 14 calendar days (`scripts/forward_calendar_check.py`, KB-VIO-353). Resolved entries before December 2026: `archive/CALENDAR_RESOLVED_2026.md`; earlier header text: git history.

## ACTIVE FORWARD CATALYSTS

| Date | Event | Impact | VIOLET checkpoint |
|---|---|---|---|
|Dec 30 (Wed)|FOMC minutes of the December 8-9 meeting, 14:00 ET (Fed calendar, read 12/23)|MEDIUM|VIX9D/VIX before, the close after; thin year-end trading. HENRY owns the substance.|
|Jan 15, 2027 (Fri)|VIO-PRED-14 window ends (a VIX close at or above 20.00 from 12/21)|MEDIUM|Grade on Cboe History; 55% as made.|
|Jan 20, 2027 (Wed)|VIX January expiration (AM SOQ, VX F7 final)|MEDIUM|F7 settled 19.0050 [12/23].|
|Mar 17, 2027 (Wed)|VIX March expiration and M1:M2 historical-average re-check (KB-VIO-310, KB-VIO-440)|LOW|Replace 5.6 only if the median differs by more than 0.5 points.|

## RESOLVED — fired catalysts and their grades

- **December 23 BEA release (08:30 ET):** fired. Core PCE +0.2% m/m, 3.4% y/y; Q3 GDP +4.3%. Not a volatility event: VIX 17.10 at 08:30 and 17.29 at 09:00 ET (vendor); it fell after the stock open to about 15.7 (vendor, PROVISIONAL). VIX9D/VIX the night before 0.8646. HENRY grades core PCE. [Read](research/2026-12-23_after-close/READ.md), KB-VIO-455.
- **December 21 post-expiry read (DOCKET line 1756):** fired. Certified on Cboe History 12/22: VIX 17.00, VIX9D/VIX 0.8724, VIX3M/VIX 1.1700, VVIX 87.38; S&P +0.66% (vendor), the first move under 1% after five over 1%. Index option open interest fell 13.7% net across the expiry, not 24.9%. [Read](research/2026-12-21_post-expiry/READ.md), KB-VIO-449.
- **December 18 quarterly options expiry, Nasdaq-100 trade, BOJ decision:** fired. VIX **17.39** (confirmed on Cboe History 12/19), VIX3M/VIX 1.1668, G7 over F7 +4.11%. 24.9% of S&P index option contracts expired (vendor chain), 94% of them on the opening settlement. Dealer gamma not established. BOJ rose to 1.5% (SAM); yen canary CALM. [Read](research/2026-12-18_expiry-micron/READ.md), KB-VIO-443, KB-VIO-445.
- **December 17 Micron FQ1 FY27:** fired. Implied ±6.9%, realized -6.2%, 0.90 of implied; VIX9D/VIX 0.9558 and no index event premium. VULCAN owns the results. KB-VIO-444.
- **VIO-PRED-11 graded (D:L1228):** fired 21:21 ET 12/16. **FALSIFIED** on Cboe History: highest close 11/23 to 12/16 is 28.29 [11/25], not over 35.89; 12/16 VIX **23.77** (VIX3M 24.51, VIX9D 23.25). Forecast 50%, Brier 0.25. A 21:13 ET read got a stale CDN copy ending 12/15. [Grade](research/2026-12-16_postclose/GRADE.md), KB-VIO-442.
- **December 16 VIX December expiration (AM SOQ):** fired. **Final settlement 24.58** (Cboe settlement CSV, read 14:24 ET), −0.66% against the 12/15 Z6 settle 24.7431, −3.23% against the 12/15 VIX close 25.40. Orderly; retail sales the same morning (0.0% m/m) gave no jolt. VIO-PRED-11 not graded: one cell left. M1:M2 average re-checked, median 5.77, 5.6 kept. [Read](research/2026-12-16_preclose/READ.md), KB-VIO-440.
- **December 14 Oracle results and December 15 PPI:** fired. VIX 23.25 → 24.61 → 25.40 [12/11, 12/14, 12/15 History]; Oracle itself rose 9.86% on 12/15 (QUBE), so the rise was broad selling and not a funding re-test. COR1M 27.37, HY 391. KB-VIO-438.
- **December 12 federal funding lapse:** resolved. H.R. 1520 signed Sat 12/12, government funded through 2027-03-19 (WALTER SIG-W-20261212-005, White House notice read at source by WALTER); the weekend gap was hours at most and no workday or scheduled release was lost. Markets were closed; no vol read. KB-VIO-437.
- **December 10 November CPI (08:30 ET):** fired. Core +0.24% m/m, headline −0.08% (PROME's BLS API index read; core 2.9% y/y). Not the cause of the day: VIX made its **low 19.89 at 09:41 ET**, an hour after the print, with the S&P at its high; yields and MOVE fell all day. Then a chip-led slide: VIX high 26.53 (13:40), close **26.3 to 26.39** (vendor TICK, +27% vs 20.73 [12/09 History]); VIX3M/VIX 0.98 inverted; VX Z6 settle 24.79 vs F7 23.41 (backwardation). Cause NOT ESTABLISHED (WALTER SIG-W-20261210-009). VIO-PRED-12 grades on Cboe History 12/10. [Read](research/2026-12-10_vix-flash/READ.md), KB-VIO-434.
- **December 10 Huang classified House Intelligence hearing:** set for 14:00 ET per WALTER, after most of the fall; no gradeable primary. VULCAN owns.
- **December 9 FOMC (14:00 ET):** fired. +25bp (98% priced, ORACLE); 2027 median dot 4.625, forward guidance dropped (HENRY). Vendor TICK: VIX 21.38 (13:55) → 22.75 (14:30) → 22.80 (15:30) → **21.08** (15:57), −3.4% vs 21.83; VIX9D peak 25.02 → 22.47; MOVE 93.51 → 88.88 (yfinance only). FOMC premium out in a late rally; 10-Q and CPI premium still in (9D/VIX about 1.066). History confirms tonight. [Read](research/2026-12-09_fomc-10q-day/CATCHUP.md), KB-VIO-431.
- **December 9 Nvidia Q3 FY27 10-Q (extended deadline):** **filed 16:41:29 ET** (EDGAR 0001045810-26-000101), after the close; 8-K Item 5.02 at 16:39:34 ET (event 12/07). NVDA 12/11 straddle ±7.20% at the close (unchanged all day); 25-delta skew 8.3 → 10.8. After hours 123.00 to 135.67, 134.00 at 16:43 (+0.8%). Content and on-time grade VULCAN's. The 12/10 open carries the reaction with CPI.
- **December 4 Nvidia 10-Q deadline (graded 12/04 evening):** no 10-Q; NT 10-Q accepted 16:45:13 ET (read at EDGAR). **Carrier test NOT MET:** VIX9D/VIX under 1 on History 12/02 (0.9663) and 12/03 (0.9745); the 12/04 re-bid to 1.0406 (TICK) came from the day's chip selloff; no close above 35.89. 10-Q re-dated to Dec 9. [Grade](research/2026-12-04_nvda-nt10q-payrolls/GRADE.md), KB-VIO-422.
- **December 4 November payrolls (08:30 ET):** −6K (BLS API, first print). QQQ −2.64% close to close, 2.20× the 1.20% straddle, but +0.27% across the release: the move was the AI and chip selloff. VIX 21.67 (vendor, TICK), VIX9D/VIX 1.0406. KB-VIO-422.
- **December 3 Huang Senate Banking testimony (10:00 ET):** fired. VIX's day high 21.87 came at 07:55 ET, **before** the hearing; the low 18.06 at 12:50 ET came as QQQ made its high. Volatility was sold through it. VIX9D/VIX close 0.9755 (TICK), the 1.05 carrier line not approached; VIX 18.40 close (TICK). NVDA −1.3% intraday with QQQ +0.9%: single-name. KB-VIO-420.

## DATA REFRESH SCHEDULE

| Feed | Required evidence |
|---|---|
| Spot VIX complex | Vendor values are provisional; `settle_ledgers.py` (first boot step) writes the official closes from Cboe History |
| SKEW | Grade when dated archive bar exists; no guaranteed publication hour |
| VX futures | Keep settlement date and both contract symbols; compare matched pairs across rolls |
| MOVE | yfinance only, UNCORROBORATED; investing.com is stopped (one try a session by hand, `move.py --try-primary`) |
| FRED credit/rates | Inspect each series' frontier; never carry an outage across a later successful pull |
| CFTC positioning | publicreporting.cftc.gov, asked every boot; no synthesized holiday schedule |
| VIX OI / FXY IV | Regular-hours usable chain; zero OI and stale quotes do not support a conclusion |
| Registered reads | `workbook/PREDICTIONS.tsv` points to frozen criteria; future evidence remains pending |

Sources: [Fed](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm), [BOJ](https://www.boj.or.jp/en/mopo/mpmsche_minu/index.htm), [Citadel](https://www.citadelsecurities.com/news-and-insights/global-market-intelligence/september-setup/), [BLS](https://www.bls.gov/news.release/archives/cpi_09112026.htm).
