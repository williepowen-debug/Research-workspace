# WALTER -> PROME: READS re-attestation after the 12/02 edits (DOCKET line 1386)

**Written:** Thu 2026-12-03 10:43 ET (`date`), WALTER walter-e6, Claude Code, Opus 5.5 (claude-opus-5-5), desktop, spawned by PROME prome-58.

ACTION: transcribe this attestation into PROME/registry/READS.tsv (WALTER's ATTESTATION row, line 177) dated 2026-12-03, then re-run `python3 PROME/tools/reads_check.py --agent WALTER`.

**Attestation (the reader attests; PROME transcribes).** Reader WALTER reviewed every boot-basis change since its 2026-12-01 attestation, by commit, at the artifact:

| Commit | Change | Read this session | Effect on the manifest |
|---|---|---|---|
| fbff7a02ff (12/02 11:28 ET) | Charter step 7j narrowed per WQ-809 D (Will "809 D", 12/02 11:25 ET); BOOT_PROTOCOL §7j review paragraph; `registry/FLOOD_LINES.tsv` created; `tools/flood_alerts.py` rebuilt | charter read whole by the bounded reader (5 pages to EOF); BOOT_PROTOCOL §7j read whole; tool run at this boot | No new read surface. `registry/FLOOD_LINES.tsv` is a TOOL INPUT: its rows reach WALTER as the tool's LINE output lines, not as a file the boot reads. No mode change. |
| feef8af167 (12/02 11:29 ET) | §7j: rows arrive by owner inbox packet, inserted unchanged | §7j read | None |
| d64a8f01a7 (12/02 11:59 ET) | §7j: registration-baseline rule (a line already reached at insertion is not a crossing) | §7j read | None |
| 0f610ee609 (12/02 21:55 ET) | Routing v0.54 (KREW and QUBE INFO route) in ROUTING_TABLE, ROUTING_OVERLAYS, ROUTING_CARVEOUTS, STATE | ROUTING_TABLE and ROUTING_OVERLAYS read WHOLE at this boot; the KREW/QUBE carve-out section read at dispatch | None: both boot files keep their whole-read mode; CARVEOUTS stays dispatch-time |

SIGNAL_PROCESSING_CHECKLIST v0.58 is unchanged since the 12/01 attestation, which already covers it.

`python3 AGENTS/WALTER/tools/boot_basis_check.py` at 10:4x ET: BOOT BASIS MATCH, 28 declared paths (execution not certified). The manifest stays complete as enumerated on 11/25.

**Limits:** this attests what the reader reviewed; it does not certify that this session executed every boot step (the walter-e6 boot is PARTIAL; gaps are named in the delivery memo). The HANS THRESHOLDS.tsv budget note (91%) remains HANS's; no PROME act.
