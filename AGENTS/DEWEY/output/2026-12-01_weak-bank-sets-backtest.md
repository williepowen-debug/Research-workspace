# Do the weak-bank sets see failures coming? A 2006–2026 backtest of four Call Report screens
**Date:** written 2026-11-30 22:45 ET onward (`date`); filename dated 2026-12-01 as commissioned | **Mode:** Thesis | **Confidence:** High (filing cells, counts, arithmetic: author-TESTED, not independently verified) / Medium (bank-quarter unit, horizon choice, exit labels)
**Commission:** PROME, class C9, WILL_QUEUE 788 receipt, DOCKET row dated 2026-12-04. Session dewey-c9-2026-11-30-70978bf5 (Claude Code, Opus). Pre-registration committed before any pull: `research/2026-12-01_weak-bank-backtest/PREREG_2026-11-30.md` (commit `82582dc0bc`), addendum 1 on field availability committed before any set ran (`a4baaf6488`).
**Not a forecast.** This moves no band, gate, grade, card or score and names no operating bank as likely to fail. A screen with tested hit rates is still not a trading signal.

## Key finding
**The sets are a good watch list and a poor warning tool.** The union of the four sets contained 540 of the 555 banks that failed from April 2006 to November 2026 at their last report before closing; 511 of those 540 were already below "adequately capitalized" (sets 1b, 1c or 1d) at that report, so that figure mostly restates what the regulator already knew. The useful evidence is lead time (POST-HOC, chosen after seeing results): 498 of 552 were in the union at one of the 4th to 8th quarter-ends before closing, which is about 9 to 12 months ahead or more; 463 were flagged at a quarter-end at least a full year (365 days) before closing, and 432 at least 410 days before (a year plus about 45 days for the report to be published), counting the last 8 quarter-ends. But about **nine of every ten banks it flags in a given quarter do not fail within a year** (91.2%; 85.1% within two years). In the 2008–2012 credit wave a flagged bank was about 10 times as likely as the average bank to fail within a year (12.7% against 1.2%); in 2013–2026 it is about 40 times as likely, but from a base so low that 96 of every 100 flags do not fail (2006–2007: 13 times). The sets saw none of the three 2023 deposit-run failures. The 11/11 concentration check that caught United Fidelity has almost no record as a screen: it flags a large share of a size band only when the band's total barely moves, which produces mass false alarms.

## Headline table: the union of the four sets (bank-quarters, flag at quarter-end q, outcome within 4 or 8 quarters)
Source: `out/era-summary.tsv` (set `any`). Base rate = share of ALL banks in the same quarters that failed within the same horizon. Lift = flagged failure rate ÷ base rate.

| Flag quarters | Horizon | Quarters | Flagged bank-quarters | Failed | **Did not fail (count, rate)** | of which survived | merged | voluntarily closed | other exit | Flagged failure rate | Base rate | Lift |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2006–2026 all | 4 q | 79 | 23,233 | 2,045 | **21,188 · 91.2%** | 19,892 | 1,131 | 150 | 15 | 8.80% | 0.436% | 20.2 |
| 2006–2026 all | 8 q | 75 | 22,964 | 3,424 | **19,540 · 85.1%** | 17,282 | 1,980 | 258 | 20 | 14.91% | 0.900% | 16.6 |
| 2006–2007 | 4 q | 8 | 3,551 | 37 | **3,514 · 99.0%** | 3,341 | 161 | 10 | 2 | 1.04% | 0.078% | 13.4 |
| 2006–2007 | 8 q | 8 | 3,551 | 177 | **3,374 · 95.0%** | 3,066 | 285 | 23 | 0 | 4.99% | 0.663% | 7.5 |
| **2008–2012** | 4 q | 20 | 14,109 | 1,793 | **12,316 · 87.3%** | 11,652 | 592 | 62 | 10 | 12.71% | 1.205% | 10.5 |
| **2008–2012** | 8 q | 20 | 14,109 | 2,921 | **11,188 · 79.3%** | 9,970 | 1,078 | 121 | 19 | 20.70% | 2.232% | 9.3 |
| **2013–2026** | 4 q | 51 | 5,573 | 215 | **5,358 · 96.1%** | 4,899 | 378 | 78 | 3 | 3.86% | 0.093% | 41.3 |
| **2013–2026** | 8 q | 47 | 5,304 | 326 | **4,978 · 93.9%** | 4,246 | 617 | 114 | 1 | 6.15% | 0.166% | 37.0 |

