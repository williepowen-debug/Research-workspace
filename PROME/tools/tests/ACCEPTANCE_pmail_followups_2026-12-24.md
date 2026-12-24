# Acceptance: the four PMAIL follow-ups (delivery-log role, copies, filed against logged, two request shapes)

**Written BEFORE any edit:** 2026-12-24 13:47 ET (`date`), PROME prome-a29 (context 3d82ebe4, laptop). **Authority:** Will, PROME's chat, prompt clock 13:45 ET 2026-12-24, verbatim: "understood.  Just checking.  Lets do the PMAIL repairs if possible". These are the four pieces he deferred on 12/23 at 19:44 ET (`PROME/proposals/2026-12-23_build-set-RULED.md` item 4; DOCKET line 1855): "delivery-log role lookup, copy-display/acceptance-record consistency, filed-versus-read distinctions, and the remaining known request-format misses". Built by ONE shadow clone; PROME reads the diff and commits.

**What this is not.** No page, no reply-to rule, no new command family, no cache or index file, no change to who may write to whom. `pmail.py` stays read-only. The owner-unconsumed boot line (`inbox_census.owner_unconsumed`, `desk_backlog`) is not edited; only the action test it shares may change, under R4.

**Files the build may change:** `PROME/tools/pmail.py`; in `PROME/tools/inbox_census.py` ONLY the action test (`_LABELLED`, `_addressees`, `_asks_desk`, `action_typed` and helpers they need); `PROME/tools/tests/test_pmail.py` and `PROME/tools/tests/test_action_forms.py` (ADD tests only; an existing assertion changes only where a condition below changes the printed text it checks, and the report lists each such change); one new report `PROME/tools/tests/REPORT_pmail_followups_2026-12-24.md`. Nothing else.

## R1. The role of a WALTER lane file comes from the delivery log

**Defect, in its own terms.** The boot line reads a lane file's role from WALTER's delivery log first and from the file's text only when the log lacks it (`desk_backlog`). `pmail.py` reads the text only, so the two can show different roles for the same file.

| # | Condition |
|---|---|
| R1.1 | For a file in a lane directory (`inbox/<LANE>/…`, filed or not), the role shown is the role in `AGENTS/WALTER/routed/delivery_log.tsv` for that file's delivery path (the path with any `processed/` part removed; later rows win, as `inbox_census.load_delivery` reads it): ACTION or INFO. Where the log has no row for it, the role is what the file's text gives today |
| R1.2 | The log is read ONCE per run through `inbox_census.load_delivery`, not re-implemented |
| R1.3 | If the log cannot be read, every role falls back to the file's text and the output says so in one line (`delivery log unreadable: roles from file text`); a TSV run says it on stderr. Never silent, never a crash |
| R1.4 | Top-level packets and Direct Messaging files are untouched: their role is `action_typed`'s, as today |
| R1.5 | The report gives, on the live tree: lane files with a log row; how many of those change role against today's output, by direction (to ACTION, to INFO, to none); the UNFILED ones that change, by path |

## R2. Copies: the record and the tool agree, and every copy is reachable

**Defect.** Acceptance B1 of 12/23 says `between` merges copies; the code never does. Copies merge by sender and file name alone, so two different packets under one name show as one row (CATO PM-2, reproduced in a temporary tree). A merged row prints one path and does not say how to reach the others.

| # | Condition |
|---|---|
| R2.1 | `between A B` merges copies the same way `search` and `sent` do, and `--copies` shows every file there too. A single-copy row keeps its direction arrow |
| R2.2 | Packets (not signal cards) merge only when sender, file name AND subject line are the same. Same name with different subjects: separate rows. Signal cards merge by card id as today |
| R2.3 | A merged row prints the path of its first copy and, on the same line or the next, how many more there are and that `--copies` lists them (for example `+15 more: --copies`) |
| R2.4 | The header count stays "N message(s) in M file(s)", with N counted after R2.2 |
| R2.5 | The report gives the live count of packet groups that R2.2 splits (same sender and name, different subject), listing up to ten by path |

## R3. Filed against logged: the tool never implies "read"

**Defect.** A card a desk has logged in its own board log often stays in the lane directory, so it shows as plain `unfiled` and reads as unhandled. The tool has one word for two states.

