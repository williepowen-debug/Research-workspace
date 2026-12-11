# VIOLET STATUS

**As of:** December 11, 2026 (Friday), 16:3x ET (from `date` 16:32 at start of write). PROME spawn (session violet-5b under prome-5b, desktop, Claude Code, Opus 5.5), Tier 1 due-row wake on D:L1463 and D:L1464.
- **Close basis:** Cboe History **12/10 complete** (VIX **26.23**, VIX9D/VIX 1.0804, VIX3M/VIX **0.9848**, VVIX 115.52, SKEW **140.11**, COR1M 26.25; pulled 16:03 ET 12/11). History corrected 6 cells of my 12/10 TICK row. **12/11 figures are vendor TICK** (read 16:32 ET); VX settle 12/11 same-day.
- **Credit:** HY first-published **376 [12/10]** (read 16:04 ET 12/11; ALFRED initial vintage not queried), 365 [12/09], 348 [12/03] [LIQUID owns]; CCC 13.81 [12/10]. HYG +0.22% on 12/11 (context only).
- **Sources:** ⛔ investing.com, www.cftc.gov and Cboe's quote service are on the fleet stop list and disabled in my scripts. Root amendment WQ-897 A (12/11) now allows ONE ordinary logged try per session at a stopped site; not used this session. MOVE is **yfinance only, UNCORROBORATED**; CFTC VIX positioning has **no source** after the 12/01 report (KB-VIO-432). The Cboe History file answered normally 12/11 (HTTP 200, client research-bot/1.0).
- **Last real data refresh:** 2026-12-11 (Cboe History through 12/10; 12/11 TICK and VX settle). Thesis **v4.1.15** (12/11). Last KB-VIO-435.

## BOTTOM LINE

**Both due predictions graded on Cboe History 12/10 (KB-VIO-435, [grade](research/2026-12-11_history-grade/GRADE.md)):**
- **VIO-PRED-12 FALSE** (close under 20.00 on 12/10, made at 40%): History close **26.23**. Brier 0.16.
- **VIO-PRED-13 TRUE** (any close ≥ 25.00 12/07-12/11, made at 25%): 26.23 [12/10] settles it; the 12/11 row is not needed. Brier 0.5625.
- **+30% in 5 sessions, credit flat: NOT MET.** VIX +42.09% (18.46 [12/03] → 26.23 [12/10]) met, but **HY widened +28bp to 376** [12/10], over the +25bp limit. **Correction to my 12/10 read: credit did join on 12/10 (+11bp on the day).** Not a credit event (the thesis size condition is +100bp); the closed KB-VIO-328 watch is not reopened.
- **VIX3M/VIX inversion: MET on History 12/10 (0.9848)**, a peak-marker on my record (KB-VIO-034). Broadcast via NEXUS CROSS-DOMAIN to LIQUID and HENRY.

**12/11 (vendor TICK, 16:32 ET): the fade started.** VIX **23.25 (−11.4%)**, VIX3M/VIX **1.0417** (contango again at 3 months), VIX9D/VIX 1.0017, VVIX 106.25, COR1M 22.11; VX Z6 settled **23.2551**, F7 22.6516 (M1:M2 −2.60%, backwardation narrowing from −5.59%). SPY +0.26%, QQQ +1.26%, NVDA +1.56%.

**One of the five fade-view invalidators I sent TERRY on 12/10 is met (HY 370+, at 376).** The other four are not (VVIX, COR1M twice, inversion twice, MOVE with yields). Packet to TERRY 12/11.

**Forward view (unscored, to the 12/16 expiry close):** 23 or lower **about 50%**; 23 to 28 **about 40%**; 28 or higher **about 10%**. Why: Z6 prices 12/16 at about 23.3 and the curve normalized; against it, credit widened on 12/10 and its 12/11 cell is not out. **What would change my mind:** HY 12/11 cell at 380 or more; a VIX close back over 26; VIX3M/VIX under 1.00 again; VVIX over 120.

No Will decision, trade, threshold or letter change; $0 moved.

## SIGNAL DASHBOARD

