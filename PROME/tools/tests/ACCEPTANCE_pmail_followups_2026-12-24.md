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

**State at the time of writing:** NOT IMPLEMENTED. (Current state: § Completion note at the end.)

## Amendment 1, written before the second build step (2026-12-24 13:57 ET, `date`; PROME prome-a29)

The builder stopped on one conflict and reported one footprint PROME had not foreseen (`REPORT_pmail_followups_2026-12-24.md`, first table). Both are PROME's conditions at fault, not the build. Decided on the measured numbers:

| # | Condition as amended | Why |
|---|---|---|
| R2.2 (replaced) | Packets merge by sender and file name, as before this build. A merged packet row whose copies do NOT all carry the same subject line, once desk names are left out of the comparison, says `subjects differ` on the row. Signal cards merge by card id as today. R2.4's count is the count under this rule | R2.2 as first written split 520 of 637 multi-copy groups, because senders write the recipient's name into the subject; one packet to 29 inboxes showed as 29 rows. That undoes the merging B1 was built for. The marker keeps what R2.2 was for: a reader can tell when a merged row is not one text |
| R2.5 (replaced) | The report gives the live count of merged packet groups that carry the `subjects differ` mark | follows R2.2 |
| R4.3 (stands) with R4.4 (one exception) | R4.3 is built. The last case of the existing test `test_l7_start_of_line_only` (`ACTION HAWK: none. ACTION SAM: do` in SAM's inbox) changes its expected value from not-action to ACTION, and that is the ONLY existing assertion in `test_action_forms.py` that may change. Condition L7 of `ACCEPTANCE_action_forms_2026-12-23.md` is narrowed by exactly this: a later `ACTION <NAMES>:` label on a line that itself STARTS with an ACTION form is tested; quotes, bullets and mid-sentence forms on lines that do not start with an ACTION form stay out of scope | Measured by the builder's scratch version: one live file gains ACTION (the HANS packet of 11/18 that asks TERRY for a tradeability read), none lose it, and no other case of the 17 in the file fails. A real request read as no request is the defect this tool's filter exists to avoid |

R3 stands as built. Known and declared: on the live tree today no unfiled card is logged (0 of 113), so the `logged` mark has no live case at this hour; the matcher is shown to work on filed cards (10,440 of 11,089 found in their desk's log).

## Amendment 2, written before the third build step (2026-12-24 13:58 ET, `date`; PROME prome-a29): R5, the `ASK` form

**Found by using the tool, not by the build.** `pmail.py box HAWK` showed PROME's own packet of this morning (`AGENTS/HAWK/inbox/2026-12-24_from-PROME_n6-is-will-queue-981-two-questions.md`, whose request line starts `**ASK HAWK, at your next session …:**`) with no ACTION word. The action test knows the word ACTION only. The fleet's text canon names both (`AGENTS/DAEDALUS/BLUEPRINTS/STRICT_TEXT.md`: "Packet ACTION/ASK lines"). PROME's rough read-only count on the live tree, top-level packets, first 4,000 bytes: 518 files hold a line starting with an ASK form; in 365 of them that line asks for something and the file reads NOT action (363 filed, 2 unfiled; the count's pattern missed long labels such as HAWK's, so it is a floor). This is larger than every R4 shape together.

| # | Condition |
|---|---|
| R5.1 | In a top-level packet, a line in the first 4,000 bytes that STARTS with an ASK form and asks for something makes the file ACTION. The forms: `ASK` or `ASKS` in capitals as a whole word, optionally opened by `**` or `## `, followed by a colon at once (`**ASK:**`, `ASK:`) or by a label and then a colon (`ASK PROME:`, `**ASK (TERRY):**`, `**ASK 1:**`, `ASK — PROME:`, `**ASK HAWK, at your next session (the 12/29 wake, DOCKET line 1844, is soon enough), reply by packet to …:**`). `ASKED`, `ASKING`, `Ask` and `ask` are not forms |
| R5.2 | The no-ask words stay negative: `**ASK:** none`, `ASK PROME: none owed`, `**ASK (TERRY):** n/a`, `ASK: no action` read as no request |
| R5.3 | Whose request it is follows the plain ACTION label rule, for the bold and heading forms too (this form is new, so the bold ACTION asymmetry declared on 12/23 is NOT copied): a label that names only known desks, none of them the inbox's desk, is not this desk's; the inbox's desk anywhere in the label counts; a label with no desk name, or any doubt, counts. So `**ASK (TERRY):** a tradeability read` is ACTION in TERRY's inbox and not in PROME's; `**ASK:** adopt or decline` and `**ASK 1:** …` are ACTION in whichever inbox holds them |
| R5.4 | Nothing that reads ACTION today stops reading ACTION; lane files and Direct Messaging files are untouched; a line that does not START with an ASK form is ignored, as for ACTION. The existing tests pass with no further assertion changed |
| R5.5 | **Measured footprint, read-only, against the code as it stands after the second step:** files that gain ACTION, by desk and by filed or unfiled; EVERY unfiled file that gains it, by path; proof that zero lose it; per desk, the owner-unconsumed line's aged-ACTION count before and after, and the boot line's text before and after. PROME decides on the numbers whether R5 ships; the builder does not tune the rule |

**Neighbours.** Ordinary: R5.1 · overlap: a file with an ACTION line that says none and an ASK line that asks (reads ACTION); a file with both asking (unchanged) · wrong owner: R5.3 · missing information: an empty rest with the asks on the lines below (`**ASK:**` alone on its line counts, as the ACTION forms do) · concurrent activity: N/A, a pure function of one file's text and its inbox path.

**Consequence named before the build:** the aged-ACTION count on the boot line can rise for desks holding old unfiled ASK packets (PROME's rough count: one at CATO of 10/31, one at RAV of 10/02). That count only makes a desk a CANDIDATE for a drain-only wake; it launches nothing by itself.

## Amendment 3, written before the fix step (2026-12-24 14:09 ET, `date`; PROME prome-a29): the four WRONG rows of the independent read

The read: `PROME/reports/2026-12-24_reader-ledger_pmail/RESULT_LEDGER.md` (one Opus reader, about 95 cases of its own, old against new on every live mail file): 4 WRONG, 11 WEAK, 21 AGREE; zero files lose ACTION, confirmed by its own run. Only the four WRONG rows are fixed. The WEAK rows are declared residue in the completion note.

| # | Reader's row | Condition for the fix |
|---|---|---|
| F1 | 1 (R1.1): `load_delivery` drops 414 log rows whose time stamp does not parse, so 383 filed lane files show no role where the log says ACTION (120) or INFO (263), and nothing says so | `inbox_census.load_delivery` gains ONE optional parameter. Without it the function returns exactly what it returns today, for every caller (the boot line's `desk_backlog` is not edited and `test_owner_unconsumed.py` passes unedited). With it, a row whose stamp does not parse is kept with its role and no date. `pmail.py` asks for those rows and uses only their role. `stats` says how many log rows had an unreadable stamp. The report's R1.5 numbers are corrected. This is the ONE permitted edit in `inbox_census.py` outside the action test |
| F2 | 2 (R4.3, L7): a later label on a line counts by the doubt rule, so `ACTION BOND: none. See the ACTION TERRY line below: it is for them` reads ACTION for BOND | A LATER label on a line counts ONLY for a desk named in that label, and only when its rest is not a no-ask. Doubt never counts for a later label. So in BOND's inbox both `ACTION BOND: none. See the ACTION TERRY line below: it is for them` and `ACTION BOND: none required; ACTION TERRY at next session: tradeability read` are NOT action; the second IS action in TERRY's inbox; the live HANS file of 11/18 still reads ACTION for TERRY. The builder's own step-two test of a later `ACTION SAM and all desks` label changes to match (not action for a desk it does not name). The first label on a line keeps every rule it has |
| F3 | 3 (R5.2): `**ASK PROME (ref: L12):** none` reads ACTION | For the ASK form the label ends at the first colon OUTSIDE brackets, and only that reading is used: `**ASK PROME (ref: L12):** none` is not action; `**ASK PROME (ref: L12):** re-date the row` is ACTION for PROME. An unclosed bracket falls back to the plain reading (doubt counts). The ACTION forms keep their both-ways reading, which protects asks that counted before |
| F4 | 4 (R2.2 as amended): subjects `SAM: spread +5%` and `HAWK: spread -5%` merge with no mark | `subjects differ` compares the subject lines with desk names removed and everything else kept (signs, digits, punctuation), runs of spaces collapsed. The report gives the new live count of marked rows |
| F5 | all | Tests for F1 to F4. The three suites pass. Footprint again, read-only: against HEAD, files gaining ACTION and proof that ZERO lose it; and every file whose label differs between the step-three build and this one, by path |

**Review.** F2 and F3 change what the action test means after the read, so ONE more read follows, bounded to this step's diff, with the reader's own counterexamples: the THIRD read of the action test's episode (12/23, today's, this one), which is the ceiling. Whatever that read leaves open is fixed only as declared residue or withheld; no fourth read without Will's word.

## Completion note (2026-12-24 14:17 ET, `date`; PROME prome-a29)

reads: `inbox_census` action test 3 of 3 (12/23; today's result read; today's fix read): the ceiling. `pmail.py` 2 (today's two). No further read without Will's named word.

| State | What it covers |
|---|---|
| **IMPLEMENTED** | R1 to R5 and F1 to F5, by one shadow clone (Opus) in four steps from this file; its report: `REPORT_pmail_followups_2026-12-24.md`. Plus ONE line by PROME after the last read (below) |
| **TESTED** | 69 tests in the three suites, run by PROME after every step and after its own line; `test_owner_unconsumed.py` unedited; three existing assertions changed, each named in the report. PROME's own old-against-new run on the live tree after the last line: 24,001 mail files, 0 lose ACTION, 388 gain it (387 by the ASK form, 1 by a later label), 3 of them unfiled (CATO 10/31, RAV 10/02, HAWK 12/24) |
| **INDEPENDENTLY VERIFIED** | By two Opus readers with cases of their own (`PROME/reports/2026-12-24_reader-ledger_pmail/RESULT_LEDGER.md`: 4 WRONG, 11 WEAK, 21 AGREE; `FIX_LEDGER.md`: 1 WRONG, 6 WEAK, 13 AGREE). Verified: zero files lose ACTION (each reader's own run on every live file, and 200,000 random lines); R1.2 to R1.4, R2.1, R2.3 to R2.5, R3.1 to R3.6, R4.1, R4.2, R4.5, R4.6, R5.1, R5.3 to R5.5, F1, F3, F4; `load_delivery` without its new parameter returns what HEAD's returns (live log, 12 built logs, 400 random); the boot line's text is unchanged; the aged-ACTION count rises for CATO (17 to 18) and RAV (1 to 2) only |
| **STILL UNRESOLVED / NOT VERIFIED** | **The last line is unreviewed.** The fix read found F2 not met: in a later label an ordinary lower-case word matched a desk's name (`ACTION BOND: none. ACTION TERRY on the bond trade at the open: price it` read ACTION for BOND; no live file). PROME changed one line of `_asks_later` to match the desk's name in capitals only, the fix the reader named and tried on a scratch copy, and added two cases to `test_f2_…`. That line was written after the final read: IMPLEMENTED and TESTED, never independently verified. Its failure direction is known: it can only make a later label count LESS, back toward HEAD's behaviour, and no packet that counted at HEAD depends on it. DOCKET line 1879 |

**Declared residue, not fixed (dated 2026-12-24 14:17 ET; the readers' WEAK rows, by ledger and row).** None has a live unfiled case today.

| Kind | Shapes |
|---|---|
| Requests still read as NO request | an answer that opens with "none" and then asks (R4.6; 330 live lines at most, upper bound) · a second addressee with no second ACTION word, `ACTION SAM: none; HAWK: re-read` (16 live lines, all filed) · `ASK SAM: none; ASK TERRY: read`, and ASK mixed with ACTION on one line (RESULT 7) · `ACTION BOND: none; ACTION ALL DESKS: re-check` (RESULT 8) · an unclosed bracket before a later name (RESULT 9) · an ASK or later-ACTION label with a bracketed remark and no colon until a later "Default: none" (FIX 2, 3) · a bare `## ASK` heading with no colon: 164 filed files, some of which ask nothing (builder's report, R5) · requests in bullets, quotes and mid-sentence (L7, unchanged) |
| Text that reads as a request and is not | a first label with a date or "by Friday" after a known desk counts in every inbox holding a copy (RESULT 5; R4.2's letter) · `ASK HAWK, at your next session:` in another desk's inbox, `ASK OF TERRY:`, a numbered `ASK 1 (SAM):` (RESULT 6) · market wording such as `ASK 101.5 vs BID 101.2 at 16:00: …`, `ASK-SIDE liquidity thinned: …`, `**ASK** none. Source: …` (RESULT 10) · `**ASK — nothing to decide, one thing to track:**` (one filed packet) · a later label that names the desk only as a remark, `ACTION TERRY will copy BOND when done:` (FIX 4) |
| The mail tool | the action test reads 4,000 characters while `pmail` reads 6,000 bytes and the boot line 8,000, so a request past a long run of multi-byte text can show in one and not the other (RESULT 11, older than this change, 0 live files) · one unreadable sub-directory hides a desk's board log (RESULT 12) · 5 delivery-log rows carry `processed/` in their own path and never match; one shows a different role (RESULT 13) · a tab in a FILE NAME breaks that TSV row (RESULT 15, older) · a later bad-stamp log row with an empty role erases an earlier ACTION for the same path (FIX 6, no live path) · a stamp of year 1 stops the tool, as it stops HEAD's loader (FIX 7, no live row) · `subjects differ` ignores letter case when removing desk names (FIX 5) · the `logged` mark has no live case today (0 of 113 unfiled cards) · searches take about 5.5 seconds against 3.7 before |

**What the request filter is now.** `pmail.py --action` and the role word see the ACTION forms, the ASK forms, a later ACTION label that names the desk, and WALTER's delivery-log role for lane files. It is still NOT a complete work list: the first row of the residue table is what it misses. A desk still reads its whole inbox.
