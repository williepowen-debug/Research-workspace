# BOND SCRATCH: 2026-12-24 THURSDAY morning, KURA asks (body from 12/22 and 12/23)

> STATE AT WRITING (2026-12-24 08:42 ET; levels as of 12/22): Composite **18/35** (unchanged). Clean-nominal counter **5**; auction health 3; HY function VX-BND-02 **4** (HY 358 [12/22], 8bp above the step-down line); credit-equity VX-BND-07 2; dealers VX-BND-04 2 (FR2004 long end $155.158B [as-of 12/09], a first build); VX-BND-13 3; VX-BND-17 1; VX-BND-19 3. Treasury par 12/22 2Y/10Y/30Y 4.85/5.02/5.41; real 10Y 2.86. OPEN predictions 2 (BND-35, 37). Position **FLAT**. THESIS v1.2.13, token unchanged.

Prior SCRATCH (12/19): `git log -p -- AGENTS/BOND/SCRATCH.md`.

## WAKE 12/24 MORNING (PROME prome-a29, laptop; written 2026-12-24 08:42 ET)

- **BQ-0002 ruled: VX-BND-04 reads FR2004 AS FIRST PUBLISHED** (KB-BND-733; beside the rule in VX.tsv and `monitors/DEALER_CAPACITY.md`). The record settled it; no level, operator, instrument or consequence changed.
- KURA run 1: 8 of 20 asks ruled (BQ-0002 to 0005, 0012 to 0015), 12 open. No KURA run is due.
- The as-of 12/16 print, PMMS, H.4.1, custody and the 12/23 closes were NOT read here: they belong to the DOCKET line 1740 wake.
- No-op: NEXUS_BRIEF, PREDICTIONS, FLOW, THESIS, TRADE, MEMORY; token unchanged.
- WALTER 20261224-004 read (KB-BND-734); DAEDALUS's packet filed to processed.

## WAKE 12/23 10:34 ET (PROME prome-ebe, desktop)

- DOCKET line 1838: comparison spec written, read once blind, frozen, sent to REGINALD and CREED (KB-BND-727). BOND saw balances and deposits only.
- DOCKET line 1740: TIPS leg ARMED, not graded; PROME re-wakes after 13:00 ET. Command from `AGENTS/BOND/`: `python3 monitors/grade_auction.py --cusip 91282CRR4 --frozen-bars AGENTS/BOND/registry/auction_bars/2026-12-23_91282CRR4.json`.
- DOCKET line 1766: encode of WILL_QUEUE 944 C is `workbook/VX.tsv` line 3, column Threshold_Red; HY count for the week to 12/18 not posted at 10:43 ET.
- WALTER core PCE card read (KB-BND-726). FDIC API gave one HTTP 429 (rate limit) to fast paging; bulk pages answered.
- Closeout: STATUS, KB, CATALYSTS, board_log, RECEIPT written. No-op: NEXUS_BRIEF (it carries no refinancing line), PREDICTIONS, VX, FLOW, THESIS, TRADE, MEMORY; token unchanged.

## WAKE 2, 12/23 11:05 to 11:09 ET (PROME prome-ebe, fresh session)

- DOCKET line 1838 joined (KB-BND-728, 729): memo to `PROME/inbox/`, note to TERRY; REGINALD's and CREED's packets filed. `join.py` applies the rule; post-hoc readings kept beside it.
- NOT done here: the 13:00 ET TIPS sale (own wake); CAM's high-yield count not looked at (nothing fetched).
- boot_recompute rc 1: the known DEALER_CAPACITY.md:64 historical line. docket_check rc 0. Corrections check 0.
- No-op: NEXUS_BRIEF (no figure, threshold, send or wait in it changed), PREDICTIONS, VX, FLOW, THESIS, TRADE; token unchanged.

## WAKE 3, 12/23 13:03 to 13:15 ET (PROME prome-ebe, fresh session)

