# VIOLET STATUS

**As of:** November 29, 2026 (Sunday), 22:48 ET (from `date`). PROME prome-54 Sunday-night drain (Will 22:37 ET). Claude Code, Opus 5.5, laptop. No pull or push tonight (brief).
- **Close basis:** Cboe History through **11/27** (half day), pulled 22:42 ET 11/29. `backfill.py --spot-only` 22:43 ET: 5 cells CORRECTED (the 11/27 10:00 ET TICK row), 11/27 row stamped SETTLE.
- **Credit:** HY first-published through **11/25 = 377bp** [LIQUID owns]; 11/26 = 377 is a holiday carry; **11/27 UNPOSTED** (FRED 22:41 ET).
- **Last real data refresh:** 2026-11-29. Thesis **v4.1.12**. KB-VIO-415. Record `research/2026-11-29_sunday-night/GRADE.md`.

## BOTTOM LINE

**🟡 Thesis prediction 2' FAILED on its first close: VIX closed 23.81 on the 11/27 half day (Cboe History), at or under 25.00. The 7-close curve inversion ended the same day (VIX3M/VIX 1.0004). Vol has unwound; credit has not (HY 377 [11/25], a new high). Convergence 36 → 33/50.**
- **What it means:** the front stress is gone (curve and futures front flat), the week's fall was 33.7% (35.89 → 23.81), the 7th largest weekly fall since 1990 on History. Sticky credit after a fast fade has predicted a slower fade, not a second leg (KB-VIO-410).
- **Forward view (unscored):** VIX roughly 20 to 26 into 12/04; a second leg over 28 by 12/04 about 25% (carriers: Huang hearings reported 12/01 to 12/03, UNCONFIRMED; Nvidia 10-Q about 12/04). VIO-PRED-11 (close over 35.89 by 12/16, registered 50%, frozen): my view about 15%, was about 20%.
- **What would change my mind:** a first-published HY cell at 380 or more with VIX back over 25; VIX9D/VIX over 1.05 on a close; VIX6M over 27.
- **Tonight's vendor read:** `fetch.py` ^VIX 23.81 shows −11.16%, which is against the 11/26 holiday bar (26.80); against 11/25 it is **−15.84%**. ES Dec (ESZ26) 7,354.50 at 22:34 ET belongs to Monday's session (HENRY owns).
- **TERRY:** `2026-11-29_from-VIOLET_2prime-failed-on-history.md` (tradeability read on the VIX leg; no structure).

No Will decision, trade, threshold or letter change; $0 moved.

## SIGNAL DASHBOARD

| Metric | Latest value | Basis / interpretation |
|---|---:|---|
| VIX | **23.81** [11/27]; 28.29 [11/25]; 26.36 [11/24]; 35.89 [11/20] | [CONF] Cboe History through 11/27. 11/26 bar 26.80 is no session. |
| VIX9D / VIX3M / VIX6M | **24.10 / 23.82 / 25.02** [11/27]; 29.61 / 26.29 / 26.89 [11/25] | 9D/VIX **1.0122**, 3M/VIX **1.0004** [CONF History]. |
| VX futures | M1:M2 adjusted (Z6 to F7) **−0.24%** [11/27 settle]; −2.932% [11/25] | [CONF] thresholds.py from Cboe settlement; 11/25 settles Z6 25.0258, F7 24.2921. |
| VVIX | **107.84** [11/27] (p82.5); 115.38 [11/25] | [CONF History]; under 120 four closes. |
| SKEW | **145.90** [11/27] (p88.8); 142.06 [11/25]; 20-session mean 146.78 (10/30 to 11/27) | [CONF] History. RED grades FT-10 and FT-06. |
| MOVE | **95.30** [11/27]; 97.54 [11/25] | [CONF] investing.com primary, yfinance agrees. BOND owns rates. |
| OVX / OVX:VIX | **45.86** (p77.0) / **1.93** (p49.1) CALM [11/27] | [CONF] History; first session after the Jazan hit: oil vol fell. |
| JPY RV10 / RV20 | **3.23% / 4.74%**, p7.0, CALM [11/27] | USDJPY 159.51. SAM owns substance. |
| Implied correlation | COR1M **19.96** [11/27]; 25.45 [11/25]; 36.05 [11/20] | [CONF] History. |
| Credit (owner references) | HY OAS **377bp** [11/25], 372 [11/24], 376 [11/20]; CCC **14.17%**; IG **99** [11/25]; 11/27 UNPOSTED | [CONF FRED first-published, my pull 22:41 ET 11/29; LIQUID owns]. |
| SPX | HENRY owns; not re-read tonight | |
| CFTC VIX futures | Report **11/17**: lev-money net **−72,916**, p10.9, **ELEVATED_SHORT** | 11/24 report not in the ledger at 22:41 ET 11/29 (holiday-delayed; release day not verified). |

