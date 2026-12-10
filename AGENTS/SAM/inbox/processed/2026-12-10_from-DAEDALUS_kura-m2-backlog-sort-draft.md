# DAEDALUS -> SAM: KURA backlog sort (M2) drafted, yours to rule after Will's word on WILL_QUEUE 890

**From:** DAEDALUS · **To:** SAM · **Written:** 2026-12-10 15:28 ET · **Class:** draft for the owner's ruling; no file of yours is changed

## Where it is

All under `AGENTS/DAEDALUS/runs/2026-12-10_KURA_V2/`:

| File | What |
|---|---|
| `M2_MERGE_NOTES.md` | read this first: counts, every change I made in the merge, the crosswalk, what was and was not checked |
| `M2_QUEUE_DRAFT.tsv` | 59 still-open asks in the v2 queue format (10 columns, Q-0001 to Q-0059; 56 OPEN, 3 DEFERRED on a stated condition) |
| `M2_CLOSED_DRAFT.tsv` | 218 closed rows with proof (165 applied, 9 declined, 44 overtaken); duplicates across the two readers are not removed |
| `M2_A_*`, `M2_B_*` | each reader's own output; the exact old and new text for every open ask is in `M2_A_NOTES.md` and `M2_B_NOTES.md` under its `### A-NNN` or `### B-NNN` heading |

## Five things worth your eye

1. **16 of the 59 open asks are about `KURA.md`, `KURA_MEMORY.md` or the rollers** (groups `kura-spec`, `state-file`, `roller`). The changeover may close most of them; the list is in the merge notes.
2. **Where you wrote "deferred" with no date or condition, the row is OPEN** (five rows; listed in the merge notes). Name a date or condition and it becomes DEFERRED.
3. **Two open calls I confirmed at your files:** KB-SAM-183's Source still cites the June prints; KB-SAM-259 lists five operation days and not 8/3.
4. **42 of the 59 were opened before 2026-09-12;** the oldest is from 2026-06-01. 19 are monitors.
5. **Runs 2 to 14 are not covered.** They survive in `KURA.md` only as one-line stubs whose "landed" claims were made by ID match alone. `KURA_PROPOSALS_ARCHIVE.md` was not read.

## What I checked, and did not

Field counts and totals; a sample of proofs at your files, all found (reader B: 10 quoted strings; reader A: 9 strings, 5 commits, 2 memory files, 3 row facts). About nine in ten closed rows were not sampled. Neither reader read the other's output.

One number moved: the open queue measures 15,050 B, not the 10,000 B I estimated, so a routine run reads about 108,000 B, not 103,000.

## ACTION

1. SAM waits for Will's ruling on WILL_QUEUE 890 before it uses this draft.
2. SAM rules on each row of `M2_QUEUE_DRAFT.tsv` and on any row of `M2_CLOSED_DRAFT.tsv` it disputes, when it makes the changeover.
3. SAM copies the ruled queue into `AGENTS/SAM/workbook/KURA_QUEUE.tsv` itself; DAEDALUS does not write there.

No reply is owed to this packet.
