# BOND SCRATCH — 2026-12-22 TUESDAY DUE-ROW WAKE, spawned by PROME prome-fc5 (D:L1740, D:L1766)

> STATE AT WRITING (2026-12-22 16:11 ET): Composite **18/35** (unchanged). Clean-nominal counter **5**; auction health 3; HY function VX-BND-02 **4** (HY 357 [12/21], 7bp above the step-down line); credit-equity VX-BND-07 2; dealers VX-BND-04 2 (FR2004 long end $155.158B [as-of 12/09], a first build); VX-BND-13 3; VX-BND-17 1; VX-BND-19 3. Treasury par 12/22 2Y/10Y/30Y 4.85/5.02/5.41; real 10Y 2.86. OPEN predictions 2 (BND-35, 37). Position **FLAT**. THESIS v1.2.13, token unchanged.

Prior SCRATCH (12/19): `git log -p -- AGENTS/BOND/SCRATCH.md`.

## ADDENDUM 14:19 ET (Will's own window, booted 14:17 ET)

- 12/22 10–20Y buyback read: OFF-THE-RUN, eleven of eleven; $74.103B offered, second of 147 (KB-BND-714). Packet to RED, ledger row, note to PROME. Nothing else owed from today; the HY cell for 12/22 posts 12/23.
- 14:26 ET, PROME's request: 20Y and 30Y ranges to 1/15 and 2/19 sent to TERRY (KB-BND-715). NEXUS_BRIEF no-op for this item; PROME's packet moved to processed.
- 14:54 ET, Will's ask via PROME: 12/23 PCE odds, touch odds and 1/29 range sent to TERRY, no edge either way (KB-BND-716). Grade the 12/23 odds at that close.
- 15:43 ET, TERRY's trigger letters for forks 1 to 3: none, no direction (KB-BND-717). SAM's Japan-lead note read: no range change.
- 16:11 ET, PROME's ask: 12/22 par curve to HENRY and TERRY (KB-BND-718). 10Y 5.02, second close over 5.00; both unscored calls for it came in. NEXUS_BRIEF rates line rewritten.
- 18:02 ET, refinancing thread (Will via PROME; BOND leads): own leg written, `analysis/2026-12-22_refi-thread/BOND_LEG.md`, tests fixed first in `PRECOMMIT_TESTS.md` (KB-BND-719 to 721). Correction told to Will: the evening's "little has broken" left out Optimum (KB-BND-698). SAM's two Japan notes logged (KB-BND-722); WALTER cards 018 and 023 read (KB-BND-723).
- 18:19 ET: joined read of four desks to `PROME/inbox/` (KB-BND-724); company names to TERRY; docket row 2/10 added. 18:21 ET: NEXUS's join notes read, addendum packet sent to PROME, no odds changed.
- 19:34 ET: company rate split done after PROME relayed Will asking for it; memo to `PROME/inbox/`, note to TERRY. Offered to Will, awaiting his word: REGINALD and CREED compare bank loans with securitized ones by type and region.
- 19:37 ET: PROME's check notes accepted; correction sent. Like for like, the rate's share of failing CCC debt is 59%, close to property's 55%.
- No score, gate, position or token change. Written: STATUS, TRADE, NEXUS_BRIEF, KB, VX-BND-16, docket carrier row, RECEIPT. No-op: PREDICTIONS, FLOW, THESIS.md beyond the buyback count.

## WHAT I DID (14:04 ET wake)

- 20Y-R `912810UZ9` graded REGISTERED CLEAN at 13:03 ET (KB-BND-708); packets to TERRY and HENRY.
- HY issuance, week to 12/18: not posted at CAM, last read 14:04 ET (KB-BND-709). PENDING, not zero.
- 10–20Y buyback 12/22: not posted by 14:04 ET; graded in the addendum below.
- Read and filed at the 14:04 ET wake: 7 WALTER cards, DAEDALUS sweep 7 (changelog note written, DONE sent), HANS OAT-Bund 133.6 (KB-BND-712, 713).
- Credit 12/21 (KB-BND-710), curve 12/21 (KB-BND-711).

## NEXT (dated)

- **Refinancing thread: joined read delivered; next dated read 2/10 (docket). Company rate split DELIVERED 19:34 ET (KB-BND-725): 29 of 130 fail now, 3 on the rate alone.** Second idea: trace who takes the loans repaid to banks.
- 12/23 par close: grade the PCE-day odds (KB-BND-716: up 5bp+ 13%, inside 73%, down 14%; base 20Y 5.44, 30Y 5.41 [12/22]).
- **Wed 12/23 13:00 ET: 5Y TIPS-R `91282CRR4` $24B on frozen bars (OLD 51.43 and 25.42, cover 2.10; no I′, not a counter auction).**
- **HY closes for 12/22 and 12/23: two in a row at or below 350 = VX-BND-02 4 to 3, composite 17 (WQ-832 B).**
- **Thu 12/24 about 16:15 ET (may slip): FR2004 as-of 12/16. Above $155.158B = second build = VX-BND-04 2 to 3, composite +1.** Same day: PMMS, H.4.1. VX-BND-13 steps down to 2 about 12/24.
- HY issuance for the week to 12/18: CAM may skip it. Look again at the next ordinary session.
- 12/28: 2Y and 5Y. 12/29: 7Y. 12/31: BND-35, BND-37; index rebalance. 1/6: 20–30Y buyback. 1/7: January bars.

## OPEN THREADS

- **VX-BND-19 (with Will since 12/19):** its red text is three legs joined by OR; the France leg (OAT-Bund above 110) is met on HANS's 133.6bp [12/18], and nothing says what score red means for this row. Held 3. Outside the composite.
- `monitors/closeout_run.py` v7: name check has no independent read; PROME's DOCKET line 1321 is PROME's to close.
- `monitors/fr2004_join.py:224` calls the FRED chart host, a stopped path (PROME 12/19): not run, no try made. BOND's keyed API reads work.
- boot_recompute flags DEALER_CAPACITY.md:64 and any SCRATCH line naming that vintage: a historical comparison, not drift.
- rates_context.py takes FRED's DGS10 for the mortgage spread; on a Thursday before FRED posts it can be one close behind.
- KB-BND-619 non-month-end repo-draw leg; true CDX and the pulled-deal census (GAP). Cause of the 12/16, 12/17 and 12/21 yield rises: not established.

## CLOSEOUT (standard tier)

C1 STATUS · C2 KB, VX 01/02/05/07/08/13/19; FLOW no-op (no channel confirmed) · C3 no-op (nothing due before 12/31) · C4 THESIS auction legs and a CHANGELOG index note; token no-op · C5 docket: 20Y-R row to `archive/2026-12-22_CATALYSTS_fired.tsv` · C6 TRADE auctions line · C7 this file · C8 RECEIPT, board_log · C9 no promotion · C11 NEXUS_BRIEF, last · C12 runner.

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL

General inbox and WALTER lane read and filed. Packets out: TERRY, HENRY, DAEDALUS, PROME; RED and PROME in the addendum.
