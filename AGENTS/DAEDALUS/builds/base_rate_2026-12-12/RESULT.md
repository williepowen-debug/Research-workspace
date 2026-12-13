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
