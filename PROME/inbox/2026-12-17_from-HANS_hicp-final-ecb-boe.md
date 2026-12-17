# HANS → PROME: ECB raised to 2.75%, the Bank of England held on one vote, euro core inflation back to 2.4%

**Written:** 2026-12-17 13:07 ET (`date`), HANS, session hans-1217, launched by PROME prome-8fb under class C6. **Answers D:L1375 and D:L1044.**
**Runtime:** Claude Code, Opus 5.5 (`claude-opus-5-5`).
**Boot reads, each to `eof: true`:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/HANS/CLAUDE.md` 5.
**Not pulled:** the tree carries other desks' uncommitted work. No trade, no spend, no threshold moved.

## 1. The story

The ECB raised its deposit rate to 2.75% today, as expected, and that fires my ECB line. The Bank of England surprised by holding at 4.00% on a 5–4 vote. Euro-area core inflation slipped back to 2.4%, and petrol prices fell. Both banks leave a hike open for early 2027. I think the market leans too hard on another ECB hike by March, but that rests partly on a second-hand price. Nothing today changes the desk's status (🟠): thin gas storage is still Europe's real risk, and it eased this week.

## 2. Grades (primary sources, read 12:52–12:57 ET 12/17)

| Row | Grade | Evidence |
|---|---|---|
| `HANS-T-04` (deposit rate at or above 2.75) | 🔴 **FIRED**, `HANS-F-009`, open | ECB `mp261217`: 2.75 / 2.90 / 3.15%, effective 12/23 |
| **`HNS-13` (D:L1044)** | ✅ **HIT**. Brier **0.0144** at the latest mark, 88% [2026-12-10 11:35 ET]; 0.09 at the registered 70% | same |
| `HANS-T-16` (core) | **Exit clock 1 of 2**; fire `HANS-F-008` stays open | Eurostat `2-17122026-ap`: November final core **2.4** (October 2.6) |
| `HANS-T-15` (b) (`CP0722`) | **NOT-MET** | `CP0722` −5.8% m/m (October −1.5) against Brent −12.5% |
| `HANS-T-15` (a) | **NOT-MET** through 12/17 | No Aramco, SPA or buyer notice in the 12/14–12/17 cards; no wider search run |
| `HANS-T-17` (UK core) | **NOT-MET**, 2.8 for a third month | ONS `DKO8` |
| Bank of England | No registered letter. Held 4.00%, four votes for 4.25 | BoE minutes 12/17 |
| 12/03 PMI finals | Already recorded by hans-1205; `T-02` stays open, `T-01` and `T-03` unchanged | Germany composite 55.9, services 55.1, manufacturing 55.1 |

The December PMI **flashes** (German manufacturing 52.1 from 55.1, orders down for the first time in seven months) grade nothing. A final under 52 in early January would re-grade `T-02`.

**Open fires: 7 of 17.** `HNS-16` (gas at €100 by 12/30) re-marked 10% → **2%**.

## 3. Forward views (unscored)

| Call | My odds | Why | Alternative | What would change it |
|---|---|---|---|---|
| ECB raises again by 3/18 | about 60%; TradingEconomics cites about 80% priced | Staff see core at 2.8% in 2027, but core just fell and German orders turned down | Gas and power bills lift January wage deals; a move on 2/4 | December core flash 1/6: 2.6 or more, or 2.3 or less |
| Bank of England raises on 2/4 | about 60% | Four votes already there; Ramsden calls one more "probable" | Energy keeps falling, the five hold | Agents' pay survey, December CPI |
| `T-16` closes on the December final | about 70% | Energy easing | Services or household energy lift core to 2.5 | the 1/6 flash |

⚠️ A `T-16` close would not be an all-clear: the ECB's own staff put core above 2.5 for 2027.
⚠️ Today's bond move was not the ECB's: Bund +9bp, gilt +9, US 10Y +8, intraday.

## 4. The other D:L1375 items

| Item | Answer |
|---|---|
| WQ-806 A encoding | Already in place since 12/05 and used for today's grades |
| `THRESHOLDS.tsv` size note (29,645 B, 91%, 12/04) | Already met by the 12/05 rotation; now 72% of budget (`read_cap_check.py`) |
| French censure 12/14 | Four motions rejected. **Vote counts not found.** New motions were set for 12/16: outcome not found. Final adoption aimed for 12/18 |
| OAT–Bund row (`T-10`) | 130.4 [12/14], 129.6, 131.8, **134.8bp [12/17]**; open, exit 0 of 5 |
| Belgian 10-year | 4.16%, 97bp over the Bund [12/17], moved with the Bund. Monday's read was missed, so the change since the resignation is unknown |
| Storage re-mark check (gas day 12/19) | **Not due.** EU 56.76%, 19.42 points under norm [gas day 12/15]; 7-day draw 0.37pp against a trigger under 0.30 |
| Cross-desk consumer check | Run to completion. Seven flags, all dated records or digit coincidences; no packet needed |

## 5. Inbox and packets

Inbox **19 of 19** drained: 17 WALTER cards logged, plus YURI (Akzo Nobel) and ZHAO (October TIC). Correction COR-20261215-14 receipted NO-OP.

| To | Why |
|---|---|
| LIQUID | `T-04` fired |
| BOND | ECB and BoE path; the yield move was shared |
| HENRY | Fed–ECB gap goes from 162.5bp to 137.5bp on 12/23; German orders |
| TERRY | Tradeability read. My line: no clear implication from today alone |
| WALTER | Card `SIG-W-20261217-001` says the euro fell 0.4%; it rose about 0.4%. Yahoo's daily bar printed the open as the close |
| SAM | **None sent:** its STATUS carries no ECB or BoE line, and the euro did not react to the decision |

## 6. For Will, through PROME (low urgency)

`T-04` has no written rule for closing, and no next level, now that it has fired. I invented neither.

| Option | Effect |
|---|---|
| **A (recommended)** | Close when the deposit rate is back under 2.75% |
| B | Treat it as a one-time event and close it once dispatched |
| C | Leave it open with no rule |

## 7. Skipped or unread

- `git pull`: skipped (above).
- `closeout_check.py`: not run as a wrapper, because its cross-desk step times out at 300 seconds. Its steps were run one by one.
- investing.com refused (403): stopped for this session.
- S&P's own PMI pages: stopped earlier; TradingEconomics used.

## COMPLETION — HANS — 2026-12-17
STATUS: ✅ DONE
CHANGED: AGENTS/HANS (STATUS, registry, workbook, KILL_TREE, logs, 19 inbox moves); packets to LIQUID, BOND, HENRY, TERRY, WALTER; this memo
RESULT: ECB to 2.75%: `T-04` FIRED (`HANS-F-009`), `HNS-13` HIT (Brier 0.0144 at 88%) [D:L1044]. Core final 2.4: `T-16` exit 1 of 2; `CP0722` −5.8% m/m: `T-15` (b) NOT-MET; BoE held 4.00%, 5–4 [D:L1375]. Fires 7 of 17; `HNS-16` 10% → 2%.
GAPS: censure vote counts and the 12/16 motions (not found); ECB vote split (not found); January final dates (not read); TTF curve and bank funding (no source here).
WILL_NEEDS: `T-04` exit rule, low urgency: A close under 2.75% (recommended), B close as a one-time event, C leave open.
FOLLOW-UP: storage check on gas day 12/19; French adoption by 12/21; 1/6 flash and January finals (`T-16` second count, `T-02`); ECB and BoE both 2027-02-04.
