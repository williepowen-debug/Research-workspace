# Ledger: independent read of TERRY's screen repair and corrected numbers
2026-12-17, 15:41 to 15:45 ET. Read-only against the repository. Reviewed: commit 7379190bc8 and the memo `PROME/inbox/2026-12-17_from-TERRY_screen-correction-and-demonstration.md`.
Commands: `q2.py`, `counter.py`, `q34.py`, `last.py` in this folder, each run as `.venv/bin/python <file>` from the repository root. CASE = `AGENTS/TERRY/research/2026-12-17_shorts-off-the-jump/`.
FRESH = daily closes fetched now from Yahoo for QQQ, SPY, SMH, NVDA (through 12/16). No option quotes were fetched; every quote is from the saved files.

**Verdict on the repair: HOLDS WITH LIMITS.** Counts: 1 ❌, 10 ⚠️, 20 ✅.

## Q1. The repair
| # | Claim | Artifact | Command | Observed | Mark, tag, fix |
|---|---|---|---|---|---|
| 1 | No fallback remains | `put_spread_screen.py` `history()`, `score()`, `tables()` | read; grep of `AGENTS/TERRY/scripts` | matched and all-days moves are separate fields; nothing substitutes one for the other | ✅ VERIFIED |
| 2 | Ranked table uses matched days only, inside one expiry | `tables()`; replay output | read; q2.py | sorted on `pay_vm` per expiry; all-days check is a separate table | ✅ VERIFIED |
| 3 | Desk's tests pass | `test_put_spread_screen.py` | `python -m unittest` | 8 run, OK | ✅ VERIFIED |
| 4 | Tests would catch the old defect | scratch copy with the old fallback put back | `python mut/test_put_spread_screen.py` | 1 of 8 fails (2981 not less than 250) | ✅ VERIFIED |
| 5 | Exactly 249 and 250 matched days | counter.py case 1 | run | 249 not ranked, 250 ranked | ✅ VERIFIED |
| 6 | Enough history at one expiry, not the other | case 2 | run through `main()` | 252 days: ranked January; 249 days: not ranked March | ✅ VERIFIED |
| 7 | Zero or NaN current volatility never ranks | cases 3, 4 | run | zero: NOT RANKED, blank payback, `iv_rv` prints `inf`; NaN: name printed as ERROR ("cannot convert float NaN to integer"); other names unaffected | ✅ VERIFIED |
| 8 | Listing shorter than the horizon | case 5 | run | "TOO LITTLE PRICE HISTORY", per expiry or for all | ✅ VERIFIED |
| 9 | A name's history is its own; separate-period count is right | cases 9, 11 | run | same row with or without a second name; 152 = brute-force 152 | ✅ VERIFIED |
| 10 | 250 overlapping days means "enough history" | case 7; replay output | run; q2.py | A made-up name with 5 separate periods ranks first (2.62). Real case: Intel is RANKED for March on 9 separate periods (276 days) and for February on 13, while the memo calls the chip fund's 9 "too little history to rank". TSM, 21 periods, is not ranked; Credo, 20, is | ⚠️ VERIFIED. Count is printed (`ep_vm`) but does not gate |
| 11 | Nothing disappears | case 6; replay output | run; q2.py | A name with no eligible spread at one expiry is absent from that expiry's tables with no line saying so. Replay: 7 names silently absent in February, 8 in March (SMH, TSLA, MSFT and others). The desk's condition 6 only asks for one appearance overall, so it passes its own letter | ⚠️ VERIFIED |
| 12 | All-days check is one basis | replay output, `since` and `n_all` | q2.py | stated as "since 2004 or listing", but the top row, CoreWeave, rests on 414 days from 2025 beside names with 5,757 | ⚠️ VERIFIED. Start year is printed |
| 13 | `--min-n 0` with no matched days | case 8 | run | whole run crashes with a pandas error. Loud, non-default | ⚠️ VERIFIED |

## Q2. The numbers
| # | Claim | Artifact | Command | Observed | Mark, tag |
|---|---|---|---|---|---|
| 14 | QQQ 650/630: 1.10 and 0.70 | both saved tables | q2.py; q34.py on FRESH closes | reproduces: 1.10, 0.70; 475 days, 40 periods | ✅ VERIFIED |
| 15 | SPY 700/670: 0.97 and 0.65 | same | same | reproduces; 813 days, 65 periods | ✅ VERIFIED |
| 16 | SMH 440/425: 1.11 on 9 periods, and 0.40 | replay table | same | reproduces; 107 days, 9 periods. The old table holds only 0.40 | ✅ VERIFIED |
| 17 | NVDA 135/125: 0.73 on 13 periods, and 0.65 | replay table | same | reproduces; 147 days, 13 periods | ✅ VERIFIED |
| 18 | Nothing among 1,196 paid back its cost on every day; QQQ 15th of 27 | both tables | q2.py | reproduces: maximum 0.98, none at 1.00 or more; QQQ 15th of 27 in January | ✅ VERIFIED |
| 19 | Implied against recent: 26/41, 20/27, 50/85, 58/124 | replay table | last.py (own solver), q34.py (own volatility) | reproduces: 26.2/40.7, 19.9/27.2, 49.8/85.3, 57.7/123.9. "Recent" is the 21 sessions to 12/16, without today's jump | ✅ VERIFIED |
| 20 | Replay agrees within 0.01 (Jan, Feb), 0.03 (Mar) | both tables | q2.py, 1,196 rows matched | reproduces | ✅ VERIFIED |

