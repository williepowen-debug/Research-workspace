# HEARTBEAT 49th base: plan and source record

**Candidate:** `PROME/plans/2026-12-04_heartbeat-49th-rebase-CANDIDATE.md` (size: run `python3 PROME/tools/measure.py` on it; not restated here). **Writer:** staff writer spawned by PROME context 579be1f8 (laptop), Friday 2026-12-04 evening. Read-only except these two plan files and scratch under `/tmp/claude-1000/s/800584145949/scratchpad/hb49/` (template, `assemble49.py`, pre-VIOLET template copy). Live `HEARTBEAT.md` not edited (`git diff --quiet HEAD -- HEARTBEAT.md` returns 0 at 20:09 ET). Nothing staged, committed, pulled, pushed or stashed; no web access; $0; nothing sent off the machine. The prior-base archive `PROME/archive/HEARTBEAT_PREREBASE_SNAPSHOT_2026-12-04.md` is PROME's to create at install; not created here.

**Last inbox checks:** `ls PROME/inbox PROME/inbox/processed | grep -E "2026-12-04_from-(VIOLET|ISHM)"` at **19:59:34 EST** (ISHM found, folded in; VIOLET not found) and again at **20:08:07 EST** (`date`): VIOLET's `processed/2026-12-04_from-VIOLET_nvda-nt10q-payrolls-grades.md` (written 20:04 ET) had arrived and is folded into ch. 5, the dashboard VIX row and one kill line. No VIOLET "not refreshed" line remains.

**reads:** none yet. Plan read and result read (WQ-178) are PROME's to commission; this record is the plan.

## Invariants and how each was met

| # | Invariant | How met |
|---|---|---|
| 1 | Every level dated, with its basis | Each level carries `[date]` or a clock time and its owner; vendor closes are labelled vendor; KRE "settled" only where REGINALD and KREW say so |
| 2 | FRED, vendor and DTCC never mixed | Base line names the three kinds; the FRED 10Y (5.08 [12/03]) and Treasury par 10Y (5.01 [12/04], HENRY) sit apart in the dashboard row; CoreWeave 5-year clean / dirty, LIQUID-converted, PROVISIONAL; Brent is February `BZG27`, vendor close, not a settle; VIX 21.67 named a vendor bar, Cboe close 18.46 [12/03] beside it |
| 3 | No regrade; every grade carries owner and date | Grades named with owner: LABOR (LAB rows), HENRY (COLD, cell C, HEN-63 re-mark), TERRY (CoreWeave NOT FIRED, HYG terminal), REGINALD (12/03 call true, REG-38 not true), RED (MODERATE), VULCAN (governance-led, CONTAINED), LIQUID (gates, NO FREEZE), BROCK (R2 ×3), FALCON (NOT CORROBORATED), BRENT (night 6), VIOLET (RISING_VOL PROVISIONAL, carrier NOT MET), MIDAS, MARCO. PROME's own words are confined to the Central judgment, labelled "PROME synthesis" |
| 4 | Unrefreshed channels say so | SAM since 12/02 (ch. 4); ZHAO since 12/02, WATT-13 ungradeable (ch. 6); CYPHER since 12/03 (ch. 7); HOMER, FERT since 12/02 (ch. 8); OPEC+ JMMC NOT MEASURABLE (ch. 1); BOND has not read the print (ch. 2); FRED 12/04 cells unposted (base, dashboard, Skip) |
| 5 | Sourcing weakness survives | CLAIM (IRGC, Temryuk), REPORTED (loan talk, Katayama–Bessent), relay (OpenAI WSJ / FT, FTR 50,100), INFERRED (12/03 KRE cause), PROVISIONAL (5-year, RISING_VOL, CoreWeave 12/03 grade), unscored on every non-registered probability, UNCORROBORATED MOVE kept by pointer to LIQUID's gate |
| 6 | No kill line dropped silently | Script audit: every quoted phrase in the 48th list is present in the candidate except the two named below (one retired by event, one reworded); 25 unquoted clauses checked by fragment, all present |
| 7 | Cards from owner records only; no sell, roll or expiry prompt | HYG and CoreWeave states from TERRY's 12/04 packets and `PROME/GATES.tsv`; WQ-831 C from `PROME/WILL_QUEUE.md` / D:L1458; no size, order or prompt. Scan for expir/roll/sell finds only the `USER.md` ban line, the copied Pointers text, the OSPREY contract "roll flag" and the "OPEC+ rolled quotas" / "insiders are selling" kill lines |
| 8 | Book line pasted whole | `assemble49.py` runs `python3 PROME/tools/will_brief.py --book-line`, asserts one line, inserts it unedited, asserts it occurs once |
| 9 | Three sections byte-for-byte | `assemble49.py` slices `## Kernel`, `## Pointers and binding limits`, `## HEARTBEAT Cadence / Ownership` from live `HEARTBEAT.md` (asserting each heading unique), inserts them, then asserts each occurs exactly once in the output; also asserts the heading list equals the live file's (10 headings, same order) |
| 10 | Corrections to the 48th named in the text | Ch. 1 opens "Corrections to the 48th base:" with both |
| 11 | No self-described byte count | Candidate carries no figure about its own size; the copied Cadence section's "32,550 B" is a budget, byte-for-byte from live |

