# BOND SCRATCH — 2026-12-19 SATURDAY CLOSEOUT, session launched by Will

> STATE AT WRITING (2026-12-19 17:58 ET): Composite **18/35** (unchanged). Clean-nominal counter **4**; auction health 3; HY function VX-BND-02 **4** (HY 371 [12/17]); credit-equity VX-BND-07 2; dealers VX-BND-04 2 (FR2004 long end $155.158B [as-of 12/09], a first build); VX-BND-17 1; VX-BND-19 3. Treasury par 12/18 2Y/10Y/30Y 4.81/4.98/5.37; real 10Y 2.84. OPEN predictions 2 (BND-35, 37). Position **FLAT**. THESIS v1.2.13, token unchanged.

Prior SCRATCH (12/17 evening and the 12/19 boot addendum): `git log -p -- AGENTS/BOND/SCRATCH.md`.

## WHAT I DID

- Boot on Will's launch text (10:19 ET): bars frozen for 12/28 and 12/29 (KB-BND-702); eight WALTER cards drained; three correction receipts; KB-BND-700 to 704.
- **WQ-944 RULED C (Will 15:55 ET), encoded** in `workbook/VX.tsv` VX-BND-02, STATUS, the credit monitor and the docket (KB-BND-705, `0fe2babcf2`). PROME verifies at the file. From 1/4 to 1/29 print LIQUID's range beside every HY close; never call an index move credit relief.
- Closeout: 16 KB rows past review dispositioned; Bund read to 12/18 (KB-BND-706); Fed calendar re-recorded and January auctions docketed (KB-BND-707); VX-BND-07 and 19 cells refreshed; NEXUS_BRIEF re-pinned.

## NEXT (dated)

- HY issuance for the week to 12/18: CAM not posted at 17:53 ET 12/19. Read at the next ordinary session; send PROME the count. Next week that counts ends 1/8.
- **Tue 12/22: 13:00 ET 20Y-R $13B on frozen bars (I′ 57.11); 13:40 ET 10–20Y buyback, F2 read to RED the same day.** Wed 12/23: 5Y TIPS-R.
- **Thu 12/24 about 16:15 ET (may slip): FR2004 as-of 12/16. Above $155.158B = second build = VX-BND-04 2 to 3, composite 19.** Same day: PMMS, H.4.1. VX-BND-13 steps down to 2 about 12/24 if no below-MIN registered print.
- 12/28: 2Y and 5Y. 12/29: 7Y. 12/31: BND-35, BND-37; index rebalance. 1/7: January bars.

## OPEN THREADS

- **VX-BND-19 (with Will, raised in chat 12/19):** its red text is three legs joined by OR; the France leg (OAT-Bund above 110) is met on HANS's 134.8bp, and nothing says what score red means for this row. Held 3. Outside the composite.
- `monitors/closeout_run.py` v7 DONE on BOND's docket row: its last condition, a clean full run with a superseded figure declared, was met 12/17 13:05 ET (transcript of that day). v7's name check has no independent read; the review budget is spent. PROME's DOCKET line 1321 is PROME's to close.
- `monitors/fr2004_join.py:224` calls fred.stlouisfed.org/graph/fredgraph.csv, a stopped path (PROME 12/19): not run, no try made. BOND's keyed API reads work.
- boot_recompute flags DEALER_CAPACITY.md:64 "as-of 7/29" every boot: a historical comparison, not drift. Left as is.
- rates_context.py takes FRED's DGS10 for the mortgage spread; on a Thursday before FRED posts it can be one close behind. Not changed.
- KB-BND-619 non-month-end repo-draw leg; true CDX and the pulled-deal census (GAP). Cause of the 12/16 and 12/17 yield rise: not established.

## CLOSEOUT (standard tier)

C1 STATUS · C2 KB (two rows, 16 dispositions), VX 07 and 19; FLOW no-op (no channel confirmed) · C3 no-op (nothing due before 12/31) · C4 no-op (no thesis, gate or token change) · C5 docket: January row · C6 TRADE: credit line, prediction count · C7 this file · C8 RECEIPT; board_log rows written at boot · C9 no promotion · C11 NEXUS_BRIEF, last · C12 runner.

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL

General inbox empty; WALTER lane empty. Packets out: PROME (VX-BND-02 rule gaps, ruled the same day).
