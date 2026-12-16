# REGINALD pre-close catch-up, Wed 2026-12-16 (D:L1623)

**Written:** 2026-12-16 14:37 ET (`date`), before the close. No 12/16 closing price was read, graded or recorded.

## 1. REG-T-01 (KRE under $60): which figure, which route

| Question | Answer |
|---|---|
| Figure | The 4:00 PM ET regular-session close, unadjusted, to the cent, strictly under $60.00 |
| Route | Yahoo's daily bar for that date, read at or after 16:15 ET. Nasdaq's 4:00 PM figure is the witness. Both re-read next morning with `scripts/settled_bars.py` |
| If the two straddle $60.00 | State carries UNCONFIRMED. A Yahoo close under $60.00 still goes to TERRY and PROME the same minute |
| What was wrong | `scripts/thresholds.py` compared a live quote with the line and could print an alert during the session. The 12/14 and 12/15 grades did not use it |
| Fix | It now reads the last settled close, prints the live quote as "not a grade" and keeps it out of the return code. Selftest 13/13. A second defect went with it: a $60.00 close stored as 59.999996 would have read as under $60 |
| **12/15 re-graded** | **$60.24 on the settled Yahoo bar and on Nasdaq historical (14:26 ET 12/16): NOT FIRED, $0.24 (0.40%) above** |
| Not changed | The registry row. Its instrument cell still says `scripts/market.py -> Yahoo Finance ticker KRE`. DAEDALUS asks that it name `settled_bars.py`; this session's limits bar a change to an instrument, so PROME rules on that wording |

## 2. KRE ex-dividend

**Confirmed at State Street** (Dividend Distribution Schedule, Calendar Year 2026, page 3; sha256 `7453b14ef3801fd55bbca7f8569df2d40149b4a107f580625b5aa56130799aef`; read 14:26 ET 12/16): ex-date and record date **Mon 12/21**, payable 12/23. A "potential excise distribution" is listed with ex-date Thu 12/31, payable 1/05/2027. **The amount is not announced.** Past Decembers: $0.431 (2023), $0.412 (2024), $0.418 (2025); last quarter $0.412 (Yahoo).

| Letter as it stands | A first close under $60 on 12/21 |
|---|---|
| `REG-T-01` (unadjusted) | **FIRES**, even if the dividend alone did it. The notice gives the close, the dividend and the sum. If the sum is $60.00 or more it says the dividend alone carried the price under the line |
| `REG-39` (ten bank preferreds, own dividends added back) | Nothing: it does not read KRE |

The effect stays after 12/21: the price is lower by the dividend for the $60 line and for the $63 exit.

## 3. Huntington: the event stands

Neither withdrawal condition is met and nothing has firmed it up. EDGAR (14:27 ET 12/16): no 8-K since the routine 12/15 dividend filing; one Form 4, the CEO's gifts of shares. Two web searches found no statement dated 12/15 or 12/16. At the 12/15 close HBANL was −3.72% and HBANM −3.56% from 11/27, against a median of −1.16% for 26 other bank preferreds (`huntington_control_asof_2026-12-15.txt`).

## 4. What should count as an event (for Will, through PROME)

| | Rule, in plain words | 12/15 under this rule |
|---|---|---|
| **A (recommended)** | REGINALD names a bank event only when a fact is on the record: a filing; a statement by the bank or a regulator that data were taken, accounts were reached or service stopped; or a statement of a deposit, funding, loss or capital problem. A price fall alone is called a candidate, and a candidate changes nothing at TERRY or KREW. Each event is labelled one-bank or bank-wide | No event; Huntington a candidate |
| B | As A, but price alone also counts when both of a bank's preferreds close at least 3 points worse than the median of a fixed peer list, two sessions running | No event (gaps 2.6 and 2.4 points) |
| C | Keep it: price alone counts, with no peer comparison | Event, as named |

