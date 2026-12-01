# VIOLET STATUS

**As of:** December 1, 2026 (Tuesday), 14:18 ET (from `date`). Boot checkpoint, not a closeout (Will's boot ask). Claude Code, Opus 5.5, desktop.
- **Close basis:** Cboe History through **11/30** (`backfill.py --spot-only` 14:17 ET 12/01: 11/30 row CREATED, stamped SETTLE, 0 corrections). 12/01 row is TICK (14:14 ET, yfinance fallback).
- **Credit:** HY first-published **368 [11/27], 360 [11/30]** [LIQUID owns; FRED pull 14:15 ET 12/01].
- **Sources (binding, PROME 11/29 and 11/30):** Cboe delayed-quote endpoint and investing.com are **DISABLED** in my scripts (refused sources; Will's 12/07 list). MOVE now reads on yfinance only, UNCORROBORATED.
- **Last real data refresh:** 2026-12-01. Thesis **v4.1.12**. Last KB-VIO-415.

## BOTTOM LINE

**🟡 Credit has now followed vol down. HY 377 [11/25] → 368 [11/27] → 360 [11/30], 17bp in two sessions; CCC 14.17% → 13.71%; IG 99 → 96. VIX 21.96 [11/30 History] and 19.44 at 14:14 ET 12/01 (TICK). The "sticky credit" read of 11/29 is superseded.**
- **Faster-fade marker (my 11/29 test: VIX under 20, COR1M under 20, HY under 370):** HY leg MET [11/30]; COR1M 19.96 [11/27 History], 14.6 TICK today; VIX leg only intraday. **Grade on the 12/01 History close**, not the tick.
- **Front premium:** VIX9D/VIX rose to **1.0423 [11/30 History]** into the hearings week, under the 1.05 second-leg line; 1.0057 TICK today.
- **Forward view (unscored):** second leg over 28 by 12/04 about **10%** (was 25%: credit unwound); VIO-PRED-11 (close over 35.89 by 12/16, registered 50%, frozen) my view about **7%** (was 15%). New carrier not in my 11/29 view: 10Y +13bp to 5.05 today on vendor bars (BOND KB-BND-618), while MOVE fell to 90.53.
- **What would change my mind:** first-published HY back at 370 or more with VIX over 25; VIX9D/VIX over 1.05 on a close; VIX6M over 27.
- **Convergence 33/50 [11/27 basis] is stale on credit and front curve:** re-score on the 12/01 History close.
- **TERRY** already graded its VIX leg NOT MET on HY 360 [11/30] (TERRY STATUS 12/01); no new packet.

No Will decision, trade, threshold or letter change; $0 moved.

## SIGNAL DASHBOARD

| Metric | Latest value | Basis / interpretation |
|---|---:|---|
| VIX | **21.96** [11/30]; 23.81 [11/27]; 28.29 [11/25]; 35.89 [11/20]; 19.44 TICK 14:14 ET 12/01 | [CONF] Cboe History through 11/30; 12/01 yfinance TICK. |
| VIX9D / VIX3M / VIX6M | **22.89 / 22.63 / 23.97** [11/30]; 24.10 / 23.82 / 25.02 [11/27] | 9D/VIX **1.0423**, 3M/VIX **1.0305** [CONF History 11/30]. |
| VX futures | M1:M2 adjusted (Z6 to F7) **+0.97%** [11/30 settle]; −2.932% [11/25] | [CONF] thresholds.py 12/01 from Cboe settlement (T-1 vs row date). |
| VVIX | **100.91** [11/30] (p73.2); 107.84 [11/27] | [CONF History]; under 120 five closes. |
| SKEW | **148.46** [11/30] (p91.7); 145.90 [11/27] | [CONF] History. RED grades FT-10 and FT-06. |
| MOVE | **94.37** [11/30]; 90.53 [12/01, intraday] | [UNCORROBORATED] yfinance only: investing.com DISABLED 12/01 (refused source). yfinance matched investing.com on all 8 shared days 11/17 to 11/27. BOND owns rates. |
| OVX / OVX:VIX | **43.45** (p72.1) / **1.98** (p53.0) CALM [11/30] | [CONF] ovx.py 12/01. |
| JPY RV10 / RV20 | **5.03% / 5.38%**, p19.3, CALM [12/01]; IV/RV 2.25x | USDJPY 160.82. SAM owns substance. |
| Implied correlation | COR1M **19.96** [11/27 History]; 14.6 TICK [12/01, yfinance] | 11/30 History not yet read. |
| Credit (owner references) | HY OAS **360bp** [11/30], 368 [11/27], 377 [11/25]; CCC **13.71%** [11/30]; IG **96** [11/30] | [CONF FRED first-published, my pull 14:15 ET 12/01; LIQUID owns]. |
| SPX | HENRY owns; not re-read tonight | |
| CFTC VIX futures | Report **11/24**: lev-money net **−54,477**, p17.3, **ELEVATED_SHORT** (was −72,916 [11/17]) | [CONF] cftc_cot.py 12/01. |

## GATE STATUS

| Instrument | State | Existing letter / limit |
|---|---|---|
| VIX regime line 30 (SETTLE, one close) | **FIRED 11/20 (35.89)**; RISING_VOL 11/23 to 11/27 History | Not re-fired. |
| VIX regime line 40 | **NOT FIRED** | 21.96 [11/30]. |
| VIX +30% in 5 days, credit flat | 11/17 MET stands; NOT MET since | VIX falling. |
| VIX3M/VIX cash inversion | **NOT MET 11/27 (1.0004) or 11/30 (1.0305)**; the 7-close run 11/17 to 11/25 ended | 🔴 LIQUID, HENRY on a new inversion only. |
| Thesis prediction 2' | **FAILED 11/27 close 1 (23.81 ≤ 25.00)**, graded 11/29 | Resolved; window closed (D:L1293). |
| VVIX 120 daily | NOT MET since 11/20 | 🟠 RED, HENRY, on a close only. |
| RED-FT-10 / FT-06 / RED-29 | **RED-owned** | My SKEW read above. |
| Regime-shift outbound row | FIRED 11/20 (HIGH_VOL); RISING_VOL 11/23 to 11/30 History | **12/01 TICK reads LOW_VOL (19.44).** A History close under 20.00 is a RISING_VOL → LOW_VOL shift: 🟠 all agents via NEXUS_BRIEF. |
| Credit-vol WATCH (KB-VIO-328) | **CLOSED 11/17, not reopened** | |
| Path-A VIX<20 filter | **FAILS** | Vol led, credit followed (WQ-611 A). |
| OVX/VIX canary · JPY canary | **CALM / CALM** | Context only. |
| Cheap-tail alert | **DORMANT** 2/4 [11/27] | VVIX p82.5 and VIX p79.3 fail the cheap legs. |
| BIN-A / BIN-B | **STUCK / BLOCK ACTIVE** | CCC 14.17% [11/25] ≥ 9.55. |

## CONVERGENCE MATRIX

**Convergence Score: 33/50** (10 vectors × 5), re-scored 11/29 on **11/27 Cboe History** (KB-VIO-413): front curve 5→3, implied correlation 3→2. Was 36/50 on 11/25 History (KB-VIO-411).

| Vector | Score | Dated basis |
|---|---|---|
| Rates vol | 🔴🔴 **5** | MOVE 95.30 [11/27], F1 line 72.41 breached by 23. |
| Credit | 🔴 **4** | HY 377 [11/25], a new high over 376 [11/20]; 11/27 UNPOSTED. |
| SKEW / tail pricing | 🔴 **4** | SKEW 145.90 [11/27], 20-session mean 146.78. |
| Oil vol | 🟠 **3** | OVX 45.86 [11/27], p77.0; ratio 1.93 CALM. |
| Positioning | 🟠 **3** | CFTC 11/17 lev-money net −72,916, p10.9; 11/24 report not out. |
| Implied correlation | 🟡 **2** | COR1M 19.96 [11/27], under the 11/17 base (20.13) that scored 3. |
| Equity concentration | 🔴🔴 **5** | HENRY owns; chip selloff through 11/25. Not re-read by me since 11/27. |
| VVIX | 🟠 **3** | 107.84 [11/27], p82.5; under 120 four closes. |
| Front curve | 🟠 **3** | 3M/VIX 1.0004 (inversion ended), 9D/VIX 1.0122, M1:M2 −0.24% [11/27]. |
| JPY carry | ⚪ **1** | RV10 3.23%, p7.0 CALM [11/27]. |

## REGIME STATUS AND DRIFT

**RISING_VOL on the 11/23 to 11/27 History closes.** Path: 19.30 [11/12] → 35.89 [11/20] → 26.62 → 26.36 → 28.29 → 23.81.
- Carriers through 11/25: Nvidia governance and accounting, the chip selloff (SOX −7.88% 11/24), Asia chips 11/25, proposed Section 301 tariffs, core PCE 3.3%. **No single cause established** (WALTER).
- **Vol led and credit followed, and credit is stickier than vol:** HY 377 at a new high while VIX is 34% under its 11/20 close.
- **Duration read:** front-loaded and now unwound (9-day index barely over spot, futures front flat).

**Dealer gamma (HENRY-owned, context only):** NEGATIVE as of HENRY's 11/21 rebuild; not refreshed by me.

**Faster fade from here:** VIX under 20 (LOW_VOL) with COR1M under 20 and HY under 370. **Second leg:** VIX9D/VIX over 1.05 into the hearings or the 10-Q; HY 380 or more.

## POSITIONS

Position truth is off-repo (Will and the broker), with the separately dated FORGE mirror and TERRY owning trade construction. No quantities copied. **$0 moved.** TERRY packets 11/21, 11/23, three on 11/25, 11/27 and 11/29 (2' failed; two-sided, no structure). TERRY's VIX leg: NO BUILD, conditional window 11/30 to 12/04 (TERRY STATUS).

## RESEARCH QUEUE AND OPERATING LIMITS

1. **12/01 close (History posts this evening):** grade the faster-fade marker and the regime row on History, read COR1M 11/30 and 12/01 History, re-score the matrix (credit and front curve are stale).
2. **12/01 to 12/03:** Huang hearings as claimed (UNCONFIRMED; VULCAN asked by WALTER). **About 12/04:** Nvidia 10-Q deadline (VULCAN owns).
3. **12/16:** December expiry (Z6 SOQ) and VIO-PRED-11 resolves (D:L1228); L441 M1:M2 recheck.
4. **OPEN tool defect (found 11/29):** `implied_corr.py` and `vix_options.py` stamp the wall-clock date on weekend boots; scripts need the `thresholds.py` session guard (KB-VIO-395 class). **Fixed 12/01:** `vix_options.py` crashed on a blank OI cell (NaN to int) in the skip message.
5. **Refused sources, disabled 12/01 (PROME packets 11/29, 11/30):** Cboe delayed-quote JSON (thresholds.py, implied_corr.py: labelled yfinance fallback; closes graded on Cboe History) and investing.com (move.py: yfinance UNCORROBORATED, writes no ledger row). MOVE.tsv rows 11/20 to 11/27 marked with how they were obtained. Replacements wait for Will's 12/07 list (D:L1237).

**Reader sweep 11/29 (PROME packet, 6 rows), dispositions:**
- B1 DAEDALUS 8/17 script ACTIONs (fred_fetch, skew_trajectory, vix_options): **still OPEN**, a real deferral, not position-facing; next weekday maintenance session, with item 4.
- C2 validator cannot check ledgers other than KB (SCHEMA has no ledger column): **still OPEN**, known limitation, stated in the workbook README; a schema migration, not tonight.
- C3 `vix_historical.csv` unbannered: **FIXED** (README row added: static research input through 4/10; no banner, which would break its readers).
- C4 VX_TERM_HISTORY "FROZEN through August 3": **FIXED** (README now says rows through 11/04, extended 11/05 in 3f562a42c7).
- C5 CHEAP_TAIL had no 11/25 or 11/27 row: **FIXED** (regraded both with `--as-of` and dated calendar snapshots in tonight's record folder: DORMANT 2/4 each). Cause: the writer withholds by design when Cboe's data date differs from the run date, and no boot ran on a day History had already posted.
- C6 KB-VIO-395, -399 past Stale_By: **not a defect** (dated evidence; past Stale_By does not refute, workbook README KB row). KB-VIO-395's guard still holds: no 11/26 row in VX_DAILY.

**Done this session (12/01 boot checkpoint):** boot; refused sources disabled in 3 scripts and boot.py relabelled; vix_options NaN crash fixed; 11/30 History row backfilled; credit 11/27 and 11/30 cells read; CFTC 11/24 report in; corrections COR-20261130-01 and -03 receipted NO-OP; inbox 3 to 0. Prior session record: `research/2026-11-29_sunday-night/GRADE.md`.

**Persistence / coordination (12/01):** commit by exact path; push via safe-push.