## Q3. What the evidence supports
| # | Claim | Artifact | Command | Observed | Mark, tag, fix |
|---|---|---|---|---|---|
| 21 | For the eight names "the script quietly used every day since 2004, including long calm stretches"; this "made their puts look dear"; they were "mostly the wildest names now" | memo part 1; replay `since`, `pay_vm`, `pay_all`, `rv` | last.py | Wrong for CoreWeave (history from 2025) and Nebius (from 2024): all 11 of their January spreads score LOWER on similar periods (CoreWeave averages 0.61 against 0.88, Nebius 0.49 against 0.64), so the fallback made their puts look cheaper, not dearer. Arm starts in 2023, not 2004. Only 4 of the 8 are among the eight most volatile names; XLK (52%) is far below Bloom, Credo, Strategy, Marvell and Intel | ❌ VERIFIED. Fix: "For six of the eight this made puts look dear; for CoreWeave and Nebius, listed only since 2024 to 2025, it made them look cheaper." |
| 22 | QQQ's 1.10 | memo part 1 table | q34.py, last.py on FRESH closes | Thin too. 40 separate periods in about 17 clusters; standard error about 0.28; resampling whole periods gives a 5% to 95% range of 0.77 to 1.45, with 32% of draws under 1.00. 2022 supplies 30% of the days; without 2022 it is 0.89. So 1.10 is not distinguishable from 1.00. The table warns about SMH and Nvidia only; the 40 appears once, at the end of the PROME section, outside "For Will" | ⚠️ VERIFIED (numbers), INFERRED (reading). Not ❌ because the memo's verdict does not rest on it |
| 23 | "QQQ and the chip fund look about the same" | same | q34.py, q2.py | Point estimates only. SMH's range is 0.41 to 1.88, and it moves from 0.69 to 1.11 as the matching band widens from 10% to 25%. The chart spread is SMH's best on ALL days; its best on similar periods is 1.22 (430/410). Sound as "cannot tell them apart", not as "equal" | ⚠️ VERIFIED |
| 24 | Two bases still compared as one, part 1 | memo part 1 | read | None found; columns are separate. "15th of 27" does rank 22 years of history against 1 to 3 years (row 12), unstated | ✅ VERIFIED |
| 25 | Credo is among the nineteen | memo; saved table | q2.py | True for January only (254 days); February and March used all days. In NOTE.md, not in the memo | ⚠️ VERIFIED |
| 26 | January chosen because later months "scored lower ... 0.75 ... 0.65 ... against 1.10" | memo part 2, structures table | `structures_output.txt` | Part 1 says it "would not lean on" a cross-horizon comparison and the script prints "Not comparable with another expiry"; part 2 then gives it as the reason for January. The strikes differ too | ⚠️ VERIFIED |

## Q4. Spot checks
| # | Claim | Artifact | Command | Observed | Mark, tag |
|---|---|---|---|---|---|
| 27 | QQQ: $464, $1,536, $645.37. Oracle: $371, $629, $111.30 | `FRESH_chains_1535ET.tsv` | q34.py | QQQ 11.76 - 7.13 = 4.63, Oracle 8.65 - 4.95 = 3.70; both follow | ✅ VERIFIED |
| 28 | SMH: $491 at a $4.90 limit, $1,009, $435.10 | same | q34.py | Arithmetic follows from $4.90, but the quoted price is 14.95 - 9.80 = $5.15, or $516 all in. That is over the desk's $500 limit and the memo does not say so. Mid is $4.05 | ⚠️ VERIFIED |
| 29 | Next day lower 52% to 69% | `history_output.txt` | read; q34.py | 69% (n 52) and 52% (n 152) | ✅ VERIFIED |
| 30 | Friday model values | `ideas_check_output.txt` | q34.py | direction and size right; rerun with the desk's own pricing function gives the same six numbers; volatility held fixed | ✅ VERIFIED |
| 31 | Waiting for the next up day costs "about $30"; "real but has usually been small" | memo part 2 | q34.py, same model, fixed volatility | No saved calculation for $30. I get about $40 to $55 at the median, and in about a quarter of past cases the spread was some $250 to $300 dearer or more. The memo gives the median and not the tail | ⚠️ INFERRED (model) |

Count check: ❌ row 21. ⚠️ rows 10, 11, 12, 13, 22, 23, 25, 26, 28, 31 = 10. ✅ all others.
## Not checked
Full replay re-run for all 27 names (four re-fetched); live option-fetch path; Yahoo data quality; the desk views quoted in part 2; QUBE, VULCAN and other odds; whether any trade is good.