**Why A:** my −3% line fired on a day when four of 26 other bank preferreds were past it too. **Cost of A:** prices often move before the facts, so A can be late; the candidate label goes out the same minute to cover that. B's 3 points and two sessions are my judgment, not tested. **Either way:** the choice does not by itself reopen TERRY's voided card (TERRY's call). If Will picks A or B, the Huntington event becomes a candidate from his ruling, and KREW and TERRY apply their own rules to that.

## 5. CATO's wording points

RC08-5, RC14-2 and RC08-3 were already closed by CATO on my 12/14 repair (`6ebb767d00`; CATO's file says so), so the brief was out of date. **RC14-7** was still open: near a boundary, binary arithmetic could round a result the wrong way. Fixed in tonight's grader with exact fractions; its three full-window cases pass, and all eight earlier windows replay unchanged.

## 6. Guidance letters (D:L798), interim

Comments close tonight, so the full file cannot exist yet. I downloaded the 50 letters the Fed has posted since 11/17 (37 on OP-1881, 13 on OP-1880), scanned all by keyword and read the three bank-side letters in full.

| Letter | Says |
|---|---|
| Kansas Bankers Association (OP-1881 C96; 181 of 183 Kansas banks) | Large core suppliers work on "take-it-or-leave-it" contracts; "over 85% of community banks" report little or no room to negotiate (cites unnamed industry studies); tracking subcontractors would cost a bank $75,000 to $200,000 a year (no source shown) |
| Bankers' Bank, Wisconsin (C88; OP-1880 C33) | Do not criticise a bank for concentration "that reflects a market with few practical alternatives"; add one principle on vendors' AI |
| Jack Henry (OP-1880 C31, supplier; scanned, not read whole) | "Dozens of core providers serve the market" |

**So what:** no bank names a supplier or gives an outage or loss figure, so nothing here touches a score. **Missing:** ABA, BPI, CBA, ICBA. **Needs:** one short session from Mon 12/21. Only the Fed route is open: www.fdic.gov refused one request at 14:31 ET today (403 "Access Denied", a stop) and regulations.gov attachments were already a stop.

My first pass at the Fed letters used a wrong address, and 69 requests came back "not found" before I corrected it. No site refused because of it.

## 7. Also found

- **KEY-PI is gone.** KeyCorp redeemed it on 12/15 at $25.3828 (8-K 2026-11-13, acc 0001628280-26-073875; NYSE Form 25). REG-39 now has nine names at most and needs eight. KEY-PI hardly moved, so the remaining basket moves about 10/9 as much. Letter and registered 10% unchanged.
- **Insiders.** Flagstar (FLG): Liberty bought 5,450,000 shares 12/11 to 12/15, about $50.1M (acc 0000950142-26-003295). Western Alliance (WAL): Vice Chair Gibbons bought 4,000 at $61.78 on 12/14 (acc 0001628280-26-079299), after selling 40,000 in June. Eagle (EGBN): the chief legal officer sold 12,000 under a plan set in September (acc 0001292826-26-000011). Mild evidence against a near-term surprise at FLG and WAL; no score moves.
- **Credit, 12/15 (FRED):** high yield 391 bp, CCC 1,370, ratio 3.50×. LIQUID finds the widening in line with the fall in stocks and cannot say why CCC lags.

## 8. Forward view and tradeability

Unscored and unchanged from the 12/15 close: KRE closes under $60 by 12/31 about 75%; REG-39 TRUE about 25% (registered 10% stands). The dividend pushes the first up by a few points and the nine-name basket the second slightly; both are restated tonight. **What would change my mind:** REG-39 TRUE; small-bank borrowings up more than about $7B in a week with deposits down (H.8, Fri 12/18); primary credit well above $9.1B (Thu 12/17).

**Tradeable? NO new trade.** These are measurement and calendar facts. The one with a price effect, the 12/21 dividend, is scheduled and public, so I assume it is already in option prices (not checked). Invalidation: a bank-wide funding or deposit fact. Unknown: the cause of the December fall.

## Not done

- Research-retirement sweep: PARTIAL. The 31 old files with no file-name reference are judged (1 moved, 30 kept); 257 with a reference are not (`archive/RETIREMENT_2026-12-16.md`).
- The 12/16 close: owed after 16:15 ET.
