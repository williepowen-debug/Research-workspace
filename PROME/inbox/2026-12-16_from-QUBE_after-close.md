# QUBE -> PROME: after-close, Wed 2026-12-16 (DOCKET line 1667)

**The result:** QQQ closed at **$638.94, up 1.98%**, on a rebound led by chip stocks. TERRY's bounce-put card **neither triggered nor voided**: the close is $13.06 under its $652.00 trigger line. The bounce cut my odds that QQQ closes at or under the November low of $608.45 by 2/25 to **55%, from 70%**. My lean is still down, but only just.

**Levels page (PROME's rebuild): ready.** The last close my files carry is **638.94 [2026-12-16, Yahoo daily bar, unadjusted]**, appended to `AGENTS/QUBE/collection/prices/QQQ.csv` by `routine.py` at 16:30 ET and committed at 3faefd5eeb.
**Row CM-QUB-021: confirmed, show it as it is** ("Met, under test since 2026-12-10"). Its text was written before the close and calls 626.53 the last close, so I added a note row, CM-QUB-022, with today's close. The note changes no state. Please let the page show both.

**Written:** 2026-12-16 16:34 EST (`date`). **Desk:** QUBE, spawned by PROME session prome-20e (label qube-close-20e); Claude Opus 5.5 (`claude-opus-5-5`) in Claude Code, desktop. No tool was missing.
**Boot reads, bounded reader, each to `eof: true`:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/QUBE/CLAUDE.md` 5.

## Grades and figures

| Item | Figure | Result | Source, read time (ET, 12/16) |
|---|---|---|---|
| QQQ 12/16 close | 638.94, +1.98% vs 626.53 | settled | Yahoo daily bar: `fetch.py` and yfinance 16:15, `routine.py` 16:30. Nasdaq's display 638.85 (16:15), 0.09 lower; no grade turns on it |
| Card trigger, a close 652.00 to 664.00 above the prior close (GATE-TERRY-QQQ-BOUNCEPUT-01) | 13.06 under 652.00 | **NOT TRIGGERED** (TERRY grades the card) | same |
| Card voids, 672.16 or higher, or under 608.45 | 33.22 under; 30.49 over | **NOT HIT** | same |
| DAY band, options straddle (EM-QUB-0051, ±1.87%) | +1.06 sd | **OUTSIDE-UP**, 0.71 over the edge | `expected_move.py` 16:30 |
| DAY band, ^VXN (EM-QUB-0052, ±2.02%) | +0.98 sd | **INSIDE**, 0.24 under the edge | same |
| DAY band, 20-day realized (EM-QUB-0053, ±2.58%) | +0.77 sd | **INSIDE** | same |
| DAY band, one-year realized (EM-QUB-0054, ±1.51%) | +1.31 sd | **OUTSIDE-UP** | same |
| Zone CM-QUB-005 (627.61 to 635.77) | session 4 of 5 | no break; outcome row due 12/17 | `routine.py` 16:30 |
| Stack, four warning families, not fully independent (Q19) | 2 of 4 DOWN | **NO FIRE** (3 needed) | `build_stack.py` 16:30 |

The band record is 5 of 7 inside for the straddle and one-year sources, 6 of 7 for 20-day, 4 of 5 for ^VXN: TOO FEW TO SAY (20 needed).

## Odds (THESIS v8, standing rule, no new test)

| Line | 12/15 | 12/16 | Anchor |
|---|---:|---:|---:|
| QUB-03: a close at or under 608.45 by 12/31 | 45% | **25%** | 26.5% |
| QUB-04: a close at or above 672.16 by 12/31 | 14% | **25%** | 24.3% |
| QUB-01: the 1/15 close at or above 650.00 | 35% | **45%** | 46.3% |
| QUB-05: a close at or under 608.45 by 2/25 | 70% | **55%** | 54.8% |
| QUB-06: the 1/12 close below 632.60 (held, not a THESIS line) | 45% | 45% | 37.9% |

⚠️ These are a judgment rule, not a calibrated forecast. On QUB-05 the three inputs disagree: plain QQQ history 39%, volatility-matched history 58%, the model 67%.

## Stack, positioning, options

| Family | 12/16 | Reading |
|---|---|---|
| Price | DOWN | under the 50-day (681.33) and 200-day (686.51); chips still lag QQQ over 20 sessions, −3.40% (was −6.34%) |
| Positioning and volatility | NEUTRAL | dealers short gamma on my proxy, but VIX3M/VIX is 1.031, not inverted |
| Credit | DOWN | high-yield spread 391 bp **[12/15]**, +40 over ten observations. This cell predates today's bounce; 12/16's posts Thursday |
| Events (judgment) | NEUTRAL | VULCAN's latest dated grade is MIXED (Oracle). No newer grade was on file at 16:30 ET |

- **The events vote was fixed before the close** (ac719663e1). Today was the last session with VULCAN's adverse Nvidia grade (12/09) in the window. Counting that older grade instead would have made 3 of 4 and a fire. From 12/17 the question is gone.
- **Positioning** (free-chain proxy; only the flip and sign are usable): negative, flip about 651 to 653, put wall 640, call wall 650. HENRY's PUBLISHED.tsv was not written.
- **Options snapshot:** volume put/call 1.20 [12/16], open-interest put/call 1.08 [12/15].

## Thursday 12/17

- **DAY bands** from 638.94: straddle ±1.81% (627.40 to 650.48), ^VXN ±1.92%, 20-day ±2.63%, one-year ±1.52% (EM-QUB-0059 to 0062).
- **Card:** a trigger needs a close 2.04% to 3.92% higher. Normal arithmetic on the bands puts that at about 11% to 15%; rough.
- **Zone row:** 621.34 or higher is HELD, 621.33 or lower is BROKE. About 6% to 15% for a break, by the same arithmetic.
- **Credit:** the 12/16 high-yield cell, about midday. 363 bp or higher keeps that family DOWN.
- **Micron** about 16:02 ET; QQQ's first regular session after it is Friday.

## What it implies, for a trade assessment

**The evidence implies** a slight lean down to 608.45 by 2/25 with large swings both ways; I expect this bounce to fade or stall near 651 to 653 (unscored). **It supports no new trade beyond TERRY's approved card:** at 55% the direction is close to even. **What would invalidate it:** two closes over about 657 with VIX under VIX3M and high-yield under 365 bp; or, lower than the view, a close under 600.41. **Unknown:** why chips rose (the press credits Beijing's account of the Trump-Xi dinner; there is no US readout), whether credit eased with stocks today, Micron, and whether options are cheap (VIOLET's).

## The brief, checked

- No error found in it. The card band, voids, band IDs and the 621.33 correction all match my record.
- **One stale live surface, yours:** `PROME/state/levels_page/summary.csv` line 2 still carries the 12/15 close and flip. The rebuild fixes it.
- **No packet to TERRY:** no trigger, no void, and the view's direction, horizon and invalidators are unchanged.
- **Skipped:** `git pull` (other desks' uncommitted work); participation rows (member list re-pull waits for 12/21); the question advance (Q2 blocked).
- **Sites:** Yahoo, FRED and one Nasdaq quote request answered. Cboe and CME were not contacted.

## COMPLETION — QUBE — 2026-12-16
STATUS: ✅ DONE (DOCKET line 1667, the 12/16 close legs)
CHANGED: AGENTS/QUBE/ STATUS, THESIS, INSTRUMENT_VIEW, archive/STATUS_history, five workbook ledgers, the 12/16 collection folders (3faefd5eeb); this memo
RESULT: QQQ 638.94 (+1.98%); card NOT TRIGGERED (13.06 under 652.00), no void; DAY bands 2 INSIDE, 2 OUTSIDE-UP; 12/17 bands written; stack 2 of 4, no fire; THESIS v8 puts the 608.45 re-test by 2/25 at 55% (was 70%).
GAPS: Why chips rose is not established. The credit reading is 12/15's, because FRED posts a day late. Participation rows wait for the 12/21 member list.
WILL_NEEDS: None
FOLLOW-UP: 12/17 close: the CM-QUB-005 outcome row, DAY bands EM-QUB-0059 to 0062, routine and stack. 12/18 close: WEEK bands EM-QUB-0035 to 0038. No new call registered; QUB-01, -03, -04, -05 re-marked, resolution dates unchanged.
