COLDREADER · PROME/SCRATCH.md · 22833 B · 62 claims
SCORE: 43/62 ✅ · 17 ⚠️ · 2 ❌
❌ 1 L17 'tell WALTER: ... the day's due desks (§ B); watch for ... the St. Johns crest 11/20' — L17 "**At the weekday boot, tell WALTER:** card the 08:30 ET releases promptly; plan a FULL closeout (two light ones in a row); the day's due desks (§ B); watch for a Fermi filing, a Florida fee-ban or flood declaration, the St. Johns crest 11/20." vs `grep '§ B' PROME/SCRATCH.md` = L17 only, and the page has no B bullet or heading (letters present: C, D, E, F, J, K, G). Pointer dead. The same live instruction asks for a watch on a past event: DOCKET L1204 "the St. Johns near Cocoa passed its flood of record 11/19", state "RESOLVED — 2026-11-23". Stranger needs: Tuesday's WALTER brief, or this sentence retired.
❌ 2 L14 'WQ-701 B (D row 2026-11-24)' — L14 "WQ-701 B (D row 2026-11-24)" vs DOCKET L1167 ("PROME — CLOSE THE PROPOSAL LOOP on WQ-701") date cell "2026-12-02" and "RE-DATED from 2026-11-24 at 2026-11-25 12:52 ET by prome-77: not done on its date"; no row dated 2026-11-24 mentions WQ-701. Its state cell also says item (3) was "DROPPED by Will" (WQ-748 B). Stranger needs: D:L1167, 12/02.
⚠️ 3 L3 'every in-process agent of the day returned and was stopped' / 'delivery receipt is the closeout commit': at read time this reader is still running (orch_closeout lists coldreader/nowrot-result ASKED_WORKING), ARGUS has not run, no closeout commit exists. Forward statement written as done.
⚠️ 4 L32 / L44 WALTER receipt row: ORCH_LOG holds only the 11/30 WALTER 1-SPAWN (ASKED_WORKING) at read time. The page's conditional covers it; append before commit if the answer has arrived.
⚠️ 5 L44 'a second ARGUS row dated 2026-11-30 records it': only the 02:07 ET row exists at read time. Conditional, covered by 'no second row means it did not run'.
⚠️ 6 L6 (self-describing) the list of rewritten lines omits others the diff against c66128ea79 shows changed (items C, D partly named, E, J, K, DEWEY, NEXUS).
⚠️ 7 L11 WQ-786 default is stated; WQ-785's default ('If no answer by Thu 12/03 17:00 ET, C applies by default', WILL_QUEUE 785) is not.
⚠️ 8 L12 'C, H and item 1': no H or item 1 elsewhere on the page.
⚠️ 9 L12-L24 labels run C, D, E, F, J, K, G, then 0, 5, 6, 7, 8 under 'Next, in order'; a stranger cannot tell the order or what is still live.
⚠️ 10 L14 'D row 2026-11-24' aside, 'next broker capture', 'the calendar registry NOT YET', '2-day window question' are undefined here.
⚠️ 11 L16 'Both questions it had out ... are in its inbox': both packets are in AGENTS/CORAL/inbox/processed/ (consumed); reads as unread.
⚠️ 12 L17 'built by DAEDALUS ..., reviewed by PROME' reads as plan; L28 says the review is DONE 11/25 and L1193 shows what remains.
⚠️ 13 L20 'D:L1162, L1163 on 11/18; D:L1164 on 11/24' vs L14 'D:L1164, re-dated to 12/02'; L1162/L1163 are RESOLVED. Historic wording of Will's instruction, not marked as such (declared in the plan-read residue).
⚠️ 14 L21 'ORACLE still re-reads Iran' and '(C4)': no row, date or definition.
⚠️ 15 L29 DEWEY 'offers Will a United Fidelity county-record borrower search': offer predates the 11/27 closure; undated, so cannot tell if still live.
⚠️ 16 L24 / L22 pointers mix bases (memory/... is repo-root; reports/... is PROME-relative).
⚠️ 17 L44 'gate069_legs.py --since 2 of 3, the last after its repair (D:L1302)': L1302 carries the owed repair and further read; the '2 of 3' count is written on D:L1332, not L1302.
⚠️ 18 L44 'UF write-up ... two fixes after that read UNREVIEWED' / flood synthesis 'one read': readable, but no pointer to either ledger on the line.
⚠️ 19 L11 / L49 / L53 shorthand ('do 3', 'the Merchants lead', MC4, I-prime fires, N-able lead, C9) cannot be resolved from the page.
POINTERS: 123/125 resolve (files, 52 DOCKET lines, 21 archive blocks, STATUS sections, 7 open WQ rows); dead: L17 '§ B'; L14 'D row 2026-11-24'
ONE-LINE VERDICT: Mostly yes. The Tuesday bullet (L11), open decisions and linked rows check out; a cold reader would go wrong only in the older carried items: L17's WALTER briefing points at a missing § B and a past crest, and L14 gives a superseded row date.

