# Independent read: profiles GIBBS, CYPHER, ISHM, YURI

Read 2026-12-16 by one cold reader, read-only. Claims are judged at `2d80aedde8`; "overtaken" covers `2d80aedde8..ba2ab0f083`. Paths are inside `AGENTS/<DESK>/` unless given in full. `P:n` is a line of the profile; other `file:n` are lines at `2d80aedde8`. EXIT = `workbook/EXIT_PROTOCOL.md`.

| Profile | Checked | SUPPORTED | OVERSTATED | WRONG |
|---|---|---|---|---|
| GIBBS | 15 | 13 | 2 | 0 |
| CYPHER | 15 | 13 | 1 | 1 (low consequence) |
| ISHM | 16 | 10 | 5 | 1 |
| YURI | 15 | 12 | 1 | 2 |

## GIBBS

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| G1 | Scope and the two questions | SUPPORTED | CLAUDE:38-42 |
| G2 | R0 miss carries no consequence (WQ-692) | SUPPORTED | EXIT:11, :14 |
| G3 | No book; re-arm condition stated | SUPPORTED | TRADE:3 |
| G4 | 64 reads tagged 17 / 6 / 41 | SUPPORTED | counted in `workbook/READS.tsv`; STATUS:23 |
| G5 | The 41 NOT-YET-DETERMINABLE are not a backlog | SUPPORTED | STATUS:23 "nothing owed either way" |
| G6 | R1/R2 flips are direction only; state rows carry 10/21 text | SUPPORTED | EXIT:24-25, :33, :35 |
| G7 | One figure with BROCK | SUPPORTED | CLAUDE:59 |
| G8 | HBAN stays REGINALD's | SUPPORTED | CLAUDE:46, :70; STATUS:30 |
| G9 | Two classes have NO OWNER | SUPPORTED | CLAUDE:65, :67 |
| G10 | FFIEC is blocked by a CAPTCHA | SUPPORTED | CLAUDE:96; STATUS:30 |
| G11 | GIB-01 70%, resolves 2027-03-15 | SUPPORTED | PREDICTIONS:5 |
| G12 | Six docket rows, next FIRM 2027-01-14 | SUPPORTED | CATALYSTS:4. The next wake of any class was 2026-12-08 (CATALYSTS:2) |
| G13 | STATUS over its own rotation line (24,448 B against 24,412 B) | SUPPORTED | CLAUDE:154; size re-measured |
| G14 | P:55, P:76: no thresholds, matrix or gates "by ruling (WQ-426)" | OVERSTATED | `PROME/proposals/2026-10-14_wq426-427-RULED.md` lists threshold under "Not ruled"; the desk ships without them "at build". CLAUDE:84 says "at build"; :155 expects a score "once you have one". Correct: absent at build, not prohibited; adding them needs Will's word |
| G15 | P:103: L4 consumer evidence is "0 qualifying cites" | OVERSTATED (understates the desk) | R0 counted cites that also MOVED something. The same row, EXIT:18, records consumption: REGINALD (`6e3914cb29`, `ff6597a8ed`), BROCK (`b7d615fd3f`, `7c4ccea0a6`). The L4 leg asks only that signals "demonstrably reach" a consumer (`AGENTS/DAEDALUS/OPERATIONS.md`, L4 row) |

**Omissions**
1. The R1/R2 flips name the Q3 10-Qs (about 11/06) as a test point (EXIT:25, :35). The 10-Q pass finished 11/08 and the rail records no result. The profile calls this only text lag.
2. The desk's main open read, Goldman's unattributed $368M provision (STATUS:12, :61), is absent. So is a live contradiction: STATUS:34 says PREDICTIONS.tsv is "empty by design" while GIB-01 is open.
3. Send triggers are not named: INDUSTRY-WIDE on two or more items goes P1 to REGINALD, PROME and NEXUS; a custody outflow goes P1 to LIQUID and PROME (CLAUDE:133-143).

