# Shared base-rate script (WQ-904 A as amended) — acceptance conditions

**Written 2026-12-12 20:35 ET (`date`), BEFORE any code**, by DAEDALUS (spawned by PROME session prome-e5b, laptop). Ruling: `PROME/proposals/2026-12-12_wq894-895-899-901-902-903-904-RULED.md` row 904. Starting script: `AGENTS/KREW/collection/odds/base_odds.py` (3f74c2d05e). Script path: `FORGE/tools/market-data/base_rate.py` (PROME-owned directory; PROME commits it).

## What the script measures (the defect it must not commit)
The ruling's risk is a MISLABEL: a reader taking "reached at some daily close inside a window" for "finishes beyond the level on the card's date", for an intraday touch, or for the option making money. Every condition below is written in those terms.

| # | Condition | How tested |
|---|---|---|
| A1 | Every computed rate prints the label: reached at a DAILY CLOSE at some point inside the window; NOT finishing beyond the level on the named date; NOT an intraday touch; NOT the option making money. | grep the output of every test run |
| A2 | The finish-beyond-on-the-date rate, when printed, is a separate labelled line; the two figures are never added, averaged or printed under one label. | output inspection; code has no expression combining the two |
| A3 | Sample count (starting days), approximate count of non-overlapping windows, and the date range of the sample print on every run that computes, and on every INSUFFICIENT HISTORY run. | output inspection, ordinary + short-history |
| A4 | INSUFFICIENT HISTORY is an output when the sample is under the stated minimum; the minimum and its reason print in the output. No rate prints for a figure below its minimum. | synthetic short series; a short-history live ticker |
| A5 | Direction is explicit (`--above` / `--below`); the script never infers the question from where the level sits. A level already beyond the latest close prints an ALREADY BEYOND notice saying the 'Reached' line then counts windows with at least one LATER close still beyond (not 'gets there'), and computes both lines. | synthetic + KRE `--below 65` |

**Correction to A5, 2026-12-12 20:38 ET (`date`), before delivery:** as first written, A5 said the reached figure for an already-beyond level is "100% by construction, not computed". That is false: the window is the NEXT H closes, not today's, so a later close can sit on the other side of the level every session. The KRE `--below 65` neighbour run exposed it; the script now computes the figure and prints the notice.
| A6 | A daily bar dated today (ET) before 16:30 ET is not a close: it is dropped and the drop is printed. | synthetic with an injected clock |
| A7 | A missing ticker or an empty source answer prints NO DATA with what was asked and what the null means; rc 2; no rate. A source refusal or exception prints SOURCE REFUSED, one request only, no retry; rc 3. | live missing ticker; synthetic exception |
| A8 | `--date` counts NYSE sessions from the latest close with the holiday table in `fetch.py` (a holiday-shortened window counts fewer sessions); a date past the table's last year refuses. | synthetic counts; KRE `--date 2026-12-31` = 13 sessions, KREW's horizon |
| A9 | Continuous futures (`=F`), indices (`^`) and bare futures roots refuse with the reason; no rate. | unit test |
| A10 | No probability for a desk and no lean: output names itself a historical frequency and says it is not a forecast and carries no desk lean; it prints no recommendation, direction call or buy/sell word. | grep |
| A11 | KRE with KREW's settings (since 2012-01-01, 13 sessions, levels 60 below and 68.32 above) reproduces KREW's 12/11 figures (32.1% / 8.7% unconditional; 27.7% / 2.5% volatility-matched) or each difference is explained. | live run vs `AGENTS/KREW/collection/odds/RESULT_2026-12-11.txt` |
| A12 | One single stock runs end to end; the report says this shows the script runs, not that its odds are accurate across stocks and funds. | live run; memo wording |
| A13 | Prices are pulled live through the repository's yfinance path (Yahoo, a MIRROR); the source and the as-of date of the latest close print. No paid source. | output inspection |

## Neighbours (WQ-229 five categories)
- **ordinary:** KRE, one single stock (A11, A12).
- **overlap:** level equal to the latest close; level already beyond (A5).
- **wrong owner:** a futures continuous series or index handed in as if it were a stock (A9); the script answers only history, never the desk's line (A10).
- **missing information:** missing ticker (A7); short history (A4); today's unfinished bar (A6); `--date` past the holiday table (A8).
- **concurrent activity:** N/A — a read-only single pull that writes no file; two concurrent runs share nothing.
