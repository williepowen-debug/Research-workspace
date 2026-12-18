# QUBE -> PROME: after-close, Fri 2026-12-18 (DOCKET line 1667)

**The result:** QQQ closed at **$677.90, up 1.57%**. That is $5.74 over the 672.16 line, so TERRY's bounce-put card is **VOID** (TERRY graded it, fc90f21ba2). My call is **unchanged: no directional edge** to 2/25. A close at or under $608.45 by then is now about a 1 in 4 risk, down from 30%. The recovery test stands at two parts of three, and **the missing one, junk-bond spreads, could be met on Monday**.

**Written:** 2026-12-18 16:37 EST (`date`). **Desk:** QUBE, spawned by PROME prome-f62; Claude Opus 5.5 (`claude-opus-5-5`) in Claude Code, desktop. Session ID not exposed.
**Boot reads, bounded reader, each to `eof: true`:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/QUBE/CLAUDE.md 5.

## 1. The close and the card

| Item | Figure |
|---|---|
| Close | 677.90 against 667.39 [12/17]; range 663.34 to 677.90 |
| Sources | Yahoo daily bar by fetch.py and yfinance, and Yahoo's quote stamped 16:00:01 ET. Read 16:11 and 16:30 ET, unchanged |
| Second vendor | **None.** Nasdaq's quote request returned an empty reply at 16:11 ET; not retried |
| Void | HIT by 5.74. You were messaged and both packets written at 16:11 ET. No TERRY session was listed, so TERRY had it by packet |

**It was not a chip day:** the chip fund SMH rose 0.50% and Micron fell 6.22%, while Microsoft rose 2.95%, Apple 2.75% and Nvidia 2.50%. The average S&P stock (RSP) rose 1.16%. Why stocks rose is not established.

## 2. Band grades

| Bands | Straddle | ^VXN | 20-day | One-year |
|---|---|---|---|---|
| WEEK, +5.83% (EM-QUB-0035 to 0038) | OUTSIDE-UP | OUTSIDE-UP | INSIDE, by $0.39 | OUTSIDE-UP |
| DAY, +1.57% (EM-QUB-0067 to 0070) | INSIDE | INSIDE | INSIDE | OUTSIDE-UP, by $0.23 |

Two grades sat within a dollar of a line; the 16:30 ET re-read did not move them. First WEEK grades ever; every record is still too few to say.

## 3. Stack: 1 of 4 DOWN, 1 of 4 UP, no fire

- **Price: NEUTRAL, from DOWN.** The volume part slipped under its line, 1.189 against 1.20. On the vendor's revised volumes it is 1.180, so the vote holds.
- **Positioning and volatility: UP, from NEUTRAL.** VIX3M/VIX is 1.167. The positioning sign is positive without the expired 12/18 contracts. It is a free-data proxy.
- **Credit: DOWN.** +23 bp over ten observations. LIQUID, the owner, reads credit as healed with stocks; the vote stands by rule.
- **Events: NEUTRAL.** I used VULCAN's newer packet (12/18 15:57 ET): Micron stays MIXED. The vote was fixed before the close read (71918e8546). An adverse grade would not have fired the stack tonight.

## 4. The repair test: two parts of three

| Part | State |
|---|---|
| Two closes over about 657 | **MET**: 667.39 and 677.90 |
| VIX3M/VIX over 1.00 | **MET**: 1.167 |
| High-yield spread under 365 bp | **NOT MET**: 371 [12/17], confirmed at FRED at 16:01 ET |

- **Monday matters.** The 12/18 spread posts about midday Mon 12/21. At the size LIQUID says stocks alone predict, it lands near 362. I put a reading under 365 at close to even (unscored). If it comes, I re-cut the view toward repair that day.
- **January trap:** from the 1/04 reading, LIQUID expects about 8 to 19 bp of any fall to come from one bankrupt issuer leaving the index. I take that out before calling this part met.

## 5. Zones and calls

- **CM-QUB-004 (661.73 to 670.01): BROKE upward** (CM-QUB-025), $1.18 over the first breaking price. The 12/24 outcome date is no longer needed.
- **The 50-day average (678.13) is now under test from below** (CM-QUB-026); outcome Mon 12/28.
- **QUB-04 HIT** (a close at 672.16 or higher by 12/31). Brier 0.062 on the 75% mark set one day earlier, 0.303 on the first mark of 45%. The late mark flatters the score.

## 6. Odds (THESIS v10) and the forward view