**Overtaken**
- P:38, P:56 "one row": GIB-02 registered 12/09 at 20%, resolves 2027-03-15 (`385d909f17`).
- Every STATUS line cite is stale; STATUS was rewritten and rotated (`bebb97e504`, `a585615726`, `24c896a769`). It is 23,901 B at `ba2ab0f083`, so the rotation debt is cleared.
- The 12/08 docket row is consumed; the next is 2026-12-18. The current judgment is now led by the 11/27 to 12/14 bank-stock fall (`e648c14037`), and the final capital rules were read 12/10 (`c486dbd9e5`).
- Still true: CLAUDE.md, TRADE.md and EXIT are unchanged in the range.

## CYPHER

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| C1 | Owns the event, not the consequence | SUPPORTED | CLAUDE:39 |
| C2 | Built against DEWEY's recommendation | SUPPORTED | CLAUDE:4, :82 |
| C3 | Crypto ownership is narrow | SUPPORTED | CLAUDE:72 |
| C4 | R0: two instruments, a recommendation only | SUPPORTED | EXIT:12-17 |
| C5 | R1 result 11/20; a row 1 fire flips it back | SUPPORTED | EXIT:25-26, :60-61 |
| C6 | Row 1 needs a named organisation | SUPPORTED | EXIT:55 |
| C7 | A FIRED row goes to its owner P1, same session | SUPPORTED | CLAUDE:106, :165 (also to PROME) |
| C8 | Composite 25/40 raw, 16/40 adjusted | SUPPORTED | STATUS:29; VX header |
| C9 | Eight predictions open, five due 12/31 | SUPPORTED | PREDICTIONS rows 03, 05, 06, 07, 08 |
| C10 | "You own" table spliced | SUPPORTED | CLAUDE:43-44; FILES:19 is right |
| C11 | Boot card lacks the root reads | SUPPORTED | CLAUDE:13, :24-31 |
| C12 | An idle listing wakes no one | SUPPORTED | CLAUDE:138 |
| C13 | Eleven boundary owners confirmed | SUPPORTED | STATUS:85. The charter also names OSPREY, YURI, HANS and SAM (:59, :65), who are not among the eleven |
| C14 | P:92: "names stay in research files and packets carry counts"; never add names | OVERSTATED | CLAUDE:91 covers EXPOSURE lists to the BOARD. A CONFIRMED victim is sent by name, P1 (CLAUDE:166); the 11/26 packet to REGINALD names Best Egg and Barclays Bank Delaware. Followed literally, the profile would strip a name the owner needs |
| C15 | P:42: two live network checks plus a news leg | WRONG (low consequence) | `boot.py` docstring legs 7 to 10: CISA KEV, 8-K Item 1.05, 8-K Item 8.01, Google News. Three checks plus news |

**Omissions**
1. Will's 10/29 bank-vendor and payment-plumbing **cluster watch**, a second standing trigger outside the nine rows (STATUS:81, :112; CATALYSTS:3). Limbs: two or more new confirmed supplier incidents in 30 days, or a core-processor outage at multiple institutions for a business day (`banking/THREAD_2026-10-29.md:40`, `:42`). The count limb was already met (EXIT:56).
2. Row 9 has a Will-approved numeric leg (WQ-635 A: PANW at or below $289.24 and at least 10.0 points behind HACK; `workbook/ESCALATION_WATCH.tsv:15`).
3. Wave mechanics: the 7-day re-check clock and the closing rule (CLAUDE:105, :107).

**Overtaken**
- P:80 and P:81 are fixed, both in `8a1e66d7c7` (12/03). Do not prepare that work.
- WAVE-2026-12 opened 12/15 with rows 1 and 2 FIRED (`6903a15248`). ESCALATION_WATCH has 18 rows, and EXIT has a new PROVISIONAL R1 section: bank test on rows 3 and 4 by 2027-01-07. The profile's own staleness trigger has fired.
- The cluster watch's outage limb was met 12/10 (`966bd4edd0`).
- Composite is 26/40 raw, 17/40 adjusted; INCIDENTS has 136 rows. CLAUDE:108 gained a re-check stop rule (`8231c29487`).
- R0 falls due 2026-12-17, tomorrow.

