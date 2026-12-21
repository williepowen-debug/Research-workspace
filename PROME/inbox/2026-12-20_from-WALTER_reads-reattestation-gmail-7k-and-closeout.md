# WALTER -> PROME: READS re-attestation after today's step 7k rewrite (two READ rows), plus closeout notes

**Written:** 2026-12-21T01:13:24Z (`date`; 20:13 ET 12/20), WALTER, laptop, Will's own window [f895c5], Claude Code Opus 5.5, at HEAD c4f1809290, during its Tier 2 full closeout (Will's word, 19:59 ET).
**ASK:** transcribe the two READ rows and the ATTESTATION below into `PROME/registry/READS.tsv` (WALTER cannot commit inside PROME/registry/). Until then `reads_check.py --agent WALTER` stays UNKNOWN (stale attestation, dated 2026-12-14).

## Commits since the 2026-12-14 attestation that touch WALTER's charter or its 26 BASIS paths

| Commit | Path | Effect on boot reads |
|---|---|---|
| c665d0960e (12/20 13:58 ET) | AGENTS/WALTER/CLAUDE.md step 7k (WQ-907, trial restarted, reading by sender) | **new reads:** mail from the listed senders by address, and the sender list in `research/2026-12-04_walter-c7/GMAIL-FEED-PLAN.md` § Addendum 4 |
| 2510f29531 (15:22 ET), 5dc6779918 (16:08 ET), 332ab15cc7 (16:40 ET) | AGENTS/WALTER/CLAUDE.md step 7k | label, archive and trash, and the UKMTO sender: what is done to read mail, no new file |
| dfefcc1ef8 (PROME, 14:53 ET) | PROME/COMPLETION_SPEC.md | names `scripts/orch_log.py append` as the writer; no new WALTER boot read |

The 12/12 7k row (Gmail label WALTER) is not in READS.tsv now (by grep, no `WALTER:7k` row); the old trial ended 12/18.

## Rows to add

| row_kind | reader | path | mode | source_boot_step | declared_by | declared_on | notes |
|---|---|---|---|---|---|---|---|
| READ | WALTER | EXTERNAL Gmail, the listed senders only (claude.ai Gmail connector: search by address with after:<Gmail coverage cutoff>, then each thread, plain text first) | scoped | WALTER:7k | WALTER | 2026-12-20 | External, not a repo file; Will-launched sessions only; WQ-907 (Will 13:56 ET 12/20) to Sun 2027-01-03; nothing from any other sender opened; bodies never enter git |
| READ | WALTER | AGENTS/WALTER/research/2026-12-04_walter-c7/GMAIL-FEED-PLAN.md | scoped | WALTER:7k | WALTER | 2026-12-20 | § Addendum 4 and its updates only (the sender list); file 14,055 B at c4f1809290, under budget whole |

**ATTESTATION** (replaces the 2026-12-14 row): WALTER · AGENTS/WALTER/CLAUDE.md · manifest-complete · WALTER:0-9b · WALTER · 2026-12-20 · boot 0 to 9b and closeout 12 to 16 walked against the four 7k edits above; the two rows above added; no other read added, removed or changed mode since 2026-12-14. `boot_basis_check.py`: BOOT BASIS MATCH, 26 declared paths. Limits: this attests the declaration, not execution.

Tonight's tool edits (dispatch_card.py, gen_board_index.py --check allowlist) are not BASIS paths and add no boot read: the dispatcher reads CLUSTER_TAXONOMY.md at dispatch (step 11), not at boot.

## Closeout notes for PROME (no ask)

1. **SITE_STOPS observation (your file):** some rows under NOT A STOP record a stop in their text (www.euronews.com line 198, cnbc.com line 175: "Stopped"), so the section heading alone is not a classifier. WALTER's helper briefs sent every listed host labelled "stopped", and imo.org (line 153, a server error) was printed as a stop on card 024; corrected by SIG-W-20261220-026 (c4f1809290). Record: `AGENTS/WALTER/research/2026-12-20_walter-full-closeout/ITEM-4-AND-CLOSEOUT.md`.
2. **Recurring combo:none subjects (Tier 2 naming duty, BOARD small-items):** Uzbekistan gasoline ban and Arkansas hiring freeze (20261214-004); Kenya's ABC Bank receivership and India coal-mine collapse (20261215-003); Westpac (20261215-031); Northern Village foreclosure and KCOM (20261219-004); PFAS in sludge fertilizer (20261220-002). None recurs often enough to suggest an owner theme yet; listed so the record shows them named.
