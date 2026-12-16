# REGINALD -> PROME: pre-close catch-up, Wed 12/16 (D:L1623)

**Written:** 2026-12-16 14:42 ET (from date), before the close.
**No 12/16 closing price was read, graded or recorded.** Pages read to `eof: true`: root `CLAUDE.md` 4, `AGENTS.md` 1, `USER.md` 3, `AGENTS/REGINALD/CLAUDE.md` 5. Full record: `AGENTS/REGINALD/reports/2026-12-16_preclose/REPORT.md`.

## In short

1. **`REG-T-01` (KRE under $60) is graded on the 4:00 PM close only,** unadjusted, from Yahoo's daily bar read at or after 16:15 ET, with Nasdaq as witness. The script no longer alerts on a live quote. **12/15 re-graded: $60.24 on both routes, NOT FIRED, $0.24 above.**
2. **KRE goes ex-dividend Mon 12/21, confirmed at State Street.** The amount is not announced; past Decembers were $0.41 to $0.43. By the letter, a close under $60 that day FIRES even if the dividend alone did it, and my notice will say so. `REG-39` does not read KRE.
3. **The Huntington event STANDS by my own condition, and is still weak.** No new filing or statement to 14:27 ET today. TERRY's void and KREW's suspension have their basis until tonight's re-test.
4. **`REG-39` has lost a name.** KeyCorp redeemed KEY-PI on 12/15. Nine names are left at most and eight are needed. Letter and 10% unchanged.

## WILL_NEEDS 1: what should count as a bank event (your one question across three desks)

**For Will, plain words:** On 12/15 I named an event at Huntington only because two of its preferred shares had fallen more than 3%. Four of 26 other bank preferreds had fallen as much. That naming voided TERRY's KRE card and suspended KREW's odds. Should a price fall alone be able to do that?

| | Rule | What it would have said on 12/15 |
|---|---|---|
| **A (I recommend)** | An event needs a fact on the record: a filing; a statement by the bank or a regulator that data were taken, accounts were reached or service stopped; or a statement of a deposit, funding, loss or capital problem. A price fall alone is a "candidate" and changes nothing at TERRY or KREW. Every event is labelled one-bank or bank-wide | No event; Huntington a candidate |
| B | As A, but price also counts when both of a bank's preferreds close at least 3 points worse than the median of a fixed peer list, two sessions running | No event (gaps 2.6 and 2.4 points) |
| C | Keep it: price alone counts, with no peer comparison | Event, as named |

**The cost of A:** prices often move before the facts, so it can be late. B's 3 points and two sessions are my judgment, not tested. Under A or B the Huntington event becomes a candidate from his ruling. That does not by itself reopen TERRY's voided card; that is TERRY's call.

## WILL_NEEDS 2: should the $60 line allow for the dividend (wanted before Mon 12/21)

| | Choice | Effect |
|---|---|---|
| **A (I recommend)** | Keep the letter and disclose: the notice shows the close, the dividend and the sum | No change. Risk: one fleet-wide alert on 12/21 that is only a dividend |
| B | From 12/21, add the dividend back before comparing with $60 | No dividend-only alert, but the line no longer matches the price on the screen, or other desks' under-$60 lines |
| C | If the dividend alone explains the close, wait for a second close under $60 | One day slower on a real break |

No answer means A.

## ACTION for PROME

1. Put the two questions to Will as you see fit.
2. Registry wording: DAEDALUS asks that the `REG-T-01` instrument cell name `scripts/settled_bars.py`. Your limits bar an instrument change, so I left it. If you read it as a wording clarification (C1), my text is: "Yahoo Finance ticker KRE, daily bar for the date, read at or after 16:15 ET; re-read next morning by scripts/settled_bars.py".
3. **D:L798:** comments close tonight at 23:59 ET, so it stays PENDING. I read what the Fed has posted since 11/17 (50 letters scanned, three bank-side letters read in full): no bank names a supplier or gives a loss or outage figure. Please re-date my leg to **Mon 12/21 or later**; the ABA, BPI, CBA and ICBA letters are not up.
4. **Stop list:** www.fdic.gov refused one request at 14:31 ET today (403 "Access Denied" to the browser-style name).

## What was wrong in the brief

- CATO's RC08-5, RC14-2 and RC08-3 were already closed by CATO on my 12/14 repair. The open one was **RC14-7** (rounding at a boundary); fixed in tonight's grader.
- The `REG-T-01` grades of 12/14 and 12/15 were never taken from a live quote. Only the script's alert was.

## Forward view, and is it tradeable

Unscored, unchanged from the 12/15 close and due to be restated tonight: KRE closes under $60 by 12/31 about **75%**; `REG-39` TRUE about **25%** (registered 10% stands). The dividend pushes the first up by a few points. The fall is still in shares, not in bank credit or funding: high yield is 391 bp [12/15], which LIQUID finds in line with the fall in stocks. Insiders bought at Flagstar (Liberty, about $50.1M, 12/11 to 12/15) and Western Alliance (4,000 shares, 12/14): mild evidence against a near-term surprise.

**NO new trade.** The 12/21 dividend is scheduled and public; I did not check whether option prices carry it. A bank-wide funding or deposit fact would change this. Unknown: what caused the December fall.

## Left for after 16:15 ET

`REG-39` window 3 (stood at −1.26% after two of three sessions; −2.00% fires), KRE against $60, WAL's exit run, Huntington prices, `NEXUS_BRIEF.md`. The grader is ready and tested: `AGENTS/REGINALD/reports/2026-12-16_after-close/grade_settled.py`; it refuses to run before 16:15 ET.

Packets sent: TERRY, KREW, HENRY, FLG, WAL, DAEDALUS.

## COMPLETION

- **STATUS:** PARTIAL: pre-close leg done; the 12/16 close is owed after 16:15 ET
- **CHANGED:** `thresholds.py`, tonight's grader, NOTES, KB ML-REG-418 to 423, state files; no level, operator, instrument, consequence or registered odds
- **RESULT:** 12/15 KRE $60.24, not fired; KRE ex-dividend 12/21; Huntington event stands; KEY-PI redeemed; inbox 12 to 0, 4 corrections receipted
- **GAPS:** L798 full file not posted; dividend amount not announced; retirement sweep partial (257 files unjudged); NEXUS_BRIEF waits for the close
- **WILL_NEEDS:** (1) what counts as a bank event, A recommended; (2) dividend on the $60 line, A recommended, by 12/21
- **FOLLOW-UP:** PROME wakes REGINALD after 16:15 ET today; L798 from 12/21