"Merged" = FDIC closing code 221–225 (unassisted absorption, consolidation or merger). **No flagged bank left through an assisted merger (code 213) in any window**; assistance cases sit on the failed-bank list or under failure codes. "Other exit" includes bank-quarters whose FDIC closing code is a failure code but whose cert is not on the failed-bank list (7 of the 15 at 4 q, all periods; 3 of the 20 at 8 q). Quarters after 9/30/2025 (4 q) and 9/30/2024 (8 q) are censored.

**Distinct banks, not bank-quarters** (`out/distinct-banks.tsv`): in 2008–2012, 2,711 banks entered the union; 303 failed within 8 quarters of their first entry in that period, **2,408 (88.8%) did not** (the pre-registered measure). That measure anchors on the first flag, so a bank first flagged in 2008 that failed in 2010 counts as not failing. Counting a failure within 8 quarters of *any* flag in the period (POST-HOC): 500 failed, **81.6% did not**. In 2013–2026, 1,050 evaluable banks entered; 51 failed within 8 quarters of first entry, **999 (95.1%) did not**.

**Mergers.** A flagged bank absorbed by another bank and later failing under the buyer's certificate is not traced. Bounds on the all-years 4-quarter rate: treating every merger as unknown (dropped), 90.7% did not fail; counting every merger as a failure, 86.3% (primary 91.2%).

## The four sets in plain words
All from the FDIC's public bank financial data (Call Reports), one row per bank per quarter-end; exact cells in the pre-registration § A.
1. **Capital below a regulatory line** on any of the capital ratios. 1a: below "well capitalized" (total 10%, tier 1 8%, common equity tier 1 6.5%, leverage 5%). 1b: below "adequately capitalized" (8 / 6 / 4.5 / 4). 1c: below the "significantly undercapitalized" line (6 / 4 / 3 / 3). 1d: tier 1 capital no more than 2% of assets, a proxy for "critically undercapitalized", the level at which the law requires closure within about 90 days.
2. **Texas-ratio form:** bad loans (90+ days late or not accruing) plus repossessed real estate exceed tier 1 capital plus loan-loss reserves.
3. **Big quarterly loss:** a quarter's loss greater than 10% of the bank's equity at the previous quarter-end.
4. **Brokered funding with thin capital:** brokered deposits above 15% of deposits and total capital ratio under 12%.

The union is any of 1a (banks reporting risk-based ratios), 1b, 1c, 1d, 2, 3 or 4.

## Each set separately, all years (2006–2026)
Sources: `out/era-summary.tsv` (false alarms), `out/recall-summary.tsv` (failures caught), `out/posthoc-early-recall.tsv` (POST-HOC column, see Method).

| Set | Flagged bank-quarters (4 q) | **Did not fail within 4 q** | Did not fail within 8 q | Lift 4 q / 8 q | Failures in set at last report (of 555) | In set 4–8 quarter-ends before closing (of 552) POST-HOC | Median quarters from first entry to closing |
|---|---|---|---|---|---|---|---|
| 1a below well capitalized | 8,986 | **81.1%** | 72.6% | 43.5 / 30.4 | 417 | 383 | 6 |
| 1b below adequately | 4,125 | **62.3%** | 52.9% | 86.7 / 52.4 | 507 | 252 | 4 |
| 1c below sig. undercapitalized line | 2,192 | **45.8%** | 38.9% | 124.4 / 67.8 | 483 | 112 | 2 |
| 1d critical proxy | 752 | **18.0%** | 17.3% | 188.4 / 91.9 | 383 | 9 | 2 |
| 2 Texas form | 8,136 | **78.9%** | 69.6% | 48.5 / 33.7 | 513 | 337 | 5 |
| 3 quarterly loss > 10% | 7,680 | **80.1%** | 71.7% | 45.6 / 31.4 | 439 | 428 | 6 |
| 4 brokered + thin capital | 9,331 | **94.3%** | 88.2% | 13.1 / 13.1 | 96 | 217 | 12 |
| **Union** | 23,233 | **91.2%** | 85.1% | 20.2 / 16.6 | **540** | **498** | 10 |

**The trade-off is the finding.** The deep sets (1c, 1d) are right most of the time but late: 1d flags 383 failures at their last report but only 9 of 552 at one of the 4th to 8th quarter-ends before closing (POST-HOC; about 9 to 12 months or more ahead), because a bank that far below the line is already on the regulator's closing path. The broad sets (1a, 2, 3, union) are early but mostly wrong. Set 4 adds little: 94% of its flags do not fail within a year, and it held only 96 failures at their last report.

