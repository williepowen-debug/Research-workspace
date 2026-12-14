# VIOLET STATUS

**As of:** December 13, 2026 (Sunday), 21:08 ET (from `date` in the writing command). PROME spawn (label violet-d2f under prome-d2f, desktop, Claude Code, Opus 5.5), Monday-readiness sweep on Will's word 20:38 ET 12/13 (`PROME/plans/2026-12-13_monday-readiness-sweep-BRIEF.md`). Markets closed; nothing below is live.
- **Close basis:** Cboe History **12/11 complete** (VIX **23.25**, VIX9D/VIX 1.0017, VIX3M/VIX **1.0417**, VVIX 106.25, SKEW **140.92**; pulled 21:07 ET 12/13). History confirmed my 12/11 TICK row except SKEW (140.11 carried from 12/10 → 140.92). VX settle 12/11.
- **Credit:** HY first-published **376 [12/10]** (FRED read 21:06 ET 12/13; the 12/11 cell is not out, expected about Mon 12/14) [LIQUID owns]; CCC 13.81 [12/10].
- **Sources:** **www.cftc.gov answered** one ordinary request 21:05 ET 12/13 (HTTP 200, client research-bot/1.0; open again under WQ-897 A, Will's word 12/11); my `cftc_cot.py` still refuses the host while `workbook/CFTC_SOURCE_STOP.txt` exists (guard change owed). ⛔ investing.com and Cboe's quote service stay on the stop list; MOVE is **yfinance only, UNCORROBORATED**. Cboe History files answered 21:07 ET 12/13. FRED answered but slowly (3 min for the credit set; boot's 61 s credit step timed out).
- **Last real data refresh:** 2026-12-13 (Cboe History through 12/11; CFTC report 12/08; FRED through 12/10). Thesis **v4.1.15** (12/11). Last KB-VIO-437.

## BOTTOM LINE

**Sunday read: the 12/10 spike is fading on the record, and nothing over the weekend changes the vol picture.** Cboe History 12/11: VIX **23.25** (−11.4% from 26.23), VIX3M/VIX **1.0417** (back in contango at 3 months after one inverted close), VVIX 106.25, SKEW 140.92. The VX front is still in backwardation (Z6 23.2551 over F7 22.6516, −2.60% [12/11 settle]). Regime **RISING_VOL** (status 🟠).

**New since 12/11:**
- **CFTC report 12/08 (released Fri 12/11):** leveraged money net short **−23,489** (p54.5 of 3 years), down from −35,622 on 12/01; flag NORMAL. Speculators covered 12,133 contracts of VIX short into the spike: no crowded short-vol position left to unwind.
- **Nvidia 12/11 weekly expiry:** −3.98% close to close (132.82 [12/09] → 127.53 [12/11], vendor) against ±7.20% priced; realized 0.55x implied.
- **Stopgap signed Sat 12/12** (funded to 2027-03-19; WALTER SIG-W-20261212-005): the 12/12 catalyst row resolved; PPI 12/15 and retail sales 12/16 go ahead.
- **Nasdaq-100 reconstitution** (relayed by VULCAN, secondary source): CoreWeave and four others leave before the open 12/21; index funds trade it into the **12/18 close, the same session as December quarterly expiry and the BOJ decision**.

**Forward view (unscored, to the 12/16 expiry close), unchanged from 12/11:** 23 or lower **about 50%**; 23 to 28 **about 40%**; 28 or higher **about 10%**. Why: Z6 prices 12/16 at about 23.3, the curve is normal at 3 months and speculators are no longer heavily short. Against it: Oracle reports Monday after the close and Micron Thursday, in a week whose last selloff was chip-led and correlation-first. **What would change my mind:** HY 12/11 cell at 380 or more; a VIX close back over 26; VIX3M/VIX under 1.00 again; VVIX over 120; COR1M back over 25.

**VIO-PRED-11** (a close over 35.89, 11/23 to 12/16, frozen 50%): needs +54% from 23.25 in three sessions; my view about 1% (was about 3% on 12/11, three sessions fewer). Resolves on the 12/16 Cboe History close.

No Will decision, trade, threshold or letter change; $0 moved.

## SIGNAL DASHBOARD

| Metric | Latest value | Basis / interpretation |
|---|---:|---|
| VIX | **23.25** [12/11]; 26.23 [12/10]; 20.73 [12/09] | [CONF Cboe History through 12/11]. |
| VIX9D / VIX3M / VIX6M | **23.29 / 24.22 / 24.89** [12/11]; 28.34 / 25.83 / 25.84 [12/10] | 9D/VIX **1.0017**, 3M/VIX **1.0417** [12/11 History]; inverted 0.9848 on 12/10 only. |
| VX futures | Z6 **23.2551**, F7 **22.6516** [12/11 settle] | M1:M2 **−2.60%** backwardation; Z6 expires 12/16 (AM SOQ). |
| VVIX | **106.25** [12/11]; 115.52 [12/10] | [CONF History]. 120 not met. |
| SKEW | **140.92** [12/11]; 140.11 [12/10] | [CONF History]; just over the 140 line. RED owns FT-10. |
| MOVE | **87.59** [12/11, yfinance only] | UNCORROBORATED. BOND owns rates. |
| OVX / OVX:VIX | 40.02 / **1.72** CALM [12/11] | ovx.py, read 21:01 ET 12/13. |
| JPY RV10 / USD/JPY | RV10 **4.21%** (p13), CALM; USD/JPY 161.56 [12/11 vendor close] | SAM owns substance; FXY IV leg STALE (off-hours quotes). |
| Implied correlation | COR1M **22.11** [12/11]; 26.25 [12/10] | Over 25 on one History close only. |
| Credit (owner refs) | HY **376** [12/10], 365 [12/09], 348 [12/03]; CCC 13.81 [12/10] | [CONF FRED read 21:06 ET 12/13; LIQUID owns]. 12/11 cell not out. |
| SPY / QQQ / NVDA | 705.36 / 640.57 / 127.53 [12/11 vendor] | HENRY owns index; context only. |
| CFTC VIX futures | Report **12/08**: lev-money net **−23,489**, p54.5; dealer −6,814 (p4.5); asset managers +36,855 (p98.1); NORMAL | [CONF CFTC FinFutWk.txt, read 21:05 ET 12/13]; was −35,622 p35.9 [12/01]. |

## GATE STATUS

| Instrument | State | Existing letter / limit |
|---|---|---|
| VIX regime line 30 (SETTLE) | FIRED 11/20 (35.89); **NOT re-fired** (23.25 [12/11]) | |
| VIX regime line 40 | **NOT FIRED** | |
| VIX +30% in 5 days, credit flat | **NOT MET** (window to 12/11: 21.67 [12/04] → 23.25, +7.3%; to 12/10 VIX met but HY +28bp > +25bp) | 🔴 HENRY, RED: no send. |
| VIX3M/VIX cash inversion | MET 12/10 only (0.9848); **1.0417 [12/11]** | 🔴 LIQUID, HENRY as a peak-marker: sent via NEXUS 12/11. |
| VVIX 120 daily | **NOT MET** (106.25 [12/11]) | |
| RED-FT-10 / FT-06 / RED-29; WL-01, WL-02 | **RED-owned** | SKEW 140.92 [12/11]; VIX 23.25 [12/11]. |
| Regime-shift outbound row | **🟠 RISING_VOL**; no change | |
| Credit-vol WATCH (KB-VIO-328) | **CLOSED 11/17, not reopened** (HY 376 [12/10]) | |
| Path-A VIX<20 filter | No gate (WQ-611 A) | |
| OVX/VIX canary · JPY canary | **CALM / CALM** [12/11] | Context only. |
| Cheap-tail alert | **DORMANT** (2/4 [12/11]: SKEW and event legs only) | OPEN (4/4) is Will's decision via TERRY. |
| DIET / STRICT coiled spring | **NOT MET** | KB-VIO-418. |
| GATE-LIQ-076 leg W3, my MOVE record | VIX over 20 on History through 12/11 | LIQUID grades; MOVE yfinance only. |
| VIO-PRED-11 | OPEN: resolves on the 12/16 close (50% frozen; my view about 1%) | `workbook/PREDICTIONS.tsv`; D:L1228. |
| VIO-PRED-12 / -13 | **FALSIFIED / CONFIRMED** 12/11 | [grade](research/2026-12-11_history-grade/GRADE.md). |
| BIN-A / BIN-B | **STUCK / BLOCK ACTIVE** | CCC 13.81% [12/10]. |

## CONVERGENCE MATRIX

**Convergence Score: 29/50** (10 vectors × 5), **on Cboe History 12/11** (no longer provisional; unchanged from the 12/11 TICK score). Positioning re-read on the CFTC 12/08 report; score unchanged.

| Vector | Score | Dated basis |
|---|---|---|
| Rates vol | 🔴🔴 **5** | MOVE 87.59 [12/11 yfinance only], over the F1 line 72.41. |
| Credit | 🟠 **3** | HY 376 [12/10], +28bp from 348 [12/03], back at the 11/20 level. |
| SKEW / tail pricing | 🟡 **2** | SKEW 140.92 [12/11 History], at the 140 line. |
| Oil vol | 🟡 **2** | OVX/VIX 1.72 CALM [12/11]. |
| Positioning | 🟡 **2** | CFTC 12/08 lev-money p54.5, NORMAL (fresh; short covered from p35.9). |
| Implied correlation | 🟠 **3** | COR1M 26.25 [12/10] → 22.11 [12/11]. |
| Equity concentration | 🔴🔴 **5** | HENRY owns; not re-read by me since 11/27 (kept, stale). |
| VVIX | 🟡 **2** | 106.25 [12/11 History]. |
| Front curve | 🔴 **4** | VX Z6 over F7 −2.60% [12/11 settle]; VIX3M/VIX 1.0417 [12/11], inverted 12/10 only. |
| JPY carry | ⚪ **1** | RV10 4.21% CALM [12/11]. |

## REGIME STATUS AND DRIFT

**RISING_VOL on Cboe History 12/04 to 12/11** (21.67, 23.26, 21.83, 20.73, 26.23, 23.25). Path: 35.89 [11/20] → 18.21 [12/02] → 26.23 [12/10] → 23.25 [12/11].
- **12/10 carrier: correlation first; credit joined modestly** (+11bp to 376); rates vol did not. 12/11: the fade began with the 3-month curve back in contango.
- **Second-leg test:** HY 370 met (376 [12/10]); COR1M over 25 met on one History close; VVIX 120 and an oil shock not met.

## POSITIONS

Position truth is off-repo (Will and the broker), with the separately dated FORGE mirror and TERRY owning trade construction. No VIX-linked line in the mirror (read 12/09). **$0 moved.** My 12/11 packet to TERRY reports the one invalidator met; it reads no level on any held line.

## RESEARCH QUEUE AND OPERATING LIMITS

1. **Mon 12/14:** Monday boot (`boot.py`; the credit step may time out at 61 s, run `fred_fetch.py --summary` alone, about 3 min 12/13); HY 12/11 cell (380 or more changes my forward view); vendor close read after 16:30 ET (quotes lag about 15 min); History 12/14 that evening.
2. **Tue 12/15:** Oracle reaction (results Mon after the close): VIX, VIX9D/VIX, COR1M at the open and close.
3. **Wed 12/16:** December expiry SOQ vs Z6 23.2551 [12/11 settle] (Cboe settlement CSV); VIO-PRED-11 resolves on the 12/16 History close (D:L1228); L441 M1:M2 recheck.
4. **Thu 12/17 to Fri 12/18:** Micron after the close 12/17; quarterly expiry, Nasdaq-100 reconstitution trade and BOJ on 12/18.
5. **Sources:** `cftc_cot.py` guard to the one-try-per-session form so the 12/15 report (released Fri 12/18) can be read (D:L1621); a second MOVE source (KB-VIO-432, investing.com stays stopped). Read `PROME/registry/SITE_STOPS.md` before any first fetch.
6. **Will's three studies from 12/03, carried:** MOVE vs VIX catch-up; VIX round trip with the S&P 5%+ under its high; index vs single-name implied vol. 12/10 adds a correlation-led spike that credit joined late.
7. **OPEN tool defects:** `implied_corr.py` and `vix_options.py` stamp the wall-clock date: on a weekend run they write a row dated the run day with Friday's data (12/13: both rows removed before commit; KB-VIO-395 class). `backfill.py` writes a blank-basis yfinance row for today when run intraday. MAINTENANCE.md at 303 lines (cap about 300): rotate before the next structural entry.
8. **Will-facing artifacts:** the vol cheat-sheet and Operating Picture have not been republished since the 12/10 spike; owed.
9. **C2:** validator cannot check ledgers other than KB (known limitation).

**Done 12/13 (Sunday catch-up):** boot (four instruction files through the bounded reader); inbox 2 → 0 (VULCAN packet, WALTER card 016); Cboe History 12/11 backfill (SKEW corrected); CFTC 12/08 read (one ordinary request); NVDA expiry graded against its implied move; 12/12 catalyst resolved and the week of 12/14 added; readiness packet to PROME.
