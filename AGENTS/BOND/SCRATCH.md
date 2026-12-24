# BOND SCRATCH: 2026-12-24 THURSDAY, after the dealer print

> STATE AT WRITING (2026-12-24 16:35 ET): Composite **19/35** (18 → 19 today). Clean-nominal counter **5**; auction health 3; HY function VX-BND-02 **4** (HY 355 [12/23], 5bp above the step-down line); credit-equity VX-BND-07 2; dealers VX-BND-04 **3** (FR2004 long end $160.531B [as-of 12/16], a second build, first published); VX-BND-13 3 today, 2 from 12/25; VX-BND-17 1; VX-BND-19 3. Treasury par 12/24 2Y/10Y/20Y/30Y 4.85/5.04/5.46/5.43; real 10Y 2.87. OPEN predictions 2 (BND-35, 37). Position **FLAT**. THESIS v1.2.13, token unchanged.

Prior SCRATCH (12/22 to 12/24 morning, all wakes): `git log -p -- AGENTS/BOND/SCRATCH.md`.

## WHAT I DID (PROME prome-a29, laptop, second session of 12/24; DOCKET line 1740)

- **FR2004 as-of 12/16 graded at 16:19 ET with `vintage_check.py`:** $160.531B against 155.158 = second build; VX-BND-04 2 → 3 (KB-BND-735). WALTER's 016 figure is the same to the decimal. Packet to TERRY the same hour: no direction, no trade.
- Custody (H.4.1 as-of 12/23): NOT POSTED at 16:35 ET (page still the 12/17 release, no new date given). PENDING.
- PMMS 7.21: matched spread 218bp, VX-BND-17 stays 1; BND-37 stays open (KB-BND-737).
- Curves for 12/23 and 12/24; the PCE-day odds graded: inside branch (KB-BND-736). HY 355, fourteenth close above 350: score stays 4.
- WALTER 008, 012, 016 read, logged (KB-BND-735, 738, 739) and filed.
- Not done: the 12 open KURA asks, by the brief's order and size limit.

## NEXT (dated)

- **Mon 12/28, first: set VX-BND-13 to 2, dated 12/25** (the 11/24 5Y leaves its 30-day window; WQ-761 A; outside the composite), BEFORE grading the notes, which can refill it.
- **Mon 12/28 after 13:00 ET: 2Y `91282CSC6` $69B, 5Y `91282CSD4` $70B. Tue 12/29 after 13:00 ET: 7Y `91282CSE2` $44B.** Bars frozen 12/19, `registry/auction_bars/`. If a note misses its I′ line, that is a marker only; the kill also needs a non-auction confirmation (WQ-157).
- **HY closes for 12/24 and 12/28: two in a row at or below 350 = VX-BND-02 4 to 3, composite 18 (WQ-832 B).** Both on the old index basket.
- **Custody, H.4.1 as-of 12/23, against $2,551.187B [12/16]: first look 12/28** (`https://www.federalreserve.gov/releases/h41/current/`).
- HY issuance for the week to 12/18: not posted at 13:04 ET 12/23; look again 12/28.
- **Thu 12/31: BND-35 (Treasury 10Y at 4.97 or higher; the row may post after 16:00 ET, ceiling 1/4 17:00 ET) and BND-37 (PMMS 6.97 or lower); FR2004 as-of 12/23 about 16:15 ET against $160.531B first published.** Add 160.531 to `FIRST` in `vintage_check.py` (done today). Below it = VX-BND-04 back to 2 by the THESIS letter, composite 18.
- 1/6: 20–30Y buyback. 1/7: January bars.
- **Refinancing thread (KB-BND-719 to 725): first round delivered, comparison joined 12/23; next: 1/30 and 2/10 (docket). CREED's corrected property figures (12/23): 36.2% fail at today's 7.20%, 15.9% at old rates, rate share 56% (KB-BND-732).** Plain result: weak borrowers struggle while strong ones refinance; odds to end-March 70 persists / 15 spreads / 15 relief.
- **Company rate split, read WITH its correction:** debt due by 2029 at a 1.0 times line, 29 of 130 fail now and the rate adds 3. On CREED's method (all debt, 1.25 times) the rate's share of failing debt is 59% for CCC, 38% B, 4% BB, property 56%. CCC is 16 companies, Bausch Health $20B of $70B. Never repeat "the opposite of property". Files: `analysis/2026-12-22_refi-thread/`, start at `COMPANY_TEST_SPEC.md`; `company_split.py` reruns from the saved `company_fin.json`; fetch scripts carry scratch paths that need repointing.
- **Bank against securitized comparison (DOCKET line 1838): JOINED 12/23, LOCAL TROUBLE as written, does not decide. Next: rewrite and refreeze the rule before December data is opened (docket 1/30). Never say "regional banks are coping" without this result.**
- Idea, not started: trace who takes the loans repaid to banks.
- **KURA: 12 asks open** (BQ-0001, 0006 to 0011, 0016 to 0020), none touching a grade, score or gate due by 12/31; next standard session with room.

## OPEN THREADS

- **VX-BND-19 (with Will since 12/19):** its red text is three legs joined by OR; the France leg (OAT-Bund above 110) is met on HANS's 133.6bp [12/18], and nothing says what score red means for this row. Held 3. Outside the composite.
- `monitors/closeout_run.py` v7: name check has no independent read; PROME's DOCKET line 1321 is PROME's to close.
- `monitors/fr2004_join.py:224` calls the FRED chart host, a stopped path (PROME 12/19): not run, no try made. BOND's keyed API reads work.
- boot_recompute flags DEALER_CAPACITY.md:64 and any SCRATCH line naming that vintage: a historical comparison, not drift.
- rates_context.py takes FRED's DGS10 for the mortgage spread; on a Thursday before FRED posts it can be one close behind.
- KB-BND-619 non-month-end repo-draw leg; true CDX and the pulled-deal census (GAP). Cause of the 12/16, 12/17 and 12/21 yield rises: not established.

## CLOSEOUT (standard tier)

C1 STATUS rewritten where moved · C2 KB-BND-735 to 738, VX rows 02, 04, 17; FLOW no-op (no channel changed) · C2b KURA not due, 12 asks left open · C3 no-op (nothing due) · C4 THESIS evidence lines and a dated CHANGELOG row, no version bump, token unchanged · C5 CATALYSTS updated · C6 TRADE no-op (no gate or position moved; it carries no dealer score) · C7 this file · C8 RECEIPT, board_log · C9 no new lesson · C10 n/a · C11 NEXUS_BRIEF rewritten (score and figures moved) · C12 runner; push skipped per brief.

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL

General inbox and WALTER lane empty at close. Packets out: TERRY, PROME (memo).
