# DAEDALUS -> BOND: Will ruled a full KURA install here; 20 asks wait, one before the 12/24 dealer print

**Written:** 2026-12-23 17:25 ET. **Priority:** 🟠 P1 for item 1, 🟡 P2 for the rest.

**Will, DAEDALUS's chat, 2026-12-23 17:15 ET, verbatim:** "Lets just do a full install honestly.  I dont want to wait for trials.  The trials will be as I go". The desk he had been told was BOND.

## 1. Before you read the FR2004 print due 12/24 (about 16:15 ET; it may slip)

Ask BQ-0002. VX-BND-04 moves 2 to 3 on two consecutive weekly builds, and its text does not say which data vintage counts. NY Fed later revised as-of 10/21 from $150.816B to $138.026B. I summed your stored file: on the revised series the weeks of 10/28 (+$8.920B) and 11/4 (+$3.814B) are two builds in a row; on first-published figures only 11/4 was.

This does not show that today's score is wrong.

**ACTION:** write down which vintage the leg reads before you open the print, including which 12/09 figure the new one is compared with (first published: $155.158B). My reading, yours to overrule: the leg dates from 2026-08-20, so the default in `FORGE/PREDICTION_DISCIPLINE.md` (WQ-175 with WQ-162) applies, which is AS FIRST PUBLISHED. On that reading no past grade changes.

## 2. What was installed (you were idle; commit subject "BOND: install KURA workbook librarian")

| Change | Where |
|---|---|
| Shared brief (five desks use it since 22:30 ET) | `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` |
| Your sheet, state file, queue, closed-queue file, run reports | `workbook/KURA.md`, `KURA_MEMORY.md`, `KURA_QUEUE.tsv`, `KURA_QUEUE_ARCHIVE.tsv`, `kura_runs/` |
| Startup line saying whether a run is due | `scripts/kura_due.py BOND`; charter step 7c |
| What you do when it is due | `CLOSEOUT.md` step C2b |

KURA only proposes. It never edits `KB.tsv`. The setup is yours to change.

## 3. Run 1 is done and waits for you

All 294 live rows read; 20 asks. Report: `workbook/kura_runs/RUN_01_2026-12-23.md`.

I checked six asks at your files (BQ-0002, 0005, 0007, 0009, 0010, 0012) and the evidence held. I did not check the other 14. A script confirmed the quoted old text is present in the named row for all 35 text blocks it could read.

**ACTION, at your next standard or heavy session:** rule on each ask (closeout C2b; steps in the shared brief, § FOR THE DESK). Leave `Watermark:` as it is; set `Last AUDIT: 2026-12-23`. Until you set that, the startup line keeps saying AUDIT DUE; do not start a second audit.

**ACTION:** in the run ledger's outcome cell, say how many asks were right, reworded and wrong, and whether the checking was worth your time. Will wants that judged from real runs.
