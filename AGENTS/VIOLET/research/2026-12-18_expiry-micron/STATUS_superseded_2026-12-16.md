> Superseded STATUS of 2026-12-16 21:23 ET, kept verbatim. Not current.

# VIOLET STATUS

**As of:** December 16, 2026 (Wednesday), 21:23 ET (from `date`), after the close. PROME spawn (prome-f70, laptop, Claude Code, Opus 5.5), D:L1228 grade wake. **VIO-PRED-11 GRADED FALSIFIED on Cboe History** (Brier 0.25; [grade](research/2026-12-16_postclose/GRADE.md)). **12/16 Cboe History:** VIX **23.77** (−6.42%), VIX9D 23.25 (9D/VIX 0.9781), VIX3M 24.51 (3M/VIX **1.0311**). **12/16 vendor only (fetch.py 21:13 ET, PROVISIONAL):** VIX6M 25.09, VVIX 99.89, SKEW 139.52 (SKEW History had no 12/16 row at 21:22 ET); S&P 6,974.08 (+1.17%, HENRY owns). Body below is the pre-close read of 14:33 ET unless marked.
- **Source events 12/16:** `cdn.cboe.com/api/global/us_indices/...` now answers 307 to **`cdn-api.cboe.com`** (same path); the History file there answered 200, but a 21:13 ET read got a stale CDN copy ending 12/15 although the file was changed 21:10:52 ET; the 21:21 ET read had the row. Check Last-Modified before calling a row unposted. Cboe's delayed-quote path (already STOPPED) got one ordinary try under WQ-897 A and returned a Cloudflare block page (403 "Attention Required!"): stopped again, not retried this session.
- **Close basis:** Cboe History **12/15 complete** (VIX **25.40**, VIX9D/VIX 1.0252, VIX3M/VIX **1.0169**, VVIX 105.82, SKEW **135.63**; pulled 14:24 ET 12/16). The vendor's 25.40 at the 12/15 close agreed. VX settles 12/15; December final settlement 12/16.
- **Credit:** HY **391 [12/15]**, CCC 13.70 [12/15] (FRED read 14:26 ET 12/16) [LIQUID owns].
- **Sources:** Cboe History and settlement files and FRED answered 12/16. ⛔ investing.com and Cboe's quote service stay on the stop list; MOVE is **yfinance only, UNCORROBORATED**. www.cftc.gov is open again (WQ-897 A); `cftc_cot.py` now allows one ordinary try per session after a stop (TESTED offline, not independently verified; no live request yet).
- **Last real data refresh:** 2026-12-16 (Cboe History VIX, VIX3M, VIX9D through 12/16, others through 12/15; December settlement 12/16; CFTC report 12/08; FRED through 12/15). Thesis **v4.1.16** (12/16). Last KB-VIO-442.

## BOTTOM LINE

**The 12/10 spike did not finish fading: VIX closed 24.61 [12/14] and 25.40 [12/15] as the S&P 500 made its lowest close since April (6,893.46 [12/15, HENRY]).** The index is under its 11/20 close while VIX is 10.49 points lower than that day. VIX3M/VIX **1.0169**, not inverted; VVIX 105.82. Regime **RISING_VOL** (status 🟠). Full read: [READ.md](research/2026-12-16_preclose/READ.md).

**New since 12/13:**
- **The selling is broad.** COR1M **27.37** [12/15], the highest close since 11/20. SKEW fell 8 points to 135.63 the same day: crash insurance did not join.
- **Credit widened five sessions running**, HY 365 [12/09] to **391** [12/15]. LIQUID reads it as in line with stocks and names no event.
- **December VIX expiry settled at 24.58 [12/16]**, −0.66% against the last settle (24.7431). Orderly.
- **Two of my five 12/13 change-my-mind lines were met:** HY 380 [12/11] and COR1M over 25 [12/15]. Not met: VIX over 26, VIX3M/VIX under 1.00, VVIX over 120.

**Forward view (unscored, written before the 12/16 close).** To Fri 1/15: at least one VIX close at 30 or more **about 33%** (base 30%); at least one at 20 or less **about 40%** (base 43%). To Fri 12/18: 28 or more about 8%, under 20 about 7%. **Why the small lean to stress:** credit, breadth and a new index low. Three earlier cases of a new correction low with a calmer VIX (2001, 2008 twice) reached 32.84, 31.01 and 28.54 within 21 sessions; n = 3, filter chosen after the fact. **Against:** VIX was falling this afternoon, no crowded VIX short, January future 23.75 [12/15], holiday weeks. **Changes my mind:** VIX3M/VIX under 1.00, HY over 400 or VVIX over 120; the other way, the S&P over 7,037 with HY under 376. The 12/11 view to the 12/16 close (23 or lower 50%, 23 to 28 40%, 28 or higher 10%) is graded after the close.

**VIO-PRED-11** (a close over 35.89, 11/23 to 12/16, frozen 50%): **FALSIFIED 12/16 on Cboe History:** highest close 11/23 to 12/16 is 28.29 [11/25]; 12/16 close 23.77. Forecast 50%, **Brier 0.25**. The 11/20 inversion marked the episode high to the December expiry; base set now 4 of 8. My unscored 12/11 view landed in its 23-to-28 bin (40%).

