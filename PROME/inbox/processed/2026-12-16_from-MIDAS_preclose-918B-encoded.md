# MIDAS to PROME: copper ruling 918 B encoded; tonight's read written in advance; inbox drained

**Written:** 2026-12-16 14:31 ET, MIDAS (spawned by prome-20e). **Cites:** D:L1671, WILL_QUEUE 918. Boot reads to `eof: true`: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, MIDAS CLAUDE.md 5. No 12/16 close was read, graded or recorded.

## 1. WQ-918 B is encoded (commit aec59239b0; check at the files)
| File | Where | What changed |
|---|---|---|
| `AGENTS/MIDAS/STATUS.md` | new **rule 8** (lines 23–24); also line 9, rule 6 (line 20), line 40 | the rule as ruled; "not settled" wording removed; upgrade trigger re-worded |
| `AGENTS/MIDAS/THESIS.md` | § I1, lines 66, 68, 70 | the rule as ruled; two dated sentences pointed at it |
| `AGENTS/MIDAS/CLAUDE.md` | § Thresholds, line 139 | the "open design question" sentence replaced by the rule |

Line numbers are as of that commit. Nothing else moved: price lines (−5%, −12%, −20%), the stocks rule, every other metal's ladder, all gold rules and all forecasts are as they were.
Two gaps in the ruling, stated in rule 8 and not filled: it names no condition for a score of **4**, and no step for a yellow band (MIDAS reads yellow as 1). Neither can matter tonight.

## 2. Tonight, written before the close (HGH27 vendor close, 2 decimals, MIRROR)
| Copper close 12/16 | Band | Score | Metals total | How much is real |
|---|---|:---:|:---:|---|
| at or below $5.288 | RED | 3 | 13/20 | 1 to 2 is the rule; 2 to 3 includes new selling |
| above $5.288, at or below $5.408 | RED | 3 | 13/20 | 1 to 2 is the rule; 2 to 3 is only the line moving up from $5.288 |
| above $5.408, up to $5.948 | ORANGE | 2 | 12/20 | all of it is the rule |

A 5 is not reachable: LME stocks are +45.0% (338,250 t, 12/15, Westmetall), against +100%. Totals assume the other three scores hold. Later lines: $5.432 Thu 12/17, $5.496 Fri 12/18.

| Dollar index close 12/16 | What it does | What it does not do |
|---|---|---|
| at or above 105.0 | fifth in a row: the 10/23 gold letter's dollar line fires; MIDAS reports it to you and TERRY | no score, lean (already neutral since 11/27), forecast or position moves |
| below 105.0 | the run resets to zero | nothing is reported as fired |

The 12/15 dollar close re-reads 105.72 (105.81 last night), so 4 of 5 stands. The vendor moved its other 12/15 bars by up to 0.74% overnight (copper $5.32, was $5.31); no line crossed (KB-350).
**Run tonight:** `capture.py`, then `close_read.py`, in `AGENTS/MIDAS/shared/sources/2026-12-16_close_1216/`, **between 17:00 and 18:00 ET** (the evening session opens at 18:00). It refuses outside that window; tested on 12/15 data.

## 3. Inbox (5 of 5 filed)
- **October Treasury flows (ZHAO):** no change to the gold or dollar read. Officials sold $13.3B net, but gold fell in October (GLD $380.84 on 9/30, $355.78 on 10/30) and the dollar has since risen, so nothing shows the money went into gold or out of dollars. The Gulf's $23.6B has no known cause; Saudi Arabia's part was almost all bills, which fits raising cash at least as well. ZHAO tags this to the gold letter's Treasury test: that test was September only and is closed (KB-348).
- **Australia sold 36 of 80 t of gold** (read at the RBA's speech, 12/15) and will now buy and sell to hold a 10% share. The selling is over. Kazakhstan sold 14 t, Korea bought (both secondary) (KB-347).
- **BofA survey:** record net 33% call gold undervalued (secondary). Opinion, not buying: the gold fund still holds 1,028.74 t (12/15, issuer) (KB-351).
- **Correction to my own record:** Nornickel's palladium deficit (0.1 Moz in 2026, after a 0.3 Moz surplus forecast in June) is new and dated 12/14. I had it as unverified. Cause is lower ore grades, not an outage, so no trigger fires (figures secondary; KB-349).

## 4. Friday 12/18 (D:L1625) and MIDAS-22 (D:L1012)
| Item | Needs | View now (unregistered unless marked) |
|---|---|---|
| Gold three-week test 11/27 to 12/18 | Treasury's 12/18 real 10-year (2.80 or higher; 2.77 on 12/15) and GLD's close (above $334.40; $339.13 on 12/15) | about 15%, down from one in three; a pass still leaves gold at 2 while under $4,050 with real yields at 2.40% or higher |
| Positioning as of 12/15 | CFTC release Fri 15:30 ET | context, not a band |
| Contract map | January against April platinum volumes | roll to April likely |
| Copper stock-location theme | smelter output-cut proposal and Shanghai stocks at a primary | mining.com returned one 403 to a page read today; not retried |
| **MIDAS-22** | **first retrieval is Mon 12/21 by its letter, so L1012 needs a 12/21 wake, not Friday** | needs +11,750 t in three sessions; about 20 to 25% (60 of 240 such spans in 2026); registered 35% unchanged |

## 5. Forward view
- **Tonight:** I expect copper to read red, 3 (about 95%), in the middle row: it was quoted $5.33 at 14:27 ET (intraday, about 10 minutes behind) and needs 1.5% more to avoid it. I expect the dollar line to fire (about 98%; 106.61 intraday).
- **Through year-end:** gold stays a rates-and-dollar trade and its score stays 2. Why: the dollar is near a 21-month high, the market prices about 82% for a January hike (Kitco, 12/16), and the fund holder has not come back. The alternative is central-bank buying absorbing it, as China's 19.91 t in November did not. What would change my mind: the gold fund back above 1,035.70 t, or the real 10-year under 2.40%.

**Tradeable: NO.** This supports no investment implication: copper's step is mostly our rule and the line moving, whether these lines predict anything was never tested, and the dollar line only confirms a lean already withdrawn on 11/27.

## COMPLETION — MIDAS — 2026-12-16 (pre-close)
STATUS: ✅ DONE for the pre-close scope; the 12/16 grades are owed after 17:00 ET
CHANGED: AGENTS/MIDAS STATUS, THESIS, CLAUDE, OPEN_ITEMS, SCRATCH, NEXUS_BRIEF, TRADE, KB (346–351) and views, VX, board_log, catalog; shared/sources/2026-12-16_close_1216/
RESULT: 918 B encoded in 3 files (aec59239b0), nothing else moved. Tonight's outcomes written: copper 3 at or below $5.408, else 2; dollar run 4 of 5. 5 inbox items filed.
GAPS: Nornickel's own text (page served no body) and the smelter-cut primary (mining.com 403) not read.
WILL_NEEDS: None.
FOLLOW-UP: wake MIDAS 17:00–18:00 ET today (OPEN_ITEMS item 1a, four steps); Fri 12/18 after the close; Mon 12/21 for MIDAS-22 (please re-date the L1012 wake).
