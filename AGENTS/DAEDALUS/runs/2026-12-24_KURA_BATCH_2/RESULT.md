# KURA at ten more desks (batch 2): install and first audits

**Written:** 2026-12-24 14:25 ET (clock at write), DAEDALUS; updated as each audit lands. **State:** DONE at ten desks: installed, first audit run, targeting check passed, run and desk packet committed. No desk has ruled on an ask yet.

## Authority

Will, DAEDALUS's window, 2026-12-24. 14:12 ET, verbatim: "Lets get KURA installed into more agents". Asked at 14:20 ET which desks and who runs the first audits, he chose "Eleven largest tables" (of three options: the four named on 12/23; the eleven fitting desks with 140 or more live facts; all 20 that fit) and "I run them now" (the other option: install only, each desk runs its own first audit).

This is later than his 14:04 ET direction (`../2026-12-24_KURA_FIRST_VERDICTS/WILL_DIRECTION_2026-12-24_1404.md`, point 5), which kept three finished desk lists as the point to bring him an expansion proposal. His 14:12 word replaces that checkpoint for these desks. The rest of that direction stands: four claims kept apart, no extra reader, the shared brief's re-check on its own trigger.

## Desks

| Desk | Live rows at install | Bytes | Past `Stale_By` | Install commit | Ask prefix |
|---|---:|---:|---:|---|---|
| OZK | 259 | 183,441 | 158 | 3daeb8a659 | OZQ |
| AEOLUS | 278 | 397,799 | 107 | 4f132403f6 | AEQ |
| ORACLE | 142 | 224,796 | 83 | d0332c673e | ORQ |
| LABOR | 232 | 222,863 | 76 | 0f9c1d6803 | LBQ |
| CARL | 324 | 326,721 | 74 | e38af9ec3a | CAQ |
| ZHAO | 231 | 271,816 | 51 | 8b4a485dc7 | ZHQ |
| VIOLET | 230 | 431,398 | 20 | 16d92117dc | VIQ |
| CRUISE | 202 | 227,961 | 39 | 9617232a69 | CRQ |
| CYPHER | 187 | 133,213 | 49 | 2de06f4d33 | CYQ |
| CREED | 152 | 241,415 | 0 | 2b0e64752d | CEQ |

**BRENT, the eleventh desk on the list Will chose, is NOT installed.** Its `workbook/KB.tsv` carries a banner, "FROZEN 2026-07-01, NOT MAINTAINED", and names STATUS, the thesis files and the demand tracker as canonical. KURA checks a live fact table; there is none there. DAEDALUS's option text counted BRENT's 141 rows as live from the Status column alone and did not read the banner. Will is told in chat.

**Not in this batch, by the survey run before the 14:20 ET question:** tables with no Status column (VULCAN, MIDAS, WATT, MARCO, CORAL), tables with no `Stale_By` column (HENRY, REGINALD), nine fitting desks under 140 live rows (WAL, GIBBS, HANS, FLG, FERT, ISHM, LIQUID, HOMER, RED), and desks with no fact table.

## What an install is

`install.py`, same folder (dry run first; refuses a desk already installed, an anchor that does not match exactly one charter line, or a step label in use). Per desk: a boot line that runs `scripts/kura_due.py <DESK>` and a closeout step, both in the desk's charter; `workbook/KURA.md` (desk sheet), `KURA_MEMORY.md`, `KURA_QUEUE.tsv`, `KURA_QUEUE_ARCHIVE.tsv`. CYPHER also gets a row in its `FILES.md`. No `KB.tsv` changed.

**Checked after the install, at every desk (14:24 ET):** the boot line prints "KURA: AUDIT DUE"; the sheet's live-rows command returns the row count in the table above, every row with the desk's field count (13; CARL 15; CREED 14); `scripts/read_cap_check.py --agent <DESK>` rc 0; the largest charter, AEOLUS, is 49,479 B against the 50,000 B ceiling. None of the ten had a live session (process list) and PROME holds their launches until the done packet (its message of 14:23 ET).

**One judgment to say plainly:** each new desk's `KURA_MEMORY.md` starts with a run hint carrying the two lessons (state, Will 12/24 15:32 ET: local hints IMPLEMENTED, shared-brief amendment DEFERRED) from the first five desks (no date inside an inline tag; an EXPIRE successor answers the same question, and a row with no replacement is stated as a gap). Will's 14:04 direction holds those two notes for the shared brief's re-check; the shared brief is unchanged. The hints are desk-local and the desk may remove them.

## First audits

One Opus helper per desk, at most three at a time, launched by DAEDALUS with the brief's own prompt. Results below as they land.