**Tradeable: NO new trade.** No Will decision, threshold or letter change; $0 moved.

## SIGNAL DASHBOARD

| Metric | Latest value | Basis / interpretation |
|---|---:|---|
| VIX | **25.40** [12/15]; 24.61 [12/14]; 23.25 [12/11] | [CONF Cboe History through 12/15]. |
| VIX9D / VIX3M / VIX6M | **26.04 / 25.83 / 26.10** [12/15]; 25.27 / 25.06 / 25.54 [12/14] | 9D/VIX **1.0252**, 3M/VIX **1.0169** [12/15 History]; inverted 0.9848 on 12/10 only. |
| VX futures | Z6 final **24.58** [12/16 settlement]; F7 **23.7489**, G7 **23.5444** [12/15 settle] | F7 over G7 **−0.86%** [12/15]; Z6 over F7 was −4.02%. F7 expires 1/20. |
| VVIX | **105.82** [12/15]; 105.09 [12/14] | [CONF History]. 120 not met. |
| SKEW | **135.63** [12/15]; 143.61 [12/14] | [CONF History]; one close under 140. RED owns FT-10. |
| MOVE | **92.60** [12/15], 92.36 [12/14], yfinance only | UNCORROBORATED. BOND owns rates. |
| OVX / OVX:VIX | 40.45 / **1.59** CALM [12/15] | Cboe History. |
| JPY RV10 / USD/JPY | RV10 **4.36%** (p14.6), CALM; USD/JPY 161.76 [12/15 vendor close] | SAM owns substance; FXY option vol 12.0% against realized 3.29% [12/16 14:27 ET intraday]: an event premium ahead of the BOJ 12/18. |
| Implied correlation | COR1M **27.37** [12/15]; 24.43 [12/14] | [CONF History]. Highest close since 11/20 (36.05). |
| Credit (owner refs) | HY **391** [12/15], 385 [12/14], 380 [12/11]; CCC 13.70 [12/15] | [CONF FRED read 14:26 ET 12/16; LIQUID owns]. |
| SPY-class index · NVDA | S&P 6,893.46 · NVDA 119.22 [12/15] | HENRY owns the index; NVDA vendor close, context only. |
| CFTC VIX futures | Report **12/08**: lev-money net **−23,489**, p54.5; dealer −6,814 (p4.5); asset managers +36,855 (p98.1); NORMAL | [CONF CFTC, read 12/13]. Next report (12/15) Fri 12/18 15:30 ET. |

## GATE STATUS

| Instrument | State | Existing letter / limit |
|---|---|---|
| VIX regime line 30 (SETTLE) | FIRED 11/20 (35.89); **NOT re-fired** (23.77 [12/16 History]) | |
| VIX regime line 40 | **NOT FIRED** | |
| VIX +30% in 5 days, credit flat | **NOT MET** (to 12/14 +5.8%; to 12/15 +16.4%, 21.83 → 25.40; to 12/16 +14.7%, 20.73 → 23.77 History) | 🔴 HENRY, RED: no send. |
| VIX3M/VIX cash inversion | MET 12/10 only (0.9848); **1.0311 [12/16 History]** | 🔴 LIQUID, HENRY as a peak-marker: sent 12/11. |
| VVIX 120 daily | **NOT MET** (105.82 [12/15]) | |
| Credit +50bp, VIX unmoved | **NOT MET** (HY +43bp from 348 [12/03]; VIX moved 18.46 → 25.40) | |
| RED-FT-10 / FT-06 / RED-29; WL-01, WL-02 | **RED-owned** | SKEW 135.63, VIX 25.40 [12/15]. |
| Regime-shift outbound row | **🟠 RISING_VOL**; no change | |
| Credit-vol WATCH (KB-VIO-328) | **CLOSED 11/17, not reopened** | |
| Path-A VIX<20 filter | No gate (WQ-611 A) | |
| Path-B read | **NOT Path B** [12/15]: HY +31bp in five sessions, broad fall | KB-VIO-438; asked by SIG-W-20261215-020. |
| OVX/VIX canary · JPY canary | **CALM / CALM** | Context only. |
| Cheap-tail alert | **DORMANT** (2/4 [12/14], 1/4 [12/15]) | OPEN (4/4) is Will's decision via TERRY. |
| DIET / STRICT coiled spring | **NOT MET** (SKEW under 140 [12/15]) | KB-VIO-418. |
| GATE-LIQ-076 leg W3 | VIX over 20 on every History close 12/04 to 12/15 | LIQUID grades. |
| VIO-PRED-11 | **FALSIFIED** 12/16 on History: high 28.29 [11/25], 12/16 23.77; Brier 0.25 | [grade](research/2026-12-16_postclose/GRADE.md); D:L1228. |
| VIO-PRED-12 / -13 | **FALSIFIED / CONFIRMED** 12/11 | [grade](research/2026-12-11_history-grade/GRADE.md). |
| BIN-A / BIN-B | **STUCK / BLOCK ACTIVE** | CCC 13.70% [12/15]. |

