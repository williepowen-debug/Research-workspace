# HEARTBEAT 48th base: plan and source record

**Candidate:** `PROME/plans/2026-12-03_heartbeat-48th-rebase-CANDIDATE.md` (size: run `python3 PROME/tools/measure.py` on it; not restated here). **Writer:** staff writer spawned by PROME prome-58, 2026-12-03, read-only except the two plan files and scratch under `/tmp/claude-1000/s/827134594935/scratchpad/hb48/`. Live `HEARTBEAT.md` not edited (`git diff --quiet HEAD -- HEARTBEAT.md` returns 0). Nothing staged, committed, pulled or pushed; $0; nothing sent off the machine. **Last inbox check:** `ls PROME/inbox PROME/inbox/processed | grep 2026-12-03` at **10:56:10 EST** (`date`); nothing new after TERRY's and WALTER's 10:49 handovers, both folded in.

**reads:** plan read 1 of at most 3: blind reader about 10:58 ET, 17 claim groups, 1 blocking (the D:L1374 time pointer), fixed in this pass (10:59 ET); its non-blocking flags are declared below, not fixed. Ledger: `/tmp/claude-1000/s/827134594935/scratchpad/cold48_plan_ledger.md`.

## Fix pass after plan read 1 (10:59 ET)

- **Blocking fix, Cards bullet:** now reads "Will's TERRY window grades the pricing from about 12:10 ET (D:L1374, re-timed from 17:00 ET to the noon book close by its 12/02 note);". Verified at `PROME/DOCKET.tsv` line 1374: the task cell still says AFTER 17:00 ET; its note "+2026-12-02 21:34 ET" moves the read to noon from WALTER's SIG-W-20261202-042 (one syndicated Bloomberg report) and says the title's time is superseded.
- **Fact update (PROME, not a reader finding):** Instrument limits now lists WILL_QUEUE 826, 825, 808, 728 and 695 OPEN; 826 verified at `PROME/WILL_QUEUE.md` line 57 (Will's hands: WALTER's X-bookmark login).
- **Cut to fit the budget (history only, no caveat):** ch. 4 lost "high 161.478 at 06:00 ET 12/02" and "The BOJ transcript confirmed the walk-back (SAM, 12/01)"; the latter's event still stands in the kill list's retirement line.

## Invariants and how each was met

| # | Invariant | How met |
|---|---|---|
| 1 | Every level dated with its basis; FRED, vendor and DTCC never mixed | Base line names the three kinds; each level carries `[date]` or a clock time and its owner; Treasury par (BOND, HENRY) is kept apart from the FRED 10Y in the dashboard row; CoreWeave 5-year printed clean / dirty, LIQUID-converted, PROVISIONAL; Brent is the February contract, vendor, intraday; no futures bar is called a settle; the dashboard pull's $95.82 is named as the stale January contract |
| 2 | No regrade | Every grade named with its owner and date (HENRY cell A, TERRY NOT FIRED, LIQUID leg (b), REGINALD T2, BRENT Ghawar, SAM rung); PROME's own words are confined to the Central judgment's synthesis, labelled as such |
| 3 | Unrefreshed channels say so | OPEC+ (ch. 1), VIOLET since 12/02 (ch. 5), MIDAS and HOMER (ch. 8) |
| 4 | Sourcing weakness survives | CLAIM (IRGC mines), REPORTED (Bloomberg talk, Katayama–Bessent, post-quantum papers, Brent cause), INFERRED (KRE cause, vendor pattern), UNATTRIBUTED (KRE lag 12/02), SEARCH-NOT-FOUND (regulator statements), UNCORROBORATED (MOVE), PROVISIONAL (5-year), one vendor, intraday, unscored on every probability |
| 5 | No kill line dropped silently | Every 47th line kept or retired by name with its ending event (table below); four 47th lines dropped in the first draft were found by line-by-line audit and restored |
| 6 | Positions and cards from owner records only | HYG and CoreWeave states from TERRY's 12/03 packets and `PROME/GATES.tsv`; no size, trade or prompt; no expiry reminder, no sell-or-roll prompt (scan for expir/roll/sell finds only the `USER.md` ban line, the copied Pointers text, "OPEC+ rolled quotas" and "insiders are selling" kill lines) |
| 7 | Book line pasted whole | `assemble48.py` runs `python3 PROME/tools/will_brief.py --book-line`, asserts one line, inserts it unedited |
| 8 | Three sections byte-for-byte | `assemble48.py` slices `## Kernel`, `## Pointers and binding limits`, `## HEARTBEAT Cadence / Ownership` from live `HEARTBEAT.md` (each heading asserted unique) and asserts each occurs once in the output; heading list asserted identical to the live file |
| 9 | Corrections named in text | One labelled block in ch. 5 carrying both corrections |
| 10 | At most 22,700 B | `measure.py` on the candidate; met by moving channel history out (SPR, QQQ volatility, chip rents, CREED, OTTO, SAM-43, OSPREY detail, the long DEWEY figures), never by gluing words |
| 11 | No self-description | No byte count or self stamp beyond the Base line; clock times are from `date` or the cited source |

