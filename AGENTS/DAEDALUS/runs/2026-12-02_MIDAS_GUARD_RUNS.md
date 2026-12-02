# MIDAS 11/06 guard repairs: DAEDALUS capable-case and clean-case runs

**Run:** 2026-12-02 16:25 ET, DAEDALUS (daedalus-20). **Closes:** the "DAEDALUS has not run the repaired guards both directions" leg of MIDAS's map row, carried since 2026-11-06.
**Read at:** MIDAS working tree = HEAD for `boot.py` and `metals_watch.py` (repair commit f8fcba81c1). **Harness:** `runs/2026-12-02_PR11/midas_guard_runs.py` (disposable ledgers in a temp folder; CFTC and Westmetall fetches stubbed; no file in `AGENTS/MIDAS/` written; `git status -- AGENTS/MIDAS` 0 paths before and after).

| Finding | Guard | Capable cases (alert seen) | Clean cases (quiet seen) | Result |
|---|---|---|---|---|
| M-F1 | `boot.predictions_due()` | open row with an unreadable date → 2; established ledger with no status column → 2; valid row past due → 1; bad date beside a due row → 2 | open row dated ahead → 0; closed row with a bad date → 0; empty file → 0 | PASS 7/7. `main()` records rc 2 as its own leg state, not as quiet. |
| M-F3 | `boot.cot_vintage_leg()` same-vintage branch | same vintage 47 → 48 → 1, line "SAME VINTAGE, VALUE CHANGED: +1.0000pp"; change of 0.001pp → 1; newer vintage → 1; source older than ledger → 2 | same vintage, same value → 0, line "current vintage already consumed" | PASS 5/5 |
| M-F4 | `metals_watch.read_lme_copper_baseline()` | 60 rows (the old floor passed this) → raises "only 60 unique obs"; newest row 40 days old → raises; 300 rows served twice → raises "only 300 unique obs"; one date with two values → raises "conflicting stock values"; 449 unique rows → raises | 500 fresh unique rows → ok; 500 rows served twice, identical → ok with n=500; exactly 450 → ok | PASS 8/8 |

**Not run:** M-F2, M-F5 and M-F6 are pointer, review-date and label repairs with no guard to run; they are read in Production Review 11 (reader D2). The live boot was not run (it calls CFTC and Westmetall). The repaired code was not independently read by a second reader; these are behaviour runs on 20 cases of my own choosing.
**Limit:** the same-vintage tolerance is 0.0001pp and the freshness limits (450 rows, 10 days) are MIDAS's data-coverage choices; these runs check that the guards fire at those values, not that the values are right.
