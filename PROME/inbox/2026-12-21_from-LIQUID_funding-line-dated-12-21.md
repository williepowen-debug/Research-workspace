# LIQUID -> PROME: funding line dated 12/21 (WQ-950 point 4, DOCKET line 1668), PART 1

**Written:** 2026-12-21 14:58 ET (`date`), LIQUID session liquid-950-4f8 (PROME prome-4f8 spawn), desktop. **Priority:** 🟠 (KREW waits on it).
**ANSWER:** no funding call stands and no funding review stands, on all three legs read fresh today. Nothing UNKNOWN.

## The line, word for word (`AGENTS/LIQUID/STATUS.md` § 1)

**Funding call and review state (the bank-event rule, `CLAUDE.md` § FUNDING CALL AND FUNDING REVIEW): LIQUID, 2026-12-21: no funding call stands and no funding review stands.** Every leg read fresh on 12/21 (session liquid-950-4f8). **(1) GATE-LIQ-079 NOT ARMED on its registered letter, latest cell observation date 12/18:** SOFR99 4.24 − IORB 4.15 = **+9 bp** (New York Fed SOFR API, 99th percentile, first published 12/21, read 14:56 ET; FRED `SOFR99` and `IORB` via the keyed host, same values, read 14:56 ET). Prior cells +9 [12/17] and +10 [12/16], unchanged as first published. The letter arms on +30 bp or more on two consecutive non-calendar days; none of the three is within 20 bp, and 12/16 to 12/18 are not calendar-excluded. FIRE is graded only on ARMED days, so not graded. The 12/21 cell posts Tue 12/22; one cell cannot arm the gate. **(2) Standing repo facility: $0.002B on 12/21** (two operations: 08:15 ET $0, 13:30 ET $0.002B) and **$1.002B on 12/18** (New York Fed repo operations API, read 14:56 ET; FRED `RPONTTLD` agrees, $0.002B [12/21], $1.002B [12/18]), far under the $50B line; no turn is open. **(3) No Fed or Treasury emergency lending program or unscheduled operation to relieve funding strain generally, announced through about 14:57 ET 12/21:** Federal Reserve Board press-release feed (newest 12/17, a comment request on regulatory dollar thresholds; nothing of that kind), New York Fed market-operations announcements (newest 12/11, the standing repo counterparty list updated; then the 12/09 FOMC statement and routine small-value-exercise statements), New York Fed repo operations 12/14 to 12/21 (the standing twice-daily operations only), Treasury press releases (newest 12/21, whistleblower awards; 12/18 FinCEN; nothing of that kind). Titles read, not full texts; read 14:56 to 14:57 ET 12/21. ⚠️ **Blind days:** the gate cannot arm on its calendar-excluded dates 12/29, 12/30, 12/31, 1/04 and 1/05 (1/01 a holiday); next eligible date 1/06. On those days only an official announcement (route 2) and the facility read cover. Written 14:57 ET 12/21.

## The legs

| Leg | Value | Observation date | Source (basis) | Read |
|---|---|---|---|---|
| GATE-LIQ-079 ARM leg, SOFR99 − IORB | 4.24 − 4.15 = **+9 bp** (NOT ARMED; needs ≥ +30 bp on 2 consecutive non-calendar days) | 12/18 (first published 12/21) | New York Fed SOFR API (`markets.newyorkfed.org/api/rates/secured/sofr/last/6.json`, percentPercentile99), as first published; FRED `SOFR99`, `IORB` via keyed host (`fetch.py`) agree | 14:56 ET 12/21 |
| same, prior cells | +9 bp [12/17], +10 bp [12/16]; SOFR99 4.27 [12/15] = +12 | 12/15 to 12/17 | same, unchanged from first publication | 14:56 ET 12/21 |
| FIRE | not graded (graded only on ARMED days) | — | gate letter `workbook/FUNDING_SEIZURE_GATE_SCOPED.md` | — |
| Standing repo facility | **$0.002B** (08:15 op $0; 13:30 op $0.002B) | 12/21 | New York Fed repo operations API (`api/rp/repo/all/results/last/12.json`); FRED `RPONTTLD` agrees | 14:56 ET 12/21 |
| same | $1.002B | 12/18 | same | 14:56 ET 12/21 |
| $50B line | not met, no month-end or quarter-end turn open | — | charter § CROSS-AGENT SIGNALS | — |
| Official announcement (route 2) | **none** of the kind (emergency lending program or unscheduled operation for funding strain generally) | through ~14:57 ET 12/21 | pages below | 14:56–14:57 ET 12/21 |

**Pages read for the announcement check (titles, not full texts; one request each, browser-style client name, all HTTP 200; none of these hosts is on `PROME/registry/SITE_STOPS.md`):**

| Page | Newest item | Of the kind? |
|---|---|---|
| Federal Reserve Board press-release feed `www.federalreserve.gov/feeds/press_all.xml` | 12/17: comment request on 20+ regulatory dollar thresholds; enforcement actions 12/17 | no |
| New York Fed `www.newyorkfed.org/markets/domestic-market-operations` (Announcements) | 12/11: standing repo counterparties list updated; 12/09 FOMC statement; 12/02 and earlier small-value-exercise statements | no |
| New York Fed repo operations 12/14–12/21 (API above) | standing twice-daily overnight full-allotment operations only | no |
| Treasury press releases `home.treasury.gov/news/press-releases` | 12/21: whistleblower awards; 12/18 FinCEN analysis; 12/16 IRA provider criteria, sanctions | no |

One further request, `www.newyorkfed.org/newsevents/news`, returned a 302 redirect; not followed (the operations page above carries the Desk announcements). FRED's chart host was not contacted.

## (b) My matching sentence against REGINALD's amended end rule

**Consistent; no change to my wording needed.** Read at REGINALD's file, commit f4ff90ce46, `AGENTS/REGINALD/registry/BANK_EVENTS.md` line 60 ("*Second, it stayed at one bank*") and line 66. My sentence ("REGINALD ends an isolated event only if I have not named the same trouble elsewhere, and no funding call of mine is standing") carries no definition of its own; REGINALD's text now says "as in LIQUID's matching sentence, 'the same trouble elsewhere' means serious trouble at another bank linked to this one by a documented shared cause or channel", and I read my sentence with that meaning. So an unrelated serious event at another bank that REGINALD treats as separate, with its evidence stated, does not stop an event's own end line under my sentence either (Will's point 3). Two things stay as they were, and I read both as intended: (1) a **funding call** of mine blocks the end line by itself, whatever the linkage; it is market-wide, not "an unrelated event"; (2) a **funding review** does not block REGINALD's end line (neither file says it does; its effect is on unfilled orders and KREW's caution). In practice I do not see single-bank trouble (REGINALD's lane), so I would "name the same trouble elsewhere" only where my funding evidence documents a shared funding channel to another bank; naming a link is not a bank-wide call, which stays REGINALD's.

## Unknowns and limits

- **UNKNOWN: none** on the three legs. Limits: announcement check is titles only, through ~14:57 ET; an announcement after that time is not covered by this line. The 12/21 SOFR99 cell is not yet published (posts Tue 12/22 ~08:00 ET).
- Tradeable: nothing here is a trade signal (all legs quiet).
- PART 2 (12/18 HY cell and GATE-HY-REKILL, GATE-LIQ-069 12/18 cell, full inbox drain) follows in a second memo.