## Failures caught, by period
`out/recall-summary.tsv` and `out/posthoc-early-recall.tsv`; per-failure detail in `out/failures-recall.tsv`.

| Closing period | Failures | Union at last report | Union in any of last 4 quarter-ends | Union 4–8 quarter-ends ahead (POST-HOC) | Failures per year ÷ banks (base rate) |
|---|---|---|---|---|---|
| 2006–2007 | 3 | 2 | 2 | — (under 8 quarters of data) | 0.035% (2007) |
| **2008–2012** | 465 | **460** | 462 | **424** | 0.29% (2008), 1.69%, 1.96%, 1.20%, 0.69% (2012) |
| **2013–2022** | 71 | **68** | 68 | **67** | 0.34% (2013) falling to 0.00% (2018, 2021, 2022) |
| **2023 deposit runs** (Silicon Valley, Signature, First Republic) | 3 | **0** | 0 | 0 | — |
| 2023–2026 other | 13 | 10 | 10 | 7 | 0.11% (2023), 0.04%, 0.04%, 0.16% (2026 to 11/27) |
| **All** | 555 | **540** | 542 | 498 of 552 | — |

Base rate = failures in the calendar year ÷ banks in the population at the prior year-end (`out/summary.json`, `yearly_base_rate`); 2026 is a partial year.

**Missed (15):** the three deposit runs above; Heartland Tri-State, Pulaski Savings and Santa Anna National (all named in the 11/28 report); and nine small failures, none over $0.2B at its last report: Metropolitan Savings Bank (2007), Sanderson State Bank (2008; in the union 6/30/2008, not at its last report), Platinum Community Bank (2009; in the union in 2007, not at its last report), La Coste National Bank (2010), First Southern Bank (2010), First National Bank of Davis (2011), Freedom State Bank (2014), Washington Federal Bank for Savings (2017), Enloe State Bank (2019). Causes were not researched here.

**Size:** of the 72 failures with at least $1B of assets at their last report, the union held 69 at that report; the 3 misses are the deposit runs.

## How big the watch list is, by year (union, average per quarter)
`out/yearly-union.tsv`; year-end counts in `out/summary.json`.

| Flag year | Average union size | Did not fail within 4 q | Flagged failure rate 4 q | Base rate 4 q | Lift |
|---|---|---|---|---|---|
| 2006 | 418 | 99.9% | 0.12% | 0.017% | 7.0 |
| 2007 | 470 | 98.1% | 1.86% | 0.14% | 13.3 |
| 2008 | 840 | 90.8% | 9.20% | 1.06% | 8.7 |
| 2009 | 993 | 83.9% | 16.09% | 2.06% | 7.8 |
| 2010 | 743 | 85.0% | 15.04% | 1.47% | 10.3 |
| 2011 | 550 | 87.8% | 12.22% | 0.90% | 13.6 |
| 2012 | 402 | 92.0% | 8.03% | 0.45% | 17.9 |
| 2013 | 289 | 93.6% | 6.41% | 0.29% | 22.5 |
| 2014 | 213 | 94.7% | 5.28% | 0.17% | 30.4 |
| 2015 | 180 | 96.8% | 3.20% | 0.09% | 35.1 |
| 2016 | 146 | 95.2% | 4.79% | 0.12% | 39.8 |
| 2017 | 123 | 98.8% | 1.22% | 0.04% | 31.4 |
| 2018 | 93 | 99.2% | 0.81% | 0.03% | 29.6 |
| 2019 | 60 | 93.8% | 6.25% | 0.09% | 69.4 |
| 2020 | 40 | 95.6% | 4.40% | 0.035% | 127.2 |
| 2021 | 25 | 100% | 0% | 0% | n/a |
| 2022 | 41 | 100% | 0% | 0.07% | 0 |
| 2023 | 71 | 98.6% | 1.41% | 0.05% | 29.0 |
| 2024 | 67 | 99.6% | 0.37% | 0.05% | 7.5 |
| 2025 (3 quarters) | 64 | 95.3% | 4.69% | 0.075% | 62.2 |

Before the 2008 wave the union already held 418–470 banks a quarter (5.1% of banks at 12/31/2006, 6.6% at 12/31/2007), mostly set 4 and set 1a, so it was large but did not separate 2009's failures from 2007's survivors well (lift 7–13). At 9/30/2026 it holds 43 banks (1.02%), the same count as the 11/28 report; no bank is named here.

