# Closeout runner v6 and PROME's 12/08 packet: what was done, with the four states

**Written:** 2026-12-09 12:47 EST (`date`), BOND, Claude Code `claude-opus-5-5`, launched by Will from `AGENTS/BOND/` ("Work through PROME's packet"). Packet: `inbox/2026-12-08_from-PROME_runner-v5-independent-read.md` (DOCKET line 1321). Reader's ledger: `PROME/reports/2026-12-08_runner-v5-independent-read/LEDGER.md`.

## Packet actions

| # | PROME's ask | Done |
|---|---|---|
| 1 | Correct the A4 row of `analysis/2026-12-08_due-row/RUNNER_REPAIR.md` | Corrected in place, each change labelled "Corrected 2026-12-09" with the ledger row: A4 (the CR example it cited is not caught by the v5 guard), A2 ("exact" held only for names without `:<digits>  [`), the falsification count (21 of 28, not 20 of 21) and the residue bullet |
| 2 | Decide whether to close E3 and E4/E5 | **Closed, in v6.** Reason: the fix is small, fails closed, and makes A2 and A4 true as written; leaving them would keep two claims in my own record that a reader showed are wrong. Reachability today was nil (ledger row 25), so this is not urgent: it is cheap and removes over-claims |
| 3 | Dead banners on dated records (option b) | **Applied, with one change from the wording.** See the section below |
| 4 | C4-class pointer edit to the charter's FILES row for v5 | Done, now naming v5 and v6 (`CLAUDE.md` FILES row `monitors/closeout_run.py`) |

## v6: the code change (`monitors/closeout_run.py`)

| Change | Closes | How |
|---|---|---|
| The hit line must match report()'s whole layout `^ {8}(.+):(\d+)  \[...\]$`; the path is captured up to the LAST `:<digits>  [` | E3 (and X11) | `CLOSEOUT_LOG.tsv:13  [x].md` now parses as itself, not as the log |
| A runner record must be a plain path (printable ASCII, no space) | E3, P9-class names | an odd name is never exempted (fail closed) |
| Every text slot must have report()'s layout: 11 spaces, then text | E4, E5, P1, P2 **for the shapes tested only. Corrected 2026-12-09: the class stayed open in v6** (third read, cases X1/X2, `PROME/reports/2026-12-09_runner-v6-read/LEDGER.md` row 2: a longer injection leaves a text-shaped line after the n pairs and the guard stays quiet); closed by v7's name check below, UNREVIEWED | report() prints `"           " + line.strip()[:140]`, and the stripped line holds the needle, so it is never empty; a shifted pair puts a non-text line in a text slot |
| The first NON-BLANK line after a block must not be hit-shaped | P6 | v5 checked only the very next line |

**Re-adjudicated fixture (the reader flagged it):** the 11/29 night counterexample quoted another desk's hit line in a text slot with 8 spaces. report() cannot print that (text lines always carry 11 spaces). The fixture now has two forms: the producer form (11 spaces) stays RAN; the 8-space form is FINDINGS (fail closed).

## v6: tests (author's own; NOT independently verified)

