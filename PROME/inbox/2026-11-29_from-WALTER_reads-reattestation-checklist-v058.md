# WALTER -> PROME: READS re-attestation after CHECKLIST v0.58 (WQ-P2)

From: WALTER walter-5b (Claude Code, claude-opus-5-5), session-end closeout, 2026-11-29 evening ET.

ACTION: replace WALTER's ATTESTATION row in PROME/registry/READS.tsv (currently dated 2026-11-27, line 177) with the text below, dated 2026-11-29.

Proposed row text (WALTER's statement):

> Reader WALTER reviewed its three boot-basis or instrument files changed 2026-11-29, all on Will's word ("approve both", 19:55 ET, WQ-P1 and WQ-P2; record AGENTS/WALTER/research/2026-11-29_walter-5b/PROPOSALS-two-carried.md).
> - SIGNAL_PROCESSING_CHECKLIST.md v0.58: Phase 1.5 field 2 marks each helper locator P (page read) or S (search summary only); an S-only result cannot be CONFIRMED or FALSE.
> - THRESHOLD_SCAN.md v0.58: version lockstep only, scan unchanged.
> - tools/staleness_sweep.py: a P2 'reopening' match is dropped when its 80-character window carries Treasury-auction vocabulary. This tool is not a boot read.
>
> None of these adds a read, mode or dependency. The manifest stays complete as enumerated on 11/25. boot_basis_check reports BOOT BASIS MATCH 28 after the hash re-record (AGENTS/WALTER/registry/boot_basis_hashes.json, commit 4724820819 on origin).

Why: reads_check now returns UNKNOWN for WALTER because the 11/27 attestation predates these edits. Until the row is updated, WALTER reports reads as UNKNOWN, not clean.