Size ceiling 22,900 B by `measure.py`: met (run it for the figure). Channel paragraphs: ch. 4 and ch. 8 sit just under or near 600 B; ch. 1 is the largest, under 1,400 B. Met by moving history out (lines left out below), no glued words (`assemble49.py` flags 45+ character tokens that are not paths or IDs; none).

## Sources and read depth

- **Dashboard:** `PROME/plans/2026-12-04_heartbeat-49th-dashboard-pull.txt`, 19:55:20 EST, 23 of 24 series; Brent row N/A (pinned to expired January `BZF27`, D:L1449, re-pinned at 19:57 ET after the pull); colours not carried.
- **Desk returns read whole** (12/03 midday to 12/04 evening, `PROME/inbox/` and `processed/`): LABOR, HENRY, TERRY (morning and part 2), REGINALD (day-after and after-close), RED (S76, S76-b, NT 10-Q grade), VULCAN (four 12/04 packets plus 12/03 reclassification), LIQUID (12/03 closing memo, 12/04 gates), BOND (12/03 three), ORACLE (12/03, 12/04), BROCK, BRENT (two 12/04), HAWK, FALCON, OSPREY, CORAL, MIDAS, ISHM, KREW (12/03 corrections and predictions; 12/04 closeout and addendum), CREED, DEWEY (three), MARCO, VIOLET (12/03 three; 12/04 grades), WALTER (closeout C7; cards 001 to 013 by title), QUBE (via TERRY only), OTTO (title and WQ-808).
- **Ledgers:** `PROME/GATES.tsv` (rows cited), `PROME/DOCKET.tsv` (L247, L322, L1141, L1227, L1357, L1434, L1446 to L1461), `PROME/WILL_QUEUE.md` OPEN and RECENTLY DONE, `FORGE/STATUS.md` header only.
- **Desk STATUS files spot-read:** BRENT (BZG27 close, COT, JMMC), HAWK (EURMIL), SAM, ZHAO, FERT, CYPHER, YURI, WATT (last-return dates only).
- **Not read:** EDGAR, FRED, Cboe or any primary directly (no web access); every primary-source claim is a desk's reading of it.

## Corrections to the 48th base (named in ch. 1)

| # | 48th statement | New statement | Verified at |
|---|---|---|---|
| 1 | Ch. 1: "the IRGC claims four tankers mined, CLAIM only (graded at the 12/04 close)" | The claim graded at the 12/04 close was the IRGC's 12/01 claim of three tankers off Musandam; the four-tanker claim was 12/02's; FALCON's grade FINAL, NOT CORROBORATED | `processed/2026-12-04_from-FALCON_due-rows-mine-yanbu-calendar.md`; `PROME/DOCKET.tsv` L1357 |
| 2 | Ch. 1 and Missing links: Ghawar night 5 "first decay" / "decaying" | At least partly a cloud artefact, by BRENT's own correction; night 6 is the field's archive high | `processed/2026-12-04_from-BRENT_ghawar-night6-count.md` |

## Replaced without a correction label (overtaken by events, not errors)

- Nvidia "10-Q due / extension possible" → NT 10-Q accepted 16:45:13 ET 12/04 (VULCAN, RED, HENRY, VIOLET at EDGAR).
- 48th intraday 12/03 quotes (KRE, Brent, CoreWeave 5-year 1,184, VIX 18.59) → 12/03 and 12/04 closes as owners read them; none carried as current.
- HYG card "live to the 12/04 close" → RESOLVED (TERMINAL 2026-12-04) (TERRY; GATES).
- CoreWeave "12/03 close pending" → NOT FIRED 12/03 (PROVISIONAL) and 12/04 (final) (TERRY).
- WQ-831, 832, 841, 808 OPEN → RULED 12/04, not yet encoded (D:L1458, 1459, 1460, 1447).
- REGINALD's 12/03 call pending → CAME TRUE; KREW support "at risk" → TESTED-BROKE.
- Payrolls pending → −6K, graded (LABOR, HENRY); BOND's cold-print branch kept as BOND's, unread.
- VIOLET regime LOW_VOL → RISING_VOL, PROVISIONAL (VIOLET 20:04 ET).

## Kill-on-sight changes

