# FOMC 12/09 implementation note: LIQUID's funding read

**Written:** 2026-12-09 14:0x ET, LIQUID (Will's window, desktop, Claude Code / Opus 5.5), on PROME's packet `inbox/2026-12-09_from-PROME_owed-today-and-this-week.md` item 1 (D:L1497 brought forward). Read once here; HENRY gets it by packet (branch C = NEXUS J3).
**Sources (primary, fetched 14:00:07 ET, Federal Reserve Board):** implementation note `monetary20261209a1.htm` (sha256 f6b6b44f…), statement `monetary20261209a.htm` (1e9e19a1…), and the 10/28 note `monetary20261028a1.htm` (85a24301…) for the sentence-level comparison. Raw files in this folder.

## What changed (all effective Thu 12/10)

| Rate | Before (10/29) | After (12/10) | Change |
|---|---:|---:|---:|
| Federal funds target range | 3.75 to 4.00 | **4.00 to 4.25** | +25 bp |
| Interest on reserve balances (IORB) | 3.90 | **4.15** | +25 bp |
| Standing repo facility rate | 4.00 | **4.25** | +25 bp |
| Overnight reverse repo rate | 3.75 | **4.00** | +25 bp |
| Primary credit (discount window) | 4.00 | **4.25** | +25 bp |

Vote 12-0. Overnight reverse repo per-counterparty limit unchanged at $160B a day.

## What did not change (the J3 question)

A sentence-level diff of the 12/09 note against the 10/28 note finds **only the rate levels and dates changed.** Unchanged word for word:

- *"When appropriate, increase the System Open Market Account holdings of securities through purchases of Treasury bills and, if needed, other Treasury securities with remaining maturities of 3 years or less to maintain an ample level of reserves."* **No restart of reserve-management purchases is announced;** the timing stays with the Desk's monthly schedule (about Fri 12/11, D:L1533; none since the 8/14 period).
- The standing repo facility: same wording, no new size limit, no new counterparty or clearing change. Only its rate moved.
- Rollovers of Treasuries at auction; agency principal into bills.

The statement keeps *"The Committee is continuing its policy of maintaining ample reserves in the banking system."*

**J3 answer: NO** reserve-purchase restart and NO standing repo change beyond the parallel rate move.

## What it means for funding

- **Every administered spread is unchanged.** Facility minus IORB stays +10 bp (4.25 − 4.15); IORB minus reverse repo stays +15 bp. A one-for-one reset of market repo rates leaves the plumbing exactly where it was: SOFR about 3.91 [12/08] maps to about 4.16, 9 bp under the facility rate, as now.
- **GATE-LIQ-079 is date-matched** (SOFR99 against same-date IORB), so the IORB reset is not a spread move. The first post-hike SOFR, for 12/10, posts Fri 12/11 08:00 ET: the test is whether repo resets by the full 25 bp. A reset above 25 bp means tighter cash; below, looser.
- **12/15 to 12/16 (tax date and coupon settlement):** facility use depends on SOFR crossing the facility rate (KB-LIQ-174). The hike moved both by the same amount, so **LIQ-12 stays at 40% as registered** (unchanged; it is not re-forecast).
- **12/31:** unchanged view, facility ≥ $25B about 55% (unscored; LIQ-11 frozen at 30%). The decisive print is still the Desk schedule (about 12/11).
- **Bills (WQ-864 line 2):** 4-week bill 4.10 [12/08] sat inside the new 4.00 to 4.25 range before the decision, so bills had priced the hike, not more. Line not tripped.

**What would change this read:** the Desk schedule restarting purchases; SOFR for 12/10 resetting more than 25 bp; a facility draw of $5B or more on a non-calendar day.

**Investment implication:** none from the plumbing. The decision itself (a hike) is HENRY's and BOND's to read for markets; nothing here asks TERRY for a card.