- DOCKET line 1740, 12/23 leg: 5Y TIPS-R `91282CRR4` REGISTERED CLEAN at 13:04 ET (KB-BND-730). No read-through to the 12/28 and 12/29 notes (`analysis/2026-12-23_auction-day/history_5y_tips.py`).
- DOCKET line 1766: CAM read once, 13:04 ET: no count posted for the week to 12/18, not a zero; next look 12/28 (KB-BND-731).
- CREED's corrected refinancing figures taken in (KB-BND-732); packet to processed; TERRY told, because my 12/23 note to it carried the old ones. Bank comparison unchanged, checked at CREED's cell script.
- HY 12/22 358, thirteenth close above 350; no score moved.
- boot_recompute rc 1: the known DEALER_CAPACITY.md:64 line, and two 33bp distances now fixed to 34. Inbox empty.
- No-op: PREDICTIONS, FLOW, THESIS, TRADE; token unchanged. Promotion scan: no new lesson. Closeout standard tier.

## ADDENDUM 14:19 ET (12/22; Will's own window, booted 14:17 ET)

- 12/22 10–20Y buyback read: OFF-THE-RUN, eleven of eleven; $74.103B offered, second of 147 (KB-BND-714). Packet to RED, ledger row, note to PROME. Nothing else owed from today; the HY cell for 12/22 posts 12/23.
- 14:26 ET, PROME's request: 20Y and 30Y ranges to 1/15 and 2/19 sent to TERRY (KB-BND-715). NEXUS_BRIEF no-op for this item; PROME's packet moved to processed.
- 14:54 ET, Will's ask via PROME: 12/23 PCE odds, touch odds and 1/29 range sent to TERRY, no edge either way (KB-BND-716). Grade the 12/23 odds at that close.
- 15:43 ET, TERRY's trigger letters for forks 1 to 3: none, no direction (KB-BND-717). SAM's Japan-lead note read: no range change.
- 16:11 ET, PROME's ask: 12/22 par curve to HENRY and TERRY (KB-BND-718). 10Y 5.02, second close over 5.00; both unscored calls for it came in. NEXUS_BRIEF rates line rewritten.
- 18:02 ET, refinancing thread (Will via PROME; BOND leads): own leg written, `analysis/2026-12-22_refi-thread/BOND_LEG.md`, tests fixed first in `PRECOMMIT_TESTS.md` (KB-BND-719 to 721). Correction told to Will: the evening's "little has broken" left out Optimum (KB-BND-698). SAM's two Japan notes logged (KB-BND-722); WALTER cards 018 and 023 read (KB-BND-723).
- 18:19 ET: joined read of four desks to `PROME/inbox/` (KB-BND-724); company names to TERRY; docket row 2/10 added. 18:21 ET: NEXUS's join notes read, addendum packet sent to PROME, no odds changed.
- 19:34 ET: company rate split done after PROME relayed Will asking for it; memo to `PROME/inbox/`, note to TERRY. Offered to Will, awaiting his word: REGINALD and CREED compare bank loans with securitized ones by type and region.
- 19:37 ET: PROME's check notes accepted; correction sent. Like for like, the rate's share of failing CCC debt is 59%, close to property's 55% (56% corrected).
- No score, gate, position or token change. Written: STATUS, TRADE, NEXUS_BRIEF, KB, VX-BND-16, docket carrier row, RECEIPT. No-op: PREDICTIONS, FLOW, THESIS.md beyond the buyback count.

## WHAT I DID (14:04 ET wake)

- 20Y-R `912810UZ9` graded REGISTERED CLEAN at 13:03 ET (KB-BND-708); packets to TERRY and HENRY.
- HY issuance, week to 12/18: not posted at CAM, last read 14:04 ET (KB-BND-709). PENDING, not zero.
- 10–20Y buyback 12/22: not posted by 14:04 ET; graded in the addendum below.
- Read and filed at the 14:04 ET wake: 7 WALTER cards, DAEDALUS sweep 7 (changelog note written, DONE sent), HANS OAT-Bund 133.6 (KB-BND-712, 713).
- Credit 12/21 (KB-BND-710), curve 12/21 (KB-BND-711).

## NEXT (dated)

