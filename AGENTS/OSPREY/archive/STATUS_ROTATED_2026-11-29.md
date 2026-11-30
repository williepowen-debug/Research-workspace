# OSPREY STATUS rotation 2026-11-29 (osprey-1129 fix-now) — VERBATIM, read-cap rotation

From `STATUS.md` § Current sourced aggregates and limits: the 11/11 and 11/6 PM/AM (+10/29) feed/sweep lines, moved verbatim. crc32 of the moved block (the two lines, each newline-terminated): 1209214559.

- **Feed / sweep (11/11):** `strike_feed.py` 25 rows, NONE 20, NOT_READ 2 (Palaemon read by hand; **Ukrinform 503 = NOT READ**), MATCHED 3; all dispositioned. Palaemon 2–9 Nov read: no counted Black Sea, Azov or Baltic item. +1 row (Ust-Luga). **Mark 11/2 → 11/9 BOUNDED;** 11/10–11 news-only. KB-281.
- **Feed / sweep (11/6 PM):** re-run 22 rows, NONE 18, NOT_READ 1, MATCHED 2 (both Afipsky, correct); +0 rows; **mark 11/2 BOUNDED**. **Feed / sweep (11/6 AM):** `strike_feed.py` 11/6: 27 rows, all dispositioned; Palaemon 26 Oct–2 Nov read; **mark 11/2 BOUNDED**; 11/3–11/6 news-only; 11/2 NONE rows skipped; FIRMS no tool; Bloomberg and ISW 403. **Prior (10/29):** `strike_feed.py` run 10/29: 28 rows, NONE 26, MATCHED 0, NOT_READ 0; **all 28 dispositioned in the feed file** (git-ignored; MATCHES committed). Palaemon 19–25 Oct read. Name-free EN/RU refinery, depot, port and pipeline queries 10/19→10/29. **Mark 10/25 (BOUNDED);** 10/26–10/29 not certified (Palaemon 26 Oct–1 Nov unpublished). FIRMS not checked (no tool on this host). Bloomberg 403.

## Part 2 — 2026-11-29 PM (osprey-1129b, Sunday-night drain) — VERBATIM, read-cap rotation

From `STATUS.md`: the 11/19 and 11/18 feed/sweep lines (§ Current sourced aggregates), the 11/29 fix-now item 4 (DAEDALUS Changelist B, closed) and thirteen CLOSED ✅ dated OWED rows. Census: every row closed by name before the move; nothing open moved. crc32 of the moved block (the 16 lines, each newline-terminated): 1131335294.

