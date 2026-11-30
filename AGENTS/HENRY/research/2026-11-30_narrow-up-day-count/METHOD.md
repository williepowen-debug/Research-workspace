# Narrow-up-day count: method, pre-registered (HENRY, 2026-11-30)

**Written 2026-11-30 17:46 ET, before any history was pulled.** Session `henry-b-2026-11-30-51110cc6` (Claude Code, Opus 5.5, desktop), PROME prome-62 wake, ORCH_LOG touch 3-SPAWN-BREADTH-COUNT. Authority: Will in PROME's chat 17:41 ET ("...determine if any agents should be spawned now? Can you orchestrate that and direct said agents."). One-off count on existing instruments; no marker, line, threshold or recurring report.

**Question.** On Monday 11/30 the S&P 500 rose 0.65% (7,344.73), the equal-weight fund RSP fell 0.40% (217.51) and the VIX fell about 7.3% (22.08, provisional). How often has a day like that happened since RSP has traded, and what followed it, against what usually follows?

**Fixed rule:** the definitions, sample, horizons, outcomes, comparisons, clustering rule and verdict rule below will not be changed after the data is seen. Any variant run afterwards is labelled **POST-HOC** in the results and cannot change the verdict.

## 1. Sources and adjustment basis

| Series | Source | Basis |
|---|---|---|
| S&P 500 index (`^GSPC`) | yfinance daily bars (the vendor behind `FORGE/tools/market-data/fetch.py`; the same source the 10/31 breadth study used for ETFs since 2003) | **price** close (an index; no dividends) |
| SPY, RSP | yfinance daily bars, `auto_adjust=True` | **total return** (closes adjusted for dividends and splits) |
| VIX | FRED `VIXCLS` (Cboe close, as FRED publishes it) | level, index points |
| High-yield spread | FRED `BAMLH0A0HYM2` (ICE BofA US HY OAS), basis points | level; used for one conditioning split only |

A session counts only if all three of `^GSPC`, RSP and `VIXCLS` have a value on that date and the prior session. Sessions dropped for a missing value are counted and reported. If FRED returns HY history for only part of the sample, the HY split covers only the dates returned and says so.

## 2. Sample

**2004-01-02 through 2026-11-27** (event days), with forward outcomes read through 2026-11-30. RSP launched in late April 2003; its first months traded thinly, and a stale close can manufacture a "down" day. Starting at the first session of 2004 gives it eight months to trade normally. Monday 11/30 itself is the case being judged and is **not** in the sample. Events too late to have a full forward window are counted for the horizons they have and dropped from the longer ones (counts printed per horizon).

## 3. Definition of the day (one primary, one looser, one stricter; no others)

All returns are close to close, day t against day t−1.

| Name | S&P 500 (`^GSPC`, price) | RSP (total return) | VIX (`VIXCLS`) | Monday 11/30 |
|---|---|---|---|---|
| **PRIMARY** | up **≥ +0.50%** | **down** (< 0) | **down** (close < prior close) | +0.65% / −0.40% / −7.3%: qualifies |
| LOOSER | up (> 0) | down (< 0) | down | qualifies |
| STRICTER | up ≥ +0.50% | down **≤ −0.25%** | down **≥ 5%** | qualifies |

**Why +0.50%:** it is a round figure just under Monday's +0.65% that makes the index leg a real up day (roughly the size of a typical daily move), so the definition captures "a clear index gain the average stock did not share" without fitting Monday's exact number. The looser version tests whether any up day with RSP and VIX down carries the same result; the stricter version requires a real equal-weight loss and a real VIX drop, both still met by Monday.

## 4. Clustering

A qualifying day within **5 sessions after** an earlier counted event is not a new event; the cluster counts once, at its first day. The raw (undeclustered) count is printed beside the declustered one. All results below use the declustered events.

## 5. Horizons and outcomes

Horizons **1, 5, 10 and 20 sessions**, from the close of day t to the close of day t+h.

| Outcome | Measure |
|---|---|
| SPY forward return | total return, % |
| RSP forward return | total return, % |
| VIX forward change | points, VIX(t+h) − VIX(t) |
| RSP against SPY | relative return, (1+r_RSP)/(1+r_SPY) − 1, percentage points |

For each: count, mean, median, hit rate (share above zero; for the VIX, share where it rose), standard deviation, 10th and 90th percentiles.

## 6. Comparisons (base rates, same sample)

- **BASE-ALL:** every session in the sample.
- **BASE-UP:** every session where the S&P 500 met the **same index leg** as the definition under test (≥ +0.50% for PRIMARY and STRICTER; > 0 for LOOSER), whatever RSP and the VIX did.

A result is read against these, never against zero.

## 7. Noise check

For each outcome and horizon, draw N sessions at random from BASE-UP (N = the event count at that horizon), 10,000 times, without replacement, and record the mean of each draw. **p** = two-sided share of draws whose mean is at least as far from the BASE-UP mean as the events' mean. Hit rates get a Wilson 95% interval. No significance stars. Caveat stated in advance: 20-session windows of events a few weeks apart can overlap, and random draws from a calm-market-heavy base can understate dispersion; the declustering rule limits but does not remove this.

## 8. Verdict rule (fixed now)

**Key tests (six):** SPY forward return, RSP-against-SPY, and VIX change, each at 5 and 20 sessions, PRIMARY definition, against BASE-UP.

- **NOTHING:** no key test at p < 0.05.
- **MILD LEAN:** at least one key test at p < 0.05 that fails any condition of a real lean. Stated in advance: with six tests, about a one-in-four chance exists that one reaches p < 0.05 by luck alone, so a mild lean is consistent with chance.
- **REAL LEAN:** a key test at p < 0.05 that (a) has the same sign at p < 0.10 under both LOOSER and STRICTER, (b) has the same sign at p < 0.10 after dropping month-end days, and (c) has the same sign at the 10-session horizon.

## 9. Conditioning (declared once; reported as counts when small)

Split PRIMARY events by:
1. **Near the 200-day:** S&P 500 close within ±2% of its own 200-session simple average on the day (price basis; 200 prior-and-including closes required). Monday: 0.16% under.
2. **HY over 320 bp:** FRED HY OAS on the event date (or the last value up to 3 calendar days before it) above 320. Monday: 368 (11/27 cell).

Each cell's event count is printed. **A cell with fewer than 10 events is reported as a list of events and their outcomes, not as a rate.** No verdict rides on a cell.

## 10. Month-end and rebalancing check

Flag each event that is the **last session of its calendar month** (Monday was, and carried the MSCI semi-annual changes at the close; MSCI's semi-annual and quarterly reviews take effect on month-end sessions, so they sit inside this flag). Report how many events are month-end days and re-run the key tests without them. S&P quarterly rebalances (third Friday of March, June, September and December) are counted too, for the record; no test rides on them.

## 11. Files

`METHOD.md` (this file, committed before the pull) · `count.py` (pull and compute) · `results.txt` / `results.json` (output) · data cache in the scratchpad, not committed. Delivery: `PROME/inbox/2026-11-30_from-HENRY_narrow-up-day-count.md`.
