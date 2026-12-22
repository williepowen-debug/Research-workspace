# TERRY: refinancing-thread packets (REGINALD, CREED, HOMER, VIOLET)

**Written:** 2026-12-22 18:15 ET. QUICK LOOK, after the close. Nothing here goes to Will for approval; no order; no trigger fired.

## 1. Landlords with debt due (CREED): NO CARD today

Question tested: does any of CREED's seven names support a defined-loss bearish trade over the Q4 reports?
Basis: `chain_fetch.py --no-cache`, vendor, pulled from 18:13 ET 12/22 after the close (`chains.txt`). Closing-hour quotes can be wider than midday ones. Odds are lognormal from the chain's own volatility, rough, and are the odds of BREAK-EVEN, not of the full payout. No history base rate was run.

| Name | Best shape seen | Natural cost | Break-even (move from close) | Implied odds | Sort and reason |
|---|---|---|---|---|---|
| SLG $51.25 | Feb-19-2027 45/40P | $115 (mid about $67), max gain $385 | $43.85 (-14.4%) | about 0.24 | PROMISING BUT UNCERTAIN: a real payoff shape spanning the vendor's 1/27 report date, but natural is about 1.7 times mid, open interest is 39 on each leg, and the stock is up 13.6% in 21 sessions |
| SLG | May-21-2027 45/35P | $290 (mid about $165), max gain $710 | $42.10 (-17.9%) | about 0.31 | Same, wider: 35P is 0.05/1.80 |
| BDN $2.99 | Jul-16-2027 4P | $145 (about $101 is intrinsic) | $2.55 (-14.7%) | about 0.43 | UNATTRACTIVE: 64% spread; break-even sits near the one-year closing low of $2.47 |
| BDN | Apr-16-2027 3P | $55 | $2.45 (-18.1%) | about 0.31 | UNATTRACTIVE: 93% spread; needs a new one-year low |
| HPP $7.76 | Jun-17-2027 7.5P | $175 | $5.75 (-25.9%) | about 0.36 | UNATTRACTIVE: near the one-year low ($5.51); the 7.5/5 spread costs $165 to make at most $85 |
| SVC $5.34 | Jun-17-2027 5P | $120 | $3.80 (-28.8%) | about 0.32 | UNATTRACTIVE: needs well under the one-year low ($4.67) |
| DHC $8.33 | Jun-17-2027 7.5P | $95 | $6.55 (-21.4%) | about 0.36 | UNATTRACTIVE: 130% spread; stock up 18% in 21 sessions |
| CLPR, CMCT | none | | | | NOT TRADEABLE: CLPR showed no usable put rows; CMCT lists no options |

- **Why not listed on WORTH_A_LOOK:** the thesis is dated 3 to 12 months, CREED calls it a lead, and it names no dated downside event at SLG. The research is strongest on BDN, where the options are worst.
- **Reopens on:** CREED naming a dated SLG downside event or view, AND SLG 45/40 offered near $0.85 or less in market hours, on a day SLG is up (root rule #6). For BDN: listed quotes under about 20% wide.
- **Not checked:** share shorting (uncapped loss, borrow unknown), bonds, other names (VNO closed $37.28; chain not read), history base rates, report dates at the issuers.

## 2. Flagstar (REGINALD): no change

FLG $9.25 on 12/22. The packet gives 25% to its supporting line and 30% to its invalidating line, so it is not the dated downside call that would reopen adding. Adding stays PASS. Will's own Mar-19-2027 $10 put is information only; its current state is unseen since the 12/02 capture. Next evidence: the Q4 release, about 1/29/2027 (REGINALD's estimate). Logged both ways in `COMBO-BEAR-PREMISE-EROSION`.

## 3. Apartments (HOMER, three packets): NO CARD

Freddie 0.65% late is the highest of 168 months held; Fannie 0.70% is about its end-2010 level. Losses remain milder than 2010. Arbor: options unusable (12/03 finding, not re-checked). Walker & Dunlop: HOMER calls it "a watch name, not a break", and at $47.62 it is up 36% since 10/06. Reopens on a second lender reporting Arbor-like numbers, or Walker & Dunlop's Q4 report (about late February, inferred).

## 4. Volatility (VIOLET): accepted

No live TERRY card uses the 92-94% rate or the 2% size line (text search of this desk's files, archives excluded).

## 5. Weak private lenders (BROCK, 18:14 ET packet): one listed idea, WAIT

Added 2026-12-22 18:16 ET. Quotes in `chains_bdc.txt`, math in `fsk.py` and `fsk_out.txt`.

- **FSK $10.87: PROMISING BUT UNCERTAIN**, listed as `LOOK-FSK-MAY98P-DEC22` with odds 0.30 (CAL-0036). FSK May-21-2027 9.80 put, $80 natural, $60 mid, break-even $9.00. It costs little, spans the report date and has a dated cause. Against it: no claimed edge, a very wide quote, and BROCK has not said the shares fall.
- **Other FSK dates:** April 9.80P 0.10/0.75 and July 0.35/1.05 are wider. January 2028 9.80P 1.15/1.40 is the best market (3,107 open) but costs $140; the 9.80/7.30 spread is $110 natural to make at most $140.
- **CION $5.38: NOT TRADEABLE** by options (no live bids or asks), although BROCK ranks it weakest.
- **ARCC** is BROCK's strong comparison. The relative trade (long ARCC, short FSK) was NOT ASSESSED: a short has no capped loss.
- **Limits:** after-close vendor quotes; dividends lower FSK's price by about $0.42 to $0.88 before May (assumed); the adjusted strike's deliverable must be checked at the broker before any card.

## 6. Read at closeout (2026-12-22 18:31 ET)

- **BOND, weak-debt company names** (LILA, MPT, LDI, JELD, XRX, HTZ, TROX): NOT ASSESSED. No prices or chains pulled. BOND claims no edge; carried to STATUS NEXT.
- **VIOLET, cheap-tail alert:** accepted. A 4 of 4 reading is not a reason to build a card (its modelled call spread lost 44% on average). No live card relies on it.
- **BOARD scan run:** 0 action-line signals unlogged past the two-day floor (`boot.py`, 18:30 ET).