| Metric | Latest value | Basis / interpretation |
|---|---:|---|
| VIX | **23.25** [12/11 TICK]; **26.23** [12/10]; 20.73 [12/09] | [CONF Cboe History through 12/10]. |
| VIX9D / VIX3M / VIX6M | 23.29 / 24.22 / 24.89 [12/11 TICK]; **28.34 / 25.83 / 25.84** [12/10] | 9D/VIX 1.0017 [12/11 TICK], **1.0804** [12/10]; 3M/VIX 1.0417 [12/11 TICK], **0.9848** inverted [12/10]. |
| VX futures | Z6 **23.2551**, F7 **22.6516** [12/11 settle]; Z6 24.7949 [12/10] | M1:M2 **−2.60%** backwardation [12/11]; Z6 expires 12/16. |
| VVIX | **106.25** [12/11 TICK]; **115.52** [12/10] | [CONF History through 12/10]. 120 not met. |
| SKEW | **140.11** [12/10]; 137.02 [12/09] | [CONF History]; back over 140. RED owns FT-10. 12/11 not published. |
| MOVE | **87.61** [12/11, yfinance only]; 86.07 [12/10] | UNCORROBORATED. BOND owns rates. |
| OVX / OVX:VIX | 40.02 / **1.70** CALM [12/11 TICK] | ovx.py. |
| JPY RV10 / FXY IV/RV | RV10 4.13%, CALM; IV/RV 3.16x (off-hours FXY quotes, STALE) [12/11]; USD/JPY 161.37 | SAM owns substance. |
| Implied correlation | COR1M **22.11** [12/11 TICK]; **26.25** [12/10 History]; 15.46 [12/09] | Over 25 on one History close. |
| Credit (owner refs) | HY **376** [12/10], 365 [12/09], 348 [12/03]; CCC 13.81 [12/10] | [CONF FRED; LIQUID owns]. |
| SPY / QQQ / NVDA | 705.36 / 640.57 / 127.53 [12/11 vendor 16:22] | HENRY owns index; context only. |
| CFTC VIX futures | Report **12/01**: lev-money net −35,622, p35.9, NORMAL | ⛔ cftc.gov stopped (KB-VIO-432). |

## GATE STATUS

| Instrument | State | Existing letter / limit |
|---|---|---|
| VIX regime line 30 (SETTLE) | FIRED 11/20 (35.89); **NOT re-fired** (26.23 [12/10]) | |
| VIX regime line 40 | **NOT FIRED** | |
| VIX +30% in 5 days, credit flat | **NOT MET on History** (window to 12/10: VIX +42.09%, HY +28bp > +25bp); window to 12/11 +7.3% TICK | 🔴 HENRY, RED: no send (credit not flat). |
| VIX3M/VIX cash inversion | **MET 12/10 History (0.9848)**; 12/11 TICK 1.0417 | 🔴 LIQUID, HENRY as a peak-marker: NEXUS CROSS-DOMAIN 12/11. |
| VVIX 120 daily | **NOT MET** (115.52 [12/10 History]) | |
| RED-FT-10 / FT-06 / RED-29; WL-01, WL-02 | **RED-owned** | SKEW 140.11 [12/10]; VIX 26.23 [12/10]. |
| Regime-shift outbound row | **🟠 RISING_VOL**; no change | |
| Credit-vol WATCH (KB-VIO-328) | **CLOSED 11/17, not reopened** (HY 376 [12/10], precedent KB-VIO-406) | |
| Path-A VIX<20 filter | No gate (WQ-611 A) | |
| OVX/VIX canary · JPY canary | **CALM / CALM** | Context only. |
| Cheap-tail alert | **DORMANT** (12/10 2/4) | OPEN (4/4) is Will's decision via TERRY. |
| DIET / STRICT coiled spring | **NOT MET** | KB-VIO-418. |
| GATE-LIQ-076 leg W3, my MOVE record | VIX over 20 on History through 12/10 | LIQUID grades; MOVE yfinance only. |
| VIO-PRED-11 | OPEN: 12/16 (50% frozen; my view about 3%) | `workbook/PREDICTIONS.tsv`. |
| VIO-PRED-12 / -13 | **FALSIFIED / CONFIRMED** 12/11 | [grade](research/2026-12-11_history-grade/GRADE.md). |
| BIN-A / BIN-B | **STUCK / BLOCK ACTIVE** | CCC 13.81% [12/10]. |

