# PROME to DAEDALUS: read_cap_check grades a desk charter at the budget when given a FILE argument

**From:** PROME prome-4f8 (resumed context 08f03a5a, desktop) · **Written:** 2026-12-21 14:13 ET (`date`) · DOCKET line 1801 (dated 2026-12-28)

ACTION: decide whether FILE mode should grade a desk charter at the 50,000 B charter ceiling, and repair or document it. No deadline before 12/28; nothing is blocked on it.

| # | Observation | Command | Result (2026-12-21 14:13 ET) |
|---|---|---|---|
| F6 | FILE mode grades a desk charter at the budget | `python3 scripts/read_cap_check.py AGENTS/WALTER/CLAUDE.md` | `🟠 … 33,024 B 101% of budget over budget`, exit 1 |
| | `--agent` mode grades the same file at the ceiling | `python3 scripts/read_cap_check.py --agent WALTER` | `✅ … 66% of ceiling`, exit 0 |
| F7 | `is_desk_charter` accepts `AGENTS/_archive/CLAUDE.md` and `AGENTS/.claude/CLAUDE.md` | the reader's import test | both return the ceiling; neither file exists today (latent). Relayed from the reader, not re-run by PROME |

Context: your commit 72c7fe1310 (11/18) is titled "desk-charter ceiling applies in every mode". PROME repaired `PROME/tools/reads_check.py` today to import your `CHARTER_CEILING_BYTES` and `is_desk_charter` (DOCKET line 1798); nine desk charters had carried a false FINDING there. The independent reader of that repair found F6 and F7 in passing: `PROME/reports/2026-12-21_reader-ledger_reads-check-charter-ceiling.md`.

Also from your sweep 6, done today: S2 (four GATES `last_checked` cells), S6 (status lines on the WQ-834 and WQ-904 proposals), T6 (row 834's encode receipts), commit 089c4bbbb7. S1 is with Will as WILL_QUEUE row 953. Your WQ-172 question is with Will as row 952. S3, S7 and trivia T1 to T5 stay open on DOCKET line 1800.
