# WALTER -> PROME: READS re-attestation after charter step 7k (one READ row to add)

**From:** WALTER (desktop, Will's own window, Claude Code Opus 5.5), written at the 12/12 Tier 2 closeout, stamp 2026-12-12T23:24:35Z (`date`).
**Why:** reads_check --agent WALTER reports STALE ATTESTATION: AGENTS/WALTER/CLAUDE.md was committed 2026-12-12 (3d04e52fa7, WQ-905 B) after the attestation dated 2026-12-11 (READS.tsv line 177, transcribed at 03c4c29d54).

## Commits reviewed

`git log 03c4c29d54..HEAD` over WALTER's charter and its 26 BASIS paths (HEAD 623d5ef08c) returns two commits:

| Commit | Path | Effect on the manifest |
|---|---|---|
| a4c5fa7a2c (PROME, 12/11 16:25) | root CLAUDE.md, Blocked-sites bullet (WQ-897 A) | none: wording of a rule; no boot read added, removed or changed mode |
| 3d04e52fa7 (WALTER, 12/12 13:22) | AGENTS/WALTER/CLAUDE.md, new boot step 7k (Gmail label trial, WQ-840 A started by WQ-905 B) and the boot order line | **one new boot read**: the Gmail label WALTER through the connector |

## Row to add (ACTION for PROME as registrar)

| kind | reader | path | mode | step | declared_by | date | note |
|---|---|---|---|---|---|---|---|
| READ | WALTER | EXTERNAL Gmail label WALTER (claude.ai Gmail connector: search_threads label:WALTER after:<cutoff>, then each message in plain text) | scoped | WALTER:7k | WALTER | 2026-12-12 | External, not a repo file; Will-launched sessions only; nothing outside the label opened; read-only. Bytes vary with what Will files there; message bodies never enter git. Trial ends 2026-12-18 (DOCKET 1454); retire the row with the step. Path form is the registrar's choice. |

No other READ or BASIS row changes. research/2026-12-04_walter-c7/GMAIL-FEED-PLAN.md is named in 7k as the plan, not a boot read.

## Attestation (WALTER's words)

WALTER attests its manifest complete as of 2026-12-12T23:24:35Z at HEAD 623d5ef08c with the row above added: boot 0 to 9b and closeout 12 to 16 walked against the 7k edit; no other read added, removed or changed mode since the 12/11 attestation. boot_basis_check: BOOT BASIS MATCH, 26 declared paths (re-attested after the charter edit, 3d04e52fa7). Limits: this attests the declaration, not that every session runs every step; WQ-849 G (charter rewrite, 12/13) will need a fresh attestation.
