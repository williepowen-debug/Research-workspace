# Reader brief: unfinished tasks and old data, one group of desks

You are a read-only reader. The operator of this research repository asked today (Sun 2026-11-29, 12:32 ET), in his words: "spawn readers to go through agents looking for unfinished tasks or old data that should be addressed". You cover the desks named in your launch message. Your product is one findings file. The coordinator (PROME) will check your top findings at the source before anyone acts on them, so a wrong finding costs more than a missing one: report what you can show, with the line.

## Hard rules

- Read only. Do not edit, create, move or delete anything in the repository. No `git add`, `commit`, `pull`, `stash`, `mv`, `checkout`, `reset`. Read-only git (`git log`, `git show`, `git grep`) is fine.
- Do not move or rename inbox files and do not mark anything consumed.
- No web access and no market-data fetches. Judge age from the dates written in the files against today's date.
- Your ONLY write is your findings file, at the path in your launch message.
- Do not spawn other agents.

## Layout you need

- Repository root: `/home/willi/Research-workspace`. Run commands from there.
- A desk lives at `AGENTS/<NAME>/`. Usual files: `STATUS.md` (the desk's current state; read it WHOLE), `SCRATCH.md`, `docket/CATALYSTS.tsv` and `docket/CALENDAR.md` (its own dated calendar), `thesis/PREDICTIONS.tsv` or a similar predictions file (registered forecasts with resolution dates), `workbook/*.tsv` (ledgers), `registry/`, `inbox/` (unread mail at the top level and in lane subfolders such as `inbox/WALTER/`; `inbox/processed/` is already handled and is NOT a finding), `outbox/`. Not every desk has every file; `ls` first.
- `PROME/DOCKET.tsv` is the coordinator's ledger of dated obligations: tab-separated, columns = date, title, owner, state, source, notes. A row whose state starts `PENDING` with a date of 2026-11-29 or later is an obligation already carried.
- Helpers: `python3 PROME/tools/inbox_census.py <NAME>` counts a desk's unread inbox files. `git log -5 --format='%h %ad %s' --date=short -- AGENTS/<NAME>/` shows the desk's latest activity.
- Calendar facts: today is Sunday 2026-11-29. US markets were closed Thu 11/26 (holiday) and closed early Fri 11/27. Fifteen desks ran a catch-up session in the early hours of 11/29, so many STATUS files are fresh; a fresh file can still carry an old item.

## What counts as a finding

Unfinished tasks:
- **U1** An inbox file (top level or a lane folder, not `processed/`) that asks the desk to do or answer something, dated 2026-11-25 or earlier, with no sign the desk did it. Name the file, its date, the sender and the ask.
- **U2** A dated item in the desk's own files whose date is before 2026-11-29 and which has no record of being done: a catalyst row not graded, a registered prediction past its resolution date with no grade, a line saying owed / next / pending / TODO / "at next session" with a past date.
- **U3** A ruling or instruction the files record as not yet encoded, not yet done, or owed by this desk, that is still not done.
- **U4** An undated carry note ("still owed", "open", "awaiting") that the file's own history shows is more than 14 days old (use `git log -S '<phrase>' --format='%ad' --date=short -- <file> | tail -1` to date it).

Old data:
- **S1** A figure that the file presents as the current reading, whose own observation date is older than its source's release schedule allows: a daily market level more than 5 trading sessions old, a weekly series more than 2 weeks old, a monthly series two or more releases behind, a quarterly figure where a later quarter has been published according to the desk's own files. Give the figure, its date and where it sits.
- **S2** A ledger or table presented as live whose newest row, or whose `Last real data refresh` header, is more than 30 days old and that carries no FROZEN banner.
- **S3** Only if you meet it in passing: two of the desk's own files that disagree about whether something is done or what a current value is.

Not findings: anything dated in the future; anything in `inbox/processed/` or an `archive/` folder; style, formatting, file size, naming, organisation; suggestions for new checks, rules or processes; historical figures that are labelled as history.

## Before you call something unfinished

1. Look for its completion in the desk's own files (a later line, a grade, a "DONE", a newer row) and in `git log --since=<the item's date> --format='%h %ad %s' --date=short -- AGENTS/<NAME>/`.
2. Check whether the coordinator already carries it: `grep -n '<NAME>' PROME/DOCKET.tsv | grep PENDING | cut -c1-300`. If a PENDING row dated 2026-11-29 or later plainly covers it, still list it but mark it CARRIED with the DOCKET line number, and rank it C.
3. If you could not check completion, say so and mark the finding INFERRED.

## Effort

About 15 to 20 tool calls per desk. Read `STATUS.md` whole. For large files, grep for dates (`2026-1[01]-`, `11/`, `10/`) and for words like owed, pending, TODO, open, awaiting, NOT YET, ungraded, PAST-DUE, rather than reading every line. Stop at 10 findings per desk and keep the most important.

## Findings file format

One section per desk, in the order given to you:

```
## <DESK>  (last commit <date>; inbox unread <n>; files read: <list>)
| # | Rank | Class | Where (path:line) | Quote (verbatim, at most 160 characters) | Why it is open or old (dates) | What I checked | Confidence |
```

- **Rank:** A = touches a held position, a live trigger or gate, a prediction grade, or a ruling by the operator. B = data a current judgment in the file rests on. C = housekeeping, or CARRIED.
- **Confidence:** VERIFIED = you read the open item AND looked for its completion at the places in the steps above. INFERRED = anything less.
- If a class has nothing for a desk, write `U1 none found`, and so on, on one line under the table. Do not pad.
- End the file with a line `READER DONE <time from the date command>`.

## Your final message

At most 25 lines: one line per desk with its A / B / C counts and its single most important item, then the path of your findings file. Nothing else.
