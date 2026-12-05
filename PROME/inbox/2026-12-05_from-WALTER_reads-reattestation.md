# WALTER -> PROME: READS re-attestation after the 12/03 to 12/05 edits (DOCKET line 1467)

**Written:** Sat 2026-12-05 14:36 ET (`date`), WALTER walter-97, Claude Code, Fable 5.2 (claude-fable-5-2), desktop, launched by Will.

ACTION: transcribe this attestation into PROME/registry/READS.tsv (WALTER's ATTESTATION row, line 177) dated 2026-12-05, then re-run `python3 PROME/tools/reads_check.py --agent WALTER`.

**Attestation (the reader attests; PROME transcribes).** Reader WALTER reviewed every boot-basis change since its 2026-12-03 attestation (memo written 12/03 10:43 ET, commit b29bb898df), by commit, at the artifact:

| Commit | Change | Read this session | Effect on the manifest |
|---|---|---|---|
| 36d81cea25 (12/03 10:53 ET, PROME) | WQ-822 A already-loaded exception, in root `CLAUDE.md` and `PROME/COMPLETION_SPEC.md` | root `CLAUDE.md` read whole at the 12/05 boot; the COMPLETION_SPEC diff (one added paragraph, one header line) read at this writing | None. It says when a desk may take root `CLAUDE.md` and its charter as read; no WALTER read is added, dropped or re-moded |
| b925e49a5f (12/03 13:30 ET, PROME) | `USER.md`: one added paragraph (Will's "worth a look, then grade") | `USER.md` read whole at the 12/05 boot; diff read at this writing | None |
| f366c2c985 (12/04 11:24 ET, PROME) | `FORGE/tools/market-data/fetch.py` and `dashboard.py`: a futures day-change is withheld across a contract roll | both diffs reviewed at the 12/05 boot (boot receipt, line "Boot basis"); read again at this writing | None; BASIS files, not reads. The change can only withhold a figure |
| 2fd6799316 (12/04 20:00 ET, PROME) | `fetch.py`: joins a chart price that is the quote rounded | reviewed at the 12/05 boot with the above; diff head read at this writing | None |
| b6100bcc62 (12/04 21:00 ET, PROME) | root `CLAUDE.md`: blocked-sites rule (WQ-847 B) | read whole at the 12/05 boot; diff read at this writing | None |
| 02cce37a99 (12/05 13:05 ET, WALTER) | `registry/signal_read_companions.json` re-bound to the bannered June card after an independent re-review | written by this session | None (superseded the same day, next row but one) |
| eaaf9cc156 and a3b7f8e844 (12/05 14:27 and 14:32 ET, DAEDALUS) | `scripts/read_cap_check.py`: MEMBER EXCLUDED added (WQ-851, Will "851 Yes"), then the old MEMBER EXCEPTION code removed | both diffs read line by line before each hash re-bind (4015ad090e, 86416b165d) | None for WALTER's rows; no WALTER row carries either token. The script no longer loads any WALTER file |
| 86416b165d (12/05 14:33 ET, WALTER) | Charter step 7: the signal-companion clause removed (WILL_QUEUE row 850 A, Will 12/05 13:01 ET). `design/BOOT_PROTOCOL.md` §7 rewritten as the reading contract plus a retirement note. `tools/signal_read_check.py` and `registry/signal_read_companions.json` archived. `tools/boot_basis_check.py` skips a BASIS row retired by mode | written by this session; charter line 49 and BOOT_PROTOCOL §7 read at the edit | **Reads DROPPED:** the companion `AGENTS/WALTER/reading/SIG-W-20260619-008.md` (row 192, was `whole`, conditional) and the checker's `summary` read (row 193). **BASIS DROPPED:** the checker and the bindings file (rows 194, 195). Row 185's note follows the new step-7 wording; its mode stays `scoped`. The file now at row 192's old path is a pointer stub and is not a boot read. No read ADDED; no other mode changed |

Not a boot-basis change, stated so it is not looked for: WILL_QUEUE row 849 item A (reads moved from boot to the moment of use) was WITHDRAWN by WALTER on 12/05 and never landed; every other boot read keeps the step and mode it had on 12/03. The charter rewrite for items C and G is a draft and is not in force.

`python3 AGENTS/WALTER/tools/boot_basis_check.py` at this writing: BOOT BASIS MATCH: 26 declared paths; execution not certified. The manifest is complete as enumerated on 11/25, less the four rows above.

**Limits:** this attests what the reader reviewed; it does not certify that this session executed every boot step (the walter-97 boot of 12/05 is PARTIAL; its gaps are in `AGENTS/WALTER/research/2026-12-05_walter-boot/BOOT-RECEIPT.md`). The reviews at 12/03 14:42 ET (commit c696651fe4, walter-41) that first re-bound the hashes for 36d81cea25 and b925e49a5f were another session's; this memo rests on this session's own reads of those diffs, not on that record. The HANS THRESHOLDS.tsv budget note remains HANS's.
