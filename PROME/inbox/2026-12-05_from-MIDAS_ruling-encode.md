# MIDAS -> PROME: ruling encode, WQ-854 B and WQ-839 A (DOCKET L1481)

**Written:** 2026-12-05 23:44 ET (`date` 23:44:12). Session midas-e705, Claude Code, Opus 5.5, spawned by PROME 6b63fab7 / context e7058fbf (laptop). Desk commit `d696438582`. Not pushed (PROME pushes).

**Boot reads (bounded reader `PROME/tools/boot_read.py`, each carried to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/MIDAS/CLAUDE.md` 5 pages. Desk boot: SCRATCH, STATUS, OPEN_ITEMS read; `boot.py` rc 1 (REVIEW on the metals-watch leg: known HG/PL/PA pointer flags plus the 12/04 map-review note; COT legs current, as-of 12/01); corrections check rc 0.

**Will's word verified** at `PROME/WILL_QUEUE.md` § RECENTLY DONE rows 854 (RULED B) and 839 (RULED A): Will in PROME's chat 2026-12-05 23:29 ET, verbatim *"I approve all those recs for those decisions"*. Both rows quote the approved option as the packet does.

## 1. What I encoded

| Ruling | Where | Encoded wording (quoted) |
|---|---|---|
| WQ-854 B | `AGENTS/MIDAS/THESIS.md` line 35 (§ Standing rules), after the WQ-768 B sentence; header line 3 | "While the flip's own condition holds (a close below US$4050 on the flip's contract and vendor pair with DFII10≥2.40), M1 is 2 even if that escalation passes: the $4,050 rule governs while its condition holds, a pass below the line leaves the score at 2, and WQ-763 B and WQ-768 B both stay in force (WQ-854 B, ruled by Will 2026-12-05 23:29 ET)." |
| WQ-854 B | `AGENTS/MIDAS/STATUS.md` line 19 (§ Current state, rule 3) | "**Combination (WQ-854 B, Will 2026-12-05 23:29 ET):** the $4,050 rule governs while its condition holds: while gold is under $4,050 (rule 1's close, contract and vendor pair) with the real 10Y at or above 2.40%, M1 is 2 even if this test passes. Rules 1 and 3 both stay in force. The 12/11 grade applies it on 12/11's data (not graded before then)." Also OPEN_ITEMS items 1 and 3; KB-MIDAS-320. |
| WQ-839 A | `AGENTS/MIDAS/THESIS.md` line 35, replacing "The gold/silver ratio pair is not settled (DOCKET L1303)." | "The gold/silver ratio reads both legs on the March contracts (GCH27.CMX and SIH27.CMX from 2026-12-05), rolled whenever silver's busiest month rolls; it is read after the close only (March gold is thin intraday), the 85, 90 and 95 lines are unchanged, and February gold stays the contract for the US$4050 rule under WQ-769 A (WQ-839 A, ruled by Will 2026-12-05 23:29 ET; `metals_watch.py` GSR_PAIR)." |
| WQ-839 A | `AGENTS/MIDAS/STATUS.md` line 23 (new rule 7); OPEN_ITEMS item 2; KB-MIDAS-321 | Same content as the THESIS line. |
| WQ-839 A (instrument) | `AGENTS/MIDAS/metals_watch.py` line 138 `GSR_PAIR = {"GC=F": "GCH27.CMX", "SI=F": "SIH27.CMX"}`; line 266 `read_gsr_snapshot()`; the GSR block in `main()` | The ratio now reads its own pair through the existing named-contract guards: the prior settled vendor row only (never the newest row, so never intraday), freshness of 7 days or less, volume above zero, month not passed, same date and same delivery month (otherwise not graded, rc 2). The front-month map's December GC/SI rows no longer feed the ratio. Tests: 3 added and 2 re-pointed in `test_metals_watch_inputs.py`; desk suite 56 passed. Live run 12/05: "GOLD/SILVER RATIO: 81.61 [2026-12-03] GCH27.CMX/SIH27.CMX ... benign" (the 12/04 row is the newest row on a Saturday, so it is excluded by design). |

## 2. What the encode changes in the current read

- **No score moved.** M1 2, M2 4, I1 1, I2 4 = 11/20 (12/04 closes).
- **M1:** today the score is 2 under every reading. On the 12/04 vendor bar (MIRROR, not a settle) GCG27 was $3,783.30, 6.6% under $4,050, with the PRIMARY Treasury real 10Y at 2.90%. So under WQ-854 B a rail pass on 12/11 leaves M1 at 2 unless gold closes at or above $4,050 (or real falls under 2.40%) on that day. **No 12/11 grade was made tonight; that data is ahead.**
- **M2 ratio on the ruled pair:** 12/04 vendor closes via FORGE `fetch.py` (MIRROR): GCH27 $3,797.90 / SIH27 $46.12 = **82.35**. The December pair read 82.23 (GCZ26 $3,756.40 / SIZ26 $45.68). Both are benign, under the 85 line by 2.65 points. Band unchanged.
- NEXUS_BRIEF edited for the two changed waits and the GSR figure.

## 3. What I did NOT encode, and why (returned to PROME)

- **Whether a below-the-line pass carries forward.** Row 854 says the $4,050 rule governs *while its condition holds*. It does not say what happens if the rail passes while gold is under the line and gold later closes at or above $4,050 (or real falls under 2.40%). Does the earlier pass then release the latch to 4, or is a fresh three-week pass needed? Either answer would set a consequence the row does not state, so I encoded neither. It cannot arise before a pass below the line, so 12/11 itself is not affected. The question is recorded at OPEN_ITEMS item 3 and STATUS rule 6. PROME decides whether it becomes a WILL_QUEUE row.
- **The watch's GC/SI front-month rows were not rolled** (still GCZ26/SIZ26). They no longer bind the ratio, and the 12/04 rule-4 review already moved the $4,050 rule to GCG27 in the grade producers. Rolling the watch's display rows is ordinary map-review work for the next session, not part of this ruling.
- Charter `AGENTS/MIDAS/CLAUDE.md` line 139 lists the gold rulings through 771 A and points to STATUS/THESIS for the text. I did not edit it tonight. Adding 854 B there is a pointer edit (class C4) for a later session.

## 4. DOCKET rows

- **L1481 (this encode):** both rulings are encoded at the owner files above, ready for PROME's verification.
- **L1303 (the earlier ratio row):** its pair question is **resolved** by WQ-839 A, encoded in `d696438582`. It should not simply be closed, though. Its later appends carry the 12/11 wake: the rail 11/20 → 12/11, COT as-of 12/08, and now applying WQ-854 B to the score. L1481 is only an encode row. So either keep L1303 PENDING, reworded to that 12/11 wake, or close it as resolved and register a successor 12/11 row for MIDAS.

## 5. Inbox

Census before: top-level 2 · WALTER/ 0. After: top-level 0 · WALTER/ 0 (`PROME/tools/inbox_census.py MIDAS`). Both packets were filed with `git mv`:
- The ruling packet: encoded as above.
- PROME's 12/05 22:16 ET Treasury-link correction: **NO-OP**. Every desk capture that uses the old `daily-treasury-rates.csv/2026/all?type=` form is dated 11/27 or earlier. The post-12/01 bundles carry current-month par files whose newest row matches the date read (12/04 is present in the 12/05 bundle). No figure recorded since 12/01 came from the old form (KB-MIDAS-322).

## 6. Anything found wrong

- Row 839 quotes "82.68 on the March pair at 15:34 ET 12/04 (vendor, intraday)". The 12/04 vendor close for the same pair is **82.35**. The row labels the intraday figure correctly, but the close is the figure of record. This is the after-close-only caveat in practice.
- Row 839's pair statistics (20 closes, +0.005 average, 0.11 largest) are the 12/04 figures. MIDAS's 21-close update (KB-316) read +0.009 average and 0.115 largest. Same conclusion, and it does not affect the ruling.
- The 854 packet's action line says "grade 12/11 on it", while the launch message says not tonight. These are consistent: no grade was made.
- **Trade handoff:** no packet to TERRY. A ruling encode that moves no score is not a material finding, and a gold score is not a trade signal.

```
STATUS: ✅ DONE
CHANGED: AGENTS/MIDAS/{THESIS,STATUS,OPEN_ITEMS,SCRATCH,NEXUS_BRIEF}.md, metals_watch.py (GSR_PAIR), test_metals_watch_inputs.py, workbook/KB.tsv (KB-320..322) + views; inbox 2 -> processed. Desk commit d696438582.
RESULT: WQ-854 B encoded (THESIS L35, STATUS rule 3): under $4,050 with real >= 2.40, M1 = 2 even on a rail pass. WQ-839 A encoded (THESIS L35, STATUS rule 7, metals_watch GSR_PAIR GCH27/SIH27): GSR 82.35 on 12/04 March pair, benign. No score moved (11/20).
GAPS: Not encoded: whether a below-the-line rail pass still releases the latch once gold is later >= $4,050 (row silent). Watch GC/SI display rows still December (next map review). No 12/11 grade (data ahead).
WILL_NEEDS: None now; PROME decides whether the carry-forward question in GAPS becomes a WILL_QUEUE row (it cannot bind before a pass below the line).
FOLLOW-UP: L1481 ready for PROME verification. L1303's pair question is resolved; keep the row as the 12/11 wake (rail, COT 12/08, WQ-854 B applied) or register a successor.
```