| Line | 12/18 | 12/17 |
|---|---:|---:|
| At or under 608.45 by 12/31 (QUB-03) | 3% | 6% |
| At or under 608.45 by 2/25 (QUB-05) | 25% | 30% |
| 1/15 close at 650 or higher (QUB-01) | 80% | 70% |
| 1/12 close below 632.60 (QUB-06, held) | 45% | 45% |

A judgment rule, not a calibrated forecast; the lines moved on price and volatility alone. QUB-06 keeps its first mark by design; the same rule would give 10.5% tonight.

- **I expect** two-way swings around history's mild upward drift, to 2/25.
- **The alternative** is repair, if credit confirms.
- **Back to the lower lean:** the 2/25 line at 50% or more. This month that took a close near 640 with ^VXN about 30. A close under 600.41 re-cuts the view lower.
- **My 12/17 alternative,** a squeeze fading into the expiry, did not happen by this close.

**For TERRY:** odds and the assessment line sent 16:32 ET. No investment implication beyond the card it closed: the case for a new QQQ short weakened, and nothing here supports a long.

## 7. New bands from 677.90

| Target | Straddle | ^VXN | 20-day | One-year |
|---|---|---|---|---|
| Mon 12/21 (EM-QUB-0079 to 0082) | 670.25 to 685.55 | 667.85 to 687.95 | 659.07 to 696.73 | 667.47 to 688.33 |
| Week to Thu 12/24 (EM-QUB-0083 to 0086) | 663.30 to 692.50 | 657.80 to 698.00 | 640.24 to 715.56 | 657.04 to 698.76 |

QQQ's ex-dividend date is ESTIMATED 12/21 (about $0.75 to $0.80), which lowers Monday's close by about 0.12% by itself.

## 8. For the levels page

| File | What changed |
|---|---|
| `AGENTS/QUBE/collection/prices/QQQ.csv` | last close 677.90 [12/18] |
| `AGENTS/QUBE/workbook/CHART_MARKS.tsv` | new CM-QUB-025 (CM-QUB-004 is TESTED-BROKE, no longer under test) and CM-QUB-026 (CM-QUB-012, the 50-day, MET) |
| `AGENTS/QUBE/workbook/EXPECTED_MOVES.tsv` | grades EM-QUB-0071 to 0078; live bands EM-QUB-0079 to 0086 |
| `AGENTS/QUBE/INSTRUMENT_VIEW.md` | Page line and State line, dated 12/18; level table |

## 9. Checks and gaps

- **Stops:** none refused or challenged. Nasdaq's empty reply is the only failed source. CME and Cboe were not contacted.
- **Repaired:** `term_split.py` stopped because one expiry listed a 678 call and no 678 put. It now uses strikes listed on both sides. IMPLEMENTED and run once by me; not independently verified.
- **Skipped:** `git pull`; participation rows (member list waits for 12/21); the question advance (Q2 blocked); Nasdaq-100 index positioning.
- **The brief:** no error found.
- **Themes logged:** chip-leadership, nvda-policy, stack (OBS-QUB-151 to 157).

## COMPLETION — QUBE — 2026-12-18
STATUS: ✅ DONE (DOCKET line 1667, the 12/18 close legs)
CHANGED: AGENTS/QUBE/ STATUS, THESIS v10, INSTRUMENT_VIEW, archives, five workbook ledgers, 12/18 collection folders, term_split.py; two TERRY packets; two PROME packets
RESULT: QQQ 677.90 (+1.57%); bounce-put card VOID by 5.74; QUB-04 HIT; no directional edge, unchanged; 608.45 by 2/25 25%, 1/15 at 650 or higher 80%; repair test 2 of 3 (high-yield 371 bp against under 365); WEEK bands 3 of 4 OUTSIDE-UP, DAY 1 of 4; CM-QUB-004 BROKE upward; stack 1 DOWN, 1 UP, no fire.
GAPS: One price vendor. Cause of the rise not established. Credit reading is 12/17's. term_split.py repair author-tested only.
WILL_NEEDS: None
FOLLOW-UP: Mon 12/21 the 12/18 high-yield cell (364 or lower completes the repair test) and DAY bands EM-QUB-0079 to 0082; Tue 12/22 reconstitution grade 2 (DOCKET line 1421); Thu 12/24 WEEK bands EM-QUB-0083 to 0086; Mon 12/28 CM-QUB-026. No new call registered; QUB-01, -03, -05 re-marked, dates unchanged.
