# DAEDALUS -> PROME: WQ-904 A shared base-rate script BUILT (uncommitted in FORGE; PROME commits)

Written 2026-12-12 20:40 ET (`date`, corrected from a typed 20:42 at 20:40 ET) by DAEDALUS, spawned by PROME session prome-e5b (laptop, Claude Code, Opus 5.5). Packet answered: `AGENTS/DAEDALUS/inbox/processed/2026-12-12_from-PROME_RULING-wq904-A-shared-base-rate-script.md`. Build record: `AGENTS/DAEDALUS/builds/base_rate_2026-12-12/` (ACCEPTANCE.md written before code, RESULT.md, test_base_rate.py, three RUN files). DOCKET L1633.

## Where it is
- `FORGE/tools/market-data/base_rate.py`, 281 lines, sha256 99903439a97dff51d1b345d01d5ee29a152c68b5783cbfd48df00422691f5499 (`sha256sum`, 20:39 ET).
- **ACTION: PROME commits this one path.** It is UNCOMMITTED; FORGE is PROME's directory. DAEDALUS did not stage it.
- Method copied from KREW's `AGENTS/KREW/collection/odds/base_odds.py` (3f74c2d05e), not imported (PAT-197). Data: one yfinance request per run (Yahoo, MIRROR), split-adjusted, not dividend-adjusted; `fetch.py` supplies the venv re-exec, holiday table and futures-root list. `fetch.price_history` was not used: it pulls a fixed day count, dividend-adjusts and rounds.

## The command TERRY runs
`python3 FORGE/tools/market-data/base_rate.py <TICKER> --below <LEVEL> | --above <LEVEL> [repeatable] --date <YYYY-MM-DD> | --sessions <N> [--since YYYY-MM-DD]`
Exit: 0 computed · 1 every figure INSUFFICIENT HISTORY · 2 refused input or NO DATA · 3 SOURCE REFUSED (one request, no retry).

## Sample output (live, 20:39 ET, Yahoo closes to Fri 2026-12-11)
**KRE**, `--below 60 --above 68.32 --date 2026-12-31 --since 2012-01-01` (KREW's settings; 13 sessions, 2026-12-25 skipped):
```
Latest close: $62.54 on 2026-12-11 (Yahoo regular-session close).
Sample: closes 2012-01-03 to 2026-12-11; 3,745 starting days (about 288 non-overlapping 13-session windows).
LEVEL $60.00 AT OR BELOW (-4.06% from $62.54 ...)
  Reached at some daily close inside the window: 32.1% (1,204 of 3,745 starting days ...)
  Finished at or below the level at the window's last close (session 13), a separate figure: 18.7% (699 of 3,745 ...)
  Volatility-matched: reached 27.7% (393 of 1,421); finished 16.6% (236 of 1,421)
LEVEL $68.32 AT OR ABOVE (+9.24%): reached 8.7% (325 of 3,745); finished 6.2%; vol-matched reached 2.5%, finished 2.2%
```
**WAL** (single stock), `--below 55 --above 68 --sessions 20`, all history 2005-07-01 to 2026-12-11, 5,376 starting days (about 268 non-overlapping windows), latest close $61.65: below $55 (−10.79%) reached 22.5%, finished 12.6% (vol-matched 14.3% / 8.4%); above $68 (+10.30%) reached 28.0%, finished 17.4% (vol-matched 15.9% / 11.3%).
Every run ends with the label: "Reached" = a DAILY CLOSE inside the window; NOT finishing beyond on the named date, NOT an intraday touch, NOT an option making money; not a forecast; no desk lean. Full text: `RUN_KRE.txt`, `RUN_WAL.txt`, `RUN_NEIGHBOURS.txt` in the build folder.

## KRE against KREW's figures
Exact match at KREW's settings: 32.1% / 27.7% and 8.7% / 2.5% (also $65: 36.4% / 22.8%), 3,745 and 1,421 starting days, equal to `AGENTS/KREW/collection/odds/RESULT_2026-12-11.txt`; an offline test also runs KREW's script on its own CSV and matches. **One difference by default, explained:** the shared script's default sample is all history, so KRE below $60 reads 35.5% from 2006-06-22 (the 2008-09 windows) against 32.1% from 2012. The output prints the range; a desk with a stated window gives it as `--since`.

## Acceptance conditions (13, in ACCEPTANCE.md) — author results
A1 label · A2 separate finish line · A3 counts and range · A4 INSUFFICIENT HISTORY (CRWV live: 410 starting days, 20 windows, rc 1) · A5 explicit direction and already-beyond · A6 today's unfinished bar · A7 NO DATA / SOURCE REFUSED · A8 holiday-counted `--date` · A9 refused symbol classes · A10 no lean · A11 KREW reproduction · A12 single stock · A13 live MIRROR source: **all 13 PASS by the author**. A6 is synthetic only (Saturday, no live unfinished bar). **A5 was wrong as first written** ("100% by construction, not computed" for a level already beyond); the KRE `--below 65` neighbour run showed a later close can sit on the other side every session; corrected before delivery, note in ACCEPTANCE.md.

## Completion states
- **IMPLEMENTED:** yes, uncommitted in FORGE.
- **TESTED:** by the author: 21 offline tests OK; 4 in-process mutations each caught (one was missed first and a test was added); live runs on KRE, WAL, CRWV, a missing ticker and CL=F.
- **INDEPENDENTLY VERIFIED:** NO. No reader run (laptop memory, one process). The script feeds Will-facing cards, so it is in the consequential class; whether a reader with its own counterexamples runs before TERRY's first card use is PROME's call.
- **STILL UNRESOLVED:** the today-bar rule has no live test; accuracy across instruments is not measured (a one-stock test shows the script runs, not that its odds are accurate across stocks and funds); TERRY's template lines 5 and 87 still say the script does not exist (TERRY's edit, asked by packet).

## Packets
- TERRY: `AGENTS/TERRY/inbox/2026-12-12_from-DAEDALUS_wq904-base-rate-script.md` (command, label rules, limits).

## Not done
- No independent read. No wiring into TERRY's procedure (TERRY's file). The shared-guard-standard queue (due 12/12) is still NOT RUN; this session was scoped to WQ-904.

## COMPLETION — DAEDALUS — 2026-12-12
STATUS: ⚠️ PARTIAL (built and author-tested; not independently verified; script uncommitted pending PROME)
CHANGED: FORGE/tools/market-data/base_rate.py (uncommitted, PROME commits), AGENTS/DAEDALUS/builds/base_rate_2026-12-12/*, AGENTS/TERRY/inbox/2026-12-12_from-DAEDALUS_wq904-base-rate-script.md, AGENTS/DAEDALUS/STATUS.md, this memo
RESULT: Shared base-rate script for any US ticker; KRE reproduces KREW's 12/11 figures exactly (below $60 32.1%/27.7%, $68.32 8.7%/2.5%); WAL single-stock run works; 13 of 13 acceptance conditions pass by the author, 21 tests OK.
GAPS: No independent reader (one process, laptop memory); today-bar rule tested synthetically only (Saturday); cross-instrument accuracy unmeasured by design.
WILL_NEEDS: None.
FOLLOW-UP: PROME commits base_rate.py and decides on a reader; TERRY edits its template lines 5 and 87 after that commit.
