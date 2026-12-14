# Shared base-rate script (WQ-904 A as amended) — RESULT

**Written 2026-12-12 20:40 ET (`date`)** by DAEDALUS, spawned by PROME session prome-e5b (laptop, Claude Code, Opus 5.5). Acceptance written first: `ACCEPTANCE.md` (20:35 ET; A5 corrected 20:38 ET before delivery, reason in that file).

## Where and how
- Script: `FORGE/tools/market-data/base_rate.py` (281 lines; sha256 99903439a97dff51… by `sha256sum` at 20:39 ET). **UNCOMMITTED: FORGE is PROME's directory; PROME commits it.**
- TERRY's command (any cwd; bare `python3` re-execs under `.venv` through `fetch.py`):
  `python3 FORGE/tools/market-data/base_rate.py <TICKER> --below <LEVEL> | --above <LEVEL> [repeatable] --date <card date YYYY-MM-DD> | --sessions <N> [--since YYYY-MM-DD]`
- Method: KREW's `AGENTS/KREW/collection/odds/base_odds.py` (3f74c2d05e), copied not imported (PAT-197), generalised to any ticker, live pull, explicit direction, a separate finish-on-the-date line, a stated minimum.
- Data: one yfinance request per run, `period="max"`, `auto_adjust=False` (split-adjusted, not dividend-adjusted; KREW's KRE.csv is the same basis). `fetch.price_history` was not used: it pulls a fixed day count, dividend-adjusts and rounds to cents. `fetch.py` supplies the venv self-heal, the holiday table and the futures-root list.
- Exit codes: 0 computed · 1 every figure INSUFFICIENT HISTORY · 2 input refused or NO DATA · 3 SOURCE REFUSED.

## Acceptance results (author-run; see states below)
| # | Result | Evidence |
|---|---|---|
| A1 label on every rate | PASS | `RUN_KRE.txt`, `RUN_WAL.txt`; test `test_ordinary_labels` |
| A2 finish line separate, never combined | PASS | same; code has no expression combining `r` and `f` |
| A3 counts and date range always | PASS | every RUN file; `test_insufficient_history` |
| A4 INSUFFICIENT HISTORY with stated minimum | PASS | CRWV live (410 starting days, rc 1); `test_min_starts_binding_alone`, `test_long_window_needs_thirty_independent` |
| A5 explicit direction; already-beyond | PASS after correction | KRE `--below 65`: notice printed, Reached 99.4%, Finished 74.7%; `test_already_beyond_computes_and_flags` |
| A6 today's unfinished bar dropped | PASS (synthetic only; Saturday run, no live case) | `Clean` tests, injected clock |
| A7 NO DATA rc 2; SOURCE REFUSED rc 3, one request | PASS | ZZQXW live rc 2; `test_source_refused_one_request` (1 call) |
| A8 `--date` session count with holidays | PASS | KRE `--date 2026-12-31` = 13 sessions, 2026-12-25 skipped (KREW's horizon); Thanksgiving week 4; past 2027 refused |
| A9 futures, FX, index, bare roots, non-US refused | PASS | CL=F live rc 2; `Symbols` tests |
| A10 no desk probability, no lean, no recommendation | PASS | label text; regex in `test_ordinary_labels` |
| A11 KRE reproduces KREW's 12/11 figures | PASS, exact | below $60: 32.1% / 27.7% vol-matched; $68.32: 8.7% / 2.5%; $65: 36.4% / 22.8%; 3,745 and 1,421 starting days; equal to `AGENTS/KREW/collection/odds/RESULT_2026-12-11.txt`; offline `KrewReproduction` test runs KREW's script on its own CSV and matches |
| A12 one single stock runs | PASS (function test only) | WAL, 20 sessions, `RUN_WAL.txt` |
| A13 live Yahoo, MIRROR named, as-of printed | PASS | every RUN header |

Tests: `.venv/bin/python -m unittest AGENTS/DAEDALUS/builds/base_rate_2026-12-12/test_base_rate.py` → 21 tests OK (20:39 ET). Mutation checks: the clock cutoff, the label and both minimum constants were each altered in-process; the matching test failed each time (the first `MIN_STARTS` mutation was MISSED by the existing test, so `test_min_starts_binding_alone` was added and then caught it).

## Differences from KREW's figures, explained
- None at KREW's settings. **The default sample is all history the source returns, not KREW's 2012 start:** KRE below $60 in 13 sessions reads 35.5% over 2006-06-22 to 2026-12-11 against 32.1% since 2012 (the 2008-09 crisis windows are in the first). The sample window moves the figure; the output always prints it; a desk that has a stated window gives it to TERRY as `--since`.
- New beside KREW's: the "Finished" line (KRE below $60 at session 13: 18.7%, vol-matched 16.6%), and the already-beyond notice.

## Limits (carried into the memo and TERRY's packet)
- A one-stock test (WAL) shows the script runs, not that its odds are accurate across stocks and funds.
- Overlapping windows: starting-day counts overstate the evidence; the non-overlapping count is printed. The volatility-matched count is a length ratio, not independent episodes.
- Single missing sessions before 2024 are not detectable (the holiday table starts 2024); gaps over 5 calendar days are listed.
- The 16:30 ET cutoff assumes a US listing; non-US symbols are refused rather than handled.
- Yahoo is a MIRROR. No primary exchange history is read.

## Completion states (WQ-229, never merged)
- **IMPLEMENTED:** yes, 2026-12-12 20:39 ET, uncommitted at `FORGE/tools/market-data/base_rate.py`.
- **TESTED:** yes, by the author: 21 offline tests, 4 mutation checks, and the live runs saved in `RUN_KRE.txt`, `RUN_WAL.txt` and `RUN_NEIGHBOURS.txt` (KRE at KREW's settings, KRE all history, KRE already beyond, WAL, CRWV short history, ZZQXW missing, CL=F refused).
- **INDEPENDENTLY VERIFIED:** NO. No reader was run (laptop memory; PROME's call whether one reads before TERRY's first card use).
- **STILL UNRESOLVED:** the today-bar rule has no live test (run on a Saturday); accuracy across instruments is unmeasured by design of the ruling; the script is not wired into any TERRY procedure by DAEDALUS (TERRY's template line 5 still says "does not exist yet"; TERRY edits it).

## Amendment 2026-12-12 21:44 ET: the independent reader's six cautions, disposed (PROME packet of 12/12 20:47 ET)

Script sha256 after the edit: `bfc29d247197c4b1…`, UNCOMMITTED (FORGE is PROME's path). Runs: `RUN_AFTER_CAUTIONS.txt`. Tests: 30 offline, all pass (21 before); 5 mutation checks, each caught by a failing test, then the file restored byte-identical and the 30 pass again. KRE at KREW's settings prints the same eight figures as before the edit (32.1 / 18.7 / 27.7 / 16.6 and 8.7 / 6.2 / 2.5 / 2.2).

| # | Caution | Disposition | Watched alert | Watched clean |
|---|---|---|---|---|
| 1 | zero-session `--date` crashed with rc 1 | FIXED: refused with a message, rc 2 | live: `--date 2026-12-12` prints REFUSED, rc 2; tests for Sat, Sun, 12/25 | `--date 2026-12-18` rc 0 |
| 2 | weekend `--date` counted through Friday unseen | FIXED: the Window line always names the session the window ends on, and adds a NOTE when that is not the `--date` | live: `--date 2026-12-20` names 2026-12-18 | a session date prints no NOTE |
| 3 | stopped feed not flagged | FIXED: STALE FEED note when the latest close is older than the last completed NYSE session (16:30 ET cutoff, holiday table) | test: series ending 12/08 at a 12/12 clock | series ending 12/11: no note; live KRE and WAL: no note |
| 4 | figure line lacked date range and basis; "already beyond" 99.9% could travel without its notice | FIXED: every percentage line carries its starting-day range and "level taken as a percentage distance"; the Reached line itself says ALREADY BEYOND | test over every percentage line | ordinary level: no ALREADY BEYOND words |
| 5 | volatility-matched subset had no date range | FIXED: same line form, own range, each line prefixed "Volatility-matched" | same test | n/a |
| 6 | unadjusted split not caught; NVDA not second-sourced | PARTLY: one-day moves of 30% or more are listed with the instruction to check a second source (it cannot tell a bad split from a real move; WAL lists five real ones, 2008 and 2023). NOT DONE: no second-source check of NVDA 11/20 and 11/23; the script reads one source by design. Dividend basis unchanged and still labelled | test: 2:1 step listed | flat series and live KRE: no note |

Also fixed from the ledger's minor rows: `--date` capped at 504 sessions like `--sessions` (row 13); a `--since` past the data now says so (row 19); "SOURCE GAPS" relabelled, since the 9/11 closure is not a source gap (row 23). Not changed: row 14 (a run between 16:00 and 16:30 ET drops a real close; the printed latest-close date shows it).

States: IMPLEMENTED yes · TESTED yes, by the author · INDEPENDENTLY VERIFIED no, for this amendment (the reader read the version before it) · STILL UNRESOLVED: caution 6's second-source check; the STALE FEED note can fire falsely for some minutes after 16:30 ET if Yahoo has not posted the bar.

## Second amendment 2026-12-12 21:58 ET: PROME's second reader, W1 to W7 and two older crashes (packet of 12/12 21:51 ET)

PROME committed the first amendment (bd682cdd32) and its reader found no error and seven cautions (`PROME/reports/2026-12-12_reader-ledger_base-rate-amendment.md`). Script sha256 after this edit: `135928a3a2574fbb…`, UNCOMMITTED. Runs: `RUN_AFTER_SECOND_READ.txt`. Tests: 34 offline, all pass (30 before); 6 mutation checks, each caught, file restored byte-identical. KRE at KREW's settings: the same eight figures.

| # | Caution | Disposition |
|---|---|---|
| W1 | a figure line did not carry its level, side or distance; the basis phrase could be read as the dollar level | FIXED: each figure line carries `[<level> at or below/above, <distance> from the latest close <price>]` and says "counted as the same percentage move from each starting day's own close, not as the dollar level". Test: on a two-level run every line names its own level and never the other. The 21:44 ET statement to TERRY that a line copied alone says what it is was NOT true on a multi-level run; corrected in TERRY's packet |
| W2 | from 2028 the stale-feed check said nothing | FIXED: prints STALE-FEED CHECK NOT RUN when the holiday table does not cover the year |
| W3 | with `--since`, moves from before the sample were listed as in the counts | FIXED: only moves on or after `--since` are listed (live: WAL since 2024 prints no note) |
| W4 | latest 5 only; 5-for-4 and 4-for-3 splits are under 30% | STATED, not fixed: the note now says how many are shown and that a smaller unadjusted split is not listed. A 20% threshold would list ordinary moves on a volatile stock |
| W5 | a holiday after the window's last session listed as skipped | FIXED |
| W6 | volatility-matched range read as continuous | FIXED: "scattered between <first> to <last>" |
| W7 | STALE FEED may false-alarm on an unscheduled closure or a late-priced fund | STATED in the note; not run |
| older | a zero close crashed; a 7-day series (BTC-USD) was accepted | FIXED: both refused, rc 2 (live: BTC-USD refused on 1,277 weekend bars) |

States: IMPLEMENTED yes · TESTED yes, by the author · INDEPENDENTLY VERIFIED no, for this second amendment; PROME says one read is left in this episode for a change to a printed figure line, and this is such a change · STILL UNRESOLVED: the NVDA second-source check; W4's smaller splits.

## Third read and declared residue, recorded 2026-12-13 21:02 ET (`date`)

PROME committed the second amendment (88fd8aefd3; sha256 prefix 135928a3a2574fbb matched by PROME) and ran the episode's third and last read (`PROME/reports/2026-12-12_reader-ledger_base-rate-second-amendment.md`): no error, five cautions, verdict safe for first card use within limits. The read ceiling for this episode is reached. Packet: `inbox/processed/2026-12-12_from-PROME_base-rate-last-read-returned.md`. File on disk at this writing: sha256 prefix 135928a3a2574fbb, unchanged since 88fd8aefd3. DAEDALUS makes no further edit to `FORGE/tools/market-data/base_rate.py` before TERRY's Monday 12/14 use; a later change is a new episode on Will's or PROME's ask, and a fourth read in this episode needs Will's named word.

**Declared residue (not fixed, by instruction):**

| # | Caution (reader's third read) | State |
|---|---|---|
| W-A | no figure line names the ticker or the latest close's date; the Reached line lacks window length and end date; Finished gives session H, no end date | RESIDUE; mitigated outside the script: TERRY copies the `Window:` line with every figure line (PROME's packet to TERRY) |
| W-B | with `--since`, the one-day-moves list is off by one session at the boundary both ways; moves in the 21 sessions before `--since` still change the volatility-matched figures (reader's test: 390 of 2,651 against 396 of 2,657) | RESIDUE, VERIFIED by the reader |
| W-C | one bad row anywhere (a 0.0 close, one Saturday row, a 0.0 bar today before 16:30) refuses the whole run, even outside `--since`; the weekend message overstates a single stray row; a close of 1e-9 is not refused | RESIDUE; fails safe (refusal, no figure) |
| W-D | level and latest close can print equal to the cent with -0.00%; the sign is the only clue | RESIDUE; sign correct in every case the reader tried |
| W-E | "scattered between X to Y" | RESIDUE, wording |

Not established by any read: real vendor output for weekend rows, zero closes and bar timing (no live run of those cases); W4 and W7 were read, not run. Also still unresolved from earlier: NVDA's prices of 11/20 and 11/23 not second-sourced; W4's smaller splits.

States: IMPLEMENTED yes · TESTED by the author (34 offline tests) and re-run by PROME · INDEPENDENTLY VERIFIED yes, third read, no error, within the limits above · STILL UNRESOLVED: W-A to W-E, the NVDA second source, W4.