## Sources and read depth

- **Read whole:** live `HEARTBEAT.md`; the 47th plan; the dashboard pull `PROME/plans/2026-12-03_heartbeat-48th-dashboard-pull.txt` (10:44 ET); 12/03 returns from TERRY (four: CoreWeave not fired / KRE no card; CYPHER no card; vendor split no card; closeout handover), REGINALD (KRE bank-side read and its report), BRENT (Ghawar night 5), LABOR (claims, Challenger), CYPHER (post-quantum alert), LIQUID (leg (b) 12/02), YURI, BROCK, ISHM; 12/01 HENRY (VIX corrected; leg 2 addendum).
- **Heads and RESULT lines:** 12/01 to 12/02 returns from LIQUID, BOND, SAM, FALCON, OSPREY, HAWK, VULCAN, ZHAO, HANS, WATT, CORAL, AEOLUS, DEWEY, FERT, CREED, OTTO, RED, VIOLET, ORACLE, MARCO; 12/03 KREW, QUBE, MARCO packets; WALTER handover and cards SIG-W-20261203-001 to -009 plus 12/02 card 042; HENRY STATUS § WED 12/02 CLOSE and commit f43e0a9176; SAM commit 0615b54c42; LIQUID commits 65badf7587, 04c0e6d69b, f6ebbd2953; CYPHER commit e747a891e9.
- **Ledger rows:** `PROME/GATES.tsv` (L3 to L33 as cited), `PROME/DOCKET.tsv` (pending 12/03 to 12/12), `PROME/WILL_QUEUE.md` (OPEN rows and rulings since 11/30).
- **Not refreshed since the 47th base:** MIDAS, HOMER, OPEC+, VIOLET after 12/02, ORACLE after 12/01, the 12/03 SRF operations (no filed LIQUID read).

## Corrections to the 47th base (named in ch. 5)

| # | 47th statement | New statement | Verified at |
|---|---|---|---|
| 1 | VIX 11/30: 22.08 (HENRY) and 21.96, neither the settle | 21.96 is the settle (Cboe `VIX_History.csv`, FRED VIXCLS); 22.08 was a pre-settle vendor bar | `PROME/inbox/processed/2026-12-01_from-HENRY_l1305-leg2-armed-vix-corrected.md` lines 15 to 23 |
| 2 | RSP 11/30 $217.51 (−0.40%) | Final bar $217.70 (−0.31%); leg 1 still MET | same file, line 81 (RESULT) |

## Replaced without a correction label (overtaken by events, not errors)

Loan books 17:00 → noon (WALTER 042); TERRY's and VULCAN's encodes done (6a5c28efb2, 8e9ed915ff, 5ca9bd61eb); LIQUID `--since` repaired (75b776bf56); T2 graded NOT MET 12/02; D:L1305 leg 2 graded NOT MET 12/01; LIQUID's funding odds (now about 90% calendar); SAM's odds and paths; VULCAN 0.70 → 0.65; BOND's odds (moved to 50/30/20 then back to 55/30/15); Car-Mart re-dated 12/04; GATE-LIQ-069 and -076 reviews to 12/04; FALCON leg 2 NOT MET; VIX leg NOT MET on the 11/30 cell (TERRY 12/01); the CoreWeave 12/01 grade (TERRY's own correction, FIRED → NOT FIRED); latest 5-year 1,196 → 1,184.

## Kill-on-sight changes

**Retired, with ending event:** a VIX settle for 11/30 as known (posted 12/01, HENRY file above); the "before the first-published 11/30 cell" condition on HENRY's marker (360 posted 12/01; the marker ban now unconditioned); the TERRY and VULCAN encode lines (commits above); "is oversubscribed" (Bloomberg 12/02 via WALTER 042, now citable as REPORTED); United Fidelity's "(T2 is due 12/02)" clause (T2 NOT MET 12/02, REGINALD); "not a December signal" as confirmed (SAM 12/01, BOJ transcript).
**Narrowed or reworded:** "spreading/contained" now "as established" (same force); latest 5-year updated to 1,184 PROVISIONAL.
**Added:** encryption alert as sourced cause; bank, deposit or credit event; "a run on banks"; "AI cracked RSA-2048"; "$34B emergency bank borrowing"; card on the dirty column; "roughly 7.6%" as clearing; Nvidia as a DOJ target; Saudi strikes on Hodeidah; GLASGOW laden or lost; Ghawar as lost crude or episode ended; "Brent fell 5% on 12/03" and contract-switch moves; Tokyo intervened or rate check; 181,000 claims as clean.
**Kept:** every other 47th line, verified line by line against the live file.

## What could not be verified

LIQUID's "no KRE cause" finding named in PROME's brief was not found at LIQUID's files; its 12/03 freeze test found no named pull. The candidate attributes the no-cause finding to WALTER, CYPHER and REGINALD only. The dashboard Brent row's observation date is unverified (stale January contract). HENRY's 12/02 close levels come from STATUS and a MARKET_DATA commit, not a filed return; they are cited as HENRY's read, not as current prices.

## Lines left out (space; each lives at its owner)

