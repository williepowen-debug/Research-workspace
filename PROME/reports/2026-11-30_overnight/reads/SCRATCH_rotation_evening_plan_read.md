COLDREADER · SCRATCH_candidate.md (plan read; candidate for PROME/SCRATCH.md) · 22796 B (measure.py) · 60 claims
SCORE: 46/60 ✅ · 7 ⚠️ · 7 ❌
(Read 2026-11-30 about 19:19 ET. "cand" = candidate line; "D:Ln" = physical line of PROME/DOCKET.tsv. #1-#5 sit on lines the rotation carries unchanged.)

## ❌
❌ 1 NEXUS wake date — cand 31: "next weekly wake 11/24 (D:L554)". Contradicts cand 11: "Tuesday 12/01 ... NEXUS weekly (D:L554)" and D:L554: "PENDING — next weekly wake 2026-12-01 (+7d under this row). November 24 wake RESOLVED".
❌ 2 CORAL successor date — cand 16: "CORAL's flood rows are D:L1204 (RESOLVED 11/23) and its successor dated 11/30." D:L1244, the successor: date cell "2026-12-05", "CORAL WAKE — FLORIDA FLOOD FOLLOW-UP (successor of D:L1204; ...)"; ran 11/29 on Will's word.
❌ 3 WQ-717 row dates — cand 17: "Both are DOCKET rows dated 2026-11-24 that cite row 717." D:L1193: "2026-12-02 ... RE-DATED 2026-11-27 → 2026-12-02"; D:L1194: "2026-12-04 ... RE-DATED from 2026-11-24".
❌ 4 News-collector check date — cand 14: "the one-week check on 2026-11-24 (D:L1164) carries the housing search". D:L1164: date cell "2026-12-02", "PENDING · RE-DATED from 2026-11-24 ... not done on its date".
❌ 5 RESOLVED rows cited as open — (a) cand 22: "PROME's own dated rows: the megacap-label stale-item cut (D:L1135)"; D:L1135: "RESOLVED 2026-11-19 09:3x ET ... DECIDED (b) ... NO collector code change". (b) cand 29: "only the exact EagleBank bridge remains UNKNOWN under D:L1119, review 11/16"; D:L1119: "RESOLVED 2026-11-16 10:17 ET ... CLOSED by DEWEY as unresolvable from public sources, the UNKNOWN CARRIED". (c) cand 13: "Owed by PROME, carried by their rows: WATT's answer ... (D:L1168, D:L1172)"; D:L1172: "RESOLVED 2026-11-19 10:59 ET ... WATT delivered" (L1168 is PENDING). (d) cand 12: "the 11/17 audit rows D:L1188 to L1191 ... are carried by those DOCKET rows"; D:L1188 "RESOLVED 2026-11-20 13:31 ET", D:L1190 "RESOLVED 2026-11-19 10:56 ET" (L1189, L1191 PENDING).
❌ 6 WALTER receipt row — cand 32: "its answer, or its absence, is the WALTER receipt row of 2026-11-30 in `state/ORCH_LOG.tsv`" (cand 44 relies on it). awk on ORCH_LOG for 11/30 WALTER returns ONE row, file line 3337, touch "1-SPAWN", delivery "IN-FLIGHT". No receipt row at read time; walter-64 (pid 39158) still running. INSTALL PRECONDITION: append the row before the page is committed.
❌ 7 ARGUS row of this closeout — cand 44: "the ARGUS row of this closeout in `state/ORCH_LOG.tsv` (the earlier ARGUS row of the same date is the 02:07 ET audit of the laptop session)". awk returns ONE ARGUS row dated 11/30, line 3336, "10-ARGUS-END-OF-DAY", whose text is the earlier audit ("deferred at the 19:43 ET machine-switch closeout and two restart checkpoints"). This closeout's row does not exist at read time. Same precondition.

## ⚠️
⚠️ 8 Yen funding question — cand 24: "The yen clause that stood here is spent (the ministry's total was zero, D:L1277 RESOLVED 11/30)". Removed text (archive Block 11) also said "how Japan would fund an intervention is OPEN with SAM, BOND and LIQUID". AGENTS/LIQUID/STATUS.md line 14: "Japan intervention funding ... question OPEN" (as of its 11/27 read); D:L1302 carries "the Japan-intervention legs". It has a home, but the page calls the clause spent and points to neither. A stranger would think the question closed.
⚠️ 9 Flood re-read of 11/29 — removed This-session bullet (Block 8): "one independent read and one correction pass (unreviewed)". cand 44 "Reads that do not reset" drops it. D:L1332 row text names REREAD_2026-11-29.md "unreviewed", but its latest "STILL OWED on this row" list omits it. Preserved, easy to lose.
⚠️ 10 Next list completeness — D:L919 (PROME's own, dated 2026-12-01, charter read-cap entry, PENDING) is absent from cand 11; so are PROME rows D:L1164, L1168, L1196 dated 12/02 (L1164/L1168 appear only in older carried items, one with a stale date). A reader may rely on the Calendar (cand 10 points there; I did not verify these rows are in it).
⚠️ 11 Item 0 — cand 20: "bring results at the already-scheduled follow-ups (D:L1162, L1163 on 11/18; D:L1164 on 11/24)". L1162 and L1163 are RESOLVED, L1164 moved to 12/02. It is a quoted standing instruction, so not graded ❌; page does not say two are spent.
⚠️ 12 "loop row for WQ-776 to 782 (D:L1335)" — cand 11. The row's headline says "WQ-776, 777, 778"; 779-782 are only in appended notes (items 4, 5 seen). A stranger reading the row head would think 779/781/782 unlooped.
⚠️ 13 Preservation claim — cand 6 "Eleven lines moved out verbatim" is true, but the old Links line (page line 59, 46th-plan pointer) changed and is not archived; cand 6 discloses it as a rewrite. git holds it.
⚠️ 14 Archive "Reads and declared residue" says "Plan read: not yet run. Result read: not yet run." and cand 44 points there for this rotation's read count. Fill before install/commit, else the pointer reports a stale count.

## ✅ (46)
15-25 Archive Blocks 1-11: each byte-identical to exactly one line of the page now (lines 3,4,7,12,13,25,34,46,5,6,26) and of c66128ea79; all 11 crc32 recompute equal. Old commit vs page differ only at line 38 (generated block), as the archive header says.
26-32 "§ Block N" pointers all land: cand 4 (Block 2 = previous session, Block 1 = open Session line) · cand 5 (9, 10) · cand 6 (1-11) · cand 11 (5 = 11/26 and morning conduct; 4 and 5 = the two Next bullets) · cand 23 (6) · cand 24 (11), cand 32 (7), cand 44 (8).
33 Older archive pointers: 11-29 Block 23; 11-30 Blocks 13-16; 11-23 Block 5; 11-27 Block 5 item (9) conduct.
34 WQ open: 786, 785, 784, 773, 728, 695, 687 all in WILL_QUEUE § OPEN; generated line says 7.
35 WQ-786 "B stands if he has not answered when the loan prices" matches the row.
36 WQ-615/717/718/730/776-783 used as ruled or closed, none cited as open.
37-46 Tuesday rows match owner, date and subject: D:L1257; L1080; L944; L1305/L1301/L1344; L986/L988/L1288; L1275; L554 (cand 11); L1320; L1314.
47-53 PROME rows match: L1332; L1237; L1243 (CREED, HOMER open); L1127; L1323/L1319; L1330/L1331/L1328/L1306/L1307/L1333; L1324/L1289/L1338/L1327/L784.
54 L490 / L1128 / L1204 / L1277 where labelled RESOLVED are RESOLVED.
55 LIQUID inbox holds RED's 11/30 counter-case packet; L1257 owes the full 11/30 trade file check.
56 HEARTBEAT 47th: installed 18:10 ET, plan and result reads, no later edit (plan § Reads).
57 TERRY answered the same evening (L1344 note 19:06 ET; commit c66128ea79).
58 Eleven RECEIPT-LINK-REPAIR rows (grep -c = 11).
59 PROME pid 824, walter-64 pid 39158, terry-44 pid 60047 present in the process list.
60 Memory note memory/2026-11-30.md has § Daytime, desktop and § End of day.

## Item 5 follow-through (chosen: removed Block 5/8/11 owed items)
LABOR WQ-764 encode (Block 5) → D:L1326 RESOLVED 11/29, correctly dropped. MARCO-DR-2 to 5 → run 11/30, row D:L1337. sweep.py decision and four refusal reports → D:L1237. RED's two wordings → settled (L1243 note). Flood re-read unreviewed → #9. Yen funding → #8. Nothing found with NO home anywhere; #8 and #9 are weakly carried.

POINTERS: file paths tested 27/27 resolve (the 30b archive counted via the scratchpad file); archive §Block pointers all resolve; ledger-row pointers dead at read time: 2 (WALTER receipt row, this closeout's ARGUS row).
ONE-LINE VERDICT: Largely yes for the top of § Next (Tuesday order and open WILL_QUEUE items check out and the rotation is byte-faithful), but not off this file alone: carried lines give stale dates and cite RESOLVED rows as open (#1-#5), and two receipt rows it points to (#6, #7) must exist before it is committed.