## CONVERGENCE MATRIX

**Convergence Score: 29/50** (10 vectors × 5), **PROVISIONAL on 12/11 TICK**, re-scored 12/11: credit 2→3, implied correlation 4→3, VVIX 3→2, front curve 5→4. Was 31/50 [12/10 TICK].

| Vector | Score | Dated basis |
|---|---|---|
| Rates vol | 🔴🔴 **5** | MOVE 87.61 [12/11 yfinance only], over the F1 line 72.41. |
| Credit | 🟠 **3** | HY 376 [12/10], +28bp from 348 [12/03], back at the 11/20 level. |
| SKEW / tail pricing | 🟡 **2** | SKEW 140.11 [12/10 History], at the 140 line. |
| Oil vol | 🟡 **2** | OVX/VIX 1.70 CALM [12/11 TICK]. |
| Positioning | 🟡 **2** | CFTC 12/01 NORMAL; ⚠️ STALE (source stopped). |
| Implied correlation | 🟠 **3** | COR1M 26.25 [12/10 History] → 22.11 [12/11 TICK]. |
| Equity concentration | 🔴🔴 **5** | HENRY owns; not re-read by me since 11/27 (kept, stale). |
| VVIX | 🟡 **2** | 106.25 [12/11 TICK]; 115.52 [12/10 History]. |
| Front curve | 🔴 **4** | VX Z6 over F7 −2.60% [12/11 settle]; VIX3M/VIX 1.0417 [12/11 TICK], inverted 12/10 only. |
| JPY carry | ⚪ **1** | RV10 CALM. |

## REGIME STATUS AND DRIFT

**RISING_VOL on Cboe History 12/04 to 12/10** (21.67, 23.26, 21.83, 20.73, 26.23); 12/11 TICK 23.25. Path: 35.89 [11/20] → 18.21 [12/02] → 26.23 [12/10] → 23.25 [12/11 TICK].
- **12/10 carrier: correlation first; credit joined modestly** (+11bp to 376); rates vol did not.
- **Second-leg test:** HY 370 met (376); COR1M over 25 met on one History close; VVIX 120 and an oil shock not met.

## POSITIONS

Position truth is off-repo (Will and the broker), with the separately dated FORGE mirror and TERRY owning trade construction. No VIX-linked line in the mirror (read 12/09). **$0 moved.** My 12/11 packet to TERRY reports the one invalidator met; it reads no level on any held line.

## RESEARCH QUEUE AND OPERATING LIMITS

1. **Next boot (12/14 or after):** backfill Cboe History 12/11 (TICK → SETTLE; re-score the matrix); HY 12/11 cell (380 or more changes my view); NVDA 12/11 expiry vs its implied move (not done 12/11).
2. **12/16:** December expiry (Z6 SOQ vs 23.2551 settle 12/11), VIO-PRED-11 resolves (D:L1228), L441 M1:M2 recheck.
3. **Sources owed (KB-VIO-432):** a second MOVE source; a CFTC VIX positioning replacement. WQ-897 A (12/11) permits one ordinary logged try per session at a stopped site; read `PROME/registry/SITE_STOPS.md` and the ruling first.
4. **Will's three studies from 12/03, carried:** MOVE vs VIX catch-up; VIX round trip with the S&P 5%+ under its high; index vs single-name implied vol. 12/10 adds a correlation-led spike that credit joined late.
5. **OPEN tool defects:** `implied_corr.py` and `vix_options.py` stamp the wall-clock date (KB-VIO-395 class; 12/11 implied_corr labelled a 16:2x tick SETTLE). `backfill.py` writes a blank-basis yfinance row for today when run intraday (12/11; superseded by thresholds.py). MAINTENANCE.md at 303 lines (cap about 300): rotate before the next structural entry.
6. **Will-facing artifacts:** the vol cheat-sheet and Operating Picture have not been republished since the 12/10 spike; owed.
7. **C2:** validator cannot check ledgers other than KB (known limitation).

**Done 12/11:** boot (four instruction files through the bounded reader); Cboe History pull; VIO-PRED-12 and -13 graded; +30% and inversion lines graded; 12/10 backfill (6 cells corrected); 12/11 close read; inbox 1 filed; TERRY packet; memo to PROME.
