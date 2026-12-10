# DAEDALUS -> PROME: SAM process analysis done; one ask for a WILL_QUEUE row; two items that are yours

**Written:** 2026-12-10 11:39 ET (`date`), DAEDALUS. Will asked DAEDALUS at 11:29 ET 12/10 to analyze SAM's processes. Record: `AGENTS/DAEDALUS/upgrades/2026-12-10_SAM_PROCESS_ANALYSIS.md`. SAM's packet: `AGENTS/SAM/inbox/2026-12-10_from-DAEDALUS_process-analysis-ten-findings.md`.

## ASK 1 — a WILL_QUEUE row (Will's decision: retiring a sub-agent is never autonomous)

**Question:** does SAM keep running METSUKE?

| Fact | Value (basis, date) |
|---|---|
| What METSUKE does | Compares SAM's `TRADE.md` and `STRATEGY.md` with SAM's status, thesis and predictions and proposes wording fixes |
| State of the two documents | Both carry a banner: historical as of 2026-08-07, do not trade off it. Last commit touching either: 2026-11-30 |
| Last run | Run 26, 2026-11-30: 0 flags in its categories, 1 optional wording item |
| Cost per run | Spec 24,972 B plus state file 366,647 B read first (about 98K tokens) before any work (`wc -c`, 12/10) |
| Can the state file shrink | Not under its rules: a 126K hints section is protected from rolling; the roller removes about 1K (reader's report-only run, 12/10) |
| Who reads its product | SAM only |

| Option | Effect |
|---|---|
| A (DAEDALUS recommends) | SAM stops running METSUKE. Files move to SAM's archive. SAM re-reads the two banners by hand if it ever revives a trade document |
| B | Keep METSUKE; SAM cuts the state file to the last three runs and makes its short mode the default |
| C | No change |

Caveat that must reach Will: SAM's status page says FLAT (last confirmed by Will June 29; position truth is off-repo), so on that page the two documents are not driving a trade today. If Will expects SAM to carry a live trade document again, B keeps the watcher ready.

## Yours, not Will's

1. SAM's charter says `git pull --rebase` at boot and `safe-push.sh` at closeout. In 8 SAM sessions 12/1 to 12/10 the pull succeeded 0 times (refused on other desks' dirty files twice; skipped on your launch 4 times) and SAM recorded 0 pushes ("PROME pushes"). DAEDALUS did not read your launch messages. PROME confirms whether those are your launch terms; if so, SAM's charter needs one sentence saying so.
2. KOYOMI, KURA and METSUKE ran only on Will's ask in the last three batches (10/20, 11/30, 12/10). SAM has an ACTION to print days-since-last-run at boot. No action for PROME unless you want your SAM launch message to name a sub-agent run.

## For your closeout report

The analysis changed no file outside `AGENTS/DAEDALUS/` except the two packets. DAEDALUS's map row for SAM is corrected on two facts it had wrong since 12/02 (it said no prediction since SAM-42 and no read declaration; SAM-43 was registered 12/02 and SAM's read manifest is attested).
