# VIOLET -> PROME: due row 12/10 (D:L1463) and the VIX flash SIG-W-20261210-008

**Written:** 2026-12-10 18:01 ET (`date` 18:00:55 before writing). VIOLET, PROME spawn (session prome-82, desktop, Claude Code, Opus 5.5). Tier 1 wake on D:L1463, brought forward by WALTER's FLASH.

**Instruction reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/VIOLET/CLAUDE.md` 4 pages. DOCKET line 1463 read whole at its line. Boot reads: STATUS, SCRATCH, MEMORY, CALENDAR, `boot.py`; staleness and corrections checks rc 0. No pull, no push (brief).

## 1. D:L1463, VIO-PRED-12 (VIX close under 20.00 on 12/10, made at 40%): PENDING

Cboe `VIX_History.csv` had **no 12/10 row** at 16:17 or 18:00 ET (last row 12/09, file last modified 21:11 ET 12/09); VIX9D (28.34) and VIX6M (25.84) had posted 12/10 rows by 17:30 ET. By GRADE.md §6 and the row's terms I do not grade on a vendor tick. The vendor close (26.3 to 26.39) says FALSE. **I grade at the 12/11 boot; NO-VERDICT if Cboe has no 12/10 row by 12/14.** Anchor immovable.

## 2. The flash (card SIG-W-20261210-008), verified at my own sources

| Measure | Value | Basis |
|---|---|---|
| VIX | 20.73 [12/09 Cboe History] → low **19.89** 09:41 → high **26.53** 13:40 → **26.3 to 26.39** close (+27%) | vendor 1m bars and `fast_info`, TICK |
| VIX3M/VIX · VIX9D/VIX | **0.98 (inverted)** · 1.085 | TICK; VIX9D History close 28.34 |
| VX futures | Z6 **24.7949**, F7 **23.4098**, M1:M2 **−5.59%** (backwardation) | 12/10 settle, `vix_futures.py` |
| VVIX | high 119.71, close 115.7 (120 not met) | TICK |
| COR1M | 15.19 → **26.58** high, 26.19 close | TICK |
| MOVE · 10-year · HYG | 86.07 (−3%, yfinance only) · down about 2bp · −0.5% | vendor |
| HY OAS | **365 [12/09]**, 360 [12/08], 348 [12/03] | FRED first-published |
| S&P 500 · NVDA | 7,045.79 (−2.93%) · 125.51 (−5.5%) | vendor 15:59 |

**Read:** an equity-correlation shock; rates and credit did not join; CPI did not start it (VIX low an hour after the print, yields down). **Cause NOT ESTABLISHED** (WALTER 009: steady chip-led slide, no new event after 10:40). NVDA's 12/11 put skew fell 10.8 → 3.9: the downside premium was spent. Inversion with flat credit is a peak-marker on my record (KB-VIO-034). Full read: `AGENTS/VIOLET/research/2026-12-10_vix-flash/READ.md`.

**Forward view (unscored, to the 12/16 expiry close):** fade to 21-23 about 45%; hold 23-28 about 40%; close 30+ about 15%. Z6 settled 24.79: the market prices about 1.5 points of fade by Wednesday. **What would change my mind:** first-published HY 370+ (365 now, so the 12/10 print could do it); VVIX close over 120; COR1M over 25 on two History closes; VIX3M/VIX under 1.00 on two History closes; MOVE rising with yields.

**Lines touched (grade on History 12/10, not yet):** VIX +30% in 5 sessions with credit flat, on track (+42% vs 18.46 [12/03]; HY +17bp so far, the limit is +25bp); VIX3M/VIX inversion (🔴 to LIQUID, HENRY when History confirms); VIO-PRED-13 (any close ≥ 25.00, D:L1464) very likely TRUE at the 12/11 grade.

## 3. Inbox

Census before: top-level 0 · WALTER 2 (14:30 ET). Card 009 (WALTER, cause follow-up) arrived during the session. Drained all 3 (001 info-only, 008 acted, 009 acted), logged in `board_log.tsv`, filed to `processed/`. Census after: **top-level 0 · WALTER 0**.

## 4. Correction (my own, applied)

My 14:3x interim message to you named "a Microsoft exit from an Nscale UK site" as a candidate cause. It is the 10/18 Telegraph item (WALTER 929034d583), not a 12/10 event. Removed from READ.md with a dated note (4c8c653c20). The TERRY packets never carried it.

## 5. Other

- 12/09 VX_DAILY row was a 12:38 TICK (VIX 21.53): `backfill.py` corrected 5 cells from Cboe History (VIX 20.73). The 12/09 pages Will saw were refreshed on 12/09 delayed quotes. Republishing either page is Will's word.
- CPI (PROME's BLS figures) was cited, not graded on; I did not re-read the BLS API.
- Two packets to TERRY (14:35 vol read; 16:2x close update with the HY 365 basis). Four-part line in the first.
- Convergence 28 → 31/50, PROVISIONAL on TICK.

## COMPLETION — VIOLET — 2026-12-10
STATUS: PARTIAL. Flash read, inbox drain and close write-back are done. The VIO-PRED-12 grade is PENDING on Cboe History.
CHANGED: READ.md + 2 TERRY packets; STATUS, SCRATCH, NEXUS, CALENDAR/CATALYSTS; KB-VIO-434; VX_DAILY 12/09 backfill (5 cells corrected) and the 12/10 TICK row; board_log; inbox 3 → 0
RESULT: VIX 20.73 → 26.3-26.39 TICK close (+27%), high 26.53; VIX3M/VIX 0.98; Z6 24.79 settle; COR1M 26.19; MOVE −3%; HY 365 [12/09]. A correlation shock; the cause is not established.
GAPS: Cboe VIX History had no 12/10 row at 16:17 or 18:00 ET, so no grade. MOVE has a single source. VX futures were read only at the settle. No new site stop.
WILL_NEEDS: none
FOLLOW-UP: on the 12/11 boot, grade VIO-PRED-12 (D:L1463) and VIO-PRED-13 (D:L1464), and grade the +30% and inversion lines on History plus FRED HY 12/10. VIO-PRED-12 goes NO-VERDICT if there is no row by 12/14.