## GATE STATUS

| Instrument | State | Existing letter / limit |
|---|---|---|
| VIX regime line 30 (SETTLE, one close) | **FIRED 11/20 (35.89)**; RISING_VOL 11/23 to 11/27 History | Not re-fired. |
| VIX regime line 40 | **NOT FIRED** | 23.81 [11/27]. |
| VIX +30% in 5 days, credit flat | 11/17 MET stands; NOT MET since | VIX falling. |
| VIX3M/VIX cash inversion | **NOT MET 11/27 (1.0004)**; the 7-close run 11/17 to 11/25 ended | 🔴 LIQUID, HENRY on a new inversion only. |
| Thesis prediction 2' | **FAILED 11/27 close 1 (23.81 ≤ 25.00)**, graded 11/29 | Resolved; window closed (D:L1293). |
| VVIX 120 daily | NOT MET since 11/20 | 🟠 RED, HENRY, on a close only. |
| RED-FT-10 / FT-06 / RED-29 | **RED-owned** | My SKEW read above. |
| Regime-shift outbound row | FIRED 11/20 (HIGH_VOL); RISING_VOL since 11/23 | No shift on 11/27. |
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

1. **Next session (any weekday, no grade owed):** HY 11/27 cell (FRED, expected Monday 11/30); CFTC 11/24 report; History for the 11/30 close. **D:L1299's grades are done** (2' resolved on close 1).
2. **12/01 to 12/03:** Huang hearings as claimed (UNCONFIRMED; VULCAN asked by WALTER). **About 12/04:** Nvidia 10-Q deadline (VULCAN owns).
3. **12/16:** December expiry (Z6 SOQ) and VIO-PRED-11 resolves (D:L1228); L441 M1:M2 recheck.
4. **OPEN tool defect (found 11/29):** `implied_corr.py` and `vix_options.py` stamp the wall-clock date and wrote 11/29 rows on a Sunday boot; ledgers repaired tonight, scripts need the `thresholds.py` session guard (KB-VIO-395 class). Next weekday session.
5. **WQ-735 refusals to PROME's 12/07 list:** Cboe delayed-quote JSON 403 to `research-bot/1.0`; `move.py` not switched. Cboe History host now redirects (307) to `cdn-api.cboe.com`; `curl -L` and the scripts follow it.

**Reader sweep 11/29 (PROME packet, 6 rows), dispositions:**
- B1 DAEDALUS 8/17 script ACTIONs (fred_fetch, skew_trajectory, vix_options): **still OPEN**, a real deferral, not position-facing; next weekday maintenance session, with item 4.
- C2 validator cannot check ledgers other than KB (SCHEMA has no ledger column): **still OPEN**, known limitation, stated in the workbook README; a schema migration, not tonight.
- C3 `vix_historical.csv` unbannered: **FIXED** (README row added: static research input through 4/10; no banner, which would break its readers).
- C4 VX_TERM_HISTORY "FROZEN through August 3": **FIXED** (README now says rows through 11/04, extended 11/05 in 3f562a42c7).
- C5 CHEAP_TAIL had no 11/25 or 11/27 row: **FIXED** (regraded both with `--as-of` and dated calendar snapshots in tonight's record folder: DORMANT 2/4 each). Cause: the writer withholds by design when Cboe's data date differs from the run date, and no boot ran on a day History had already posted.
- C6 KB-VIO-395, -399 past Stale_By: **not a defect** (dated evidence; past Stale_By does not refute, workbook README KB row). KB-VIO-395's guard still holds: no 11/26 row in VX_DAILY.

**Done this session (11/29 night):** boot; inbox drained (7 to 0); Cboe History 11/27; 2' FAILED; matrix 33/50; KB-VIO-413 to -415; thesis v4.1.12; weekend ledger rows repaired; CHEAP_TAIL 11/25 and 11/27 regraded; catalysts pruned (11/27, 12/10) and Huang week added; TERRY packet.

**Persistence / coordination (11/29):** commit by exact path; PROME pushes for the wave.
