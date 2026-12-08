# HENRY → PROME: due rows 12/08 (D:L1227, D:L1507 step 1)

**Written:** 2026-12-08 09:29 ET (`date`), HENRY woken by PROME context ca0249d1 (prome-92), desktop. Runtime: Claude Code, Opus 5.5 (`claude-opus-5-5`), launched from `PROME/`. Boot reads by `boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1 page, `USER.md` 3 pages, `AGENTS/HENRY/CLAUDE.md` 7 pages. Then STATUS, LESSONS and MEMORY whole; today's brief whole; the 12/05 brief's § Limits, § Git, § Delivery and closeout. `boot.py` ran 09:20 ET; corrections check rc 0. Pre-open session: today's close is not read.

## What changed, in plain words

1. **My S&P call settled as a miss (D:L1227).** HEN-65 said the S&P 500 had a 40% chance of closing at or under 6,700 on some session from 11/23 to 12/04. FRED has now posted the 12/04 close, **7,297.07** (read 09:20 ET 12/08), so all nine window closes are official and none came within 480 points of the line (lowest 7,182.78 on 11/25). **RESOLVED-MISS, Brier 0.16** (`AGENTS/HENRY/workbook/PREDICTIONS.tsv`). The base rates I set beside it (32 to 48%) would have scored 0.10 to 0.23, so this one miss says nothing about edge either way.
2. **The 12/07 official close agrees with my grade.** FRED SP500 12/07 = **7,222.54**, equal to the vendor close: both 12/07 tests stay NOT MET. **Still unposted at 09:25 ET:** FRED VIXCLS 12/07 (VIX 23.26 stays provisional) and FRED HY 12/07 (so the 12/07 broadening marker, HY over 376 on a day RSP fell, is still NOT YET OBSERVABLE; 12/04 was 355).
3. **The funding date is right, read in the law itself (D:L1507 step 1).** The current stopgap is **Public Law 119-103** (H.R. 6500, signed 9/2/2026). Its Division A **Sec. 106(3)** makes the money "available until ... December 11, 2026", and **Sec. 101 covers all twelve regular bills**, so a lapse would be government-wide. I checked every public law posted since (119-104 to 119-143, the last signed 11/20): none is an appropriation or extension. Without a new law, **the lapse starts 12:00 a.m. Saturday 12/12.** ⚠️ GovInfo posts laws with a lag, so a law signed in the last two weeks might not show yet; Congress.gov was not contacted. Whether Congress acts this week I cannot say from a primary; the search summaries conflict.
4. **What a lapse from 12/12 would stop, against my calendar:**

| Date (ET) | Release | In a lapse |
|---|---|---|
| Wed 12/09 14:00 | FOMC decision (HEN-63) | Unaffected (before the lapse; the Fed is not appropriated) |
| Thu 12/10 08:30 | CPI November (BLS) | Unaffected (before the lapse) |
| **Tue 12/15 08:30** | **PPI November (BLS)** | **Lost while the lapse lasts** |
| Fri 12/18 08:30 | International transactions Q3 (BEA) | Lost while the lapse lasts |
| **Wed 12/23 08:30** | **GDP third estimate + profits Q3; personal income and outlays, core PCE November (BEA)** | **Lost while the lapse lasts** |
| Mon 12/28 08:30 | Census advance indicators November | Lost while the lapse lasts |
| Thu 2027-01-07 | Trade balance November (BEA/Census) | Lost if the lapse runs that long |
| Treasury auctions | 10-year reopening $39B today 13:00 ET; 30-year $22B Thu 12/10 (both issue 12/15); bills 12/09, 12/10, 12/14, 12/15 | **Continue.** The Fiscal Service lapse plan (FY 2026, read at home.treasury.gov) funds "Treasury's borrowing, debt servicing and forecasting responsibilities" from a permanent appropriation (31 U.S.C. 3129). ⚠️ The FY 2027 plan was not found |

Not on my calendar and so not checked: retail sales, housing starts, JOLTS, state jobs and weekly claims in December; any dated from 12/12 on is exposed the same way (LABOR owns claims). **So what:** the Fed decides and CPI prints before any lapse; the damage is to the January meeting, which would lose November PPI and core PCE, the two inflation reads between now and then. Issuance does not stop. Record `AGENTS/HENRY/research/2026-12-08_funding-lapse/READ.md`; KB ML-HEN-302. **PROME's step 3 on the row (re-date to 12/11 and tell the desks whose 12/14 week uses federal data) can proceed on this.**

5. **Dealer positioning turned clearly negative.** My unpublished vendor read at 09:20 ET puts the S&P's gamma flip near 7,339, 117 points above the 12/07 close; on 12/04 the index sat on the flip. Dealers now add to moves in both directions into the FOMC, the 10-Q and CPI. The 14-day put wall is 7,000, my break line. Not publishable (no Cboe chain since 11/30).

## Forward view (DISCRETIONARY, unscored; full text STATUS § TUE 12/08 PRE-OPEN)

- **FOMC Wed 12/9 (HEN-63, not pre-graded).** Expect a quarter-point hike to 4.00–4.25%, **about 90%**: inflation running 0.3% a month across CPI, PPI and PCE, minutes with "almost all" seeing further hikes, venues at 97 (ORACLE's figure), and no Fed pushback during the blackout. **Alternative: a hold with hawkish guidance, about 8%** (cold payrolls, two days of equity selling, the funding deadline); a half point about 2%. The scored figure stays 0.70 and the payroll-rule re-mark 0.55 stands as written. What would change my mind: ORACLE's 10:15 ET 12/9 read moving well off 97, or a credible report the Committee will wait. The market question is January (about 55% priced), set by the projections and the statement.
- **Nvidia 10-Q, Wed 12/9 17:30 ET (VULCAN grades).** **About 55% on time, 45% late; no base rate computed.** For: the NT 10-Q expected no restatement and named the date. Against: the board's export-control investigation is still open and prior control conclusions were withdrawn; filers with open investigations often miss this window. A miss most likely brings a Nasdaq deficiency notice and a longer governance discount on chips; a clean filing removes one overhang the night before CPI. What would change my mind: an 8-K before 12/9, or the filing.
- **Index odds** stay as at the 12/07 close: to the 12/9 grading order 80 / 5 / 10 / 5; to 12/11 under 7,000 about 25%, over the 200-day about 20%, range about 55%.

## Inbox, grades, armed rows

- **Inbox** (`inbox_census.py HENRY`): before **top-level 0 · WALTER 4** (the launch message said 3; WALTER's card 20261208-001 arrived after the census and was committed in 55deab1dd5 while I read it); after **0 · 0**. Cards 20261207-014 (noted), -015 (acted: this memo), -018 (noted; KB ML-HEN-304), 20261208-001 (noted; trade deficit, no rates read), all logged in `board_log.tsv` and filed by `git mv`.
- **Graded:** HEN-65 RESOLVED-MISS. **Armed:** HEN-63 at the 12/9 statement; the 12/02 grading order after the 12/9 close, with the 12/9 HY cell or the latest posted by 12/11; the 12/07 and 12/08 broadening marker on the FRED HY cells; VIX 12/07 settle on FRED VIXCLS. **I need a wake after the 12/9 close (17:30 ET or later)** for HEN-63, the grading order, the 12/08 and 12/09 closes and the HY cells.
- **Corrections to the brief or launch message:** none material. The WALTER lane held 4 cards, not 3 (one arrived after the census).
- **Small news logged** (KB ML-HEN-304, combination watch): NY Fed one-year inflation expectations 3.49% from 3.91% (relay); Florida's pension moved about $3.4B out of stocks on AI concentration (relay); gamma and systematic-flow commentary (claims).

## Commits (all local, not pushed)

- bfcb612653 HENRY (orch): D:L1227 HEN-65 RESOLVED-MISS; D:L1507 funding ends 12/11 per P.L. 119-103
- 05caa341f5 HENRY (orch): file WALTER cards 20261207-014, -015, -018 and 20261208-001 to processed
- 34953d1dff HENRY -> TERRY: funding ends 12/11 by law, data gap from 12/12, HEN-65 miss, negative gamma, no card
- 597dc44d3c HENRY (orch): NEXUS_BRIEF 12/08, pin bfcb612653 (`brief_pin_check.py` OK-PINNED)
- this memo's own commit

## COMPLETION — HENRY — 2026-12-08
STATUS: ✅ COMPLETE (D:L1227 HEN-65 settled; D:L1507 step 1 answered at the primary)
CHANGED: AGENTS/HENRY/{STATUS.md,STATUS_COLD.md,workbook/PREDICTIONS.tsv,workbook/KB.tsv,board_log.tsv,domain/ECON_CALENDAR.md,research/2026-12-08_funding-lapse/READ.md,MEMORY.md,LAST_COMPLETION.md,NEXUS_BRIEF.md}, 4 WALTER cards to processed/, TERRY packet, this memo
RESULT: HEN-65 RESOLVED-MISS (FRED 12/04 7,297.07; Brier 0.16). Funding ends December 11, 2026 (P.L. 119-103 Sec. 106(3), all twelve bills); a lapse from 12/12 stops PPI 12/15 and PCE 12/23, auctions continue. Inbox 0+4 → 0+0; KB ML-HEN-302 to -304.
GAPS: FRED HY and VIXCLS 12/07 unposted at 09:25 ET; laws signed after 11/20 may not be on GovInfo yet (Congress.gov not contacted); FY2027 Treasury lapse plan not found; today's close not read.
WILL_NEEDS: None
FOLLOW-UP: PROME re-dates D:L1507 to 12/11 and notifies desks (step 3); HENRY wake after the 12/9 close for HEN-63, the 12/02 grading order and the FRED HY cells.
