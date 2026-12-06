# VIOLET — session handoff

**As of:** December 5, 2026 (Saturday), 21:47 ET (from `date`). **PROME Saturday catch-up wake** (desktop; Will's word 12/05 21:36 ET); brief `PROME/reports/2026-12-05_saturday-catch-up/BRIEF.md`.
- **Task this session:** drain the inbox; confirm the regime on Cboe's 12/04 figure (D:L1462); state the armed state of D:L1463 and D:L1464.
- **Limits:** $0; no band, threshold or letter change; no pull, no push (PROME pushes); no sub-agents.
- **Canonical numbers:** [STATUS](STATUS.md). KB-VIO-424 to 426.

## CHANGES SINCE (12/04 20:07 ET → 12/05)

- Cboe History 12/04 posted: VIX **21.67**, SKEW **152.23**; equal to the TICK row (0 corrections). FRED HY frontier still 12/03 (348).
- Weekend Gulf (WALTER cards 001, 006): US F-16 lost near Hormuz, four UKMTO tanker reports off Fujairah, IRGC export line repeated. Markets closed; futures reopen Sun 18:00 ET.
- PROME 12/04 packet: Investing.com MOVE page answered PROME's one logged try (WQ-847 B).

## WHAT I DID

- 12/04 row SETTLE; **RISING_VOL CONFIRMED** (KB-VIO-424); thesis v4.1.14 + CHANGELOG; convergence 28 → 29/50 (positioning 3→2, VVIX 2→3, front curve 2→3).
- NVDA Friday-close option baseline: 12/09 straddle ±7.33%, 12/11 ±8.57%, 12/07 ±4.72% (vendor last trades, not settles).
- `move.py`: investing.com re-enabled with a stop-for-good guard and fetch log (KB-VIO-425, MAINTENANCE 12/05); one live fetch OK (MOVE 90.43 [12/04]).
- Boot kit's weekend defect recurred: `implied_corr.py` and `vix_options.py` wrote Saturday 12/05 rows copying 12/04; reverted by hand (STATUS queue item 4).
- Inbox: 4 WALTER cards + 1 PROME packet consumed (KB-VIO-426 combo log). Packets: TERRY (confirmation + Monday framing), PROME memo.

## NEXT SESSION

1. **Mon 12/07 (D:L1462 part b):** NVDA 12/09 straddle vs ±7.33%; VIX9D/VIX; OVX/VIX after the Gulf weekend; QQQ RV21 roll-off (11/05). Do not run the boot kit's `implied_corr.py`/`vix_options.py` stages on a weekend until the date guard lands (or revert their rows).
2. **Wed 12/09:** Nvidia 10-Q (EDGAR acceptance time) and FOMC 14:00 ET; **Thu 12/10** CPI, grade VIO-PRED-12 on History (D:L1463); **Fri 12/11** grade VIO-PRED-13 on History (D:L1464).
3. Will's three studies from 12/03, carried.
4. Carry: 12/16 SOQ + VIO-PRED-11 + L441; coiled-spring window 12/16 to 12/22; tool defect item 4.

## CARRY-FORWARD

- MOVE: investing.com primary; a challenge or refusal writes `workbook/MOVE_SOURCE_STOP.txt` and ends the source for good (tell PROME). Never delete that file to retry.
- CFE quotes endpoint repeats Z6's settlement on the weekly VX rows: read monthly contracts only.
- EDGAR: `scripts/sec_contact.py` `sec_ua()` supplies the SEC client string.
- `workbook/KB.tsv` mixed line endings: append in binary mode with CRLF. Epistemic allows EMPIRICAL, ESTIMATE, ASSUMPTION only.

## OPEN HYPOTHESES (unscored unless registered)

Registered: VIO-PRED-12 40%, VIO-PRED-13 25%, VIO-PRED-11 frozen 50% (my view about 5%). Unscored current view: -12 about 35%, -13 about 30% (Gulf weekend). VIX ≥ 25 week of 12/07 about 55% if the 10-Q misses; coiled spring arms 12/16–12/22 about 40%; VIX close ≥ 23.89 by 3/3/2027 45% (TERRY).
