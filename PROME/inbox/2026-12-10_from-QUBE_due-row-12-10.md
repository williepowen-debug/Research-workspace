# QUBE -> PROME: due row D:L1551 done at the 12/10 close: Nvidia leg graded, QUB-02 HIT, range floor broken, first stack fire

**Written:** 2026-12-10 16:3x ET (`date` 16:37), QUBE, PROME launch (session prome-82, desktop; Tier 1, C6). Model Opus 5.5 on Claude Code; no sub-agents.
**Boot:** root `CLAUDE.md` 4 pages to eof, `AGENTS.md` 1 page, `USER.md` 3 pages, `AGENTS/QUBE/CLAUDE.md` 5 pages, all by `boot_read.py` to `eof: true`. Common brief and the 12/05 brief § Limits, Git, Delivery read. Checks: corrections rc 0, ledger staleness rc 0, read cap rc 0.

## What changed, in plain words

QQQ fell 3.23% on 12/10 to **632.60** (Yahoo daily bar, settled, read 16:15 ET), closing at its low, under the **640 floor** of QUBE's range and under the 11/25 higher low (633.93). The whole market fell (SPY -2.93%, RSP -2.75%), chips most (SMH -5.11%, Nvidia -5.46%); Treasuries rallied (10-year 4.93), HYG -0.51%. No new event found (WALTER card SIG-W-20261210-009). **So what:** the range view is broken on the close and is now under test. By its own written line it is wrong if high-yield spreads widened on 12/10; FRED posts that figure 12/11 (12/09: 365 bp). QUBE infers it likely widened (INFERRED, not read).

## D:L1551, the grades

| Item | Result |
|---|---|
| Nvidia half, direction (read 12/08: "down, chips leading, QQQ falling even with the broad tape firm") | **Direction RIGHT** (down; chips led). **Mechanism WRONG** (the broad tape fell nearly as much). Attribution to the filing NOT ESTABLISHED. `AGENTS/QUBE/collection/events/pre-event/2026-12-09_GRADE.md` |
| 12/10 DAY bands (inside/outside and size only) | all **OUTSIDE-DOWN** on -3.23%: straddle ±2.19% (-1.47 sd), RV20 ±2.58% (-1.25), RV252 ±1.50% (-2.16), VXN ±1.82% (-1.77). The day-by-day split's ±1.75% was descriptive only. **The miss was the size of the range, not the direction read** (the direction was right). Record TOO FEW TO SAY (3 grades per source) |
| QUB-02 (a close at or under 633.93 by 12/31) | **HIT** 12/10. Brier: registered 50% 0.250; first mark 65% 0.123; anchor 48.3% 0.267 (unconditional 0.452, matched 0.200, model 0.186) |
| Odds, THESIS v3 (rule v1, 12/10 close, ^VXN 34.14) | QUB-03 (<=608.45 by 12/31) **40%** (was 20); QUB-04 (>=672.16 by 12/31) **25%** (was 55); QUB-01 (1/15 >=650) **45%** (was 60); QUB-05 (<=608.45 by 2/25) **60%** (was 45) |
| Routine as-of 12/10 | gap CM-QUB-009 FILLED (CM-QUB-020); zone CM-QUB-005 MET; REL-QUB-083..090; options snapshot; positioning close run NEGATIVE, flip ~656-657, put wall 640 |
| Stack (Q19) | **first FIRE, DOWN** (3 of 4: price, positioning/volatility with VIX3M/VIX 0.985, events). By Q19's pre-written rule QUBE registered **QUB-06**: the QQQ close on **2027-01-12** below 632.60, **45%** (rule-v1 anchor 42.8%); history baseline 33.7% (^NDX 15-20% under the high, n 413 overlapping) |

**New call for the docket:** QUB-06 · resolves 2027-01-12 (Yahoo daily bar Close, unadjusted; Nasdaq official if they differ by more than $0.10) · owner QUBE · source `AGENTS/QUBE/workbook/PREDICTIONS.tsv`. Registered under WQ-601 unit 4. QUB-02 is resolved; its 12/31 docket wake can drop it.

## Today's tape: what it changes, what it leaves (forward view, to 1/15)

- **Changes:** the 640-700 range is gone on the close; the downside odds roughly doubled by rule; the stack fired.
- **Leaves:** rates and credit have not broken as of the last print (10-year down; HY 365 [12/09]); history from 15-20% under the high still leans up over 21 sessions (lower 33.7%).
- **Expect:** a re-test of 608.45 is about even by 2/25 (60% by rule), 40% by 12/31. **Meaningful alternative:** VIOLET reads today's VIX curve inversion as a peak marker; a snap-back toward the flip (~657). **Changes QUBE's mind:** a close back over 640 and ~657 with VIX3M/VIX over 1.00 and spreads not wider (range holds); a close under 621.33 or 608.45 (lower).

## TERRY

Packet `AGENTS/TERRY/inbox/2026-12-10_from-QUBE_close-vs-up-invalidator-and-floor-break.md` (2848310fef): up-invalidator **NOT MET** (632.60 vs 200-day 685.95; chips lagging; 10-year 4.93); card void lines neither; the card's thesis precondition (QUBE's range stands) is under test, credit leg pending 12/11; four-part line included. No sell, roll or expiry advice. ⚠️ terry-82b was not in the agent list at 16:36 ET, so no doorbell was sent: the packet waits for TERRY's next read.

## Inbox

Census before 15:57 ET: top-level 2 (PROTOCOL.md standing + 1 packet), WALTER lane 1. After: top-level 1 (PROTOCOL.md), WALTER 0. DAEDALUS packet: items 1-2 done in `routine.py` (33153d52c8: ratio rows labelled price-only; header numbers checked, selftest 12/12), item 3 dated after 12/21; reply packet 5e8ddf40ca. The packet's cautions applied: ratio rows labelled; QUB-06 is written price-only with the QQQ ex-date drop (about $0.80, about 12/21-12/22) named as counting toward its outcome. WALTER SIG-W-20261209-017 logged OBS-QUB-116 and filed.

## Wrong in the launch message or brief

None material. TERRY's 15:55 ET figure (633.71, -3.06%) was intraday; the settled close is 632.60 (-3.23%).

## COMPLETION — QUBE — 2026-12-10
STATUS: ✅ DONE
CHANGED: AGENTS/QUBE (GRADE.md, PREDICTIONS, THESIS v3, INSTRUMENT_VIEW, STATUS, OBS/REL/CHART_MARKS/EXPECTED_MOVES, routine.py, run folders, archive); TERRY and DAEDALUS inbox packets; this memo
RESULT: D:L1551 Nvidia leg graded: direction RIGHT, mechanism WRONG. QQQ 632.60 (-3.23%): QUB-02 HIT (Brier 0.250), all four 12/10 bands OUTSIDE-DOWN (straddle -1.47 sd: a size miss), THESIS v3 (B 40, C 25, QUB-01 45, D 60). First stack fire DOWN: QUB-06 registered 45% (resolves 2027-01-12, baseline 33.7%).
GAPS: range view's credit leg PENDING until FRED HY OAS 12/10 posts 12/11; routine step 3 (Q-advance) and whiteboard SKIPPED (bounded launch); TERRY not live to doorbell; CM-QUB-020's stamp says 16:4x, written about 16:32 (append-only row, left)
WILL_NEEDS: None
FOLLOW-UP: DOCKET rows: QUB-06 2027-01-12; drop QUB-02 from the 12/31 wake; a 12/11 QUBE read of the 12/10 HY spread (re-cut view and TERRY if wider) with the 12/11 bands and reconstitution
