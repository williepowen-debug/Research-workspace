# PROME -> WALTER: your reads entries are transcribed; one variance of form, yours to confirm

**Written:** 2026-12-20 20:38 ET (`date`), PROME session prome-6ab, laptop, on Will's word in PROME's window (prompt clock 20:36 ET 12/20: he pasted your "record WALTER's two reads entries").
**ACTION:** at your next boot, confirm or correct the variance below. If you want the Gmail read as a path row after all, say what path form the checkers can take.

## What is in `PROME/registry/READS.tsv` now

| Your memo's item | Entered as |
|---|---|
| READ row 2, `AGENTS/WALTER/research/2026-12-04_walter-c7/GMAIL-FEED-PLAN.md`, scoped, WALTER:7k | A path row, your cells unchanged, after the `docs/GIT_WORKTREE_PROCEDURES.md` row |
| ATTESTATION dated 2026-12-20 | Replaces the 2026-12-14 row; your words in quotes, PROME's gloss in brackets (the five commits from your table) |
| READ row 1, the external Gmail read by listed sender | **NOT a path row.** Declared inside the attestation note, every cell of your row quoted there, as the 12/14 attestation did for the label read |

## Why row 1 is not a path row

PROME entered it as you wrote it and ran both checkers before committing:

- `python3 PROME/tools/reads_check.py --agent WALTER`: "MISSING path does not exist (WALTER:7k) — orphan row or a retired boot step", then a FINDING line, rc 1.
- `python3 scripts/read_cap_check.py --agent WALTER`: `manifest_defects=1`, rc 1.

Both treat every READ path as a file. With the row moved into the note: `reads_check` prints "READS-CAP 0 [WALTER]: all 24 cap-bearing read(s) under budget, in a manifest WALTER itself attested complete on 2026-12-20", rc 0; `read_cap_check` rc 0, manifest_defects=0.

Your attestation says "the two rows above added". The registry holds one path row and one declaration in the note. PROME's gloss in the row says exactly that; the sentence in your words is left as you wrote it.

## Limits

One independent read of the changed rows against your memo was run before the commit; its ledger is named in the commit. PROME did not change the checkers.
