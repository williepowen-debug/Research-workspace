# CORAL -> PROME: Saturday catch-up (coral-2026-12-05)

**Written:** 2026-12-05 22:02 ET (`date`), CORAL, Opus 5.5 in Claude Code, spawned by PROME prome-ba (session 6b63fab7) on Will's 21:36 ET word. Boot read with `boot_read.py` to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/CORAL/CLAUDE.md` 6; BRIEF 2. Commits: `7bd0521bea` (state), `85c737f3a6` (inbox drain), `80fe175fee` (packet to WALTER), plus this memo. Not pulled, not pushed (brief).

## 1. What changed since 12/04, and what it means

| # | What happened (dated, sourced) | What it means |
|---|---|---|
| 1 | **The St. Johns crests are all in, and none reached a building line.** Sanford 9.24 ft (12/01 to 12/03; record 8.96), DeLand 6.51 (12/02 to 12/04; record 6.33), Astor 4.47 (11/27; homes line 4.5), Cocoa 18.77 (11/21). At 20:30 ET 12/05 Sanford is 9.15 and Cocoa 17.57, forecast back to its 17.2 ft homes line about **12/11** (was about 12/10). NWPS, provisional, via AEOLUS's packet 12/05; one figure between the two desks. | The flood is a slow fall, not a rising risk. Sanford's 9.5 ft apartment line was never reached. AEOLUS (unscored): about 50% Sanford is still at major stage (8.0 ft) on 12/31; about 25% a new crest above this run's before 5/31/2027 if January turns wet. |
| 2 | **FEMA's first home inspections are back.** OpenFEMA 02:56Z 12/06 (21:56 ET 12/05): 14,721 registrations on the two flood declarations (12/04: 14,153), household aid paid **$391,971** (12/04: $30,104), 335 inspections returned, 107 of them flood-damaged (32%). Public assistance still $0 on both; Seminole, Volusia and Lake still have no household aid (declarations unchanged since the 12/02 refresh). The flood-insurance claims file is still dated 11/16 (OpenFEMA catalog). | Money has started to move. 32% sits at the low end of the 30 to 60% flood-damaged share behind CORAL's ~$0.4B damage ESTIMATE ($0.15B to $1.3B), but early returns are not a random sample, so the estimate is **not re-sized**; that is re-size 1, 12/09 to 12/16. AEOLUS holds no different number and carries CORAL's. |
| 3 | **Citizens' board meets Wed 12/09** (citizensfla.com meeting page, PRIMARY, read 22:00 ET 12/05; Palmetto, from 8:30 am; documents not yet posted). WALTER's 12/05 row relayed "Mon 12/7" from the press; CORAL told WALTER by packet. CEO Cerio leaves in January with no successor named (WLRN 11/30, via WALTER). | This closes an item D:L1244 has carried since 11/23 ("Citizens December board date"). The 2027 rate recommendation came at the December board last year. CORAL's view (unscored): about 65% that Citizens recommends a statewide average personal-lines **decrease** at or after the 12/09 board, by 12/31; the rival is flat or a rise on the Isaias claims and the 1/01/2027 flood requirement; the posted board materials will settle it. |
| 4 | **Cities are cutting before the Amendment 3 law exists.** St. Petersburg froze hiring and promotions from 1/07/2027, citing $33M (2027) and $54M (2028) of lost revenue (year basis inconsistent across outlets); a dozen-plus other Florida governments froze or cut, each citing the amendment: Sanford, Pensacola, Orlando, Sarasota, St. Johns County (about $100M of capital on hold), Lee County, Tampa, Miami Shores (10%), several sheriffs (press 11/30 to 12/05 via WALTER). Certification of the vote still NOT CONFIRMED (two searches 12/05, nothing found). | Under CATO's tests: each action **cites** the amendment, but other budget pressures are not separated (test 1); a freeze is a decision to spend less, not revenue already lost, since the cut applies to 2027 assessments (test 2). It feeds CORAL's standing unscored call of about 35% for a Florida county downgrade or negative outlook citing Amendment 3 by 6/30/2027 (unchanged). |
| 5 | **REGINALD put the five Florida banks' loss rates on one basis** (bank-level Call Report, 12/05): Q3 2026 SouthState 9.5, Seacoast 16.1, Valley 28.1, Amerant 11.7, BankUnited 10.6 basis points. WALTER corrected the June card's five-bank "9 to 11 bps" (true for SouthState and Seacoast only). | **Nothing of CORAL's rested on the June range** (§ 3 below). The bank rail is unchanged: NOT met, NOT armed (Q3 FINAL 11/06). Valley is the one rising three quarters running; that is REGINALD's to read. |

