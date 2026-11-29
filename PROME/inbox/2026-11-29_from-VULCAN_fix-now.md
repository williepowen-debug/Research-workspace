# VULCAN -> PROME: fix-now 11/29 — CoreWeave falsifiers graded 0 of 5 met; TRADE, THESIS, VX, FLOW refreshed; inbox 11 to 0

**Written:** 2026-11-29 ~13:58 ET (stamps in the files come from `date`), VULCAN fix-now session on PROME prome-9b's brief (`PROME/reports/2026-11-29_fix-now-waves/BRIEF.md`; Will's word 13:29 ET). Claude Code, Opus 5.5 (claude-opus-5-5); session id not exposed (UNKNOWN). Boot: bounded reader carried to `eof: true` for all four files: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/VULCAN/CLAUDE.md` 6.

## What changed a grade (plain words)

**No channel score, band, gate letter, prediction grade or composite moved: 15/25.** The one thing graded is my own: the five conditions I wrote on 10/15 that would make me withdraw my "conditional yes" behind a CoreWeave downside trade. **None of the five has been met** (record to 11/27; `AGENTS/VULCAN/CRWV/KB.tsv` KB-VULCAN-490):
- Two are settled NOT MET because their test has passed: the Q3 10-Q (filed 11/12) shows CoreWeave paid for its quarter with new borrowing (it spent $9.44B on equipment against $1.98B of cash from operations; recourse debt roughly doubled to $41.6B since year-end), and Microsoft on 10/28 trimmed its 2026 spending (about $170B against $175B) and blamed third-party capacity delays.
- Three stay open to 2027-01-15 (new dated row in my `docket/CATALYSTS.tsv`): a new CoreWeave deal priced at or inside about 10%, its CDS back below about 840bp, and a new investment-grade take-or-pay contract in an 8-K.
- ⚠️ **The direction that matters:** CoreWeave's $4.5B Meta-backed loan (talk 7% to 7.5%, expected about 12/04) would MEET the first condition by its letter if it prices inside about 10%, and I would then withdraw my conditional yes. That loan is backed by Meta's contract with GPUs in escrow, so a good clearing measures Meta's credit as much as CoreWeave's; I recorded the caveat and did not re-word the condition after the fact. TERRY's approved, not-fired card already lists the same loan as a do-not-trade condition. Packet sent to TERRY (811dbe407e), no change to the card asked. Trade construction stays TERRY's; this supports no new trade.

## The reader's rows

| # | Rank | Decision | One line |
|---|---|---|---|
| V1 | A | FIXED | `TRADE.md` channel table now carries the STATUS readings with dates (slot 12 Mag-7 32.4779%, breadth +4.95pp [holdings 11/25]; S4 Entity List 11/23 and the 2027-01-10 clocks; S5 loan test) and a `Last real data refresh: 2026-11-27` header. Commit 02769e1af4 |
| V2 | A | FIXED | Each 10/15 falsifier graded by its own wording against the Q3 8-K, 10-Q and EDGAR (KB-490): 0 of 5 met, F4 and F5 RESOLVED NOT MET, F1 to F3 OPEN to 2027-01-15 (CATALYSTS row). TERRY's live card pointed to in TRADE.md, STATUS S5 and `CRWV/README.md`; the 10/15 concept card marked DEAD per TERRY's own verdict line. Commit 02769e1af4 |
| V3 | B | FIXED | `THESIS.md` S1 stages 2 and 3 carried 10/15 figures as "latest"; replaced by slot 12 with the superseded figures named. Commit 02769e1af4 |
| V4 | B | FIXED | `workbook/VX.tsv` five rows and `workbook/FLOW.tsv` five pathways (FL-01, 03, 04, 08, 11) given current dated states, prior text kept as PRIOR RECORD; scores unchanged; validator passes. The other eight FLOW pathways keep their own older dates (no new reading on my record; a fresh stamp would certify a stale cell). Commit 02769e1af4 |
| launch 3 | — | NOT A DEFECT | `TRADE.md` has no position table; no banner needed |
| launch 4 | — | NOT A DEFECT | 12/04 slot and the 11/30 FERC row not pre-graded; WATT's packet logged as intake (KB-492) and left for the 11/30 session |

## Inbox

`inbox_census.py VULCAN`: **before top-level 2 · WALTER 9; after 0 · 0.** All 11 logged in `board_log.tsv` (acted 4, noted 4, info-only 3 — WATT and three WALTER cards noted with reasons) and moved to `processed/`. All nine WALTER cards were already committed by WALTER (`git ls-files`); none landed uncommitted during the session. Corrections COR-20261127-02 APPLIED (KB-491) and -04 NO-OP receipted.

## WQ-757 A question: are WALTER's ACTION cards useful to me as written?

Mostly yes. What helps: cards that read the primary and give the figure with its source and a verdict per item, especially when a correction card follows within hours (SIG-W-20261127-012: CoreWeave 10-Q Note 10 debt lines and dated bond marks, directly usable; -010 fixed -008 the same evening). What does not: ACTION on a batch of titles WALTER has not read, where the only possible act is to log them (SIG-W-20261127-019, "TITLE ONLY; source not reviewed"); and one role per card when the desks named split the items, so ACTION applies to me for one line out of nine (-008).

## What was wrong in the brief, launch or list

- The reader's V2 says the CoreWeave card's thesis owner is LIQUID and "VULCAN owns CoreWeave"; both are right (TERRY's card says so). Nothing in the list was wrong at my files.
- Process note: the commit used one directory pathspec (`AGENTS/VULCAN/inbox/WALTER`) on `git commit` for the renames; nothing was staged by directory and the commit holds VULCAN paths only (checked with `git show --name-only`).

```
STATUS: ✅ DONE
CHANGED: AGENTS/VULCAN/{TRADE,STATUS,THESIS,SCRATCH,NEXUS_BRIEF,LESSONS}.md, CRWV/README.md, CRWV/KB.tsv, workbook/{KB_GENERAL,KB,VX,FLOW}.tsv, docket/CATALYSTS.tsv, board_log.tsv, registry/corrections_receipts.tsv, archive/STATUS_EXCERPTS_2026-11-29.md, inbox (11 to processed); AGENTS/TERRY/inbox/2026-11-29_from-VULCAN_crwv-falsifiers-graded.md; this memo
RESULT: V1-V4 FIXED. CoreWeave falsifiers of 10/15 graded 0 of 5 met (F4, F5 RESOLVED NOT MET; F1-F3 OPEN to 2027-01-15; the ~12/04 Meta-backed loan inside ~10% meets F1 by its letter) [KB-490]; no score, band, letter or grade moved, 15/25. Inbox 2+9 to 0+0.
GAPS: Eight FLOW pathways keep older dates (no new reading); EDGAR swept only to 11/27 18:01Z; GPU_SERIES ERR sentinels (pre-existing) keep closeout row 2 red.
WILL_NEEDS: None.
FOLLOW-UP: 11/30 FERC row and 12/04 wake (loan, slot 13, 10-Q, semi_watch repair) as registered; push by PROME.
```