## ISHM

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| I1 | The question and its composition test | SUPPORTED | CLAUDE:63, :65 |
| I2 | Never re-grades the owner's figure | SUPPORTED | CLAUDE:79-82 |
| I3 | Frozen eight names; Eaton and HONA out | SUPPORTED | PERIMETER:1 and HON row; CLAUDE:93 |
| I4 | ISM below 47 is ISHM's | SUPPORTED | CLAUDE:116, :151; EXIT:24 |
| I5 | R1 CANNOT-FIRE on both branches; one recovery 12/03, then no live print | SUPPORTED | EXIT:99-104; STATUS:18 |
| I6 | 18/35 raw, 13/25 adjusted | SUPPORTED | STATUS:32; VX header |
| I7 | R0 review 2027-01-29 | SUPPORTED | EXIT:7 |
| I8 | J1 is a paired test | SUPPORTED | EXIT:36 |
| I9 | Zero prediction rows | SUPPORTED | `workbook/PREDICTIONS.tsv` |
| I10 | Two operator rules; send list | SUPPORTED | CLAUDE:218-223, :235-243 |
| I11 | P:60, P:81: new prediction rows "need approval"; "not the desk's to fix alone" | **WRONG, material** | `PROME/proposals/2026-11-04_wq591-601-RULED.md:37`: "a desk may register an ordinary new prediction row ... without Will's approval". CLAUDE:210 only cites that ruling. STATUS:41 records the empty ledger as a desk choice. **Correct: ISHM can clear its L2 hold itself.** Same error in `AGENTS/DAEDALUS/FLEET_MAP.tsv` line 51, still there at `ba2ab0f083` |
| I12 | P:82: "twice now" the letter was consumed and the desk waited on a ruling | OVERSTATED | The first was closed the same evening (EXIT:81); the second still had its 12/03 recovery pending |
| I13 | P:84: the STATUS archive rule and practice "disagree" | OVERSTATED | CLAUDE:266 rotates at 24,412 B; STATUS was 18,105 B. The rule had not triggered |
| I14 | P:39, P:86: FLOW is eight seeded UNTESTED mechanisms | OVERSTATED | True of the seed. State column at the cutoff: 4 MODELED, 3 UNTESTED, 1 CONFIRMED |
| I15 | P:85: the OWED bands are "with Will through PROME" | OVERSTATED (minor) | STATUS:47 "stays a proposal only"; EXIT:50 sends them to Will only after calibration is complete |
| I16 | P:96: prices-paid is "shared with CARL" | OVERSTATED (minor) | CLAUDE:117 names CARL as owner |

**Omissions**
1. J1 and J2 warning conditions and states. J1: all three legs contracting. J2: two consecutive negative Cass releases plus a negative four-week AAR comparison. Neither is a registered gate; both NOT-MET (EXIT:36, :46; STATUS:22, :26).
2. The desk calls itself "not a fully calibrated desk" (STATUS:5).
3. The current judgment is never stated: the upturn is real but narrow, its durability unproved, and less of the equipment spending is US production (STATUS:9).

**Overtaken**
- P:75 and P:124: **R1 has a live letter again.** WQ-825 A, encoded 12/05, is keyed to the ISM Manufacturing report for December 2026, released 2027-01-05. The line 3 stamp reads 2026-12-05 (P:69 is stale) and EXIT line numbers have shifted. The encoding sits in `4bc45eaf5d`, whose subject line is HOMER's.
- The 12/03 S&P recovery was not attempted; the November grade stands as final CANNOT-FIRE (`25ebb52d0a`).
- P:84: `archive/` now exists (files dated 12/08, 12/13, 12/15).
- Still true: zero prediction rows; CLAUDE.md, VX and FLOW unchanged.

