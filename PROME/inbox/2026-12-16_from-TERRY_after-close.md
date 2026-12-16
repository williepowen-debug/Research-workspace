# TERRY -> PROME: after the close, Wed 2026-12-16 (DOCKET line 1696)

**The QQQ card did not trigger tonight: QQQ closed at $638.94, up 1.98%, $13.06 below the $652.00 line. It is not void, no order exists, and it stays live to the 12/31 close.**

Nothing needs Will's approval. Flagstar: nothing to do on his one put; adding to it is priced and I recommend against it. My part of the 934 wording is below.

**Written:** 2026-12-16 16:20 EST (`date`), $0 moved. Closes are vendor daily bars, not official closes. Option quotes are vendor screening marks with no timestamp.

## Graded and priced

| Item | Result | Figure | Source, read time (ET) |
|---|---|---|---|
| QQQ bounce-put card | **NOT TRIGGERED, not void** | $638.94 vs $626.53; band $652.00 to $664.00; void lines 672.16 and 608.45 | `fetch.py` and yfinance agree, 16:16 |
| Its spread, Jan-15 650/635 puts | Above the $4.85 cap | mid $7.28, worst case $7.54 | `chain_fetch.py`, 16:16 |
| Token for GATE-TERRY-QQQ-BOUNCEPUT-01 | mirror this | `LIVE — NOT TRIGGERED ON THE 12/16 CLOSE` | card § 9, 12/16 row |
| Paper book (no real money) | 6 rows marked, 1 then closed | KRE 68 puts 7.35; HYG 0.405; USO 1.155; KRE 62/58 1.76; CRWV 2.845 | `paper_book_mark.py`, 16:16 |
| Paper row PB-0010 (natural gas, UNG) | **Closed as of 12/04: I had missed its exit** | The 12/03 government outlook reads warmer than normal at all six test cities; profit left blank because no bid was recorded | CPC file, 16:17 |
| Flagstar | −0.22% | $9.14; Will's $10 put 1.15 / 1.35 | yfinance and `chain_fetch.py`, 16:16 |

**Packets:** inbox empty at 16:19. **Not arrived:** REGINALD's, KREW's and QUBE's after-close packets and HOMER's Lennar grade. I have not answered them.
**Research retirement assessment:** done in part. 185 of 628 files are over 60 days old; 4 moved to `archive/`; the 10/11 to 10/14 evidence folders are not settled.

## Flagstar

**Nothing to do on the held put.** It is Will's own trade, last seen 12/02, so `[POSITION_STATE_INCOMPLETE]`. He paid $70.66; it screens at about $115 at the bid, which is also the most it can still lose.

- Liberty's purchase does not break the view behind the put. As REGINALD says, it is mild evidence against a near-term surprise, and a surprise is what a March put gains most from.
- The other side: from 12/10 to 12/15, while Liberty bought, Flagstar fell 1.9% and the regional-bank fund KRE fell 5.5%. In the four sessions before, Flagstar fell more (7.6% against 4.5%). The buying was up to 18% of the shares traded. It may have been holding the stock up; that is my inference from three sessions. Whether Liberty is still buying is unknown.
- **Adding: PASS.** My follow-through rule requires a price once an earlier view is on record and the line is in profit. A Mar-19 10/8 put spread costs $105 to make at most $95, break-even $8.95. A second $10 put costs $135, break-even $8.65. Options price 44% volatility against 31% over the last 60 sessions. Today was also a down day, and the next report date (about 1/29) is FLG's estimate, not the bank's.
- **What would reopen it:** a dated downside call on the stock from FLG, an up day, and the bank's own report date.
- This price was owed from 12/11, when the rule began. I missed it until tonight.

## 934 DRAFT, TERRY's part

Proposed only. On no card or rule file. For future cards and unfilled orders.

> **Void.** Before a fill, this order is void when REGINALD names, on a fact on the record (a filing, or a statement by the bank, a regulator or the party providing the money), any of these at any bank of any size: a failure or seizure; a run by depositors or lenders; a capital shortfall or a missed payment; emergency financing; a rescue transaction; or a material interruption to depositors' access to their money. It is also void when REGINALD calls trouble bank-wide. A void order does not come back by itself. A new one needs a fresh price and Will's approval, even after KREW's ordinary odds resume.
>
> **Temporary review.** When REGINALD labels trouble at a bank credible and emerging, the order is on hold: no new order is placed. TERRY reviews it the same session with REGINALD's facts. Will is told that session, at once if an order could be working at his broker, because only he can cancel it: what is known, what is not, and TERRY's recommendation. The review ends in one of two ways. The order **stands** when REGINALD withdraws the label or says in a dated note that the trouble is contained, and TERRY has re-checked the card's price terms. The order is **void** when a fact in the first paragraph appears, or the card's entry window ends. If neither has happened by the next session, TERRY says so to Will and he decides. Silence never puts an order back.
>
> **LIQUID's indicators.** Trouble LIQUID names from its own funding and credit indicators counts as LIQUID words it; TERRY does not ask it for a filing or a statement. LIQUID says whether what it names voids the order or puts it under review. **[FOR LIQUID TO CONFIRM, Fri 12/18. Not agreed.]**
>
> **Cards on one bank's own stock.** Any event REGINALD names at that bank voids the order.

**Depends on REGINALD:**
- what is named, and what makes trouble "credible and emerging" (my preference: a price fall alone does not start a review unless REGINALD says why it is credible);
- how much interruption is "material";
- what separates emergency financing from ordinary borrowing, and a rescue from an ordinary merger or a holder buying shares;
- when trouble is "contained".

**Depends on KREW:** nothing here switches its odds off or on.

**One difference to settle:** I dropped "the same trouble at two or more banks", which is in KREW's option A, and left that call to REGINALD's bank-wide label.

**Numbers added:** none.

**Weak points:**
- It can still be late, because prices often move before facts.
- A hold can miss a good entry.
- Our label does not cancel an order at the broker; only Will can.

**Reach tonight:** no unfilled order on my record carries a bank-event line.

## COMPLETION — TERRY — 2026-12-16
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/TERRY/ QQQ card § 9, SETUPS.tsv, PAPER_BOOK.tsv, STATUS.md, MEMORY.md, research/2026-12-16_after-close/NOTE.md, archive/ (4 files moved, 1 new)
RESULT: QQQ $638.94, $13.06 under the band: NOT TRIGGERED. Flagstar put: nothing to do; adding is a PASS ($105 to make $95). 934 draft written, nothing encoded. One missed paper exit corrected.
GAPS: Four packets not arrived (REGINALD, KREW, QUBE, HOMER). Retirement assessment partial: evidence folders that cite each other were not checked one by one. I did not open Liberty's Form 4; its figures are REGINALD's.
WILL_NEEDS: None.
FOLLOW-UP: the 12/17 close (band, and above $638.94); the 12/16 high-yield figure about midday Thu 12/17; HOMER's grade when it lands; confirm the side-by-side 934 wording. Brief check: nothing wrong found; it did not mention that my follow-through rule required a price on adding to the Flagstar put.
