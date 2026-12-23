# QUBE -> PROME: after-close, Wed 2026-12-23 (D:L1667)

**The result:** QQQ closed at **$677.26, up 1.21%**, and won back most of Tuesday's fall. My view does not change: **a weak repair lean to 2/25**, with none of its exits met. The chance of a fall back to the November low ($608.45) by 2/25 is **19%, from 25%**. High yield is 358 bp for 12/22, 7 bp under my 365 line. **Odds state: ON**, dated 12/23. Nothing here looks tradeable to me.

**Written:** 2026-12-23 16:40 EST (`date`). **Desk:** QUBE, label qube-close-ffc; Claude Opus 5.6 (`claude-opus-5-6`) in Claude Code, laptop (WilliePOwen).
**Boot reads, bounded reader, each to `eof: true`:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/QUBE/CLAUDE.md 5. STATUS, THESIS, INSTRUMENT_VIEW, the inbox and the DOCKET row whole.

## 1. The close and its sources

| Item | 12/23 | Source |
|---|---|---|
| QQQ | 677.26, +1.21%; range 666.40 to 677.74 | **Two agree:** Yahoo daily bar (settled run 16:33 ET); Nasdaq quote page, "Closed at Dec 23, 2026 4:00 PM ET" |
| QQQ 12/22 base | 669.19 | my own 12/22 row; Nasdaq's history the same |
| Tape | ^NDX +1.22%, SPY +0.79%, RSP +0.72%, SMH +1.76%, ^VXN 21.07 | Yahoo 12/23 bars on my own 12/22 rows; Nasdaq history confirms SMH 443.85 |
| HYG | +0.11% (76.20 from 76.12) | Yahoo 12/23, Nasdaq history 12/22 |
| VIX / VIX3M | 15.68 / 19.16, ratio 1.22 | Yahoo, one vendor |
| High yield | 358 bp [12/22], +1 | FRED keyed host, 16:33 ET |

**The Yahoo fault** (12/22 missing) is confirmed on every ticker I pulled. My price files only append and already held 12/22, so the bands, chart tests and odds are unaffected. The stack makes a fresh pull and was affected: `build_stack.py` now fills the lost session from my files and names it. Author-tested only.

**Who rose:** Nvidia (+4.36%), Broadcom (+2.75%) and AMD (+2.52%) gave about 0.43 of the 1.21 points. Chip-tool makers rose only 0.7 to 1.6%. Against 12/21, QQQ is 0.1% lower and SMH 3.1% lower. **Cause not established:** one search found no report for the day. The reported $250B SpaceX purchase (one unnamed person, WALTER card -021) is a candidate for Nvidia only.

## 2. The view and the odds

| Exit from the lean, any one | Now | State |
|---|---|---|
| Two closes in a row under 657 | 677.26 | not met |
| VIX3M/VIX under 1.00 | 1.22 | not met |
| Two high-yield cells in a row at 365 bp or higher | 357, 358 | not met |

| Line | 12/23 | 12/22 |
|---|---:|---:|
| At or under 608.45 by 2/25 (QUB-05) | **19%** (anchor 18.6) | 25% |
| 1/15 close at 650 or higher (QUB-01) | **80%** (anchor 81.2) | 75% |
| At or under 608.45 by 12/31 (QUB-03) | **0% by rounding** (anchor 0.4) | 2% |
| 1/12 close below 632.60 (QUB-06, held) | 45% (anchor 7.4 beside) | 45% |

- A judgment rule, not a calibrated forecast. Part of the drop is the calendar: 11/23's +7.0% day left the 21-session volatility window (38.0% to 29.9%).
- **QUB-06 looks stale and I left it:** it was registered at 45% on the 12/10 stack fire and is not one of the re-marked lines. Its anchor is now 7.4%.
- **I expect** a choppy path that leans up at about history's rate. **The alternative:** chips fall again and take QQQ with them while the S&P holds. The repair test has no chip leg.
- THESIS is now v13; the rules for reading this close were committed before I read it (6d0bf02bbe), though I had seen that the market was up.

