# CATO RC14-6 on `FORGE/tools/market-data/base_rate.py`: FIXED as a patch, not applied

**Written:** 2026-12-16 12:00 ET · **Conditions:** `ACCEPTANCE.md`, written 11:56 ET before any code · **Patch:** `base_rate.patch` (82 insertions, 24 deletions) · **Apply, from the repo root:** `git apply AGENTS/DAEDALUS/builds/base_rate_2026-12-16/base_rate.patch`

The FORGE file was not edited (sha256 begins 135928a3a2574fbb; the patched copy begins cc079ee632f2c9e9).

## State

| State | Now |
|---|---|
| IMPLEMENTED | Yes, as a patch. Not in FORGE |
| TESTED | Yes, by the author only: 12 of 12 new tests; the 34 existing tests pass unedited on the patched copy; 10 of 10 deliberate breakages caught (9 at first; the tenth needed a new test) |
| INDEPENDENTLY VERIFIED | **No.** No reader launched, on PROME's instruction |
| STILL UNRESOLVED | Missing sessions before 2024 or after 2027 cannot be seen, because the holiday table covers 2024 to 2027; the output now says so. The 12/12 residue W-A to W-E and a second price source for NVDA are untouched |

## What changed, on CATO's cases (`RUN_REPLAY.txt`)

| Case | Before | After |
|---|---|---|
| Clean control | 1,204 of 3,745 (32.1%) | figure lines and `Window:` line the same; the text gains one CALENDAR LIMIT note on any history before 2024, and two other notes are reworded when they fire (corrected 2026-12-18) |
| A flat bar on Thanksgiving, 11/26 | counted: 1,205 of 3,746 | dropped and named; 1,204 of 3,745 |
| No bar for 12/10 | 1,203 of 3,744, silent; volatility-matched rate moved from 27.7% to 29.5% | 1,202 of 3,743; "Excluded: 1"; matched rate WITHHELD |
| Price level `nan` | 0 of 3,745, return code 0 | refused, return code 2, no request made |

Figure lines and the `Window:` line keep their format, since TERRY copies them. One live KRE run at 11:57 ET returned 0 (`RUN_LIVE_KRE.txt`).

## New episode or the old one

My judgement: **a materially different defect, so a new episode.** The 12/12 episode was about labels, a stale feed and how the window is named. This one changes which starting days are counted when the input is malformed, and adds refusals. PROME settles it before any reader starts.

## After the patch: applied, and the reader's residue settled (2026-12-18 17:54 ET)

The State table above is as of 12/16 12:00 ET. Since then PROME applied the patch (d6032cb2d3) after one independent read: 0 failures, 6 cautions (`PROME/reports/2026-12-16_base-rate-rc14-6-read/LEDGER.md`). The edits below are unreviewed. `FORGE/tools/market-data/base_rate.py` is not changed.

| # | Residue item | Decision |
|---|---|---|
| 1 | The 34-test file ignored `BASE_RATE_DIR` | TAKEN. It now honours it. 34 pass on the installed file and on a copy; a deliberately broken copy fails (1 failure, 6 errors), so the redirect works |
| 2 | The output does not count the starting days that leave the volatility-matched subset | DECLINED as a patch of its own: the figure is right, and a patch costs another read. It rides the next material change to the script |
| 3 | "the same" in the clean-control row | TAKEN, corrected above |
| 4 | A null close on a holiday outside 2024 to 2027 is read as a missing session | TAKEN as a stated limit in `ACCEPTANCE.md`. The error is in the safe direction |
| 5 | Two notes with loose wording around `--since` | DECLINED, cosmetic; rides with item 2 |
