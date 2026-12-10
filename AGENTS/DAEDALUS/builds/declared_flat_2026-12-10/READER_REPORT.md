# Reader report: DECLARED FLAT change to scripts/ledger_staleness.py (diff only)

Reader: independent Opus reader, 2026-12-10. Read-only against the repository. Fixtures are in `/tmp/claude-1000/s/485037974986/scratchpad/reader/` (`direct.py` = direct calls with fixed `now` = 2026-12-10 12:00 local (EST); `cli/` = fixture dirs, page `touch -d '60 days ago'`, fresh STATUS.md).

**Verdict: 3 BLOCKING findings.** Words that cancel the mark still quiet the page (F1), and so does an old banner kept quoted, struck through or commented out (F2): in both cases a page that should stay flagged goes quiet. A date at the edge of the calendar crashes the scan (F3).

## Findings

| # | Severity | Input (line in TRADE.md, page 60 days old) | Command | Actual output / rc | Expected |
|---|---|---|---|---|---|
| F1 | **BLOCKING** | `> **DECLARED FLAT — LIFTED 2026-12-01; long KRE puts opened, see below.**` | `python3 scripts/ledger_staleness.py --trade cli/C01_lifted` | `quiet +60d [DECLARED-FLAT dated 2026-12-01, lapses 2027-03-01]`, **rc=0** (the old script: `⚠️ STALE +60d`, rc=1) | STALE, rc 1. The page says the flat state ENDED and a position is open. |
| F1 | (same class) | `> DECLARED FLAT until 2026-11-01, then KRE puts` | `--trade cli/C04_until` | `quiet [DECLARED-FLAT dated 2026-11-01, lapses 2027-01-30]` rc=0 | STALE. The date is an END date that has passed. |
| F1 | (same class, direct call) | `DECLARED FLAT ENDED 2026-12-01` · `DECLARED FLAT — REVOKED 2026-12-01` · `DECLARED FLAT? NO — 2026-12-01 we hold puts` · `DECLARED FLAT-PENDING 2026-12-01` | `direct.py` D03, D42, D10, D11 | all `('DECLARED-FLAT', 'dated 2026-12-01, lapses 2027-03-01')` | None (stays flagged) |
| | | **Cause:** the gap `[^0-9\n]{0,12}` between the phrase and the date allows up to 12 LETTERS, which is enough for one word that cancels the mark. (`SUPERSEDED` and `NO LONGER,` escape only because they are longer than 12 characters.) **One-line fix:** make the gap non-alphanumeric: `[^0-9A-Za-z\n]{0,12}`. | | | |
| F2 | **BLOCKING** | An old banner kept for history under a new ACTIVE banner: `> **ACTIVE — position opened 2026-11-20.**` / `> Previous banner, kept for history:` / `> > DECLARED FLAT — 2026-10-10.` | `--trade cli/C02_preserved` | `quiet +60d [DECLARED-FLAT dated 2026-10-10, lapses 2027-01-08]` **rc=0** | STALE rc 1. The fleet does keep old banners (the self_flag comment records "a preserved original inside a struck banner" from the 10/22 survey). |
| F2 | (same class) | `> ~~**DECLARED FLAT — 2026-10-10.**~~ REOPENED 2026-12-01` (struck through) | `--trade cli/C03_struck` | `quiet [DECLARED-FLAT dated 2026-10-10, ...]` rc=0 | STALE |
| F2 | (same class) | `<!-- DECLARED FLAT — 2026-12-01 -->` then `ACTIVE: long puts` | `--trade cli/C05_htmlcomment` | `quiet [DECLARED-FLAT dated 2026-12-01, ...]` rc=0 | STALE. The mark cannot be seen on the rendered page. |
| F2 | (same class, direct call) | `\| DECLARED FLAT — 2026-12-01 \| x \|` (a table cell) · `> ❌ DECLARED FLAT — 2026-12-01 (revoked, see ACTIVE)` · the mark inside a fenced ``` code example | `direct.py` D09, D06, D08 | all quiet | None |
| | | **Cause:** the prefix `[^A-Za-z0-9]{0,12}` lets in `~`, `<!--`, `\|`, a nested `> >` and any emoji. **One-line fix:** `^﻿?\s*>?[^A-Za-z0-9~<\|>`]{0,12}DECLARED FLAT\b` (together with F1's gap). I checked that this still matches the real CORAL, MARCO and SHADE lines, the BOM, tab and plain forms, and every drill the author wrote; it rejects every F1 and F2 input except the code-fence and ❌ ones (a regex alone cannot catch the fence). | | | |
| F3 | **BLOCKING** (it crashes and does not fail closed; it breaks the fleet sweep) | `> DECLARED FLAT — 9999-12-31` (a "forever" placeholder) | `--trade cli/C11_y9999` | Traceback, `OverflowError: date value out of range` at line 615 (`d + timedelta`), **rc=1** (the old script: `⚠️ STALE`, rc=1). `0001-01-01` gives `ValueError: year 0 is out of range` at `d.timestamp()` (EST) | STALE. An exception in `--trade --all` stops the sweep and every later desk goes unchecked; rc 1 cannot be told apart from FINDINGS. **One-line fix:** wrap the lapse and timestamp arithmetic in `except (ValueError, OverflowError): return None`. |
| N1 | NOTE | Two dates on one line: `DECLARED FLAT 2026-01-01, re-affirmed 2026-12-01` | direct D20 | None (flagged) | Fails closed. This is the correct direction, but an owner who re-affirms by adding a date to the end of the line stays flagged with no message saying why. |
| N2 | NOTE | Boundary: mark `2026-09-11` at `2026-12-09 23:59:59` → quiet; at `2026-12-10 00:00:00` → None. Mark `2026-12-11` at `2026-12-10 23:59:59` → None; at `2026-12-11 00:00` → quiet | direct BOUNDARY | as stated | The mark is quiet from local midnight on day D until local midnight on D+90, so a mark exactly 90 days old is flagged. A1 says "0 to 90 days" (inclusive?) and A2 says "older than 90". The code is the stricter reading. Crossing a DST change is fine (mark 2026-02-01 lapses at local midnight on 2026-05-02). |
| N3 | NOTE | SHADE's `AGENTS/SHADE/TRADE.md:3` also carries a valid mark (`2026-11-29`, lapses 2027-02-27) | `declared_flat` on the live file | `('2026-11-29','2027-02-27')` | A12 holds today only because SHADE's page is not stale yet. The mark will quiet it once it ages. That is intended, but ACCEPTANCE names only CORAL and MARCO. |
| N4 | NOTE | Workbook mode: `declared_quiet` runs on every live stale file in any glob, gated only by basename. CARL's LEDGER_GLOB includes `sub_agents/*/workbook/*.md`, so a `POSITIONS.md` or `TRADE.md` there would be quieted in `--all` mode | read of the code; no such file exists today (`ls`) | n/a | A6 is tested only with a `.tsv` name. The gate is the file name, not the `--trade` scan. |

## Counterexamples that behaved correctly

| Case | Result |
|---|---|
| `--selftest` (after) | `LEDGER-STALENESS SELFTEST ✓ 56/56 ... + DECLARED FLAT`, rc 0. Before: `✓ 40/40`; all 40 old cases are unchanged |
| Fleet `--all` (workbook), old vs new script, same tree, run in-process | identical output, rc 1 both |
| Fleet `--trade --all` | exactly 2 rows change: CORAL `quiet [dated 2026-09-28, lapses 2026-12-27]`, MARCO `quiet [dated 2026-10-10, lapses 2027-01-08]`; total 2 → 0; rc 1 → 0 (A12 holds) |
| `--trade --all --quiet` | the ℹ️ line names CORAL and MARCO with their dates and lapse dates |
| C06 correct CORAL-shape mark (73d) | `quiet [DECLARED-FLAT dated 2026-09-28, lapses 2026-12-27]` rc 0 |
| C07 lapsed mark 2026-08-31 | `⚠️ STALE +60d` rc 1 |
| C08 `trade/TRADE.md` | quiet (it is a trade surface) |
| C09b mark + line-initial `RECONCILIATION REQUIRED — audit pending` | `⚠️ SELF ... [surface declares 'RECONCILIATION REQUIRED' ...]` rc 1 (A9 holds) |
| C10 mark + `# FROZEN 2026-10-01` banner | `FROZEN` rc 0 (FROZEN still takes precedence; nothing changed there) |
| C12 CRLF, C13 UTF-8 BOM, D16 tab before `>`, D15 NBSP before the date, D17 `2026-12-01T09:00` | quiet (correct) |
| C14 no mark | `⚠️ STALE` rc 1 |
| C15 symlink TRADE.md → a marked page | quiet (follows the target; the owner chose it) |
| D14 NBSP inside `DECLARED FLAT`, D34 double space, D18 `2026/12/01`, D19 `2026-9-28`, D38 `2026-12-011`, D37 `DECLARED FLAT v2 2026-12-01`, D35 Arabic-Indic digits, D32 13 decoration characters | None (fail closed) |
| D23 impossible first mark, valid second | None (the first mark governs; fails closed) |
| D21 fresh date first, old second; D22 fresh mark, then a lapsed one lower down | quiet (first-mark rule) |
| D24 mark on line 12 → quiet; D25 line 13 → None | |
| D26 `trade.md`, D27 `STATUS.md`, D28 `TRADE.md.bak` | None |
| D30 TRADE.md with `Cadence: SCHEDULED next_due=2026-11-01` (past) + fresh mark; D31 bare `EXEMPT-BY-CHARTER` + mark | None. The earlier misdeclared Cadence branches return before the flat branch, so a bad Cadence line cannot be rescued by a flat mark |
| D39 `**NOT** DECLARED FLAT — ...`, D41 `DECLARED FLAT (SUPERSEDED) ...`, D43 `DECLARED FLAT — NO LONGER, ...` | None |

## Changes outside the new branch

- Ordering in `declared_quiet`: the flat branch comes after the three Cadence branches and is reached only when none of them is declared. For a file with no DECLARED FLAT mark it returns None, exactly as before. The basename gate runs before any file read. **No change for unmarked files**; the fleet `--all` output is identical.
- Message text: the ℹ️ line changed from `(Cadence: declaration, WQ-147)` to `(Cadence: or DECLARED FLAT declaration; WQ-147, WQ-886)`, and the selftest ✓ line gained `+ DECLARED FLAT`. Grepping the `.py`, `.sh` and `.md` files found no script that parses either string (`docket_view.py` and `queue_parser_selftest.py` hit only on their own `SELFTEST ✓`). `validate_all.py` A7 runs `--selftest` and reads only its rc. Only old run records in `AGENTS/DAEDALUS/runs/` quote the old text.
- Selftest harness: the new drills append to `drills` and pin `fnow`; the 40 old cases pass unchanged.

## Not tested

- `--nudge` (it does not call `declared_quiet`; checked by reading the code, not run), `--writes` and `--abs-floor` together with a flat mark (the abs floor raises `any_stale`, and declared_quiet then quiets it the same way; not run).
- A git-tracked fixture: every fixture used mtime, not the git-commit time or the content clock.
- Timezones other than EST. F3's `0001` crash depends on a negative UTC offset; the `9999-12-31` crash does not.
- Case variants of the file name on a case-insensitive filesystem (this is Linux/WSL ext4).
- Non-`fixed` drill timing in the selftest across midnight.

## Follow-up read of the fix

**Verdict: 2 BLOCKING (B1, B2).** All of F1, F2 and F3 are fixed. Two new shapes still make a page quiet when it should stay flagged: a cancelling word placed AFTER the date on the mark line (B1), and an ACTIVE banner written as a heading above the mark (B2). B2 contradicts the code comment's own claim that any line standing above the mark, "an ACTIVE banner" included, keeps the page flagged.

Fixture tree: `/tmp/claude-1000/s/485037974986/scratchpad/reader/v2/` (`direct2.py` calls `declared_quiet` with `now` fixed at 2026-12-10 12:00 EST; `cli_*` = fixture dirs, page 60 days old). Every page carries the title `# X — TRADE surface` followed by a blank line unless the input says otherwise.

| # | Sev | Input (TRADE.md) | Command | Actual | Expected |
|---|---|---|---|---|---|
| B1 | **BLOCKING** | `> **DECLARED FLAT — 2026-10-10 — ENDED 2026-12-01: long KRE puts opened.**` | `python3 scripts/ledger_staleness.py --trade v2/cli_N01` | `quiet +60d [DECLARED-FLAT dated 2026-10-10, lapses 2027-01-08]`, **rc=0** | STALE rc 1. This is F1's cancelling word, moved past the date. The regex stops at the date and never reads the rest of the line. |
| B1 | (same) | `> **DECLARED FLAT — 2026-10-10.** ~~No position.~~ REOPENED 2026-12-01: long KRE puts` | direct2 N02 | `('DECLARED-FLAT', 'dated 2026-10-10, lapses 2027-01-08')` | None |
| | | One-line fix: return None when the remainder of the mark line (`line[m.end():]`) matches `(?i)~~\|LIFTED\|ENDED\|REVOKED\|REOPENED\|UNTIL\|NO LONGER\|SUPERSEDED\|ACTIVE`. That is a deny-list, so it narrows the hole without closing it. The alternative is to state this shape as part of the known limit, and the lead decides which. As written, the known limit covers a mark left UNCHANGED, not an owner who edits the mark line itself to say ENDED. | | | |
| B2 | **BLOCKING** | `# X — TRADE surface` / blank / `## ⚠️ ACTIVE — long KRE puts opened 2026-12-01` / blank / `> DECLARED FLAT — 2026-10-10.` | `--trade v2/cli_N03` | `quiet +60d [DECLARED-FLAT dated 2026-10-10, lapses 2027-01-08]`, **rc=0** | STALE rc 1. Every `#` line is skipped as a "heading", so a heading-shaped ACTIVE banner never blocks the mark. |
| B2 | (same) | `#ACTIVE long puts 2026-12-01` / `> DECLARED FLAT — 2026-10-10.` (no space after `#`) · `# ~~DECLARED FLAT — 2026-08-01~~` / `# REOPENED: long puts` / `> DECLARED FLAT — 2026-10-10` | direct2 N04, N05 | both quiet, dated 2026-10-10 | None |
| | | One-line fix: allow at most ONE heading above the mark, and only on the first content line, written `#{1,6}` followed by a space (the page title). This closes N03 and N05; N04, where the only heading is itself the banner, remains. All three live pages have exactly that shape (title, blank line, mark). | | | |
| N1 | NOTE | `# DECLARED FLAT — 2026-12-01` followed by a position table row `\| KRE 50P \| 10 \|` | direct2 N06 | quiet | Falls inside the stated known limit (the mark is the first line). Bounded by the lapse date. |
| N2 | NOTE | `# T <!--` / `> DECLARED FLAT — 2026-12-01` / `-->` / `ACTIVE long puts` (a comment opened on a heading line) | direct2 N07 | quiet | Contrived. It is the same skip-every-`#`-line class as B2; B2's fix does not close it. |
| N3 | NOTE (fails closed: a legitimate mark is rejected, no danger) | YAML front matter (`---`) · an empty `>` line · a one-line `<!-- owner -->` comment above the mark · `*DECLARED FLAT*` (single asterisk) · an emoji other than ⬜ (`🟢`) · `> ⬜ **DECLARED FLAT` (box before the bold) · a non-breaking-space indent · a setext title (`===`) | direct2 L01–L03, L05–L09 | all None | Acceptable for a check that fails closed. None of these shapes is in live use today. |

**Behaved correctly (actual outputs):**
- **F1 re-runs:** LIFTED, until, ENDED, REVOKED, "? NO", "-PENDING" → None. CLI C01_lifted → `⚠️ STALE`, rc 1.
- **F2 re-runs:** the old banner kept under ACTIVE, the struck mark, the HTML comment, the table cell, the code fence and ❌ → None. CLI C02_preserved → `⚠️ STALE`, rc 1.
- **F3 re-runs:** `9999-12-31` and `0001-01-01` → None with no crash. CLI C11_y9999 → `⚠️ STALE`, rc 1. `1969-12-31` → None.
- **Dates:** a mark dated today → quiet; dated tomorrow → None; split across two lines → None; full-width and Arabic-Indic digits → None.
- **Line handling:** 11 `#` lines and the mark on line 12 → quiet; BOM + heading + mark → quiet; CRLF throughout → quiet; `**DECLARED FLAT** — 2026-12-01` → quiet.
- **Live pages:** `declared_flat` on CORAL → (2026-09-28, 2026-12-27), MARCO → (2026-10-10, 2027-01-08), SHADE → (2026-11-29, 2027-02-27), MIDAS → None.
- **`--selftest`:** `LEDGER-STALENESS SELFTEST ✓ 65/65 cases behaved [... + DECLARED FLAT]`, rc 0.
- **Fleet `--all`, HEAD vs working tree, run in-process on the same tree:** 494 lines each, no diff, rc 1 both. My before copy is byte-identical to HEAD.
- **Fleet `--trade --all`:** only the CORAL and MARCO rows change (STALE → quiet); total 2 → 0; rc 1 → 0.

**Not tested:** anything outside `declared_flat` and `DECLARED_FLAT_RE`, including the new selftest drills' wording; `--nudge`, `--writes` and `--abs-floor` combined with a mark; git-tracked fixtures; timezones other than EST; TRADE_BOOK.md and POSITIONS.md under the new rule (same function, name-gated only).

## Last pass

**Verdict: 1 BLOCKING (B3).** The fixes for B1 and B2 hold against my inputs. B3: the void rule recognises only a padded ISO date or `d/d` as a second date, so the same cancelled mark written with any other date form still quiets the page. This falls outside the three stated limits, because (b) covers only "ended in words with no date". One-line fix: `FLAT_VOID_RE = re.compile(r"~~|\d")`, which treats any digit after the mark's date as voiding it. The live CORAL, MARCO and SHADE mark lines have no digit after the date, so all three stay honoured.

Script: `/tmp/claude-1000/s/485037974986/scratchpad/reader/v2/direct3.py` (`now` fixed at 2026-12-10 12:00 EST). Every page has the title `# X — TRADE surface` and a blank line unless the input says otherwise.

| # | Sev | Input (mark line or page) | Command | Actual | Expected |
|---|---|---|---|---|---|
| B3 | **BLOCKING** | `> **DECLARED FLAT — 2026-10-10 — ENDED Dec 1: long KRE puts opened.**` | `python3 scripts/ledger_staleness.py --trade v2/cli_V01` | `quiet +60d [DECLARED-FLAT dated 2026-10-10, lapses 2027-01-08]`, **rc=0** | STALE rc 1 |
| B3 | (same) | `ENDED 1 December 2026` · `ENDED 2026-12-1` · `ENDED 2026‑12‑01` (U+2011 hyphens) · `ENDED 20261201` · `ENDED 12.01.2026` · `ENDED 12-01, puts on`, each after `> DECLARED FLAT — 2026-10-10 — ` | direct3 V02 to V07 | all `('DECLARED-FLAT', 'dated 2026-10-10, ...')` | None |
| N2 (still open, contrived) | NOTE | `# T <!--` / `> DECLARED FLAT — 2026-12-01` / `-->` / `ACTIVE long puts` (a comment opened on the title line hides the mark; the rendered page shows ACTIVE) | direct3 H03 | quiet | None. Not among the three stated limits; the lead decides. |
| re-run B1 | ok | `... 2026-10-10 — ENDED 2026-12-01 ...` · `... ~~No position.~~ REOPENED 2026-12-01` | direct3 R-B1a, R-B1b | None, None | None |
| re-run B2 | ok | title + `## ⚠️ ACTIVE ...` above the mark · `# ~~DECLARED FLAT~~` + `# REOPENED` above the mark | direct3 R-B2a, R-B2c | None, None | None |
| fresh, ok | ok | `<del>...</del> REOPENED 12/1` → None · `<s>**DECLARED FLAT — 2026-10-10**</s>` → None · `ENDED 12/1/26` → None · full-width ISO second date → None · a second bare `#` heading → None · an NBSP-led ACTIVE line → None · a zero-width-space line → None | direct3 V08 to V11, H02, H04, H05 | as stated | stays flagged |
| fresh, ok | ok | a whitespace-only line above the mark → quiet · `## DECLARED FLAT — 2026-12-01` under the title → quiet | direct3 H01, H06 | quiet | quiet |
| fail closed | NOTE | `(first declared 2026-09-28)` after the date · `1/2 size` on the mark line · title + `## Status` + mark | direct3 L01 to L03 | None | A legitimate mark is rejected. No danger, and none of these shapes is in live use. |
| live | ok | CORAL, MARCO, SHADE TRADE.md | `declared_flat(..., time.time())` | (2026-09-28, 2026-12-27) · (2026-10-10, 2027-01-08) · (2026-11-29, 2027-02-27) | honoured |
| selftest | ok | | `--selftest` | `✓ 68/68`, rc 0 | 68/68 |
| fleet | ok | | `--trade --all --quiet` | 2 DECLARED-FLAT ℹ️ entries (CORAL, MARCO), rc 0 | as A12 |

No crash on any input. **Not tested:** anything outside the two changed rules; the whole-fleet `--all` output (not re-diffed on this pass); timezones other than EST.
