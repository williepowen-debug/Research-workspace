# KREW and QUBE `routine.py`: whole read against the twelve ACTION items of the 12/02 packets

**Written:** 2026-12-10 10:52 ET (`date`), DAEDALUS, desktop, Claude Code, Fable 5.2 (Will's launch). **Authority:** Will 2026-12-10 10:44 ET in this window ("Then lets do this", pasted list item 2: do the KREW and QUBE read first). **Reader:** DAEDALUS alone, who also wrote the 12/02 packets; no independent reader. **Subjects:** `AGENTS/KREW/collection/scripts/routine.py` (403 lines) and `AGENTS/QUBE/collection/scripts/routine.py` (348 lines), both read whole at HEAD on 12/10. No KREW or QUBE file was edited; nothing was written in either desk's folders (functions were imported read-only; neither routine was run).

## Bottom line

Both routines do what the packets asked, and the numbers they hold today check out. Stored closes match a fresh vendor pull exactly (KREW 6 tickers, 64 sessions each; QUBE 9 inputs, 64 sessions each; QQQ high, low and close over 251 sessions). Every OPEN marking recomputes to the state the desks last printed: QUBE 11 of 11 lines equal to its saved 12/09 run; KREW 6 tested, all NOT MET. Both self-tests pass. No finding changes a level or a state on 12/10. Seven cautions go to the owners, three of them tied to dates in the next two weeks.

## Checks run on 12/10

| Check | KREW | QUBE |
|---|---|---|
| `--selftest` (`.venv/bin/python -I`) | SELFTEST PASS, rc 0 | SELFTEST PASS (9 checks) |
| Stored closes vs vendor (Yahoo via yfinance, pulled 10:50 ET, settled bars, last 3 months) | 0 differences over 0.01% in 6 files | 0 differences in 9 files |
| Stored dividends vs vendor | 0 mismatches (6 September ex-dates present) | no dividend column (see Q1) |
| Stored highs and lows vs vendor | KRE: 4 cells differ on 12/04, 12/07, 12/08 (e.g. 12/07 high 67.21 stored, 67.37 vendor); KBWB 2, KBE 2 | QQQ: 0 over 251 sessions |
| Price files: order, duplicate dates, blank dividends | clean | clean |
| Ledger IDs | 85 rows, max 85, no duplicate ID | 82 rows, max 82, no duplicate ID |
| OPEN marking states recomputed from stored prices | 6 tested, all NOT MET; CM-KRW-002 has an outcome row | 11 tested: 8 NOT MET, 3 NOT FILLED; equal to `collection/routine/2026-12-09/summary.txt` |
| Marking-test numbers vs the ledger header (0.5%, 1.0%, 5 sessions) | read from the header at run time | typed in the script; equal to the header today |

## The twelve items

| # | Item | KREW | QUBE |
|---|---|---|---|
| 1 | one script, dated folders left alone | PASS | PASS |
| 2 | `--asof`, default last common settled close, printed first | PASS | PASS on the default; the AS-OF line prints after the price-update lines |
| 3 | writes only the run folder and the two appends; stops on a completed run | PASS (`DONE` marker) | PASS (`inputs.txt` marker) |
| 4 | running price files, append only newer bars | PASS | PASS, and it re-pulls 10 days and warns when a stored close differs |
| 5 | no typed date, price or as-of constant | PASS (window starts such as 2012-01-01 are typed and printed from the data) | PARTIAL: the three marking-test numbers and the member-list date "2026-12-02" in the participation Source text are typed |
| 6 | one line per OPEN marking by the header's test; ledger not written | PASS, trend line included | PASS for zone, level, gap and average; a trend line would be read as a flat band (none in the ledger today) |
| 7 | `--append` with system-clock Date_Read, As_Of from data, continuing IDs, refusal naming rows | PASS; next ID comes from the row COUNT, not the highest ID | PASS; next ID from the highest ID; header date moves with the append |
| 8 | charts into the run folder; `inputs.txt` with every input and output hash | PARTIAL: the short-interest file, the OCC file, `oi_vintage.tsv` and `states.txt` are not hashed | PASS (the member list file is not hashed) |
| 9 | `--selftest` with the five known answers | PASS (uses the live header's numbers) | PASS |
| 10 | owner watched the refusal and the clean line on real runs | NOT FOUND in the places searched (STATUS, outbox, run folders, packets to DAEDALUS) | accepted 12/05 on QUBE's 12/03 packet |
| 11 | DATA_MAP row and charter line | PASS (2 lines, 1 line) | PASS (3 lines, 1 line) |
| 12 | commit and one line to DAEDALUS | PASS (12/05) | PASS (12/05) |

## Cautions (none blocks; each is the owner's edit)

| ID | Desk | Caution | Why it matters, with date |
|---|---|---|---|
| K1 | KREW | A bar is appended once and never looked at again. Highs and lows stored on 12/04, 12/07 and 12/08 differ from the vendor's figures now (8 cells in 3 files). Closes agree. | The gap test reads highs and lows. KREW has no gap marking today, so no state is wrong. QUBE's routine already re-pulls and warns; KREW's does not. |
| K2 | KREW | A dividend is captured only if the vendor shows it on the day the ex-date bar is appended. A late posting leaves 0 for good, and the total-return ratios then carry the ex-date drop as a return. | Last year's ex-dates: IWM 12/16, SPY 12/19, KRE, KBE, KBWB and XLF 12/22. This year's fall in the weeks of 12/14 and 12/21. Not observed to fail: all six September dividends are present. |
| K3 | KREW | `workbook/RELATIONSHIPS.tsv` line 1 still reads "Last real data refresh: 2026-12-02" and names the old dated script; rows run to 12/09. `--append` does not move the header. | `scripts/ledger_staleness.py` reads that header first, so a ledger appended daily will print as stale in early January. |
| K4 | KREW | The next ID is the row count plus one. | Equal to the highest ID today (85). One removed or hand-numbered row would make the routine issue an ID already in use. |
| Q1 | QUBE | The ratio readings (QQQ/SPY, SMH/QQQ) use plain closes with no dividends, and the Measure text does not say so. | SPY went ex 12/19 last year (about 0.29% of price), QQQ and SMH 12/22 (about 0.13% and 0.3%). The 20- and 63-session changes will carry that step from the week of 12/14. The percentile history is on the same basis, so ranks stay comparable; the label is what is missing. |
| Q2 | QUBE | The marking-test numbers are typed in the script as a mirror of the ledger header. | If the header's test is ever re-written, the routine keeps grading by the old numbers and says nothing. KREW's routine reads them from the header. |
| Q3 | QUBE | The participation rows use the member list saved 12/02, and the Source text types that date. | The Nasdaq-100's annual reconstitution takes effect after the third Friday of December (12/18 this year; date not verified at the issuer by DAEDALUS). After it, `--refresh-members` counts the old membership. |

Smaller notes, no action asked: QUBE's refusal key is (As_Of, Measure) without the Relationship, and the ledger already holds 13 hand-written stack rows that share a key across families (not written by the routine); the weekly chart labels a partial week by its coming Friday; on a bond-market holiday both routines pair a two-day yield change with a one-day equity return (about two days a year).

## Not done

- The routines were not run end to end (a run writes in the desks' folders). The price pull, FRED call and chart code were read, not executed.
- KREW's `fundcal.py`, the options `build.py`, QUBE's `study_*.py` and `v_episodes.py`, and each desk's stack or thesis method were not read.
- Whether the levels themselves are well chosen is the desks' judgment, not read here.
- Ex-dividend dates for December 2026 were not looked up at the issuers; last year's dates are the basis for K2 and Q1.