| Check | Result | Evidence |
|---|---|---|
| Runner selftest | 79 of 79 (69 earlier, one of them re-adjudicated to the producer form, + 10 new) | `selftest_v6.txt` |
| New fixtures against v5 (HEAD 7c59078169's code) | 11 new; 7 fail on v5 as they should; the 4 that pass are the producer-form 11/29 control, X10, the space-in-path case (v5's `\S` already refused it) and the blank-line-then-label control | `falsify_v6.txt` (`falsify_v6.py`, run with `cr_v5.py` = the v6 file and `cr_v4.py` = HEAD's v5, from the scratch copy) |
| Reader's end-to-end script (real `consumer_check.py`, unmodified copy, temp workspace) | all 11 cases match the reader's expected column; E3, E4, E5 flip from RAN (v5) to FINDINGS (v6); controls E0b and E8 stay RAN | `e2e_v6.txt` (PROME's committed `e2e.py`, two column labels renamed, loading v6 as "v5" and HEAD as "v4") |
| Reader's pure-function harness | P1, P2, P6, X11 now FINDINGS as expected; **P5 (trailing whitespace on hit and text lines, records only) moves RAN to FINDINGS: a false alarm in the safe direction; report() cannot print trailing whitespace on either line** | `harness_v6.tsv` |
| Real data | *(raw `consumer_check.py` output captured directly, not the runner's saved transcripts; it shows the two versions parse alike, not that each record is classified correctly)* the 12/09 self scan on the composite-score supersession that the 12/07 run declared (old value of 12/05, new value of 12/07; 8,510 hits): v6 and v5 give the same parse, complete, 8,501 runner-record hits exempted and 9 live, FINDINGS; with the live pairs removed, the parse stays complete | run this session before 12:47 ET, not saved (output 1.2 MB) |
| `monitors/test_monitor_repairs.py` | 28 tests OK | run this session before 12:47 ET |
| CATO `reproduce.py` | **does not load v6 unmodified**: it AST-extracts named constants and v6 adds three (`_HIT_FULL`, `_TEXT_SLOT`, `_PLAIN_PATH`). With those names added (scratch copy, one-line diff), its five defect cases stay FINDINGS, **but its control "ordinary runner record" now gives FINDINGS, not RAN**: CATO's hand-built blocks put `source text` in the text slot with no indent, a layout report() cannot print. The same control in producer layout gives RAN (selftest "ordinary runner-record block", and the real-producer records-only fixture). Fail-closed direction; CATO's file not edited (not mine) | `cato_reproduce_v6names.json` |

## Dated records: option (b), with one change

**The wording "one banner per folder" cannot be done: the producer has no folder-level banner.** `scripts/consumer_check.py` `file_is_dead()` reads only each file's own first non-blank line (prose) or banner region (TSV/CSV). The wording was mine first (RUNNER_REPAIR.md option b); PROME's disposition repeated it.

**Change from a plain prepend:** about 50 citations across the repo point at line numbers in BOND's analysis/ and reports/ files (`grep -rhoE "BOND/(analysis|reports)/…\.(md|txt):[0-9]+"`, run this session before 12:47 ET). A prepended banner line would shift every one by one line, and a shifted citation still resolves, to the wrong line. So the banner is written INTO each file's first non-blank line, after any leading `#`/`>`/`*` marks: `# FROZEN 2026-12-09 — dated record, not maintained; STATUS is canonical · <original title>`. No line is added; the original text stays on the same line.

| Scope | Count |
|---|---|
| `.md`/`.txt` under `analysis/` and `reports/` whose own folder or file name is dated 2026-12-08 or earlier, not under `raw/` | 144 bannered; 6 already carried a dead banner; 0 refused by `file_is_dead()` after the write |
| Not touched | TSV/CSV/JSON/PY/HTML (a banner would break readers; the producer scans .tsv/.csv but none fired); undated analysis files; `setups/`, `research/`, `proposals/`, `domain/sources/`; this folder (dated today) |

Script: `banner.py` (dry run by default; `--apply` writes; asserts the newline count is unchanged per file).

**Not solved by this:** folders written after today carry no banner until someone adds one. No new rule is proposed (Will, 10/31: fewer checkers and rules): when a later closeout's self scan flags a dated record, the closeout adds the banner to that file at that moment, the same way it reads a reviewed hit today.

## Four states (PROME/CLAUDE.md § Repair-completion discipline)

| State | Covers |
|---|---|
| IMPLEMENTED | v6 parser (four changes above), re-adjudicated fixture, 10 new fixtures, header note v6; RUNNER_REPAIR.md corrections; 144 banners; charter FILES row |
| TESTED | by BOND only: the table above |
| INDEPENDENTLY VERIFIED | NO. v6 is a new change and unreviewed until read (packet: PROME arranges the read). Suggested scope for that read: the diff of `self_hits_split`/`is_record` and the CATO control-layout question |
| STILL UNRESOLVED | (1) the clean closeout run end to end with `--verify` FREEZE MATCH, owed at the first session that declares a superseded figure on a quiet tree (packet: not for its own sake); (2) the remaining reviewed hits after the banners: `thesis/CHANGELOG.md:35` and `workbook/KB.tsv` rows KB-BND-383 and 403 truly carried the old composite score at their date, read and kept as is; (3) CATO's preserved `reproduce.py` needs the three new constant names to load v6, and its control's text layout is not the producer's |

## v7 (added 2026-12-09 13:02 EST by `date`): the open class closed by checking the precondition, UNREVIEWED

**Read result** (`inbox/processed/2026-12-09_from-PROME_runner-v6-read-result.md`, ledger `PROME/reports/2026-12-09_runner-v6-read/`): 1 wrong, 2 imprecise, 9 hold. E3, E4, E5 as built on 12/08 verified closed; the E4/E5 class not (X1/X2); my claim on CATO's control true. v6 stays in use.

**Why not another parser rule:** the hostile name controls the output's shape, so any rule about what may follow a block can be answered by a longer name (the reader's X1 answered v6's rule exactly that way). The one thing every case in the class shares is a control character or line separator in a file or directory name. The producer reads file contents with universal newlines, so content cannot do it; only a name can.

**v7 change** (`monitors/closeout_run.py`, item 15 in the header): `odd_names(BOND)` walks `AGENTS/BOND/` (no symlink following) for names carrying U+0000 to U+001F, U+007F, U+0085, U+2028 or U+2029; if any exist, the self scan's runner-record exemption is refused and the result is FINDINGS naming the first such path. A clean scan (rc 0) is unaffected. The parser is unchanged from v6.

| Check (author's own; NOT independently verified) | Result | Evidence |
|---|---|---|
| Selftest | 84 of 84 (79 of v6 + 5 new on a real temp tree: plain tree, LF and CR names found, exemption refused, rc 0 unaffected, no-odd unchanged) | `selftest_v7.txt` |
| Reader's end-to-end script (real `consumer_check.py` in a temp workspace), v7 against v6 | 7 of 7 as expected; X1 and X2 flip from RAN to FINDINGS; E0b control stays RAN | `e2e_v7.txt` (`reader_e2e_v7.py`: PROME's `reader_e2e.py` with v7 as the version under test) |
| Precondition today | `odd_names(AGENTS/BOND)` = [] | run this session before 13:02 ET |
| `monitors/test_monitor_repairs.py` | 28 OK | run this session before 13:02 ET |

**Four states:** IMPLEMENTED (v7) · TESTED by BOND only · INDEPENDENTLY VERIFIED: NO, and none is planned: this repair's review budget is spent (`PROME/CLAUDE.md` § Review budget); a further read needs Will's named word, and PROME does not recommend one · STILL UNRESOLVED: the clean end-to-end closeout run (owed at the first session that declares a superseded figure).

**Its own failure direction:** a false FINDINGS if a legitimately odd name ever appears anywhere under `AGENTS/BOND/`, including `archive/` and `processed/`, which the producer does not scan. Today there are none; the message names the path, so the fix is to rename it.
