# Rotation plan: `MESSAGING/CROSS_SESSION_MESSAGING.md` (DOCKET line 1407)

Written 2026-12-04 20:08 ET (`date`) by PROME (context 579be1f8, laptop), before any edit. Class: archival split of a ratified canon file; one plan read, one result read (`PROME/CLAUDE.md` § Review budget). Authority: class C13 does not name this file as PROME's own manual without doubt (its Owner line reads "PROME (operations) · Will (ratification)"); PROME treats a verbatim move of history, confirmed meaning-neutral by a blind reader, as inside C13 and reports it the same day under "Done without asking". If the reader cannot confirm it, the rotation stops and goes to Will.

**reads:** plan read 1 (blind cold reader, 2026-12-04 20:09 ET): CLEAN, 0 blocking, 5 non-blocking, declared below; all five passages byte-identical in the history file, nothing else differs, numbering intact. Installed after it in one edit (the candidate copied over the live file). Result read: see the last section.

## What moves (five passages, verbatim, to a new file `MESSAGING/CROSS_SESSION_MESSAGING_HISTORY.md`)
Candidate result: `/tmp/claude-1000/s/800584145949/scratchpad/msgrot/CANDIDATE.md`. New history file: `/tmp/claude-1000/s/800584145949/scratchpad/msgrot/HISTORY.md`. Sizes: run `python3 PROME/tools/measure.py` on each.

| # | Where it sits | What it is | Why it is history, not a rule |
|---|---|---|---|
| H1 | Status line (line 5) | who drafted and reviewed the addendum, Will's ratifying words, the ruling record's path | provenance of the 2026-08-16 ratification; "RATIFIED 2026-08-16" and "All six rules + §3 scope BINDING" stay |
| H2 | Status line (line 5) | a 2026-08-16 note about a DAEDALUS pointer line and how rule 6 was added | provenance; rule 6 itself is unchanged in § 2 |
| H3 | rule 6b ① (line 44) | the 2026-08-23 SAM incident | the reason for ①; the rule sentences of ① and the sentence "A failure NOTICE is not a death certificate" stay |
| H4 | rule 6b (line 68) | the measurement behind the drain clause | a reason; the drain clause itself stays in the paragraph above it |
| H5 | rule 6b (line 70) | a clause struck on 2026-08-23 and why it was wrong | a struck clause; the pointer left behind keeps "do not re-carry" |

One line is ADDED to the guide, directly above the Owner line: the pointer sentence (see the candidate).

## Invariants
1. Every sentence that tells a session what to do or not do, every threshold, every definition and every named owner in the guide is byte-identical before and after, in the same order.
2. The five passages appear byte-identical in the history file.
3. The rule numbers (1 to 7, 6b, ① to ③, 3a, 3b) are unchanged.
4. Nothing else in the guide changes; no other file changes.
5. The guide ends under 22,785 B by the instrument.

## Known oddity left alone
The Status line says "All six rules"; the guide has seven since 2026-08-20. Not touched here: correcting it is a wording edit, not a move.

## Declared residue from the plan read (2026-12-04 20:09 ET; not fixed)
- The pointer keeps "do not re-carry" for the struck clause, but a reader of the guide alone cannot tell what the clause said; that is in the history file, block H5.
- In rule 6b ①, "the identical class" in the surviving sentence has lost its antecedent (the incident); rule ① still states the point.
- Rule 3 says "verbatim word in the ruling record"; the path to that record now sits in the history file, block H1. Who ratified is still stated.
- The Status line and the pointer line have no blank line between them (they render as one paragraph, as Status and Owner did before).
- Block H2 cites a DAEDALUS inbox path that no longer resolves (the file is under `inbox/processed/`); it was already stale in the guide and moved verbatim.

## Result read (2026-12-04 20:10 ET): CLEAN, 0 blocking, 1 non-blocking
One blind cold reader, from `git diff HEAD` and the two files: every removed span byte-identical in the history file; no numbered rule changed; two scenarios of its own (a desk reported dead while a process is still writing; a packet committed to a desk dark nine days) run the same in both versions; the pointer resolves; the guide measures under the stop line by `PROME/tools/measure.py`. State: IMPLEMENTED, INDEPENDENTLY VERIFIED on that read; no edit after it.

**Declared residue, not fixed:** the guide's line 59 still says "(see the struck clause below)"; the struck clause is now in the history file, block H5, so the cross-reference dangles. It carries no rule. Budget for this episode: two reads spent, both clean; no third.