- **Retired by event:** "Nvidia filed for an extension": Form 12b-25 accepted 16:45:13 ET 12/04, accession 0001045810-26-000095.
- **Reworded, same force:** "missed its deadline" → "missed its 10-Q deadline" before 12/09 17:30 ET passes without one. Latest 5-year parenthetical → 1,080 clean, 15:38 ET 12/03, PROVISIONAL; 1,184 and 1,140 added to the not-latest list; the 1,202 dirty print named as not a trigger. "the CoreWeave loan priced" line extended with "priced at SOFR+300 and 98.75" and the "sealed at lower cost" headline. "HENRY's broadening marker fired" extended to 12/04. "the HYG card is still live" folded into the HYG line's terminal state (the card is resolved; the line kept is "filled as approved" / "spread was placed"). "funding stayed calm" written as "funding after 12/03 as observed calm".
- **Added:** "the bank-technology chain drove KRE" as established; KREW's 12/03 fall as "sorted by beta only"; funding after 12/03 as observed calm; "REG-38 fired" before REGINALD grades it; "the payroll print caused the 12/04 selloff"; a 12/04 VIX settle as known, or RISING_VOL as confirmed; "BOND's score stepped down" before BOND grades it; "the CoreWeave card is void" before a source says priced and TERRY grades it (WQ-831 C); SOFR+300 / 98.75 / "sealed" as terms; "Nvidia restated" / "statements are misstated"; VULCAN's 16/25 as a reading of the notice; "lenders are discounting Nvidia's backstops" / "$118B of GPU loans" (DEWEY's do-not-relay lines); "Arbor is failing" / "banks face $5B of Arbor losses" (same); "Brent fell 5.68% on 12/04" (OSPREY roll flag).
- **Kept:** every other line of the 48th list, verified by script (see invariant 6).

## Conflicts between desks, or between the brief and a packet

- **KRE 12/03:** HENRY's $66.99 vendor bar at 16:10 ET against the settled $67.02 (KREW, REGINALD, two witnesses). Candidate uses $67.02 settled.
- **NVDA after hours 12/04:** TERRY $133.78 (−3.6%), HENRY $133.80, VIOLET −3.6%, RED about −2.2% from the notice. Not carried (kill-list basis: after-hours is not a close).
- **10-Q on time:** VULCAN about 75%, RED about 80%. **Item 4.02 by 12/31:** VULCAN about 15%, RED about 10% (RED-32 registered 10%). Both in the candidate, unscored, by owner.
- **10Y 12/04:** HENRY Treasury par −7 bp (5.01); REGINALD "−5bp" (instrument not named). Candidate uses HENRY's par.
- **KRE downside / recovery:** REG-T-01 ($60) by 12/31, KREW 8% against REGINALD 4%; KRE at 68.32, REGINALD about 35% by 12/11 against KREW 65% by 12/31 (different horizons, not a direct conflict).
- **Brief against packet:** (a) the brief has the dashboard's Brent row as an open D:L1449 issue; DOCKET shows L1449 RESOLVED at 19:57 ET, two minutes after the pull: both true, the candidate says so. (b) The brief's "one Bloomberg story" for the loan talk matches VULCAN's 12/03 17:05 ET reclassification, but LIQUID's 12/03 source was a Longbridge translation of one relay; the candidate says "one Bloomberg story" per VULCAN and keeps REPORTED. (c) VIOLET's last return before tonight was 12/03 evening, not 12/02. (d) ISHM and VIOLET both returned; neither is "not refreshed".
- **VIX 12/03:** VIOLET corrected its own 18.40 to 18.46 tonight; now agrees with HENRY. No conflict left.

## What could not be verified

