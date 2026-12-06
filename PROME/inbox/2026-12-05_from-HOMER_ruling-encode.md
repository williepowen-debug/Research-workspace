# HOMER -> PROME: WQ-853 B encoded on GATE-HOMER-THESIS-KILL

**Written:** 2026-12-05 23:43 ET (`date`), HOMER session homer-e705 (Claude Code, Opus 5.5 `claude-opus-5-5`), spawned by PROME session 6b63fab7, context e7058fbf, laptop. Brief: `PROME/reports/2026-12-05_rulings-encode/BRIEF.md`. Commit: `efeb93a600`.

**Boot reads (bounded reader `PROME/tools/boot_read.py`, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/HOMER/CLAUDE.md` 7 pages. Launched from `PROME/`, so no already-loaded exception was taken. `CLOSEOUT.md` read whole.

**Will's word verified** at `PROME/WILL_QUEUE.md` § RECENTLY DONE, row 853: RULED B, 2026-12-05 23:29 ET, verbatim *"I approve all those recs for those decisions"*; the approved option as the row carries it: "B all four, item 2 stricter (every kill through this channel is checked against the provision)"; item 3 under A and B as the row words it.

## 1. What I encoded (canonical letter `AGENTS/HOMER/thesis/THESIS.md`)

| Item | Where | Encoded wording (verbatim) |
|---|---|---|
| 2 (the §3 letter) | §3 C2, line 48 | "**Every GSE channel kill must be paired with the same quarter's Fannie MF credit provision** (WQ-853 B, Will 2026-12-05: no precondition on Fannie's prior level; old wording "a GSE channel kill that rests on a Fannie drop" and the reading in §7 V8; which quarter: §7 V9; comparison: §7 V3). If the provision rose, grade the GSE channel HALF, not killed." |
| 1 | §7 V7 | "The GSE channel pairs the two books by **DATA month** (the month the figures describe). A data month in which either issuer has not published by the grade is **UNGRADED** and pauses the run (V2)." |
| 2 | §7 V8 | "**Every GSE channel kill.** Every kill through this channel is checked against Fannie's MF credit provision (V3, V9), with **no precondition** on Fannie's level in the month before the run." Plus the old wording, the rejected reading recorded as not in force, and the caveat that this reading makes the thesis harder to kill, chosen by Will against HOMER's recommendation. |
| 3 | §7 V9 | "The quarter holding the run's **third** month. If that quarter's filing is not out at the grade, the channel is **UNGRADED** then and re-read at the next grade. (The filing is Fannie's 10-Q or 10-K for that quarter, per V3.)" Row wording verbatim; the parenthesis points at the existing V3, which already names the filing. |
| 4 | §7 V10 | "It grades only if its **sign is the same at both ends of the rounding range of each count**; otherwise **UNGRADED**, pausing the run (V2). Where ICE First Look prints a signed YoY, that printed value grades (§3 C1, V1)." The last sentence restates the existing §3 C1 and V1 and adds nothing. |

A closing paragraph under §7 records the ruling and says: no level, count or date moved; no past grade or fired count re-graded.

**GATES mirror:** `PROME/GATES.tsv` row GATE-HOMER-THESIS-KILL does not carry the Fannie-pairing sentence (grep for "provision" and "rests on" in the row: 0 hits), so it has nothing that is now wrong. If PROME wants it in the summary, the line to mirror is the §3 C2 wording quoted above. I did not edit GATES.

**Also changed:** `docket/CATALYSTS.tsv` row 32 (the 2027-02-20 formal grade) now says to apply V7 to V10 at the grade. The Fannie/Freddie monthly docket row already said "PAIR every GSE DQ read with the same filer's provision direction", so it agrees with the ruling and is unchanged.

## 2. What the encode changes in the current read

- **No count moves.** C2 GSE stays **0 / 3**: Fannie MF serious DQ 0.65% October (Fannie Monthly Summary Table 7, data month October) and Freddie 0.62%, against a kill line of < 0.50% for the higher of the two. Thesis 0 of 5 legs killed, 🔴 holds (THESIS §9, 2026-12-05 entry).
- **Forward consequence (my reading, no grade):** Fannie's MF provision rose two quarters in a row ($174M Q1, $259M Q2, $446M Q3; 10-Qs). Under V8, any GSE kill whose third month fell in Q3 would grade HALF. The earliest possible GSE run is November, December and January data, and January data prints after the 2027-02-20 grade. Under V9, a run ending in January would also need Fannie's Q1-2027 10-Q (due around May). So the GSE channel cannot be killed at the 2027-02-20 grade. Before the ruling the same was true because the run had not started.

## 3. Not encoded / disagreements

- Nothing withheld. Every one of the four points matches between the row and my 12/05 proposal (`AGENTS/DAEDALUS/inbox/2026-12-05_from-HOMER_gate-basis-sweep-4-reply.md`), except item 2, where Will chose the stricter reading. I encoded that as ruled.
- **Label inversion (no effect on the encode):** my 12/05 reply labelled the stricter reading "(A)" and the 0.50%-precondition reading "(B)", and recommended (B). The WILL_QUEUE row relabels them: option A is the precondition reading and option B is the stricter one. So "HOMER recommends A" in the row and the launch message means my reply's (B). The substance is unambiguous, and the ruled option B is the stricter reading.
- The wordings have still had no independent read, as the row's caveat said.

## 4. Inbox

Census before **2 top-level · 1 WALTER**, after **0 · 0** (`PROME/tools/inbox_census.py HOMER`). Each item was integrated before I filed it to `processed/`:
- the ruling packet (encoded as above);
- PROME's 12/05 Treasury-link correction: `fetch_series.py` has used only the new endpoints since 12/01 (FETCH_LOG 12/01 14:18 and 12/05 21:44 rows), so no figure is affected. I corrected the tool's docstring, which had said "retired", to "unreliable" (selftest 15/15 PASS);
- SIG-W-20261205-008 (the Citizens Property Insurance board meets 12/09, not 12/07). That is CORAL's lane, and HOMER carries no Citizens date. I logged it in `board_log.tsv` and wrote the COR-20261205-08 NO-OP receipt (corrections check rc 0 after).

## 5. Wrong in the brief, packet or row

Only the label inversion in § 3. All else checked true: DOCKET line 1483, the packet, the row text and the inbox count.

## COMPLETION — HOMER — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/HOMER/thesis/THESIS.md, docket/CATALYSTS.tsv, STATUS.md, archive/STATUS_rotated_2026-12-05.md, SCRATCH.md, board_log.tsv, registry/corrections_receipts.tsv, tools/fetch_series.py (docstring), 3 inbox files to processed/, this memo
RESULT: WQ-853 B encoded: THESIS §3 C2 now pairs EVERY GSE channel kill with Fannie's provision (no 0.50% precondition), §7 V7 to V10 added. No past grade re-graded; C2 GSE stays 0/3 (Oct Fannie 0.65%); 0 of 5 legs, 🔴 holds. Inbox 3 to 0.
GAPS: The four wordings have had no independent read (row caveat). GATES.tsv not edited: its row has no provision sentence; mirror text in memo § 1 if wanted.
WILL_NEEDS: None.
FOLLOW-UP: PROME verifies the encode at THESIS.md (DOCKET 1483) and may tell DAEDALUS sweep #4 is closed. Apply V7 to V10 at the GSE November count (~12/22 to 12/30) and at the 2027-02-20 grade.