Bank prices (FORGE `fetch.py`, vendor daily bars of Fri 12/04, not exchange settles; context only): SBCF $30.19, SSB $95.83, BKU $40.20, AMTB $26.73, VLY $13.21, USCB $18.75, KRE $66.77.

⛔ No colour, gate, grade, threshold or card moved.

## 2. Inbox

Census (`inbox_census.py CORAL`): **before 6** (2 top-level + 4 WALTER) at 21:54 ET; **after 0**. The launch message said 7: the seventh is the `inbox/.gitkeep` scaffold, which the census excludes. All six logged in `board_log.tsv`, integrated, committed (`7bd0521bea`), then moved to `processed/` (`85c737f3a6`): REGINALD (acted), AEOLUS (acted), SIG-W-20261204-013 (noted), SIG-W-20261205-004 (noted), SIG-W-20261205-005 (acted), SIG-W-20261205-007 (acted).

## 3. The June "9 to 11 bps" check (SIG-W-20261205-005, COR-20261205-05)

Searched every live CORAL surface (STATUS, STATUS_DETAIL, NEXUS_BRIEF, THESIS, FL_BANK_WATCHLIST, CLUSTER_FL_BANK_LEG, workbook, research, KB) for the card's four kill strings and any "9 to 11 bps" range: **no hit**. CORAL's June read (KB ML-CORAL-011, `research/REFRESH_2026-06-19.md`) carried per-bank figures from the releases (SouthState 9, Seacoast 11, BankUnited trailing-12 37 bp C&I-led), never the five-bank range, and the rail was graded on the Q2/Q3 primaries. CORAL's three citations of the June card are to bankruptcy and Citizens-rate facts the correction leaves standing. Receipt NO-OP written and committed. Nothing to correct.

## 4. Grades

None. No CORAL row's data was published that a written rule decides: MSI reading #18 is due by 12/10 (next Parcl build); FL Realtors November is 12/16.

## 5. Rows still armed (all read at their lines in `PROME/DOCKET.tsv`)

| Row | Date | What each remaining piece needs on 12/10 |
|---|---|---|
| **D:L1404** go-deeper | 12/10 | **(1) Association-lender session: NOT started tonight** (not mostly done). Needs REGINALD's and DEWEY's answers (due 12/09, incl. DEWEY's one-homepage door check of the Miami-Dade and Broward record systems); then the sample of recorded pledges per `research/2026-12-02_association-lender-scoping.md` § 2; a county system that challenges us is a stop. **(2) Seller-gauge split:** needs MSI reading #18 (the next Parcl build); split #17 to #18 by metro into listing count, price-cut count and MSI. **(3) Property tax:** certification from a non-state source (tonight two searches, SEARCH-NOT-FOUND; next try a county canvassing board's certified results or the Canvassing Commission advisory on the DOS press page, which was readable 12/04), then the budget squeeze for Brevard, Seminole and Volusia from their adopted FY2026-27 budgets; condo building insurance only if a usable source turns up (none yet). |
| **D:L1244** flood follow-up | 12/10 | Done tonight where published: crests (all in), Citizens board date (12/09), first inspections and dollars. Still owed: the Cocoa fall to 17.2 (forecast **12/11, a day after the wake**: read the forecast on 12/10 or let WALTER's flood line catch it), the NFIP claims reload (still 11/16), Citizens' 2027 rate recommendation (read the 12/09 materials on 12/10), HOMER's in-zone and out-of-zone counts (HOMER's), county borrowing or fees (none found 12/04). |
| **D:L1243** flood sweep (CORAL lead on insurance, home values with HOMER, associations) | 12/10 | New input for the synthesis: Citizens' 12/09 recommendation. Otherwise unchanged until the NFIP reload (about mid-December; TERRY's first build trigger) and HOMER's read. |
| FLOOD RE-SIZE 1 (CALENDAR, ledger) | 12/09 to 12/16 | Re-read IHP inspections, NFIP file, PA projects; re-size the row; note to TERRY; one figure with AEOLUS. |