## The 11/11 screen that flagged United Fidelity, tested as its own screen
Definition (pre-registered § E, from the 11/11 method): a bank's increase in noncurrent loans as a share of its asset band's net increase that quarter; bands $10–100B and $1–10B; flag at 50% (primary) or 25% (secondary). 11/11 used it once, with no threshold; the thresholds were set knowing United Fidelity's 69.1%. All its inputs (noncurrent loans, assets, charter class) exist for every quarter since 2006.

| Screen | Flagged bank-quarters (4 q) | Failed within 4 q | Did not fail 4 q | Did not fail 8 q | Failures ≥ $1B caught in last 8 quarter-ends (of 72) |
|---|---|---|---|---|---|
| ≥ 50% of band increase | 412 | 1 | **99.8%** | 97.9% | 2 |
| ≥ 25% of band increase | 489 | 6 | **98.8%** | 93.6% | 7 |
| Union of the four sets, for comparison | 23,233 | 2,045 | 91.2% | 85.1% | 69 at last report |

**Most of its record is one quarter:** 364 of its 412 four-quarter flags fall on 6/30/2025, and its 8-quarter column rests on 48 flags. The verdict below stands; the rates should be read as that thin.

**Why it fails:** when a band's net change in noncurrent loans is small and positive, ordinary banks each account for "50%" or more of it. At 6/30/2025 the rule flagged 364 banks in the two bands at once; 9/30/2006 (12), 9/30/2009 (5), 12/31/2011 (10) and 12/31/2025 (12) show the same effect (`out/conc-screen-flags.tsv`). It caught United Fidelity at 9/30/2026, its last report (United Fidelity was also in the 6/30/2025 mass flag), and First NBC Bank at 12/31/2016, four months before that bank closed. Its two outside-the-11/11 extensions (banks under $1B, banks over $100B) are in the data files; the under-$1B version flags 2,457 bank-quarters at 50%, 97.2% of which did not fail within 4 quarters. **Verdict: no demonstrated value as a standing screen.** It worked on 11/11 as a one-off attribution check, which is what it was.

## Method
- **Data:** FDIC BankFind financials API (`api.fdic.gov/banks/financials`) [PRIMARY], 83 quarter-ends, 3/31/2006 to 9/30/2026. New pulls 2006–2018 made 2026-11-30 22:31–22:40 ET, 52 quarters × 2 field lists, every row count equal to the API total, no retry and no refusal (`fdic/*-meta.json`); 2019–2026 reused from the 11/28 pulls, all 31 main files matching their saved hashes. The API reached 3/31/2006 without trouble; the study starts there because the commission set that start.
- **Population:** all rows except insured branches of foreign banks (OI) and non-bank trust companies (NC): 8,790 banks at 3/31/2006, 4,205 at 9/30/2026.
- **Failures:** FDIC failed-bank list, `fdic.gov/bank-failures/download-data.csv` [PRIMARY], read 2026-11-30 22:40 ET, sha256 `61166c936ac1a07631ec3241e845ddc27f7cf300aad2796659a257275fea915e` (identical to the 11/28 read); 555 failures closing after 3/31/2006, the last United Fidelity on 11/27/2026.
- **Exits:** FDIC institutions API, all 23,634 inactive institutions with closing change code [PRIMARY], code descriptions from the FDIC history API.
- **Set logic:** not retyped. `backtest.py` loads the four functions from the 11/28 `pool.py` and refuses to run if that file's hash differs from the pre-registered one. Re-running reproduces every 11/28 union count from 3/31/2019 to 9/30/2026 except 3/31/2019 (57 → 65), where set 3 can now be computed from a prior quarter (pre-registered addendum 1, item 6).
- **Field availability** (addendum 1, before any set ran): every field present 2006–2018 except the common equity tier 1 ratio, which did not exist before 2015; set 1 used the other three ratios then. No substitution was needed. The pre-declared sensitivity with the pre-2015 legal capital lines (tier 1 well-capitalized 6%, not 8%) changes little: union 22,783 flagged bank-quarters, 91.0% did not fail within 4 quarters, lift 20.6 (primary 23,233, 91.2%, 20.2).
- **Unit and censoring:** a flag is one bank in one quarter. A bank flagged in several quarters counts in each; the distinct-bank figures above count each bank once, anchored on its first flag. A quarter enters a horizon only if the full window ends by 9/30/2026.
- **Labels:** IMPLEMENTED and TESTED by the author: the reproduction of the 11/28 counts, the row-count and hash checks, and one raw-cell spot check (Corus Bank, cert 13693, 6/30/2009: total risk-based ratio −3.11%, leverage −2.08%, noncurrent loans $2.625B against tier 1 capital −$0.157B; in the union from 9/30/2008, four quarter-ends before its 9/11/2009 closing). NOT independently verified.
- **POST-HOC (added after seeing results, not pre-registered):** the "4th to 8th quarter-ends before closing" column, because first-entry lead is distorted by flags years earlier; the 365- and 410-day lead counts; the any-flag distinct-bank rate; the merger bounds; and the per-year roll-up table. None changes a definition. The 4th quarter-end before closing falls 274 to 365 days before it (median 310), so "4 quarter-ends ahead" is about 9 to 12 months, not a full year.
- **Correction 2026-11-30 23:05 ET (independent read 1, PROME):** the key-finding and set-1d lead-time sentences said "at least four quarters ahead" without the POST-HOC label; reworded, with 463 (365 days) and 432 (410 days) added. The reader's 451 for 410 days counts any earlier quarter-end, not only the last 8; on that wider window this run also gives 451 (and 473 for 365 days). Also added from that read: 511 of 540, the 81.6% any-flag rate, the merger bounds, the one-quarter concentration of the 11/11 screen, "2013–2026" in place of "outside the wave", and 45.8% for set 1c. Checks: `readfix_check.py`, output `out/readfix-check.txt`. Every headline count was reproduced by the reader; the conclusion is unchanged.