## YURI

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| Y1 | Domain; never trades; not macro | SUPPORTED | CLAUDE:14, :16, :18 |
| Y2 | Seat conditions | SUPPORTED | CLAUDE:5, :22-25 |
| Y3 | DECISION / OBJECT / TARGET / REACTION chain | SUPPORTED | CLAUDE:31-34 |
| Y4 | Document test; no local widening | SUPPORTED | CLAUDE:37, :49 |
| Y5 | One decision, one row; STUCK is a legitimate close | SUPPORTED | CLAUDE:40, :52, :63 |
| Y6 | Bands banned on the ledger | SUPPORTED | CLAUDE:65 |
| Y7 | Score 3, with conditions up and down | SUPPORTED | STATUS:11-16 |
| Y8 | YUR-009 15% and YUR-010 45% open; resolved rows as listed | SUPPORTED | ledger:8, :10-15. YUR-010's letter needs a 05.12 late re-read before a NO, so its grade lands after the listed 12/03 |
| Y9 | Part B has no live row although the charter says it does | SUPPORTED | CLAUDE:69; ledger:8 HIT |
| Y10 | PROME docket rows are the only wake | SUPPORTED | `PROME/DOCKET.tsv:1207`, `:1209` |
| Y11 | Boot card names no root reads | SUPPORTED | CLAUDE:92-94 |
| Y12 | Never route around WALTER | SUPPORTED | CLAUDE:77 |
| Y13 | P:63: "fewer than 3 qualifying calls means a retire or re-merge proposal" | **WRONG, material** | CLAUDE:69: "0 such calls" triggers the proposal; ledger:8 says the same; STATUS:26 "Zero-call branch not fired". **Correct: fewer than 3 is a MISS; only zero triggers a retirement proposal** |
| Y14 | P:108: no other desk's brief or STATUS line reads the Score | **WRONG, material** | `AGENTS/NEXUS/STATUS.md:34` carries "YURI 3/5 [11/20]" in its Russia row, added `dc3ec2b130` (11/25). The profile copied YURI STATUS:16, a check dated 11/20. **Correct: NEXUS carries the Score, which is consumer evidence for the L4 leg and means a Score move must reach NEXUS** |
| Y15 | P:44: the missing surfaces, `docket/` included, are "by design, not by omission: see §4" | OVERSTATED | §4 itself (P:77) calls the missing wake register Debt. I found no charter line ruling out a docket |

**Omissions**
1. Who gets the signals. CLAUDE:77: expropriation to the equity's desk plus HANS; mobilisation and posture to OSPREY and HAWK; energy coercion to BRENT. The profile says only "the pricing owner".
2. Forecast record: Brier 0.16, 0.09, 0.64, 0.36 for YUR-005 to 008 (STATUS:27-32). Will ruled on 11/30 that the desk is judged on its scored predictions (`PROME/proposals/2026-11-30_wq787-RULED.md`), so this is now the desk's test.
3. Evidence limits behind every NOT-DECIDED: no imagery or paid OSINT, mil.ru unreachable, mid.ru refused, restricted decree numbers unseen (CLAUDE:40; STATUS:24, :39, :67).

**Overtaken**
- Y9 is fixed: charter line 69 was rewritten 12/03 (`70ce506ef2`). The desk test is closed and a new one opens only on Will's word, so P:63 has no live row. The F02 row has also left the live ledger (`f604575e51`).
- YUR-010 graded MISS 12/05, Brier 0.2025 (`a0498b1704`).
- YUR-009 re-marked 15% to 8% (`fe146421e1`); YUR-011 registered 12/10 at 45% (`9336776ae8`).
- Score still 3; earliest fall to 2 is now 2026-12-25 (`c4761488b4`).
- Still true: no `docket/` folder at `ba2ab0f083`.

## Limits

One reader, about 30 minutes. Claims were chosen by consequence, so the counts are not an error rate for the whole profile. Ledgers were sampled or counted, not audited, and no desk's research conclusion was tested. The four desks' `CLAUDE.md` and `STATUS.md` were read at `2d80aedde8`; later commits were read by diff and log, so an overtaken statement may be missing. No repository script or test was run; `boot.py` claims rest on docstrings. The consumer check behind Y14 was a text search of other desks' files for YURI's name and Score, so other consumers may exist. The ISHM profile states it read only the first 330 characters of long STATUS and EXIT rows; I did not test whether that caused its errors.

END OF REPORT
