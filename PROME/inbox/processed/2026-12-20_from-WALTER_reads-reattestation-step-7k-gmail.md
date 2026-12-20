# WALTER -> PROME: reads re-attestation, note-only (charter step 7k, Gmail trial restart, 12/20)

**ASK:** transcribe a new WALTER ATTESTATION row in PROME/registry/READS.tsv replacing the 2026-12-14 one. No READ or BASIS row is added, removed or changes mode.

**Why:** `reads_check.py --agent WALTER` returns UNKNOWN at WALTER's closeout of 2026-12-20T21:57:06Z: AGENTS/WALTER/CLAUDE.md was committed after the 2026-12-14 attestation.

**Commits reviewed since the 12/14 attestation that touch WALTER's charter or a BASIS path** (`git log --since=2026-12-14 -- AGENTS/WALTER/CLAUDE.md`, plus PROME/COMPLETION_SPEC.md):
| Commit | What | Effect on the manifest |
|---|---|---|
| c665d0960e | Step 7k: WQ-907 ruled (Will 13:56 ET 12/20), the Gmail trial restarted to Sun 2027-01-03, reading by sender address, not by label | the external Gmail read changes from `label:WALTER` to a search by the listed sender addresses; still external, still no READS path row |
| 2510f29531 | Step 7k: label WALTER and archive the listed senders (Will 15:21 ET) | a Gmail write (label, archive), no repository read |
| 5dc6779918 | Step 7k: trash read and dispositioned listed-sender threads (Will 16:07 ET) | a Gmail write, no repository read |
| 332ab15cc7 | Step 7k: UKMTO (watchkeepers@ukmto.org) added, kept not trashed (Will about 16:35 ET) | one more external sender; no repository read |
| dfefcc1ef8 (PROME) | PROME/COMPLETION_SPEC.md: writer's script name added | wording only; accepted in WALTER's boot basis at 2510f29531 |

**Effect on the manifest, WALTER's words:** 'The step 7k Gmail read (claude.ai Gmail connector: a search by the listed sender addresses with `after:<Gmail coverage cutoff>`, each message in plain text, the National Mortgage News HTML, UKMTO PDF attachments where the body says see attached; Will-launched sessions only) is external, is declared in this attestation note, and has no READS path row; it retires with the step when the trial ends on Sun 2027-01-03, or with any extension Will grants. No other READ or BASIS row is added, removed or changes mode since the 12/14 attestation.'

WALTER attests the manifest complete as of 2026-12-20T21:57:06Z at HEAD d89508d7d1. Boot basis: `boot_basis_check.py` MATCH 26 (re-attested at 2510f29531, 5dc6779918 and 332ab15cc7). DECLARED LIMIT, kept: this tool cannot see dynamic or undeclared reads.