- CREED: DONE 14:31 ET. 20 asks (17 CORRECT, 2 EXPIRE, 1 ESCALATION), 152 of 152 live rows; targeting check 28 of 28; run b14e7bcce2, packet c586ddc1bc. Read at source by DAEDALUS: CEQ-0001, 0003, 0010. Dated: CEQ-0020 before 12/31.
- ZHAO: DONE 14:33 ET. 20 asks (8 CORRECT, 5 MONITOR, 3 EXPIRE, 1 each ESCALATION, REGRADE, ADD, XREF), 231 of 231 live rows; targeting check 54 of 54 read by DAEDALUS's script (KURA's own script reports 124). Read at source by DAEDALUS: ZHQ-0001, 0003. Dated: ZHQ-0001 before the 12/28 close; ZHQ-0002 before 12/31.
- VIOLET: DONE 14:35 ET. 20 asks (17 CORRECT, 1 ESCALATION, 1 EXPIRE, 1 XREF), 230 of 230 live rows; targeting check 122 of 122. Read at source by DAEDALUS: VIQ-0001. Dated: VIQ-0001 to 0004 at the 12/28 boot; VIQ-0001 touches GATE-LIQ-076 leg W3 (LIQUID grades; window ends 12/31).

### Working-file collision between helpers (found 14:33 ET, no reading affected)

The first three helpers ran in one session and so shared one scratch folder. VIOLET's helper and CREED's both wrote parts named `p10.txt` and `p11.txt` at its root, 11 seconds apart; CREED's overwrote VIOLET's. VIOLET's helper noticed, re-split into a private folder 24 seconds after its first split and read from there. Checked at 14:35 ET from the files' times and row IDs: VIOLET's private parts hold 230 KB-VIO rows and nothing else; ZHAO's private parts hold 231 KB-ZHAO rows; CREED's parts were not overwritten until 14:33:11, after its helper returned at 14:30; LABOR's ten parts hold 232 KB-LAB rows; CYPHER's six hold 187 KB-CYP rows. LABOR's and CYPHER's helpers were told at 14:34 ET to move to private folders and to confirm their parts; every helper launched from AEOLUS on is given a private folder in its prompt. A desk that launches one helper from its own session has its own scratch folder; the collision needs several helpers under one session.

`run_check.py` (same folder) is the targeting check DAEDALUS runs on each return. It reads four report forms; a report form it cannot read is reported as CANNOT CHECK, never as a pass. Shown on a capable case (HAWK's run 1 report against today's table: 182 of 198 old texts no longer match, as expected after HAWK applied them) and on clean cases (HAWK, OSPREY, BOND at their audit commits: 198, 56, 35 of the same number). It checks that an edit can be applied where it says. It says nothing about whether the new text is true.
- LABOR: DONE 14:38 ET. 20 asks (15 CORRECT, 4 EXPIRE, 1 XREF), 232 of 232 live rows; targeting check 147 of 147. Read at source by DAEDALUS: LBQ-0002. Dated: LBQ-0002 before the 12/31 claims report; LBQ-0004, 0006 before 1/5; LBQ-0001, 0003, 0008 before 1/8.
- CYPHER: DONE 14:39 ET. 20 asks (12 CORRECT, 3 ESCALATION, 3 EXPIRE, 1 MONITOR, 1 REGRADE), 187 of 187 live rows; targeting check 79 of 79. Read at source by DAEDALUS: CYQ-0001 (the file facts, not the qualifying-document question). Dated: CYQ-0001 CYP-03 needs a dated search inside 12/24 to 12/31 or ends NO-VERDICT, and the desk's 12/28 and 12/29 wake lines do not name it; CYQ-0003 on 12/28; CYQ-0005 before the 12/29 to 12/31 KEV pull.
- AEOLUS: DONE 14:43 ET. 20 asks (16 CORRECT, 3 EXPIRE, 1 REGRADE), 278 of 278 live rows; targeting check 64 of 64. Read at source by DAEDALUS: AEQ-0001. Dated: AEQ-0001 before 2027-01-01; AEQ-0002 to 0006 before 2027-01-12.
- CARL: DONE 14:47 ET. 20 asks (12 CORRECT, 2 MONITOR, 2 ESCALATION, 2 EXPIRE, 1 XREF, 1 REGRADE), 324 of 324 live rows; targeting check 154 of 154. Read at source by DAEDALUS: CAQ-0001. Dated: CAQ-0001, 0005 before 12/30; CAQ-0003, 0004 before 12/31; CAQ-0002 before 1/8. CAQ-0006 names a TERRY-dated watch with no read on file.
- ORACLE: DONE 14:49 ET. 20 asks (15 CORRECT, 2 EXPIRE, 1 MONITOR, 1 ESCALATION, 1 REGRADE), 142 of 142 live rows; targeting check 170 of 170. Read at source by DAEDALUS: ORQ-0001. Dated: ORQ-0001, 0002, 0003, 0006 before 12/31; ORQ-0004 before the January pins. ORQ-0002 asks the desk whether LIQUID needs a packet (SOFR above 4.25% at year-end, 54 to 83 on a small book).
- OZK: DONE 14:53 ET. 20 asks (15 CORRECT, 2 ADD, 2 EXPIRE, 1 ESCALATION), 259 of 259 live rows; targeting check 96 of 96. Read at the source PDFs by DAEDALUS: OZQ-0001 (at Q1 26 the share of RESG total commitment, unfunded included, in office, life science, land and hotel is 26.5%, not 29.6%; labels by position in Figure 14; this is a commitment mix, not a share of impaired or problem loans) and the sentence of OZQ-0003 that gives the annualized net charge-off ratio as 1.18% for Q4 2025 and 0.50% for full-year 2025. Dated: the Q4 print, about 2027-01-19 (OZK-02 25%, OZK-03 55%, OZK-12 45%); OZQ-0020 asks which series grades OZK-03 (P-OZK-5, Will and PROME).
- CRUISE: DONE 14:54 ET. 18 asks (11 CORRECT, 3 EXPIRE, 2 ESCALATION, 1 XREF, 1 REGRADE), 202 of 202 live rows; targeting check 55 of 55. Read at source by DAEDALUS: CRQ-0004. Dated: none before year-end; CRQ-0001, 0002 by Norwegian's Q4 print, 2027-03-15.