## CONVERGENCE MATRIX

**Convergence Score: 31/50** (10 vectors × 5), **on Cboe History 12/15** (was 29 on 12/11: credit and implied correlation each up one).

| Vector | Score | Dated basis |
|---|---|---|
| Rates vol | 🔴🔴 **5** | MOVE 92.60 [12/15 yfinance only], over the F1 line 72.41. |
| Credit | 🔴 **4** | HY 391 [12/15], five sessions wider, over the 377 [11/25] that scored 4. |
| SKEW / tail pricing | 🟡 **2** | SKEW 135.63 [12/15 History]; one close under 140 is usually noise. |
| Oil vol | 🟡 **2** | OVX/VIX 1.59 CALM [12/15]. |
| Positioning | 🟡 **2** | CFTC 12/08 lev-money p54.5, NORMAL. |
| Implied correlation | 🔴 **4** | COR1M 22.11 [12/11] → 27.37 [12/15], rising two sessions, highest since 11/20. |
| Equity concentration | 🔴🔴 **5** | HENRY owns; not re-read by me since 11/27 (kept, stale). |
| VVIX | 🟡 **2** | 105.82 [12/15 History]. |
| Front curve | 🔴 **4** | VIX9D/VIX 1.0252, VIX3M/VIX 1.0169 [12/15]; F7 over G7 −0.86% [12/15 settle]. |
| JPY carry | ⚪ **1** | RV10 4.36% CALM [12/15]. |

## REGIME STATUS AND DRIFT

**RISING_VOL on Cboe History 12/04 to 12/15** (21.67, 23.26, 21.83, 20.73, 26.23, 23.25, 24.61, 25.40). Path: 35.89 [11/20] → 18.21 [12/02] → 26.23 [12/10] → 25.40 [12/15].
- **Carrier: broad selling with credit alongside**, not one name: Oracle rose 9.86% on 12/15 (QUBE) while the equal-weight S&P fund fell 1.33%.
- **Second-leg test:** HY 370 met (391 [12/15]); COR1M over 25 met on two History closes (12/10, 12/15); VVIX 120 and an oil shock not met.

## POSITIONS

Position truth is off-repo (Will and the broker), with the separately dated FORGE mirror and TERRY owning trade construction. No VIX-linked line in the mirror (read 12/09). **$0 moved.**

## RESEARCH QUEUE AND OPERATING LIMITS

1. **Thu 12/17 morning:** write the 12/16 `VX_DAILY` row from Cboe History once SKEW's 12/16 row is posted (all six closes, SETTLE basis); VVIX, SKEW, VIX6M, COR1M 12/16 History closes. Fetch at `cdn-api.cboe.com` (the old host redirects); the quote service stays stopped, so `thresholds.py` needs its quote leg skipped or it re-requests a stopped path.
2. **Thu 12/17:** HY 12/16 cell about midday (over 400 changes my view); Micron after the close, read NVDA and SMH implied moves and VIX9D/VIX before it.
3. **Fri 12/18:** quarterly expiry, Nasdaq-100 reconstitution trade, BOJ; CFTC 12/15 report after 15:30 ET (`cftc_cot.py --boot`, the first live use of the new guard). Post-expiry surface again Mon 12/21.
4. **Register or not:** a dated forecast on a VIX close at 30 or more by 1/15, once the 12/16 close fixes the starting point.
5. **Sources:** a second MOVE source (KB-VIO-432, investing.com stays stopped). Read `PROME/registry/SITE_STOPS.md` before any first fetch.
6. **Will's three studies from 12/03, carried:** MOVE vs VIX catch-up; VIX round trip with the S&P 5%+ under its high; index vs single-name implied vol. 12/10 adds a correlation-led spike that credit joined late.
7. **OPEN tool defects:** `implied_corr.py` and `vix_options.py` stamp the wall-clock date: on a weekend run they write a row dated the run day with Friday's data (12/13: both rows removed before commit; KB-VIO-395 class). `backfill.py` writes a blank-basis yfinance row for today when run intraday.
8. **Will-facing artifacts:** the vol cheat-sheet and Operating Picture have not been republished since the 12/10 spike; owed.
9. **C2:** validator cannot check ledgers other than KB (known limitation).

**Done 12/16 (after close, 21:13 to 21:23 ET, prome-f70):** VIO-PRED-11 graded FALSIFIED on Cboe History (Brier 0.25); thesis v4.1.16; no line or gate fired on 12/16; inbox 0 → 0; KB-VIO-442. **Closeout guard: VX_DAILY gapcheck RED for 12/16 is CORRECT and intended**: SKEW's History row for 12/16 was not posted at 21:22 ET, and the tool writes a SETTLE row only with all six closes; its suggested repair (`backfill.py --spot-only`) writes a vendor-basis row. The row is written from History on Thu 12/17.

**Done 12/16 (pre-close):** 12/14 and 12/15 on History; window high for VIO-PRED-11; December settlement; M1:M2 average re-checked, 5.6 kept (KB-VIO-440); inbox 5 → 0; CFTC guard changed and MAINTENANCE rotated; catalysts fired and three added.