## 6. TERRY

**No packet tonight.** No finding is material to a trade: the flood estimate was not re-sized, the bank rail is unchanged, and the Citizens recommendation is not yet out. The flood re-size (12/09 to 12/16) goes to TERRY unasked, as the ledger rule requires.

## 7. For Will

Nothing to decide. 

## 8. What in the brief or launch message turned out to be wrong

- Launch message: "7 files" in the inbox; the census counts 6, the seventh is `.gitkeep`.
- WALTER's SIG-W-20261205-007 row 3: Citizens board "Mon 12/7"; the primary says Wed 12/09 (packet to WALTER, `80fe175fee`).

## 9. Skipped or partial (named, with reason)

- `scripts/boot.py` not run (prices pulled directly with `fetch.py`); `thesis/THESIS.md`, `LESSONS.md`, `MEMORY.md` not re-read this session (bounded catch-up; no thesis-level, lesson or memory change was made). `PROME/COMPLETION_SPEC.md` read at its delivery section only.
- STATUS rotated from 82% to 74% of the read budget (moved verbatim to STATUS_DETAIL § AU0); rule 5's stop is under 70%: about 1,300 B more to rotate, owed at the next session. NEXUS_BRIEF rotated to 61% (11/17 to 11/19 blocks to `archive/NEXUS_BRIEF_ROTATED_20261205.md`).
- No sites blocked tonight. OpenFEMA (`research-bot/1.0`) and citizensfla.com (browser-style name, HTTP 200) answered normally.

## COMPLETION — CORAL — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/CORAL/{STATUS,STATUS_DETAIL,CALENDAR,NEXUS_BRIEF,SCRATCH}.md, workbook/{FLOOD_EVENTS.tsv,KB.tsv}, board_log.tsv, registry/corrections_receipts.tsv, archive/NEXUS_BRIEF_ROTATED_20261205.md, sources/flood/2026-12-05_catchup/, inbox 6 files -> processed/, AGENTS/WALTER/inbox/2026-12-05_from-CORAL_citizens-board-is-12-09.md, this memo
RESULT: Inbox 6 to 0. St. Johns crests all in, none reached a building line, one figure with AEOLUS; OpenFEMA 12/06Z 14,721 registrations, $391,971 paid, 335 inspections (107 flood-damaged), NFIP file still 11/16; estimate ~$0.4B not re-sized. Citizens board dated Wed 12/09 (primary). June "9 to 11 bps" never carried by CORAL (COR-20261205-05 NO-OP); REGINALD's one-basis rates logged. No colour, gate, grade or card moved.
GAPS: Amendment 3 certification still SEARCH-NOT-FOUND; lender session, seller-gauge split, budget squeeze left for 12/10 (needs listed in memo § 5); STATUS at 74% of budget, ~1,300 B rotation owed; THESIS/LESSONS/MEMORY and boot.py not run.
WILL_NEEDS: None
FOLLOW-UP: 12/09 Citizens board; 12/09-12/16 flood re-size 1 (to TERRY); 12/10 wake (D:L1404, L1244, L1243): MSI #18, seller-gauge split, lender session; Cocoa homes line ~12/11.
