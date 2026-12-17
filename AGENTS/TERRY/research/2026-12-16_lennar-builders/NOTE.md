# Builders after Lennar: priced follow-through choice, WAIT
**Written:** 2026-12-16 16:56 EST (`date`), TERRY, PROME prome-20e. Market CLOSED. No card, no order, $0.
**Sources:** Lennar figures are HOMER's from the 8-K (SEC 0001628280-26-079770); I did not open it. Closes are vendor daily bars, 12/16. After-hours quotes are vendor, 16:53 ET, thin, not closes. Option quotes are vendor SCREENING marks left from the session (freshest trade 15:49 ET), so they predate the release.

## 1. Why a priced choice is owed tonight
Both parts of the follow-through test (`RISK_SCORING.md` § 1b) hold. Earlier view on record: HOMER 12/08, builder orders broke, and HOM-12 at 65%. Price since the 12/08 close: ITB $92.28 to $84.93 (−8.0%), DHI $144.98 to $132.73 (−8.4%), LEN $76.32 to $69.93 (−8.4%), before tonight's fall. I marked the 12/08 packet NO CARD.

## 2. Which instrument
| Candidate | Quote | Verdict |
|---|---|---|
| LEN puts | $69.93 close, about $63.41 after hours (−9.3%) | PASS: the news is in the price, and every option quote predates it |
| ITB puts | Apr-16-2027 is the only listed month between January and June; 84.46 strike $5.10/$6.80 | PASS: spread about 29% of mid |
| KBH puts | No February listing; report date not announced (HOMER); vendor shows 12/22 | PASS: event date unconfirmed |
| **DHI Feb-19-2027 125/110 put spread x1** | 125P $4.90/$5.70, 110P $1.40/$2.05; DHI $132.73 close, $129.87 after hours | The one to watch: its next report falls inside the term |

## 3. The five lines (DHI spread)
| Line | |
|---|---|
| **Cause** | HOMER: discounting has stopped holding volume at the largest volume builder; it expects weaker orders and margins across the volume builders for one to two quarters. Still standing: much of it is Lennar's own (option land held longer, bulk rental buyers pulling back). HOMER holds no view on share prices; the trade view is mine |
| **Why consider it** | D.R. Horton guides 18 to 18.5% gross margin and reports 1/19 (HOMER's date; the vendor agrees; not checked at the issuer). HOMER, unscored: orders down on the year about 80%, margin at or below 17.5% about 40%. Claim graded: DHI closes at or below $120.70 on 2/19/2027. Mine 0.36, subjective |
| **Cost** | $4.30 natural, about $3.58 mid. Max loss $430 plus fees, max gain $1,070, break-even $120.70 (−9.1% from the close, −7.1% from after hours). Implied volatility about 41% against 40% realised over 60 days: not cheap. The options imply about 0.33 from the close and 0.37 from after hours: **no edge at the natural price** |
| **How it loses** | Horton prints inside its guide with orders flat or up; builder traffic at 20 or higher (16 now); rates fall; Horton simply holds. DHI fell after 6 of its last 12 reports. Rising rates also drive Will's bank puts, so this is partly the same bet; combined dollars UNKNOWN (bank lines incomplete). No builder line found on the FORGE mirror |
| **Recommendation** | **WAIT** |

**Expected value** (`ev.py`, my two branches: 40% bad print, Horton 8% lower; 60% about 3% higher; 36% volatility): worth about $4.25 from $132.73 and $3.73 from $135. Against $4.30 that is −$5 and −$57. From $129.87 it is worth $4.93, but the spread will cost more there too. The 40% is HOMER's margin odds; the price moves are my judgment.

**History, weak** (`dhi_model.py`): after LEN fell 5% or more on a report (8 cases since 2008), DHI was lower 42 sessions later in 6, median −5.9%, against 41% down for any stretch. Only 2 of 8 fell 8% or more, the base rate (20%) about the same. It supports the direction, not the distance this spread needs.

## 4. What would have to be true before I bring it to Will
All four, on fresh live quotes:
1. HOMER, after the Thu 12/17 11:00 ET call, still reads it as the group and not mainly Lennar.
2. Horton's report date is confirmed at the issuer and falls before 2/19.
3. A green regular session for DHI (root rule #6). It has closed lower in 5 of the last 7.
4. The spread costs $3.75 or less at the natural price: about what my odds say it is worth with DHI near $135.

**Dropped if** traffic prints 20 or higher, HOMER calls it mainly Lennar's, or Horton reports first. **Cost of waiting:** if builders fall again without a green day, this is missed.

## 5. What my earlier call cost
At 14:27 ET I passed on a Dec-18 70 put at $2.35. At the after-hours $63.41 it would be worth about $6.59 at expiry, a gain of about $424 a contract, if the price holds. My reasons then: 46% down over 99 reports, and a red day. One result does not overturn them, but HOMER's 60% odds of a low margin guide pointed the right way and I gave them little weight.

## 6. After the 12/17 Lennar call: still WAIT (2026-12-17 12:57 EST, TERRY; HOMER packet 12/17 12:56 ET)
| Condition (§ 4) | 12/17 state |
|---|---|
| 1. The group, not mainly Lennar | **SPLIT, so NOT MET in full.** Orders: the group. Size of the margin fall: mainly Lennar's own; HOMER says do not carry 11% to Horton. Its Horton odds: margin at or below 17.5% still 40%, orders down about 85% (was 80%), unscored |
| 2. Horton's date at the issuer | **MET:** Tue 2027-01-19 before the open (HOMER, Horton's release page) |
| 3. Green DHI session | Green when read: $133.27, +0.4%, 12:56 ET (a moment reading) |
| 4. $3.75 or less natural | **NOT MET:** $4.20 natural (125P 4.40/5.30, 110P 1.10/1.80), $3.40 mid, vendor screen 12:56 ET |

**Next test before Horton:** KB Home, Tue 12/22 after the close (HOMER, company release), same September to November months as Lennar. Orders down 15% or more supports "the group" (HOMER about 50%); down less than 10% says more of it is Lennar's and weakens this idea.

**KB Home itself, re-opened because its date is now confirmed: PASS.** KBH $40.79 (+1.8%, 12:56 ET). Jan-15-2027 40 put $1.80/$2.00, volatility about 51%: $200 at risk, break-even $38.00 (−6.8%). A 10% fall by expiry makes only about $129; making $200 needs about −11.7%. On 32 reports since January 2019 (vendor dates and bars) the next-day move was lower 20 times, 5% or more lower 8 times, and that large once. Costs too much for its payoff. No usable lower strike showed on the screen for a spread.