| # | Condition |
|---|---|
| R3.1 | A signal-card copy in a lane, NOT under `processed`, shows `unfiled · logged` when its card id (`SIG-W-<date>-<n>`) appears in the recipient desk's own board log, else `unfiled`. The board log is every file named `board_log.tsv` (case ignored) at the desk's top level or one directory down, excluding any path with `archive` in it. Filed copies show `filed` as today. Packets and direct messages are unchanged: nothing but filing is known about them |
| R3.2 | A desk with no readable board log never shows `logged`; `stats` says for how many desks with lane mail no board log was found. Never a guess |
| R3.3 | `--unfiled` keeps both kinds. A new flag `--unlogged` keeps unfiled rows that are not logged (packets included). `stats`' "unfiled by desk" shows the logged part, for example `HANS 13 (9 logged)` |
| R3.4 | Every non-TSV listing that prints a state ends with one legend line: `filed = moved to processed · logged = the desk's board log names the card · neither means read`. The TSV keeps its `state` column values and gains a LAST column `logged` (`yes` or empty) |
| R3.5 | Board logs are read once per desk per run. Total run time on the live tree is reported before and after (three runs each, `search vanke --since 2026-12-20`); more than double is a finding to report, not to hide |
| R3.6 | The report gives, on the live tree: unfiled lane cards, how many are logged, by desk |

## R4. Three request shapes the action test still misses (`inbox_census.action_typed`)

**Defect.** Declared on 12/23 as STILL UNRESOLVED or as known misses (`ACCEPTANCE_action_forms_2026-12-23.md`): each reads as NO action for a desk it asks.

| # | Condition |
|---|---|
| R4.1 | A remark in brackets inside the label does not end it: `ACTION SAM (note: urgent), HAWK: re-read the row` is ACTION in SAM's inbox AND in HAWK's; `ACTION SAM (at 16:00), HAWK: …` likewise. In BOND's inbox it is NOT action (every name is a known desk and BOND is not one) |
| R4.2 | A label that opens with a known desk and goes on with words that are not desk names leaves doubt, and doubt counts: `ACTION PROME and this desk: confirm`, `ACTION SAM and all desks: re-check` are ACTION in any desk's inbox |
| R4.3 | A line that STARTS with an ACTION label and holds a later `ACTION <NAMES>:` on the same line is tested once per label: `ACTION BOND: none required; … ACTION TERRY: tradeability read` is ACTION in TERRY's inbox and NOT in BOND's. The live file `AGENTS/TERRY/inbox/processed/2026-11-18_from-HANS_T16-ea-core-watch-fired.md` reads ACTION for TERRY |
| R4.4 | Nothing that reads ACTION today stops reading ACTION, and conditions L1 to L5, L7 and L8 of `ACCEPTANCE_action_forms_2026-12-23.md` still hold: the 40 existing tests pass with none edited, weakened or deleted (R2 and R3 output changes in `test_pmail.py` excepted, each listed). A line that does not START with an ACTION form stays as it reads today (quotes, bullets, mid-sentence) |
| R4.5 | **Measured footprint, by a script that only reads the live tree:** files whose label changes, by desk and by filed or unfiled; every UNFILED file that becomes ACTION, by path; proof that ZERO files go from ACTION to not-ACTION; per desk, the owner-unconsumed line's aged-ACTION count before and after. PROME decides with the numbers; the builder does not tune the rule to make them small |
| R4.6 | NOT attempted, stays declared: an answer that opens with "none" and then asks (`ACTION PROME: none now; please re-date the row`): no rule separates an ask from a remark there without guessing. The shorthand second addressee with no second ACTION word (`ACTION SAM: none; HAWK: re-read`) likewise. The report counts live lines of each shape |

## Neighbours considered

Ordinary: R1.1, R2.1, R3.1, R4.1 to R4.3 · overlap: a lane file that is filed AND has a log row (R1.1); a card logged by one desk and not another, merged in one row (the merged row counts logged copies, as it counts unfiled ones); a line with an existing bold form and a later plain label (R4.3, R4.4) · wrong owner: a role in the log for another desk's path is never applied (the key is the full path); a label naming only other desks (R4.1) · missing information: no log row (R1.1), unreadable log (R1.3), no board log (R3.2), a card id absent from the name (no `logged` mark) · concurrent activity: a desk filing mail or WALTER appending to the log during a run is seen as it stood at each read; the tool writes nothing, so N/A for writes (operation: one `records()` pass).

## Review

Consequential: R4 changes a shared test that feeds a boot line. ONE independent reader, with counterexamples of its own, on the finished diff before any of it is called fixed. Read counts: `inbox_census` action test, read 2 of its episode (read 1 was 12/23); `pmail.py`, read 1.

**State at the time of writing:** NOT IMPLEMENTED.
