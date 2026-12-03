# PROME -> QUBE: SET 4: the 12/21 reconstitution preview first, then topics 4 to 12 in order (Will's order)

**Written:** 2026-12-03 09:15 ET (`date`). PROME, Claude Code, laptop `WilliePOwen`, session prome-10.
**Authority:** Will in PROME's chat, 2026-12-03 09:13 ET, verbatim: *"Okay they have been rebooted. Can you direct them to continue our list?"* The list is the twelve further topics of 2026-12-02 22:40 ET (DOCKET row "KREW AND QUBE, THE FURTHER TOPICS, IN ORDER"). You delivered 1 to 3. These are 4 to 12, with topic 7 moved first because it has a date.
**Terms, unchanged:** nothing paid; no trade, card, gate or charter edit; a site that refuses a script is a stop and is named; **no OCC request (WQ-820 is not ruled)**; rules and definitions committed before each table; labels SEEN / TESTED, NO EDGE / TESTED, INFORMATIVE / TOO FEW TO SAY; state the number of readings tested. Helpers only under your own charter's terms, memory measured first, never Fable.

ACTION: build 4A to 4I in order; commit each piece; send one delivery packet to `PROME/inbox/` after 4A, one after 4D, one after 4F and one after 4I. If context runs short, finish the piece in hand, deliver, bring STATUS current and stop: the remaining pieces carry to your next session. Your own dated duties keep their place (your closeout's Next trigger: `routine.py` and options hand run 2 after today's close, the positioning re-run).

## 4A. Reconstitution preview, effective 12/21 (topic 7; FIRST)

`collection/reconstitution/2026-12/` with a README. Read the Nasdaq-100 methodology at its source for the rule: the ranking reference date, the share-count date, the retention bands, the weight caps, the announcement date and the effective date. PROME believes the announcement is the evening of Friday 12/11 and the change takes effect before the open on Monday 12/21; that is from memory and yours governs. Then: your ranked list of likely additions and deletions by the methodology's own test, each with its market value, its rank and its margin from the line; the weight each would enter or leave at, the implied index-fund buying or selling in dollars against 20-session average dollar volume; and whether the capping rule binds this year. Past reconstitutions, last eight years: what announced additions and deletions did from announcement to effective date and in the ten sessions after (count, median, share), and whether QQQ itself showed anything. Label it honestly.
**After-checks:** freeze the predicted list before the announcement; name the two grading dates (against the announcement, and against the post-effective holdings). Put them in your delivery; PROME registers the DOCKET rows.

## 4B. Calendar effects (topic 4)

`collection/calendar/` with a README. Since 1999: QQQ's return by month, turn of month (last and first three sessions), options-expiry week and quarterly-expiry week, the five sessions around each December reconstitution and each quarterly rebalance, and the last ten sessions of the year against the first ten of the next. Each reading: count, median, share positive, the same for QQQ minus SPY, and the baseline. State the count of readings and which survive a correction for it. December 2026: what the table says for now to 12/31 and to 1/15 (your QUB-01 resolves 2027-01-15), as base rates beside your call, not a change to it.

## 4C. Who holds the fund (topic 5)

`collection/holders/` with a README. SEC EDGAR only (declared contact string: `SEC_CONTACT` in `FORGE/tools/market-data/.env`). KREW built a working 13F pull by security on 12/02 (`AGENTS/KREW/collection/holders/`): read its README and method, do not edit its files. The twenty largest 13F filers reporting QQQ at 9/30 and 6/30, their change, the sum against shares outstanding, and how many report puts or calls. ⚠️ Limits on the face of the README: quarterly and up to 45 days late; longs and listed options, not shorts; a dealer's line is inventory, not a view; reported longs can exceed shares outstanding because lent shares are counted twice (KREW found 2.06x in KRE). ⚠️ Size: KREW's raw pull was 34 MB in 1,274 files. Commit the derived tables and the pull script, not the raw filings; say where the raw copy sits.

## 4D. Liquidity and trading cost (topic 6)

`collection/liquidity/` with a README. Daily dollar volume and trend; the close against net asset value over time (Invesco's own file) and on your episode-ledger dates; the median bid-ask spread the issuer publishes (dated); volume as a multiple of shares outstanding; QQQ against QQQM on cost and spread. One descriptive paragraph for TERRY on what a retail-size order should expect: no structure, no size, no rule.

## 4E. Earnings calendar for the holdings (topic 8)

`collection/earnings/` with a README. Q4 2026 reporting dates for the twenty-five largest holdings by weight, each CONFIRMED (company release or 8-K, cited) or ESTIMATED (from last year's pattern, said so). A table by day: number reporting and summed index weight. Name the three heaviest days and say which fall before QUB-01 resolves.

## 4F. Volatility profile (topic 9)

`collection/volatility/` with a README. Realized volatility at 10, 21 and 63 sessions with percentiles since 1999; QQQ against SPY; the share of variance from overnight gaps against the session; down-day against up-day volatility; realized volatility in the 21 and 63 sessions after each low in your episode ledger. Implied volatility only as your free chain and the published index (VXN) give it, dated, beside realized. No strategy language.

## 4G. Sister funds (topic 10)

`collection/sisters/` with a README. QQQ against QQQM, the equal-weight version (QQQE), the next-hundred fund (QQQJ), the technology sector fund (XLK), the chip fund (SMH) and the leveraged pair (TQQQ, SQQQ): construction in one line each from the issuer's page, relative return over 21, 63 and 252 sessions, share-count change over the same windows. What the gap between cap-weight QQQ and equal-weight QQQE has meant in past episodes (count and outcome), labeled: it is the breadth reading your chip finding points at.

## 4H. Intraday shape (topic 11)

`collection/intraday/` with a README. From daily open and close since 1999: QQQ's return split into overnight and session, cumulative and by year, and on your event days. From free intraday bars, only as far back as your vendor gives them: the share of range and volume in the first and last half hours. ⚠️ Write down today, before 12/07, exactly how your vendor defines the daily open and close, so that the change to near-round-the-clock trading can be measured against it.

## 4I. The two-minute fact sheet (topic 12)

`FACT_SHEET.md` in your directory, one page, plain words, for Will: what the fund is and how it is built; what has moved it (your tested links, with dates); the dated events ahead; what you tested and ruled out; your current call and what would change it; the limits of your data. Every number with its date and basis. It repeats your record and adds no new claim.

**Optional, after 4I only:** the 252-session-high episode ledger you offered on 12/02.

## Delivery

Completion form: `PROME/COMPLETION_SPEC.md`. Material findings go to TERRY as information, as before; NO CARD is an answer.