CYPHER's new incident rows 104 (BRED, confirmed) and 106 (Fiserv allegation, 649 institutions), SPR level, QQQ volatility, chip rents, CREED and OTTO results, SAM-43, OSPREY ranges and OSP-14, DEWEY's excess-sales count, FERT's NFL tender, ZHA-27, HANS's HICP, AEOLUS, MARCO, Car-Mart view numbers, the Nasdaq-100 change.

## Declared residue

- The copied Cadence and Pointers sections carry the live file's "channel paragraphs target ≤600 B" and "Plan/read record above" wording; several channels exceed 600 B, and "above" points to no plan in the file. Copied byte-for-byte per invariant 8; not fixed.
- The 47th result-read residue carried forward: TERRY's "wait" with no antecedent is gone (now "no order before the loan prices"); DEWEY's Florida coverage now names the unmeasured counties but no longer states the 27% (12,872 of 48,107) coverage figure.
- PENDING, not in the candidate: CoreWeave loan final pricing (books closed noon ET; Will's TERRY window from about 12:10 ET; LIQUID; VULCAN S5, D:L1374); settled 12/03 closes (KREW's grade; REGINALD REG-T-01, REG-T-02); H.4.1 discount window about 16:30 ET (REGINALD's read about 16:36 ET); BOND D:L1285 after 16:15 ET; Ghawar night 6 after about 21:30 ET (BRENT); DTCC 12/03 file about 20:15 ET (LIQUID); Fri 12/04 payrolls 08:30 ET (LABOR), H.8, HEN-65, COT #17, Nvidia 10-Q, FALCON's IRGC claim grade, BROCK 08:30 ET, GATE-LIQ-069/-076/-079 reviews, HYG window end (TERRY); FOMC 12/09; auctions 12/08 and 12/10; CoreWeave window end 12/11; BOJ 12/18.
- TERRY's clean-vs-dirty options (A/B/C) have no WILL_QUEUE row found at the time of writing; PROME to register if Will is to see it.
- Plan-read 1 non-blocking flags, declared not fixed: the bitcoin part of the KRE trigger names no source in the file (WALTER SIG-W-20261203-001 and CYPHER carry it); "yield-down day" carries no 12/03 yield level; the CoreWeave window reads as both the 12/11 close and 12/10 (one window, 12/10 its last triggering close), which a stranger cannot tell; the HYG fill is not specified; Ghawar's 12.7× has no stated baseline in the sentence; the discount-window $8.886B carries no date; "Plan/read record above" points to nothing (declared above).
- The calendar bullet's "loan pricing from about 12:10" carries no D:L1374 pointer; only the Cards bullet was changed, per PROME's instruction.
- Snapshot path `PROME/archive/HEARTBEAT_PREREBASE_SNAPSHOT_2026-12-03.md` is named in the Base line but does not yet exist; PROME creates it before install.

## Install and result read (PROME, 2026-12-03 11:02 ET)

**reads:** 2 of at most 3. Result read by a second blind reader, about 11:00 ET, on the installed `HEARTBEAT.md` before the commit: about 30 claims, 24 ok, 6 flagged, 0 blocking, no line contradicting another, pointers 33 of 33 resolving (the STATUS files, `USER.md`, the commit ids and the cold-file sections were not tested one by one). It answered the eleven set questions: the latest CoreWeave level and that it is provisional; the card NOT FIRED with both legs; D:L1374 followed and found to agree on the noon re-timing; the KRE cause as INFERRED with the four things that would change the read; the open WILL_QUEUE rows followed and found to be the same set; the prior base opened at the snapshot (47th, 2026-11-30 evening, amendment chain 2) and the VIX correction recovered; this plan found from the Base line. No text changed after the result read. Ledgers were in the session scratchpad and are not kept.

**Install:** the 47th base copied verbatim to `PROME/archive/HEARTBEAT_PREREBASE_SNAPSHOT_2026-12-03.md` and compared byte for byte; the candidate copied over `HEARTBEAT.md` in one write and compared byte for byte.

**Residue from the result read, declared, not fixed:**
- Channel 3 uses "latest" for both the 12/01 and the 12/02 CoreWeave print (each is the latest of its day) and says "all three 12/02 prints" while giving one.
- The Cards bullet lists TERRY's VIX leg after the CoreWeave card; a stranger read it as a third leg of that card. It is a separate TERRY item.
- "About 12:10 ET" is the desks' planned read time; the docket row's note says noon. The noon time itself rests on one syndicated Bloomberg report.
- The Missing-links table says Ghawar is "decaying, not ended" beside channel 1's "ELEVATED a fifth unbroken night": both are BRENT's (the whole field still over its line, both boxes down from night 4).
- "7.619%" in the AI-capex clock is VULCAN's encoded reference yield for its S5 grade and is not defined or dated in the file.
- TERRY's options A, B and C on the clean and dirty columns have no WILL_QUEUE row: TERRY recommends no change, Will was told in chat on 12/03, and a row is registered only if he asks to change the basis.
- "Tonight's H.4.1" and "about 16:30 ET" are the same release.

