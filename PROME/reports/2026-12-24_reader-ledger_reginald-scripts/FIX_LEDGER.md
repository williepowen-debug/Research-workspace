# Fix ledger: commit `735c084767` (REGINALD `settled_bars.py`, `thresholds.py`)

**Scope:** the fix diff only. Line numbers are the committed files (the working tree was identical when read). `SB` = `AGENTS/REGINALD/scripts/settled_bars.py`, `TH` = `AGENTS/REGINALD/scripts/thresholds.py`.

**Method:** copies of the old and new scripts run under `unshare -rn` (no network). The real `main()` and the real Nasdaq parser ran on constructed prices, with a stand-in `yfinance` and `urlopen` and a fixed clock. The mock Nasdaq honours `limit` and returns newest first. Harnesses and outputs are in `/tmp/claude-1000/s/853983665099/scratchpad/reader_reginald/` (`h.py`, `a.py`, `sweep.py`, `b.py`, `c.py`, `t2.py`), which is temporary. Nothing was run against the live vendors.

**Harness corrections:** the first `thresholds.py` run (`t.out`) overrode today's bar instead of the last settled bar, and the first offset case in `a.py` moved prices along with their dates. Both were discarded and rerun as `t2.py` and `b.py`; only the reruns are cited.

**Selftests, run once offline:** `SB` 20/20, exit 0. `TH` 17/17, exit 0. Not used as evidence below.

## Table 1: F1 to F9

| # | Fixed? | Grade | Claim | File, line | Command or input | Observed |
|---|---|---|---|---|---|---|
| F1 | MET | AGREE | VERIFIED: the span is the last N dates on either route, so a short Yahoo history no longer shrinks it | SB 71, 83 | Every single-date Yahoo gap; run dates 11/20/2026 to 2/27/2027, weekends included; `--days` 1, 2, 5, 10, 30 | 4,800 runs, all exit 2. Old script on the gap at the old end (12/21 seen 1/06): exit 0 |
| F2 | MET | AGREE | VERIFIED: a NaN Yahoo bar inside the span counts as a problem | SB 75 to 76, 81, 189 | Yahoo NaN at start, middle and end, run 1/06/2027 | Exit 2 each. Old script, start: exit 0 |
| F3 | MET | AGREE | VERIFIED: `--days` under 1 is refused | SB 166 to 171 | CLI: `KRE --days 0`, `KRE --days -1` | Exit 2, "Nothing was checked" |
| F4 | MET offline; live service CANNOT TELL | WEAK | VERIFIED: the requested row limit now grows with the span. UNKNOWN: whether the live service honours a limit above 60. VERIFIED: no selftest case covers this change | SB 175, 183 | Clean data, `--days` 61, 78, 79, 80, 100, 120, run 2/26/2027. Mutant: put the limit back to 60 and run the selftest | All exit 0 (old script: 100 and 120 exit 2). Mutant selftest still passes, exit 0 |
| F5 | MET | AGREE | VERIFIED: the selftest runs `main()` and catches a disabled exit code. The old "older-than-window" case is gone | SB 122, 126 to 146 | Mutants of SB 204 (`return 0`), SB 83 (short-span check removed), SB 71 (Nasdaq dates removed), SB 166 (`days < 1` removed) | Selftest exits 1 on all four |
| F6 | MET | AGREE | VERIFIED: today on Nasdaq only is now stated. Exit stays 0, as documented. See C15 for the neighbour | SB 199 to 201 | Evening 1/06/2027, Yahoo lacks today | "2027-01-06 NOT GRADED — on Nasdaq only, no Yahoo bar" |
| F7 | MET | AGREE | VERIFIED: two tickers are refused | SB 166 | CLI: `KRE WAL`; also `KRE WAL --days 5` in the harness | Exit 2 |
| F8 | MET | AGREE | VERIFIED: the latest SPY date must match on Nasdaq, or no registered row is graded. Limits at C11 and C12 | TH 99 to 106 | Yahoo lacks 1/05/2027 for all tickers, run 1/06 | Exit 2, both rows NO DATA. Old script: exit 0 |
| F9 | MET | AGREE | VERIFIED: a Nasdaq gap prints "MISSING on Nasdaq", and the exit-0 text no longer says "every shared date" | SB 15 to 18, 78 | Nasdaq gap at every span position, same sweep as F1 | 4,800 runs, all exit 2 |

## Table 2: own counterexamples