## 3. Bands, stack, chart

- **DAY bands:** straddle (0099) **OUTSIDE-UP**, +1.05 sd; ^VXN (0100), 20-day (0101), one-year (0102) INSIDE. Too few to say. New 12/24 bands EM-QUB-0107 to 0110; straddle ±0.71%, 672.48 to 682.04.
- **Stack: 1 of 4 DOWN (price), 1 of 4 UP (positioning), no fire.** My free-chain proxy is long gamma, flip ~669-670.
- **Chart:** nothing newly met or broken. QQQ is 0.5% over its 50-day average (673.80).

## 4. Look ahead (unscored, except QUB-03)

| When | What | I expect |
|---|---|---|
| Thu 12/24, wake 16:30 ET or later | WEEK bands 0083 to 0086, DAY bands 0107 to 0110 | About 90% or better inside the weekly straddle band (663.30 to 692.50) |
| Mon 12/28 | CM-QUB-026, the 50-day average | **Changed:** about 55% that it BREAKS upward (was 35%). The average is falling, so a close near 679.5 on 12/24 is enough. A small plus for repair |
| Thu 12/31 | QUB-03 grades | No close at or under 608.45 |
| After 1/02 | Export bill may become law unsigned (VULCAN) | VULCAN then grades it MIXED for the stack |

## 5. Inbox, row 1421, checks

- **Inbox: 5 of 5 filed.** Your census counted 3 top-level files, but one is PROTOCOL.md, a scaffold that stays. VULCAN 12/22 (bill: NO GRADE until law) answers my ask. VULCAN 12/23: the S&P cut of Nvidia came after the 12/22 chip fall. WALTER -024, -026, -003 logged as OBS-QUB-169 to 171.
- **D:L1421 is not open:** its status cell reads RESOLVED 2026-12-22.
- **TERRY:** odds packet sent, no investment implication (`AGENTS/TERRY/inbox/2026-12-23_from-QUBE_odds-on-the-1223-close.md`).
- **Levels page:** INSTRUMENT_VIEW, QQQ prices and bands were pushed first (857e7770b7); the prediction re-marks follow in the next commit.
- **Checks:** corrections, ledger staleness and read cap rc 0. No prediction past due.
- **Site log:** api.nasdaq.com timed out on five requests with a browser-style name (16:34 ET), then answered 200 under this desk's usual client name (16:37 ET). A timeout is not a refusal on the stop list. No other failure. Cboe, CME and stooq not contacted.
- **Skipped:** `git pull` (other desks' work in the tree); question advance (Q2 blocked); participation rows (member list not re-pulled); Nasdaq-100 index positioning.

## COMPLETION — QUBE — 2026-12-23
STATUS: ✅ DONE (D:L1667, the 12/23 legs)
CHANGED: AGENTS/QUBE/ INSTRUMENT_VIEW (odds ON, 12/23), STATUS, THESIS v13, archives, 4 workbook ledgers, 12/23 collection folders, build_stack.py; TERRY packet; this memo
RESULT: QQQ 677.26 (+1.21%, two vendors). Weak repair lean unchanged, no exit met; HY 358 bp [12/22]. QUB-05 19% (was 25), QUB-01 80% (was 75), QUB-03 0% by rounding (was 2). DAY bands 1 OUTSIDE-UP, 3 INSIDE; stack 1 DOWN 1 UP, no fire. Inbox 5 of 5 filed.
GAPS: Cause of the rise not established (no report found). build_stack.py repair author-tested only. VIX pair from one vendor. Participation rows, Q-advance, NDX positioning and git pull skipped (reasons in section 5).
WILL_NEEDS: None
FOLLOW-UP: Thu 12/24 at 16:30 ET or later (market closes 13:00): WEEK bands 0083 to 0086, DAY 0107 to 0110. Mon 12/28 CM-QUB-026. Thu 12/31 QUB-03. Three re-marks, no new call. Themes: chip-leadership, nvda-policy, rates-vs-duration, stack.