## Result, all ten desks (written 14:55 ET)

| | Count |
|---|---:|
| Desks installed and first-audited | 10 |
| Live rows read whole by the helpers (their own report) | 2,237 of 2,237 |
| Asks filed | 198: CORRECT 138, EXPIRE 25, ESCALATION 12, MONITOR 9, REGRADE 6, XREF 5, ADD 3 |
| Quoted old texts DAEDALUS's script found exactly once in the field named | 969 of 969 that it could read. PARTIAL at ZHAO: 54 checked against 124 KURA's own script reports, so 70 there rest on KURA's check alone |
| Asks DAEDALUS read at the desk's or the source's files | 14 (one in part); each held on the point read |
| Asks a desk has ruled on | 0 |
| `KB.tsv` files changed | 0 |
| Helpers | ten Opus 5.6 runs, 14:24 to 14:54 ET, at most three at a time, about 3.1 million tokens in all; none still running |

**What this does and does not show (Will's four claims, 12/24 14:04 ET).** KURA found it: 198 asks, each with its evidence in the desk's report. The desk applied it: not yet, anywhere. The result is correct: checked for 14 asks on the point read, by DAEDALUS, who wrote the brief; not checked for the other 184. It reached the decision: not yet. The targeting check says an edit can be applied where it says and nothing about whether the new text is true. No helper opened an outside source, by design, and each report lists what it did not read.

**The catch with the strongest evidence:** OZK's OZQ-0001 and the first sentence of OZQ-0003, read by DAEDALUS at the bank's own documents in `AGENTS/OZK/raw/` (label positions in Figure 14 of the Q1 2026 management comments; the net charge-off sentence of the Q4 2025 comments). Three open forecasts use those figures (OZK-02 25%, OZK-03 55%, OZK-12 45%); whether any moves is OZK's call.

**One due-line repair made on the way:** CARL's helper wrote `RUN_01` in the ledger's Run cell and `scripts/kura_due.py` read only a bare number, so CARL's boot line still said AUDIT DUE after a whole audit. The script now reads both; selftest 18 of 18, with the label form shown on a counted case and on a first-half case that must stay due.

**Held for the shared brief's own re-check, not changed today:** no date inside an inline tag; an EXPIRE successor answers the same question; a private scratch folder when helpers run together; one fixed report form (ten helpers produced four).

**Commit IDs in this file were corrected after the push (2026-12-24 14:59 ET).** Other desks' `git pull --rebase` rewrote DAEDALUS's unpushed commits several times during the batch, so IDs written before the push no longer existed on the shared branch. All 10 install, 10 run and 10 packet commits are on origin (counted by subject). Six desk reports (AEOLUS, ORACLE, CARL, VIOLET, CYPHER, CREED) had proposed a watermark by such an ID; each was corrected in place to the surviving ID, with a note at the foot of the report. A desk that had copied the old ID into its `Watermark:` line would have got UNKNOWN from its due line on the other machine.

## Will's direction on this report (2026-12-24 15:32 ET; whole at `WILL_DIRECTION_2026-12-24_1532.md`)

Local starting hints stay: local hints IMPLEMENTED, shared-brief amendment DEFERRED. Four notes go to the shared brief's scheduled re-check: no date inside an inline tag; an EXPIRE successor answers the same question; a private scratch folder per helper; a single report form. OZK's figures are named exactly above. The targeting check's partial coverage at ZHAO stays visible. No proposal for the remaining desks until owner dispositions are in and Run 2's incremental value and cost can be read. Written 15:33 ET.