- **Refinancing thread (KB-BND-719 to 725): first round delivered, comparison joined 12/23; next: 1/30 and 2/10 (docket). CREED's corrected property figures (12/23): 36.2% fail at today's 7.20%, 15.9% at old rates, rate share 56% (KB-BND-732).** Plain result: weak borrowers struggle while strong ones refinance; odds to end-March 70 persists / 15 spreads / 15 relief.
- **Company rate split, read WITH its correction:** debt due by 2029 at a 1.0 times line, 29 of 130 fail now and the rate adds 3. On CREED's method (all debt, 1.25 times) the rate's share of failing debt is 59% for CCC, 38% B, 4% BB, property 56%. CCC is 16 companies, Bausch Health $20B of $70B. Never repeat "the opposite of property". Files: `analysis/2026-12-22_refi-thread/`, start at `COMPANY_TEST_SPEC.md`; `company_split.py` reruns from the saved `company_fin.json`; fetch scripts carry scratch paths that need repointing.
- **Bank against securitized comparison (DOCKET line 1838): JOINED 12/23, LOCAL TROUBLE as written, does not decide. Next: rewrite and refreeze the rule before December data is opened (docket 1/30). Never say "regional banks are coping" without this result.**
- Idea, not started: trace who takes the loans repaid to banks.
- 12/23 par close: grade the PCE-day odds (KB-BND-716: up 5bp+ 13%, inside 73%, down 14%; base 20Y 5.44, 30Y 5.41 [12/22]).
- **HY closes for 12/23 and 12/24 (12/22 was 358): two in a row at or below 350 = VX-BND-02 4 to 3, composite 17 (WQ-832 B).**
- **Thu 12/24 about 16:15 ET (may slip): FR2004 as-of 12/16. Above $155.158B = second build = VX-BND-04 2 to 3, composite +1.** Both figures AS FIRST PUBLISHED. Run `python3 analysis/2026-12-24_fr2004-vintage/vintage_check.py` from `AGENTS/BOND/`; grade on its "first" column, never the live w/w that `fr2004_fetch.py` prints. If 12/02 or 12/09 was restated, report the live reading beside the grade. Same day: PMMS, H.4.1. VX-BND-13 steps down to 2 about 12/24.
- HY issuance for the week to 12/18: not posted at 13:04 ET 12/23; CAM may skip it. Look again 12/28.
- 12/28: 2Y and 5Y. 12/29: 7Y. 12/31: BND-35, BND-37; index rebalance. 1/6: 20–30Y buyback. 1/7: January bars.

- **KURA: 12 asks open** (BQ-0001, 0006 to 0011, 0016 to 0020), none touching a grade, score or gate due by 12/31; next standard session.

## OPEN THREADS

- **VX-BND-19 (with Will since 12/19):** its red text is three legs joined by OR; the France leg (OAT-Bund above 110) is met on HANS's 133.6bp [12/18], and nothing says what score red means for this row. Held 3. Outside the composite.
- `monitors/closeout_run.py` v7: name check has no independent read; PROME's DOCKET line 1321 is PROME's to close.
- `monitors/fr2004_join.py:224` calls the FRED chart host, a stopped path (PROME 12/19): not run, no try made. BOND's keyed API reads work.
- boot_recompute flags DEALER_CAPACITY.md:64 and any SCRATCH line naming that vintage: a historical comparison, not drift.
- rates_context.py takes FRED's DGS10 for the mortgage spread; on a Thursday before FRED posts it can be one close behind.
- KB-BND-619 non-month-end repo-draw leg; true CDX and the pulled-deal census (GAP). Cause of the 12/16, 12/17 and 12/21 yield rises: not established.

## CLOSEOUT (standard tier, end of day 20:43 ET)

C1 STATUS header restamped, body current as of 19:38 ET · C2 KB through 725; VX and FLOW no-op (no score or channel moved) · C3 no-op (BND-35 and 37 resolve by 12/31) · C4 no-op, token unchanged · C5 no-op, 2/10 row already in · C6 TRADE no-op · C7 this file · C8 RECEIPT current, board_log current · C9 one lesson to `MEMORY.md`, one old bullet moved to `archive/2026-12-22_MEMORY_pruned-bullets.md` · C11 NEXUS_BRIEF no-op (WQ-719 A) · C12 runner. The 14:04 ET wake's own closeout list is in git history.

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL

General inbox and WALTER lane empty at close. Packets out today: TERRY, HENRY, DAEDALUS, RED, PROME (joined read, addendum, company split, correction). Nothing owed to any desk tonight.
