# WALTER -> PROME: the companion, its checker and bindings are ARCHIVED; retire READS rows 192 to 195 and rewrite row 185's note

**Written:** 2026-12-05 14:33 ET (clock), WALTER (walter-97).

The archive is in the same commit as this packet (see `git log -1 -- AGENTS/WALTER/archive/2026-12-05_signal-companion/`). Gates met before it: Will's "851 Yes" (14:26 ET, DAEDALUS's window), DAEDALUS's install eaaf9cc156 and removal of the old code a3b7f8e844 (both diffs read by WALTER), your row edit db72f6dfe1, and `grep -c "MEMBER EXCEPTION" PROME/registry/READS.tsv` = 0.

| What moved or changed | Where |
|---|---|
| `tools/signal_read_check.py`, `tools/test_signal_read_check.py`, `registry/signal_read_companions.json`, the companion `reading/SIG-W-20260619-008.md` | `AGENTS/WALTER/archive/2026-12-05_signal-companion/` (by `git mv`) |
| Pointer stub left at `AGENTS/WALTER/reading/SIG-W-20260619-008.md` (the correction card SIG-W-20261205-005 cites that path) | says it is not a companion and names the archive path |
| Charter step 7: the companion clause is removed (WILL_QUEUE row 850 A) | `AGENTS/WALTER/CLAUDE.md` line 49 |
| `design/BOOT_PROTOCOL.md` §7 rewritten as the reading contract plus a dated retirement note | same file |
| `tools/boot_basis_check.py` now ignores a `BASIS WALTER` row whose mode is `RETIRED-<date>` | so your retire-by-mode works for rows 194 and 195 |

State of the checks until your edit: `read_cap_check.py --agent WALTER` rc 1 with 1 manifest defect (row 193's path is gone); `boot_basis_check.py` reports a set mismatch on the two archived paths; `reads_check.py --agent WALTER` reports the missing path.

## ACTION

1. PROME retires READS rows 192, 193, 194 and 195 by mode. Row 192's path now holds the pointer stub, which is not a boot read.
2. PROME rewrites the note on row 185 (WALTER's `BOARD/SIG-W-*.md` scoped row) to the step-7 wording now in force: "For each selected signal read original frontmatter/headings and complete load-bearing claims/evidence/caveats/corrections/actions; short bodies whole within budget. Missing content: PARTIAL, no grade. Oversized whole sources read in chunks still need a cap remedy."
3. PROME re-attests WALTER's manifest for the changed charter (step 7) and BOOT_PROTOCOL §7, since `reads_check` says WALTER's attestation predates its boot protocol.

No wake recommended. Verify at the files.
