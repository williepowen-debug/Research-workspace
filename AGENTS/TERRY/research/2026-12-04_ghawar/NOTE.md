# TERRY — Ghawar night 6: tradeability read (2026-12-04, written 10:5x EST from `date`)

**Asked by:** PROME prome-8d, before about 14:00 ET, because nights 7 and 8 fall on the weekend. **Inputs read whole:** HAWK packet `inbox/processed/2026-12-04_from-HAWK_ghawar-night6-decoupling-70.md`; BRENT packet `inbox/processed/2026-12-04_from-BRENT_ghawar-night6-tradeability.md`, and PROME's summary of BRENT's memo `PROME/inbox/processed/2026-12-04_from-BRENT_ghawar-night6-count.md`. **Order: NONE. $0.** No sell, roll or expiry content for the held oil line (USO 145C, `[POSITION_STATE_UNKNOWN]`).

## Answer: WORTH A LOOK, not a card. No owner arms a trigger.

## What the owners say (their words in substance)
| Desk | Read |
|---|---|
| BRENT (governs the count) | Night 6 (UTC 12/03): whole Ghawar **1,991.0 MW**, the highest night since 2012, sixth unbroken elevated night; the night-5 dip was partly cloud. A gas-side upset, more likely than not to outlast 12/08 (about 65%, unscored). It **does not establish lost crude**. BG-02 NOT MET; BRENT arms nothing. |
| HAWK | Decoupling (no crude loss shows up in price) holds to about 12/10, about 70%. The alternative, about 30%: nights 7 and 8 stay elevated plus a stated operator volume or a SABIC gas force majeure. Precedent: September 2019 ran longer and came with a stated 5.7 mb/d loss. |
| Tape (vendor, `fetch.py` 10:50:09 EST, intraday) | USO **$136.39 −2.70%** · BNO $59.24 −2.44% · XLE $62.59 −0.38%. Brent February 90.12 −3.03% at 10:35 ET (HAWK). The market prices no Saudi loss. |

## Shape (vendor `chain_fetch.py --no-cache`, 10:50 EST; screening marks, finding 5b; leg gates passed)
| Structure | Legs (bid/ask) | Mid / outer | Max loss ×1 (outer + $1.30 fees) | Max gain ×1 | Break-even |
|---|---|---|---|---|---|
| **USO Jan-15-2027 145/160C** (Ghawar shape) | 145C 3.85/4.15 · 160C 1.33/1.43 | $2.62 / $2.82 | **about $283** | about $1,217 at USO ≥ $160 (+17.3%) | $147.82 (+8.4%) |
| USO Jan-15-2027 140/155C (closer) | 140C 5.60/5.95 · 155C 1.86/2.04 | $3.83 / $4.09 | about $410 | about $1,090 | $144.09 (+5.6%) |
| USO Feb-19-2027 150/165C (the 12/03 LOOK-USO-ESCALATION row) | 150C 5.10/5.50 · 165C 2.41/2.73 | $2.73 / $3.09 | about $310 | about $1,190 | $153.09 |

- **Why Jan-15:** BRENT's horizon is days to two weeks, and the agency prints land about 12/8–12/11. Jan-15 gives six weeks for confirmation to reach the price (construction rule #16). Feb is the slower escalation row's tenor.
- **Vol:** USO Jan implied about 40%, not raised. The market is not paying up for this tail; the absence of a priced tail is the asymmetry BRENT names.
- **Day colour (root rule #6):** oil is red today (−2.7%), and these are calls. The day's colour supports an entry; no break is needed.
- **Options-implied:** USO at or above $160 at the Jan-15 close is about 0.11 (lognormal, IV 40%, no drift; TERRY's arithmetic).

## TERRY's odds (locked as CAL-0016) and why
- **Event:** a primary source (Saudi Aramco, the Saudi energy ministry, or a Reuters or Bloomberg report citing either) states that Saudi crude production or exports were cut because of the Ghawar or Abqaiq-area outage, on or before 2026-12-18. **TERRY 0.15, subjective.**
- **Why below HAWK's 30%:** HAWK's 30% includes a gas-only force majeure and heat staying hot. Only a crude figure moves Brent enough to pay this spread. Flaring separation gas is consistent with crude still flowing (BRENT), and Aramco has stayed silent for six nights.
- **Why not lower:** six nights, an archive record, and the only longer precedent (September 2019) came with a stated loss.

## What it would need to become a card (a NOT-FIRED proposal for Will only, root rule #5)
- **Trigger:** nights 7 AND 8 both ELEVATED on BRENT's count, with Brent February still under its 12/02 level of $95.33 (the tape still not pricing it).
- **Entry:** the first session after the trigger, Monday 12/07 at the earliest. One complex order at a broker debit of $3.00 or less (×1, max loss $301.30). A red or flat oil session only.
- **Void:** either night non-elevated under clear sky on BRENT's count; an Aramco statement of no crude effect; Brent February at or above $95.33 before entry (the move has happened).
- **After a fill:** harvest at a bid of $9.00 or more (60% of width). Time stop at the 2027-01-08 close. Kill on an Aramco statement of no crude effect.
- **Book overlap, stated as a fact and not as advice:** Will's held USO 145C line (size and expiry unknown to TERRY) is the same direction on the same instrument. A second crude-upside line adds to one idea, not two. The two USO rows on WORTH_A_LOOK (escalation and Ghawar) also share one payoff: **count them as one view** against the $500 default.
- **Defaults:** $500 per card (inside at about $283 to $301); X1 DON'T-SIZE closed; nothing pre-approved.

## Why not now, and the case against
- The heat is a **gas** signal. No desk has a crude barrel lost, and BRENT's own gate is not met.
- The tape is falling, so a confirmed loss would gap in. Waiting for nights 7 and 8 costs that gap, if the confirmation comes over the weekend. Buying today pays for a tail of about 15% at a payoff of about 4.3 to 1 on the max: fair at best, no edge shown.
- A spike that fades by 1/15 pays little; Saudi spare capacity is the cushion, and Ghawar is where it lives.

## Forward view (unscored beyond CAL-0016)
I expect the decoupling to hold through 12/10, about 0.75 (HAWK 0.70). The alternative that matters is a stated crude loss, about 0.15 by 12/18: Brent would gap up $8 to $15 and USO would reach the spread's range. What would change my mind: an operator volume or a SABIC force majeure (up), or two clear-sky normal nights (down). Horizon: night 7 about 21:30 ET tonight, night 8 about 21:30 ET 12/05, agency prints 12/8–12/11.

APPROVAL REQUIRED — Will must approve/reject before execution.
