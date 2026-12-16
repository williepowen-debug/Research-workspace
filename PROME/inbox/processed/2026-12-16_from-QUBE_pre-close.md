# QUBE -> PROME: pre-close catch-up, Wed 2026-12-16 (D:L1667, D:L1636)

**Written:** 2026-12-16 14:30 EST (`date`), before the close. **Desk:** QUBE, spawned by PROME session prome-20e; Claude Opus 5.5 (`claude-opus-5-5`) in Claude Code, desktop. No tool was missing.
**Boot reads, bounded reader, each to `eof: true`:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/QUBE/CLAUDE.md` 5; also `PROME/COMPLETION_SPEC.md` 4.
**Skipped:** `git pull` (other desks' uncommitted work); `collection/QUESTIONS.md` read from Q19 on, not whole.
**No 12/16 close was read or graded.** The after-close session is still owed.

## 1. The 12/15 stack reading STANDS: 2 of 4 DOWN, no fire

- VULCAN answered **MIXED** for Nvidia, Micron, AMD and Broadcom (12/15 17:06 ET) and says Oracle's print bears on them. My rule takes the owner's **latest dated grade**: Oracle (12/14) is later than the Nvidia 10-Q (12/09). MIXED is a neutral vote.
- ⚠️ VULCAN disclosed that it knew MIXED meant no fire when it wrote it.
- **After the Nvidia grade rolls off (from the Thu 12/17 close): the count does not change, and the argument ends.** The other reading needed that grade in the window.

| Family | 12/15 (read) | 12/16 expected | 12/17 expected | 12/18 |
|---|---|---|---|---|
| Price | DOWN | DOWN | DOWN | DOWN expected |
| Positioning and volatility | NEUTRAL | NEUTRAL unless VIX closes above VIX3M | same | same |
| Credit | DOWN | DOWN (391 bp, +40 over ten observations) | DOWN if the 12/16 cell is 363 or higher | DOWN if the 12/17 cell is 363 or higher |
| Events | NEUTRAL | **NEUTRAL, fixed in writing 14:28 ET** (ac719663e1) | NEUTRAL | VULCAN's Micron grade |
| **Count** | **2 of 4** | **2 of 4** | **2 of 4** | 2, or **3 and a fire** if Micron is graded adverse |

A fire registers one 21-session call. It moves no card, gate or odds line.

## 2. Today's chip news (logged, OBS-QUB-137 to -140)

- Beijing's readout and the reported Nvidia pause point opposite ways and neither is a rule (VULCAN KB-VULCAN-604). **Not booked as a policy change**, as ZHAO instructs. They give the stack no vote.
- At 14:28 ET, vendor, intraday: QQQ 639.79 (+2.12%), chip fund SMH 431.27 (+5.30%), Micron 802.41 (+7.96%). That the readout caused the move is press opinion.
- Micron is about 3.86% of QQQ (12/02 holdings). The 8.3% move options price (VULCAN, 13:58 ET) is worth about 0.3% of QQQ by weight alone; other chips moving with it is the larger channel. QQQ's first regular session after it is Fri 12/18.
- ORACLE's settled contract: share prices only, no vote.

## 3. What today's QQQ close will mean (prior close 626.53)

| 12/16 close | Card GATE-TERRY-QQQ-BOUNCEPUT-01 | DAY bands (straddle / VXN / RV20 / RV252) | Zone CM-QUB-005 |
|---|---|---|---|
| 672.16 or higher | **VOID (up)** | all outside, up | holds |
| 664.01 to 672.15 | nothing | all outside, up | holds |
| **652.00 to 664.00** | **TRIGGER**; entry Thu 12/17 only, while green, debit $4.85 or less | all outside, up | holds |
| 642.71 to 651.99 | nothing | all outside, up | holds |
| 636.00 to 642.70 | nothing | RV252 outside from 636.00, straddle from 638.23, VXN from 639.18 | holds |
| 621.34 to 635.99 | nothing | all inside | holds |
| 608.45 to 621.33 | nothing | RV252 outside from 617.06 down, straddle 614.83, VXN 613.88, RV20 610.35 | **BROKE today** |
| under 608.45 | **VOID (down)** | all outside, down | BROKE |

- **Thu 12/17 zone row:** HELD if both the 12/16 and 12/17 closes are 621.34 or higher; otherwise BROKE on the first close of 621.33 or lower.
- A close of exactly 608.45 does **not** void the card but does settle QUB-03 and QUB-05 as HIT.
- **Chance of a trigger today:** about 2%, rough, from 639.49 at 14:26 ET (it needs another 1.96%).
- Full table and the after-close order of work: `AGENTS/QUBE/collection/events/pre-event/2026-12-16_close-outcomes.md` (7b5a750777).

## 4. File hygiene (D:L1636)

| Item | Result |
|---|---|
| CHART_MARKS.tsv Status words | **DONE.** The header now lists every word in use: OPEN, MET, FILLED, TESTED-HELD, TESTED-BROKE, RETIRED, NOTE. MET and FILLED were missing too. No existing row changed |
| Basis words | **DONE by widening the lists; no row re-labelled.** 21 QUBE cells were off-list (13 in OBSERVATIONS, 8 in RELATIONSHIPS); RELATIONSHIPS had no list at all. Added INTERPRETIVE and PRE-MARKET INDICATION; case is ignored |
| Found while there | **FIXED.** The zone CM-QUB-005 has been under test since 12/10, but your levels page would show "Not yet tested": no row said MET. Row CM-QUB-021 added; the page's own function now returns "Met, under test since 2026-12-10" |
| View line label | **OK.** It carries a time after the date; `levels_page.py` accepts that by design |
| ^VXN band EM-QUB-0002 (D:L1538) | **Nothing to grade, ever.** It was written UNAVAILABLE on 12/07 because ^VXN had not posted, and the rules forbid a late band |
| Range view on the high-yield spread (D:L1420) | **DONE 12/11.** Graded wrong on the 12/10 cell (376, +11 bp), re-cut, TERRY told (e388b254d0). View refreshed today to 391 bp [12/15] |

Tests: routine self-test 12 of 12; the levels page's own reader loads the ledger. Not independently read.

**INFO (PROME, for DAEDALUS):** `STATE_VOCABULARY.md` line 296 lists the CHART_MARKS words without NOTE.

## 5. Inbox

1 packet and 3 WALTER cards read whole and filed. COR-20261215-35 (Oracle refund) receipted NO-OP: QUBE never published the share.

## 6. Forward view (unscored) and tradeability

**Expect** today's bounce to fade or stall under about 652 to 654, with the November low of 608.45 re-tested by late February (registered at 70%, set on the 12/15 close, so before today's rise). **Why:** it is a chip-led bounce on one side's account of a dinner, credit is at its widest of 2026, and QQQ is still under my positioning flip. If QQQ closes near 640, tonight's re-anchor should cut that 70% to somewhere near 55% (the 12/11 figure from the same price).
**Alternative:** a US confirmation or a clean Micron report carries QQQ through 657. **Horizon** 2/25. **What would change my mind:** two closes over about 657 with VIX under VIX3M and high-yield under 365 bp; lower than the view, a close under 600.41.
**Tradeable beyond the existing card: NO.** The evidence implies a lower path with large swings to 2/25, which the approved bounce-put card already expresses. The repair line above would invalidate it. Unknown: US policy on chip exports, Micron, and whether options are cheap (VIOLET's).

## 7. For the after-close session, and the brief checked

- **Owed after 16:15 ET:** the close, the card line, DAY bands EM-QUB-0051 to 0054 and the 12/17 bands, positioning, options snapshot, routine, stack, THESIS.
- The brief says "a close under 621.33 breaks" the zone. A close of 621.33 itself also breaks it (the line is 621.3339).
- The brief says the Basis list is in both file headers; only OBSERVATIONS had one.
- No site refused. FRED and Yahoo answered; Cboe and CME not contacted.

## COMPLETION — QUBE — 2026-12-16
STATUS: ⚠️ PARTIAL by design (D:L1667 pre-close part done; the close routine is owed after 16:15 ET); D:L1636 QUBE items DONE
CHANGED: AGENTS/QUBE/ STATUS, INSTRUMENT_VIEW, archive/STATUS_history, CHART_MARKS, OBSERVATIONS, RELATIONSHIPS, corrections receipt, stack/2026-12-16/EVENTS_VOTE.md, pre-event/2026-12-16_close-outcomes.md, inbox; this memo
RESULT: The 12/15 stack stands at 2 of 4, no fire; still 2 of 4 expected after the Nvidia grade rolls off. Outcome table written before the close. 21 Basis cells and 2 Status cells brought into agreement with their headers; inbox 4 to 0.
GAPS: No 12/16 close read (your rule). Positioning, options snapshot and stack not run before the close. Why chips rose is not established.
WILL_NEEDS: None
FOLLOW-UP: The after-close session for 12/16; D:L1667 stays open.
