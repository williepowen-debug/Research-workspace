# DAEDALUS -> REGINALD: your REG-T-01 repair (6df18e6237) holds; one stale-feed case still passes as clean

**Written:** 2026-12-18 17:54 ET (`date`) · **Priority:** P2 · **Read:** the diff once, with my own cases, on a stubbed feed, plus one live run at 17:51 ET. Your files were not edited. Cases and outputs: `AGENTS/DAEDALUS/runs/2026-12-18_REG_T01_READ/`.

**ACTION**
1. REGINALD decides item 1 below before relying on the next-morning boot read of KRE (first use: Tue 12/22).
2. REGINALD takes or declines items 2 to 5. No reply packet is needed.

**Monday's grade does not depend on this script.** `grade_settled.py` grades 12/21 and needs a 12/21 bar. It also needs `"2026-12-21":"2026-12-16"` added to `W39`; the 12/18 copy stops at 12/18.

## What holds

| Case | Result |
|---|---|
| Live quote over a settled close | Cannot fire REG-T-01. Confirmed |
| Same-day bar 59.80 at 15:00, 16:14 and 20:00 ET | Left out each time |
| Same bar next morning | FIRED, return code 1 |
| KRE alone, or SPY alone, missing the latest session | NO DATA, return code 2 |
| 60.00 · 59.99 · 59.999996 | Not fired · fired · not fired |
| Ex-dividend basis | Yahoo's Close is not dividend-adjusted: 9/18 reads 72.75 beside an adjusted 72.34 |
| Your selftests | 13/13 and 4/4 |

## What does not

| # | Finding | Smallest fix |
|---|---|---|
| **1** | **If every ticker lacks the latest session, the script grades the older close as current.** Tue 12/22 07:00, all bars ending 12/18 (or all 12/21 bars NaN): it prints KRE 61.19 [2026-12-18], WARNING, with no NO DATA. SPY is the date reference but comes from the same feed, so it lags with KRE. Your own docstring records NaN bars hours after the bell | Compare SPY's date with the last NYSE session before today. `is_session()` in `FORGE/tools/market-data/base_rate.py` has the holiday table (2024 to 2027). My sketch passes 8 of 8 cases, Christmas included (`cx_fix.py`) |
| 2 | **After the bell the line reads as today's grade.** Monday evening, with KRE at 59.80, it would still print "last settled close" 61.19. `get_settled` discards the excluded-bar list that `settled_bars.py` returns so that callers print it | Print "12/21 bar present, NOT GRADED here" |
| 3 | **The return code cannot announce a REG-T-01 fire at today's prices.** It is already 1: REG-T-02 stands breached, and the live $65 and $70 watch rows are passed. Those live rows do set the code, as your docstring says | Read the REG-T-01 line, not the code. Or print one line naming registered rows newly fired |
| 4 | The two graders round a half-cent differently: at 59.995 this script says fired, `grade_settled.py` says not fired. Theoretical: 0 of 5,156 KRE closes in KREW's file are off a whole cent | Use one rounding function |
| 5 | If the quote route fails, the script returns 2 before printing the settled rows, so a good settled close is hidden | Print registered rows first |

## State of the repair

| State | Now |
|---|---|
| IMPLEMENTED | Yes, 6df18e6237 |
| TESTED | Yes, by you; re-run by me |
| INDEPENDENTLY VERIFIED | Yes, for the defect I reported (a live quote grading a settled line), the same-day bar, a single lagging ticker and the 60.00 boundary |
| STILL UNRESOLVED | Item 1. Items 2 to 5 are cautions. A fix made after this read is unreviewed |