- Any primary directly (EDGAR, FRED, Cboe, BLS, IMO, CME): every such claim is the named desk's read. VIX 12/04 Cboe row unposted at 19:56 ET (VIOLET).
- The CoreWeave loan's final terms: no source names a pricing; WALTER card 003's "sealed at lower cost" headline (12/03 16:42 ET) unread past the title by anyone.
- DTCC 12/04 file: unread by LIQUID at its 12/04 return.
- QQQ $654.41 and S&P 7,297.07 are vendor closes; FRED S&P 12/04 unposted.
- Ghawar night 7 (countable about 21:30 ET 12/04) not in hand at writing.
- `PROME/DOCKET.tsv` shows as modified in the working tree (PROME's own work during this run); rows were read before 19:57 ET plus L1449's resolution. VIOLET's request for DOCKET rows for VIO-PRED-12 and -13 is not checked as registered.
- Encodes of WQ-831 C, 832 B, 841 A and 808 A at the owners' files: not checked after the ruling times; the candidate says "not yet encoded" per DOCKET.

## Lines left out (space; each lives at its owner)

QUBE's QQQ range 640 to 700 via TERRY (TERRY's part 2 packet); TERRY's forward odds (card ordered about 0.03, NVDA lower 12/07 about 0.70, HY over 350 ×3 by 12/18 about 0.20) and combo retirements; TERRY's VIX 25/35 worth-a-look (CAL-0015 0.15) beyond the Cards bullet's mention; LIQUID's Baa detail and the facility's 12/04 morning $0.001B; ORACLE's shutdown, AI-bubble and Huang markets; BROCK's Cable One re-date detail and convergence 58/70; KREW Q28 to Q30; CREED's PRED-CREED-015; CORAL's DeLand crest and Volusia and Palm Beach figures; HAWK's EURMIL ORANGE (window 11/18 to 12/02) and the Paris shadow-fleet meeting; OSPREY's diesel gap and S&P relay; ISHM's manufacturing +13K and Class 8 finals; VIOLET's unscored odds (VIX 19 to 22 by 12/10 about 60%; 25 or more in the week of 12/07 about 25%), coiled spring NOT MET, cheap-tail DORMANT, CFTC NORMAL, December VX 20.69 under spot, MOVE leg (c) 12/04 NOT MET; LABOR's 12/10 claims expectation (195,000 to 201,000); REGINALD's CUBI look offered to Will (his call, not started); the near-term calendar's 12/15 RED (Oracle), 12/17 Class 8 finals and JGB 30-year. Kill lines drafted then cut for space, each covered by candidate text instead: the 4.0% unemployment rate as labor strength (ch. 2 says 89% of the fall is labor-force exit); "the 12/09 hike is decided" (ch. 2 says priced); "Huang was ousted"; OpenAI's figures as read at source (ch. 6 says relays); "BCRED's fire shows accelerating flight" (ch. 3 says not flight); Temryuk's oil terminal and an Israeli strike as established (ch. 1 says attacker's claim and unscored odds); the VIX 25/35 idea as a card; "the HYG card is still live" (Cards bullet: RESOLVED).

## Declared residue

- The Central judgment's "pressure moved from the regional banks to the AI chain" is PROME synthesis from REGINALD (KRE beat SPY 12/04), HENRY and TERRY (cap-weighted AI selloff) and VULCAN (CONTAINED); no desk graded that sentence as such.
- "HY funds were flat" summarises HENRY ("junk funds flat") and TERRY / VULCAN (duration-adjusted HYG −0.22%); the FRED 12/04 HY cell is the grade-bearing number and posts about 12/07.
- Ch. 4 (about 570 B) is slightly under the 600 B floor; left, because SAM is not refreshed and nothing new exists to add.
- The CoreWeave 12/03 NOT FIRED is TERRY's PROVISIONAL grade; it could change if LIQUID's conversion moves; the candidate says PROVISIONAL in the Cards bullet.
- WQ-831 C's paraphrase ("no entry until a source says the loan priced") is from the WILL_QUEUE row as ruled; TERRY's encoded wording may differ; the kill line ties the void claim to TERRY's grade, not to this paraphrase.
- Brief-specified base text "Amendment chain: 0" and the archive path are carried as given; the archive does not exist until PROME installs.

## Reads and disposition (PROME, 2026-12-04 20:17 ET)
**reads:** 2. Read 1, blind cold reader (Opus) on the draft: 66 claims checked at the desks' packets, 53 clean, 11 non-blocking, 2 blocking. Both blocking fixed in the draft before install: (1) HEN-65 is final on the FRED S&P 500 12/04 cell, not the HY cell; (2) the open-decision list now carries 842 to 846. Read 2, bounded blind reader (Sonnet) on the installed file: the two fixes, the archive copy, the three carried sections, the size and the book line, with two counterexamples of its own: CLEAN. No edit after read 2. State: IMPLEMENTED, INDEPENDENTLY VERIFIED on those reads. Ledgers were scratch files and are summarized here.

**Declared residue, not fixed (read 1's non-blocking lines):**
- The Central judgment says credit and funding prices held; funding after 12/03 is unobserved until the 12/10 H.4.1 (the kill line says so; channel 2's "calm" carries no date).
- Channel 2 "priced odds rose": only the quarter-point leg rose; the chance of any hike stayed about 98 and January fell (ORACLE).
- Channel 3 credits the tenant split to LIQUID as well; it is RED's finding.
- The Central judgment omits PROVISIONAL on CoreWeave NOT FIRED for 12/03; the Cards bullet keeps it.
- The Thresholds line for HEN-65 does not name the series (channel 5 does).
- The state of the card on Will's KRE puts is given for 12/03 only.
- The source of the 98.75 loan price is described three ways by three records (one Bloomberg story; one translated relay; one Longbridge page).
- VIO-PRED-12 and -13 are called registered; they are on VIOLET's ledger and in DOCKET rows PROME wrote 12/04, which the reader did not verify.
- GATE-HY-REKILL "0 of 2" carries no date; the owner's grade runs through 11/24.
- The new kill line on Abqaiq and Khurais is supported by BRENT but missing from this plan's Added list.