- **Feed / sweep (11/19):** `strike_feed.py` 46 rows (NONE 44, NOT_READ 1 = Palaemon, 9–15 Nov already read; MATCHED 1, correct: Nizhnekamsk); all 46 dispositioned. Name-free EN/RU port, terminal and tanker queries 11/16–19: none in geography. +1 row (Kaleykino). **Mark stays 11/15 BOUNDED;** 11/16–19 maritime news-only (Palaemon 16–22 Nov unpublished). KB-301, KB-304.
- **Feed / sweep (11/18):** `strike_feed.py` 44 rows (NONE 41, NOT_READ 1 = Palaemon, read by hand; MATCHED 2; ⚠️ corrected 11/29: the committed `MATCHES_2026-11-18.tsv` holds Volgograd (true) and Finland warship → Ust-Luga (FALSE), not the Afipsky pair this line named; a same-day re-run overwrites the file, so which run the Afipsky note described is UNKNOWN); all 44 dispositioned. Palaemon 9–15 Nov read. Name-free EN/RU port queries 11/15–17. +7 rows. **Mark 11/9 → 11/15 BOUNDED;** 11/16–18 news-only. KB-294.
4. **DAEDALUS WQ-678 Changelist B:** applied E-OS1, 2, 4, 5 (first sentence), 8, 9 (pointer and stale-text fixes in CLAUDE.md); declined E-OS3 (both instruments valid), E-OS6 and E-OS11 (large provenance moves out of EXIT RULES: not a fix-now edit), E-OS7 (quote no longer in the file), E-OS10 (route wording).
| **✅ 11/14** | **Sweep 11/10–11/14 DONE (KB-287/289):** Omsk 11/11 + Volgograd 11/13 rowed; gap to Bloomberg's nine is now ONE, unexplained | Residual: read Bloomberg's list when reachable. |
| **✅ 11/29** | **DAEDALUS WQ-678 Changelist B:** 6 applied, 5 declined (ACTIVE 11/29 item 4) | Closed. |
| **✅ 11/6** | **WQ-470 → WQ-637 A ADOPTED (KB-270).** History: `domain/energy-strikes/WQ470_C3_LIMB2_QUALIFIER_OSPREY-SIDE_2026-10-29.md` §7–11. | Closed. |
| **✅ 11/27** | **C3 first grade under WQ-637: HAWK canvassed 11/26–27, limb 2 (c) NOT MEASURED; limb 1 none qualifying ⇒ C3 KILLED limb 1 only (KB-317)** | Closed. |
| **✅ 11/11** | **Bloomberg weekly print (3.63 to 11/8, KB-278) + Abu Dhabi outcome (no moratorium, KB-279)** | Read. Settlement-brake review 11/18. |
| **✅ 11/14** | **OWED-44 CLOSED: WQ-669 RULED A (Will 11/11 10:01 ET), the Ust-Luga 11/11 row counts for C2; encoded 11/14 (KB-282).** | Closed. |
| **✅ 11/18** | **+5d re-read: Ust-Luga 11/11: RUN, nothing found** → OWED-43 | Rolls into OWED-43. |
| **✅ 11/14** | **+5d re-read: Kirishi 11/9 RUN: no halt or unit report found; UNRESOLVED → OWED-43** (KB-289) | Rolls into OWED-43. |
| **✅ 11/18** | **+5d re-reads Omsk, Volgograd, Ust-Luga RUN: nothing new found, UNRESOLVED → OWED-43** (KB-298) | Rolls into OWED-43. |
| **✅ 11/27** | **+5d re-reads Ilsky/Afipsky 11/18, Salavat 11/17, Nizhnekamsk identity, Vitino date: RUN, nothing found** (searches return only earlier events) → OWED-43 | Rolls into OWED-43. |
| **✅ 11/18** | **OSP-07 RESOLVED CONFIRMED** (YANOS 11/3; KB-296) | Closed. |
| **✅ 11/20** | **OSP-08 RESOLVED FAILED** (Ust-Luga 11/11, WQ-669 A; KB-309) | Closed. |
| **✅ 11/6** | **+5d re-reads RUN, all three UNRESOLVED (KB-257):** Novokuibyshevsk all CDUs?, Ufa Novoil identity, Kstovo identity/halt | Rolls into OWED-43. |

## Part 3 — 2026-11-29 PM (osprey-1129b) — VERBATIM, read-cap rotation

From `STATUS.md` § ACTIVE — 11/27 REGISTERED WAKE: items 8, 9 and 10. crc32 of the moved block (the 3 lines, each newline-terminated): 1822522583.

8. **WQ-735 A done:** `strike_feed.py` now sends `research-bot/1.0`; run 11/27, all 7 sources answered, none refused.
9. **Packets 11/27:** HAWK (limb-1 count) · BRENT (C3 kill, runs; asked for the 4-wk print) · TERRY (tradeability read on the refining low) · ORACLE (diesel market: do not pin) · WALTER (owner returns).
10. **§12 falsification check (11/27):** C3 §1 kill FIRED (item 1). C1 1/30 from 11/26 · C2 16/30 (re-kill 12/11). §2 theater clock NOT running (C1, C2 live). §3 BRENT-owned legs not read. **§5 EXIT RULES re-read in full at boot 11/27** (next by 12/27).

## Part 4 — 2026-11-29 PM (osprey-1129b) — VERBATIM

From `STATUS.md` § ACTIVE — 11/29 FIX-NOW: item 3 (leads; Novoshakhtinsk date since resolved, KB-328). crc32 (1 line, newline-terminated): 3775933125.

3. **Leads, not rows:** Novoshakhtinsk claim (Bloomberg title 11/28), date RESOLVED 11/29 PM: 11/23 and 11/28 (KB-328). Novorossiysk 11/27 title NOT FOUND; war-risk '11/26' title = the 2025 repricing (KB-324, WARRISK attempt 11/29). Jet ban Resolution 1586, 1 Dec–31 Mar, at primary (KB-324).
