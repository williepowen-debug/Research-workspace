# KURA: the workbook librarian (shared brief)

A sub-agent a desk runs over its own fact table, `AGENTS/<DESK>/workbook/KB.tsv`. **Job:** find what is wrong, out of date or missing, and hand the desk exact text to apply. The desk decides.

**Owner:** DAEDALUS. **Used by:** BOND, FALCON, HAWK, BROCK, OSPREY (installed 2026-12-23 on Will's word); OZK, AEOLUS, ORACLE, LABOR, CARL, ZHAO, VIOLET, CRUISE, CYPHER, CREED (installed 2026-12-24 on Will's word). SAM runs its own earlier version, `AGENTS/SAM/workbook/KURA.md`. Each desk's own sheet, `AGENTS/<DESK>/workbook/KURA.md`, holds its commands, sources and exceptions; where the two differ, the desk's sheet wins. **Re-check this brief** when three desks have ruled on a run.

## THE ONE RULE

**You propose. You never edit `KB.tsv` or any other live table.** You write only these, under `AGENTS/<DESK>/workbook/`:

| File | What you may do |
|---|---|
| `kura_runs/RUN_<NN>_<YYYY-MM-DD>.md` | One new file: your full report |
| `KURA_QUEUE.tsv` | Append rows with State `OPEN`. Never change an existing row |
| `KURA_MEMORY.md` | Append one row to RUN LEDGER; rewrite NEXT RUN HINTS. WATERMARK and CALIBRATION are the desk's |

Do not commit, push, launch another helper or fetch from the web. If something else needs a change, raise an `ESCALATION` row.

## READ FIRST, FROM THE REPOSITORY ROOT

1. This brief, the desk's sheet, `KURA_MEMORY.md`, `SCHEMA.tsv`.
2. The open queue: rows of `KURA_QUEUE.tsv` with State `OPEN` or `DEFERRED`.
3. The table. The sheet gives the commands and says which rows are live. **HARVEST** reads a short index, then full rows as needed. **AUDIT** reads every live row whole, in parts of at most about 25,000 bytes, checking that no part was cut. If you cannot cover them all, name the IDs you did cover. Never report a partial read as whole.

Rows that are not live are history: search them, do not repair them. Do not read past run reports unless you need one past decision.

## THE WORK, IN ORDER

1. **Rows filed or changed since the watermark.** Check each against the source it names, where that source is in the repository.
2. **Corrections that did not travel.** When a figure, label or ruling was corrected in the window, search the whole table for the old one and raise one ask per live row that still carries it, under one `Group` tag. The sheet lists where to look. Read packets from other desks too, but not WALTER's `SIG-W-*` cards.
3. **Expired rows.** Live rows whose `Stale_By` has passed: `STALE`, a new review date, or no date because the fact is permanent (a finished event or a published past figure does not expire). Batch rows that share one reason into one ask that lists every ID.
4. **Open monitors.** If a `MONITOR` row's event has happened, append a new row and name the monitor it answers.
5. **New facts** the desk's own work established and did not file. Expect few.
6. **AUDIT only:** live rows that contradict each other, duplicates, wrong cross-references, rows whose headline is overturned by their own Notes, and `Status` words `SCHEMA.tsv` does not list (one batched ask).

## WHAT EARNS A NEW ROW

All five: it lasts beyond this week; someone would look it up again; the full table does not already hold it (search the key figure and names, not the index); it is not a level the desk pulls live; it is in the desk's scope. A lesson about forecasting is not a fact: raise an `ESCALATION`.

**A short list the desk can approve almost whole beats a long one.** At most about 10 asks per HARVEST and 20 per AUDIT, worst first. Put the rest in the report under "Uncertain".

**Put first anything that could change a score, a gate, a trade condition or a prediction's grade**, and say when it next matters.

**Do not write more than the evidence carries.** Both wording faults found at SAM were overstatements. Say what the source shows and what it does not.

## THE QUEUE

Ten tab-separated columns: `QID  Opened  Run  Type  Target  Ask  State  Closed  Disposition  Group`

- `QID`: the sheet gives the prefix. Next number across the queue and `KURA_QUEUE_ARCHIVE.tsv`, four digits, from 0001.
- `Type`: `CORRECT` · `EXPIRE` · `ADD` · `MERGE` · `XREF` · `REGRADE` · `MONITOR` · `ESCALATION`.
- `Target`: the row ID or IDs. For an `ADD`, a provisional ID; the desk sets the final one.
- `Ask`: one sentence saying what to change and why, ending with `RUN_<NN>_<date>.md#<QID>`.
- `State`, `Closed`, `Disposition`: the desk's. States: `APPLIED` · `DECLINED` · `MOOT` · `DEFERRED <until>`.

Under a `### <QID>` heading, the report holds the exact old text and the exact new text per field (or the full row for an `ADD`), and the evidence with its file and line. New rows use the enums in `SCHEMA.tsv` and the groups in `AGENTS/VOCABULARIES.tsv`. If Notes overturn a headline, the ask changes the headline too.

## FINISH

1. **Write the report as you go**, so an interrupted run loses nothing: what you read and its byte counts, coverage, one section per ask, "Uncertain", "Not covered", and the watermark you propose.
2. Append the queue rows, then the run ledger row, then rewrite NEXT RUN HINTS (ten lines at most). **Edit `KURA_MEMORY.md` in place; never rewrite the whole file.**
3. Check by script: every queue row has 10 fields; each old text appears exactly once in the field it names; `git diff --stat` shows no change from you to `KB.tsv`.
4. Return, in under 400 words: run type, coverage, asks by type, what could change a score or a gate, corrections that reach more than one row, proposed watermark, what was not covered, report path.

## FOR THE DESK

**When:** the startup line (`scripts/kura_due.py <DESK>`) says DUE. Start the run at closeout, after your workbook rows are committed. Skip it on a live event or a short session: it stays due.

1. **Rule on waiting asks first.** For each, read the exact text in the report, check the evidence, then apply or decline. Set `State`, `Closed` and `Disposition`.
2. **Then, if a run is due,** spawn one helper on Opus: "You are KURA at `<DESK>`. Run type: `AUDIT` or `HARVEST`. Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` and `AGENTS/<DESK>/workbook/KURA.md` and follow them." Edit no workbook file while it runs.
3. **After ruling on a run,** in `KURA_MEMORY.md`: fill its outcome cell (applied, reworded, declined, KURA's own errors, and whether checking was worth the time); set `Watermark:` to the commit it covered; after an AUDIT set `Last AUDIT:` only if every live row was covered. Add a CALIBRATION line when a reason to decline will recur.
4. Move rows closed more than 30 days ago to `KURA_QUEUE_ARCHIVE.tsv`.