## Counter-evidence and limits
- **Late information.** Call Reports are due about 30 days after quarter-end and published after that. The union's hits that rest only on a report ending within 60 days of the closing are few (3 of 555), but for set 1d it is 108, and the deep sets mostly restate what the regulator already knew.
- **Regulatory forbearance cuts both ways.** Many flagged survivors may have been recapitalized or merged under supervisory pressure; 1,980 flagged bank-quarters ended in an unassisted merger within 8 quarters. A merger of a weak bank is not a clean survival, so the survived column is the cleaner false-alarm count: 85.6% of union flags (19,892 of 23,233) were still operating a year later.
- **Bank-quarters overweight long-flagged banks.** A bank flagged for 12 quarters counts 12 times. Counted by bank, 88.8% (first flag, pre-registered) or 81.6% (any flag, POST-HOC) of 2008–2012 entrants did not fail within 8 quarters; the direction is the same, the size smaller.
- **Negative ratios.** The 11/28 rule treats a bank with a negative risk-based ratio as leverage-only (152 bank-quarters in 2006–2018). Such banks still enter 1b, 1c and 1d, but not 1a or 4. This is the 11/28 rule, kept unchanged.
- **What no capital screen sees:** deposit runs (0 of 3 in 2023), fraud, losses not yet recognized (United Fidelity's loans were reported current until the quarter they went to nonaccrual), and confidential supervisory ratings.
- **Lift in 2013–2026 is from tiny numbers.** 2013–2026 lift of 41 rests on 215 failed bank-quarters; individual years with 0–8 failures swing from 0 to 127.

## Source quality
All load-bearing numbers come from saved FDIC primary pulls and the script outputs listed. The failed-bank list does not distinguish failure causes. Exit labels depend on FDIC closing codes; a few failure-coded exits are absent from the failed-bank list and are counted as "other exit", not failures (7 flagged bank-quarters at 4 q).

## Reproduce
From the repository root: `pull_hist.py <dir>/fdic`, `pull_exits.py <dir>/fdic`, `avail.py`, `backtest.py`, `yearly.py`, `posthoc_lead.py`, where `<dir>` = `AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest`. The 2006–2018 raw pulls (36 MB) are kept on this machine and not committed; their URLs, row counts and payload hashes are committed in `fdic/*-meta.json`, and `pull_hist.py` re-fetches them. The 2019–2026 pulls are committed under the 11/28 research directory.

## Process report
- **Pulls:** 104 FDIC financials pulls, 3 institutions pages, 16 history lookups, 1 failed-bank CSV. No refusal, challenge or short count. No web search, no sub-agents, no paid source.
- **What went to plan:** definitions and field check committed before results; the 11/28 counts reproduced.
- **What surprised:** the pre-crisis union was 5–7% of all banks, so the screen's size depends on the era's capital norms; and the 11/11 concentration rule's denominator problem, visible only once it is run every quarter.
- **Not done:** failure causes for the 15 misses; holding-company data; the government-guaranteed share of noncurrent loans before 9/30/2026 (affects set 2 only); an independent read (PROME's to arrange).
- **If I had more time:** a lead-time-versus-false-alarm curve per set, and the same test on the FDIC's quarterly problem-bank count as a baseline.
