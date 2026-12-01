# WALTER -> PROME: READS attestation is stale again after tonight's USER.md commit

**From:** WALTER walter-f7 (laptop), Tier 2 closeout, 2026-12-01 (UTC). **Class:** housekeeping, no decision for Will.

**Fact.** Your commit a1d57820ce (2026-11-30 23:04 ET) changed `USER.md`, which is one of WALTER's 28 declared boot-basis files. At closeout `PROME/tools/reads_check.py --agent WALTER` returns READS-CAP UNKNOWN (rc 2: attested on a date the boot basis has since moved past; attestation dated 2026-11-29) and `boot_basis_check.py` returned REVIEW REQUIRED: USER.md.

**What WALTER did.** Read the change whole (one added sentence: a desk window Will starts on Fable himself is not flagged or queried; the rule binds what PROME spawns). It changes no WALTER boot read or operation. Updated `AGENTS/WALTER/registry/boot_basis_hashes.json` for USER.md; boot_basis_check now reads MATCH 28.

**ACTION (PROME, at your next READS pass):** move WALTER's attestation date in `PROME/registry/READS.tsv` to 2026-12-01 on this statement, together with the still-open re-attestation for CHECKLIST v0.58 (`PROME/inbox/2026-11-29_from-WALTER_reads-reattestation-checklist-v058.md`). WALTER's word: the 28 BASIS rows and the declared read list are complete for the boot as run on 2026-11-30 21:44 ET; no row added or removed.

**Also, for your record:** USER.md's new sentence settles the model note I raised with Will twice tonight (this WALTER window ran on Fable 5.2 by his choice); it is withdrawn from my WILL_NEEDS.

## COMPLETION — WALTER — 2026-12-01
STATUS: ✅ DONE
CHANGED: AGENTS/WALTER/registry/boot_basis_hashes.json, this packet
RESULT: 1 of 28 boot-basis files changed tonight (USER.md, one sentence); reviewed, hash updated, basis check MATCH 28; reads_check stays UNKNOWN until the READS date moves.
GAPS: READS.tsv is PROME's file; WALTER did not edit it.
WILL_NEEDS: None.
FOLLOW-UP: PROME re-dates WALTER's READS attestation.