✅ list:
✅ 20 L3 context id, host, model; closeout called 19:03, line written 19:16
✅ 21 L3 pids 824 / 39158 / 60047 exist on this host
✅ 22 L4 previous and earlier header in 30b Block 2 and Block 1
✅ 23 L5 two pointer lines in 30b Block 9 and 10
✅ 24 L6 eleven lines in 30b Block 1-11
✅ 25 L7 WQ-658 A rebuild; replaced page path resolves
✅ 26 L11 Tuesday LIQUID / ISHM / LABOR rows and dates (D:L1257, L1080, L944); RED packet in LIQUID inbox
✅ 27 L11 HENRY, REGINALD, TERRY rows (D:L1305, L1301, L1344)
✅ 28 L11 MARCO, CARL, NEXUS, OSPREY rows (L986, L988, L1288, L1275, L554, L1320)
✅ 29 L11 CREED on publication, WQ-777 A (D:L1314)
✅ 30 L11 VULCAN loan grade, commitments 12/03 17:00 (CATALYSTS row); loop row D:L1335 carries WQ-776 to 782
✅ 31 L11 WQ-786: B stands if unanswered when the loan prices
✅ 32 L11 TERRY's written correction (D:L1344 note)
✅ 33 L11 PROME's registered rows and dates (L1332, 1237, 1243, 1127, 1323, 1319, 1330, 1331, 784, 1333, 1328, 1306, 1307, 1324)
✅ 34 L11 HOMER restatement before 2027-02-20 (L1289); H-2A 12/30 (L1338); WAL 12/08 (L1327)
✅ 35 L11 prior bullets in 30b Block 4 and 5; 11/27 Block 5
✅ 36 L12 carried rows L1189, L1191, L1164
✅ 37 L13 L1168 / L1172 RESOLVED / L1179; 11-30 Block 13
✅ 38 L16 D:L784 re-dated 12/04; L1204 RESOLVED; L1244 dated 12/05; 11-23 Block 5
✅ 39 L17 two items; D:L1193 12/02, D:L1194 12/04; row 718 closed 11/29
✅ 40 L18 Nvidia card dead, D:L1128 RESOLVED
✅ 41 L22 D:L1127; SYNTHESIS bannered SUPERSEDED by WRITEUP
✅ 42 L23 HEARTBEAT 47th base installed 18:10; two reads; no later edit; plan record
✅ 43 L23 next-base notes (card line, Florida 12,872 of 48,107, RED search summaries)
✅ 44 L24 yen: L1277 RESOLVED, funding open on L1302
✅ 45 L24 residue homes resolve; WQ-615 words; 30b Block 11
✅ 46 L27 WQ-730 retired 11/23
✅ 47 L28 DAEDALUS: L1196, L490 RESOLVED, L1189, L1193 review done, L1294
✅ 48 L29 EagleBank UNKNOWN carried, L1119 RESOLVED 11/16
✅ 49 L31 NEXUS next wake 12/01
✅ 50 L32 WALTER collectors 09:45 / 10:39 (matches daily note); D:L1333
✅ 51 L36 seven open rows and dated needed-by values (786, 785, 784)
✅ 52 L41 broker capture 11/18; FORGE vintage; position_management.tsv FROZEN; L1200, L1090; WQ-548 declined
✅ 53 L44 TERRY correction commit c66128ea79
✅ 54 L44 eleven malformed receipts answered by RECEIPT-LINK-REPAIR rows
✅ 55 L44 C9 one of two (WQ-783); daily note section exists
✅ 56 L44 launches on Will's words match the daily note
✅ 57 L44 HEARTBEAT 2 of 2; swap grader 3 of 3 accepted with residue
✅ 58 L45 MARCO WQ-678 edit open, WILL_QUEUE 773; 11-30 Block 15
✅ 59 L46 commit_check.py, boot_read.py, GIT_COORDINATION resolve
✅ 60 L50 offered-not-opened items (self-contained)
✅ 61 L54 STATUS Restrictions and Quartr memory resolve
✅ 62 L57 links resolve

Not tested: block byte-identity/crc32 (the plan read reports it); USER.md wording; line contents of broker/FORGE detail.
SCORE: 43/62 · ⚠️ 17 · ❌ 2