| # | Grade | Claim | File, line | Input | Expected safe behaviour | Observed |
|---|---|---|---|---|---|---|
| C1 | AGREE | VERIFIED: a date missing on one vendor is caught anywhere in the span | SB 71 to 82 | Gap at 12/21, 12/29 or 1/05, on Yahoo or on Nasdaq, run 1/06/2027 | Exit 2 | Exit 2, all six |
| C2 | AGREE | VERIFIED: NaN or zero on one vendor is caught | SB 75 to 81 | Yahoo NaN, Yahoo 0, Nasdaq "NaN", Nasdaq "$0.00", Nasdaq "N/A", and Yahoo NaN with Nasdaq missing; each at start, middle and end | Exit 2 | Exit 2, all 18. The last kind exited 0 in the old script |
| C3 | WEAK | VERIFIED: a date missing on BOTH vendors is not detected. The owner's statement is true. The span reaches back one older date, so N "agree" rows still print. Declared at SB 19, but the run output says nothing. Same exit as before the fix, so not a new hole | SB 71, 191 | 12/29 absent on both, run 1/06/2027; plus every span position over the sweep dates | Exit 2, or a printed warning | Exit 0, ten "agree" rows, 12/29 absent and 12/18 added. Sweep: 1,000 of 1,000 exit 0 |
| C4 | AGREE | VERIFIED: fewer dates than asked is caught | SB 83, 195 to 196 | Both vendors hold only 1/05/2027, ten asked; separately, two settled dates, ten asked | Exit 2 | Exit 2, "only 1 of the 10" and "only 2 of the 10". Old script on the second: exit 0 |
| C5 | AGREE | VERIFIED: malformed arguments are refused | SB 160 to 171 | `--days x`, `--days 2.5`, `--days` with no value, no ticker, `--days` twice, `--day 5` | Exit 2 | Exit 2, all |
| C6 | WEAK | VERIFIED: a very large `--days` crashes instead of giving the documented exit 2. Unlikely input, and not a false pass | SB 175 to 176 | CLI: `KRE --days 400000` | Exit 2 with a message | Traceback, `OverflowError`, exit 1 |
| C7 | AGREE | VERIFIED: no false alarm on clean data across Thanksgiving, the 11/27 and 12/24 half days, Christmas, the year end and the January and February holidays | SB 71, 175 | Clean data, run dates 11/20/2026 to 2/27/2027, 08:30 and 20:30, `--days` 1, 2, 5, 10, 30, 60 | Exit 0 | 1,200 of 1,200 exit 0 |
| C8 | AGREE | VERIFIED: date lists offset by one day are caught | SB 71 to 82 | One vendor's dates shifted by one session or one calendar day, either way, either vendor, with and without today's bar; prices stay with their true day | Exit 2 | 16 of 16 exit 2, zero "agree" rows. With identical prices every day and no bar for today: nine "agree", one MISSING, exit 2 |
| C9 | WEAK | VERIFIED: a zero close on both vendors reads as agreement. Unlikely input; same in the old script | SB 80 | 0.00 on both for 12/29/2026 | Exit 2 | "0.00 nasdaq 0.00 agree", exit 0 |
| C10 | AGREE | VERIFIED: if Nasdaq does not confirm Yahoo's latest SPY session, nothing registered is graded, even with a breach on Yahoo | TH 99 to 106 | KRE 59.99 on Yahoo; Nasdaq SPY lacks 1/05/2027, or Nasdaq is down. Separately: Nasdaq returns no rows | No grade, exit 2 | Both rows NO DATA, exit 2, all three. Old script: exit 1, 1 and 0 |
| C11 | WEAK | VERIFIED: if both vendors lack the latest session, `thresholds.py` grades the older close as the latest. The row shows its date but gives no warning, and this file does not declare the limit. Same as before the fix | TH 100 to 107 | 1/05/2027 absent on both, run 1/06 | Exit 2, or a printed warning | Rows graded on 2027-01-04, exit 0 |
| C12 | WEAK | VERIFIED: only SPY's date is confirmed. KRE and WAL closes are never compared with Nasdaq, so a price split across a line passes. No text claims the comparison, and the header sends the day's own close to a separate two-route read (TH 7 to 8) | TH 93 to 107 | KRE 60.01 on Yahoo, 59.99 on Nasdaq, 1/05/2027 | Not specified by the script | WARNING at $60.01, exit 0, no mention of Nasdaq's 59.99 |
| C13 | AGREE | VERIFIED: no false "ungraded" on clean data in `thresholds.py`. UNKNOWN: whether live Nasdaq posts the prior session late enough to alarm on a normal morning | TH 99 to 107 | `get_settled()` on clean data, 100 run dates from 11/20/2026, 08:30 and 20:30 | Graded on the latest session | 200 of 200 correct |
| C14 | WEAK | VERIFIED: the docstring says excluded bars are printed as NOT GRADED instead of dropped silently. A NaN bar inside the longer pull but older than the span is now dropped silently. The NaN is outside the dates checked, so exit 0 is right; the text is not | SB 6 to 8, against 71 and 199 to 201 | Yahoo NaN on 12/14/2026, run 1/06/2027, ten days | Bar named, or text changed | 12/14 not printed, exit 0 |
| C15 | WEAK | VERIFIED: on an evening run when neither vendor has today's bar, nothing is printed about today | SB 199 | Evening 1/06/2027, today absent on both | A line saying today is not graded | No line for 1/06, exit 0 |
| C16 | WEAK | VERIFIED: when the Nasdaq route fails as a whole, every row says "MISSING on Nasdaq", although no date was shown to be missing there. One unparseable close does the same to all ten rows. The closing line gives the real cause, and exit is 2 | SB 77 to 78, 184 to 185, 202 to 203 | Nasdaq down; separately, one "N/A" close | Rows say the route is unavailable | Ten "MISSING on Nasdaq" rows, then "second route unavailable", exit 2 |
| C17 | WEAK | VERIFIED: the exit-2 text in `thresholds.py` does not list the new cause (Nasdaq did not confirm). The row then says "NO DATA for the latest settled session" when Yahoo has the data. The line above it gives the real cause | TH 19 to 20, 102, 248 | Nasdaq down, Yahoo complete | Text names the cause | As claimed, exit 2 |

## Answers to questions 3 and 4

- **New hole of the same class:** SEARCH-NOT-FOUND. Every exit 0 found on incomplete data (C3, C9, C11) also exits 0 in the old script.
- **False alarm on ordinary complete data:** SEARCH-NOT-FOUND offline (C7, C13). Live vendor timing and the live row limit are UNKNOWN.
- **Messages that do not match the code:** C14, C16 and C17.

## Summary

1. All nine findings F1 to F9 are fixed offline; F4 also depends on the live Nasdaq row limit, which was not tested.
2. A session missing on BOTH vendors still exits 0 in both scripts. `settled_bars.py` declares this; `thresholds.py` does not. No new hole and no false alarm on clean data were found.
3. Counts: WRONG 0 / WEAK 10 / AGREE 16.
