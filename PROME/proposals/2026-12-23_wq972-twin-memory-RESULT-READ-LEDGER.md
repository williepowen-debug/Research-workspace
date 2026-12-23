2 ❌ · 5 ⚠️ · 9 ✓. Verdict: not yet as installed: the definition holds, but two seed lines need editing before launch (no definition change needed).

Read 2026-12-23 ~18:29-18:31 ET. "def" = PROME/.claude/agents/twin.md; "rec" = PROME/proposals/2026-12-23_wq972-twin-memory-RULED.md.

| Claim | Exact sentence | How checked | Observed | Smallest change |
|---|---|---|---|---|
| ❌ P1 not closed: ZHAO seed reveals a TERRY candidate | ZHAO MEMORY.md:15 "`HEARTBEAT.md` was on the reading list and names ideas TERRY lists, so the look at FXI was not independent of TERRY's list." | Against rec:94 "never TERRY's candidates" and TERRY's memo Step 1 (LOOK-FXI-FEB30P-DEC23) | Tells the next $ZHAO run that FXI is on TERRY's list | "- **Flaw on this run:** the reading list was wider than it is now, so this run does not count as an independent look." Same in SAM MEMORY.md:15 |
| ❌ Seed reinstates the P4 fault | SAM MEMORY.md:13 "Open with what is new since SAM's last packet to TERRY and leave out what that packet already said." | Against def:27 "Do not repeat that packet's background; always write parts 1 to 6, briefly where the packet already said it." | Two instructions read in the same run; one helper may drop parts the other writes | "...and do not repeat that packet's background; parts 1 to 6 are still all written." |
| ⚠️ Seeds carry TERRY's verdicts on the pages | ZHAO:13 "worth its time."; SAM:13 "worth reading once, not worth a repeat in this form." | rec:94 "adds only what TERRY asked of the page's FORM" | A verdict on the page, not a form request; no idea verdict or price revealed | Delete both phrases |
| ⚠️ ZHAO:13 and SAM:13 method notes hint at TERRY's work | "A comparison that removes \"broad Chinese equity\" from a broad Chinese equity fund removes what is being tested"; "say what kind of holding it assumes" | TERRY memo "Two limits in the SAM page", "One limit in the ZHAO page" | These are TERRY's critiques; no structure or price leaks | Optional: none |
| ⚠️ SAM seed pointer is wrong | SAM:14 "odds in `workbook/PREDICTIONS.tsv` and `NEXUS_BRIEF.md`" | ls / find | No such file; it is AGENTS/SAM/thesis/PREDICTIONS.tsv | Replace `workbook/` with `thesis/` |
| ⚠️ P2 residual | def:21 "you open no file whose name contains `from-TERRY`" | Letter test: Grep over AGENTS/<DESK>/ returns lines of those files without "opening" them | SAM inbox/processed holds two from-TERRY files a folder-wide search would surface | "you open or search no file..." |
| ⚠️ Date table against page cap (M4, not a P fix) | def:30 "every date on which the desk logged both" / def:25 "60 lines or fewer" | Letter test | A long joint series could not fit; current cases are short | None now |
| ✓ P2 closed for opening | def:21 as above | find for TERRY-named and TERRY-authored files in SAM, ZHAO; from-SAM/ZHAO in TERRY inbox | TERRY files in the two desk inboxes are all named from-TERRY | - |
| ✓ P3 closed | def:47 "Name no energy instrument, by ticker or by name, anywhere on the page, in your memory or in your final message; an energy alternative is written only as \"energy (rail)\"." | Tried fund by name, alternative with direction | Both barred; desk quotes are declared W3 | - |
| ✓ P4 closed in the definition | def:27 "always write parts 1 to 6, briefly where the packet already said it." | Against 60-line cap and part 0's three lines | Compatible (see SAM seed ❌) | - |
| ✓ P5 closed | def:41 "The shell is for reading files (`boot_read.py` included), for `date`, and for the price tool." | grep boot_read.py for writes | No write calls found; time obtainable via date | - |
| ✓ long/short wording | def:45 "never the words buy or sell, nor long or short for a position" | Against "gains if <instrument> rises/falls" | No contradiction; "20-year-plus", "short-dated" stay usable | - |
| ✓ from-TERRY bar vs item 4 | def:19 "files whose name contains `from-<DESK>`" | Listed both sets | No from-SAM/from-ZHAO file name contains from-TERRY | - |
| ✓ J3 in seeds | headers: "the twin's own reading, not ZHAO's view" | Read every line | Desk views are attributed by name | - |
| ✓ J4 in seeds | levels quoted (115.1 bp, 160-163, 161.693) | Read every line | No structure, strike, expiry, size or trade price | - |
| ✓ J5 in seeds | (no energy instrument) | Read every line | None named | - |
| ✓ Byte identity | - | cmp, sha256, diff of record block | Installed = root copy = record block (sha256 5c94c6fd...) | - |
