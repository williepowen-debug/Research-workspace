# ACCEPTANCE — fetch.py: a futures day-change that spans a contract roll is withheld (DOCKET line 1359) — 2026-12-04

**Written BEFORE the edit**, 2026-12-04 11:19 ET (`date`), PROME prome-8d (context 1dd4e1d3, desktop). Purpose class: DOMAIN (a fleet price instrument). Consequential: a shared tool, and the defect has recurred (12/01, 12/03, 12/04).

reads: 1
- 2026-12-04, read 1 (one Sonnet reader, read-only, its own fake vendor and counterexamples, one live command, on f366c2c985): ACCEPT WITH RESIDUE, 0 blocking, 5 minor. Ledger `PROME/reports/2026-12-04_fetch-roll-check-read1.md`.

## The defect, in its own terms
`fetch.py price` computes a future's day-change as last price over `fast_info.regularMarketPreviousClose`. That previous close is the second-to-last bar of the vendor's CHART series. When a continuous ticker rolls, the quote moves to the new delivery month while the chart's prior bar still holds the old month's close, so the tool divides one contract's price by another contract's close and prints the result as a day-change.

Measured live 2026-12-04 11:17 ET (vendor, read-only):

| Ticker | Last | Chart previous close (what the tool used) | Quote-endpoint previous close (`info.regularMarketPreviousClose`) | Change printed | Change on one contract |
|---|---|---|---|---|---|
| BZ=F | 87.90 (the March price, BZH27) | 92.94 (February's 12/03 close, BZG27) | 90.27 (March's 12/03 close) | −5.4% | −2.6% |
| ZC=F | 462.00 | 450.00 | 465.00 | +2.7% | −0.6% |
| CL=F, GC=F, NG=F, HO=F, ES=F, BZG27.NYM, BZH27.NYM, BZJ27.NYM | | equal to the quote figure | equal to the chart figure | right | same |

So the defect is not Brent's alone (corn shows it the same morning, with its contract month identified), and the two previous-close figures agree exactly on every ticker measured that is not mid-roll.

## Acceptance conditions (properties)
| # | Category | Condition |
|---|---|---|
| R1 | **Ordinary** | A future whose chart previous close and quote-endpoint previous close agree within the tolerance keeps its price, previous close and change exactly as before. The row also carries the quote figure (`prev_quote`) and `roll_check` = `agree`. |
| R2 | **The defect** | A future whose two previous closes differ by more than the tolerance has NO change published (`change_pct` null) and a `change_basis` that starts `withheld:` and states both figures. The price is kept. The table prints no percentage for it and marks the row. The tool never chooses one of the two figures and publishes a change from it. |
| R3 | **Missing information** | When the quote-endpoint figure cannot be had (the call raises, the key is absent, the value is null, not a number, a boolean, NaN, infinite, zero or negative) the future's change is withheld with a reason that says the check could not run. Price kept. No traceback. The check failing is never read as the check passing. |
| R4 | **Wrong owner (scope)** | A non-future (equity, fund, index, currency pair) gets no extra vendor request and its row is unchanged, key for key. |
| R5 | **Overlap** | A future whose change is ALREADY withheld (evening bar, non-session date, unverified session, prior-bar gap, history failure) keeps that reason word for word and costs no extra request. The roll check can only withhold; no path lets it restore a change that another rule withheld. |
| R6 | **Boundary** | A difference equal to the tolerance agrees; one just over it withholds. Vendor float noise (94.19999694824219 against 94.2; 3770.8999 against 3770.9) agrees. |
| R7 | **Concurrent activity** | N/A, justified: one process per call; the result cache is written once per call after every row is built. The neighbouring cache case IS in scope: a row cached before this change has no `roll_check` key; the price cache lives 120 seconds (`CACHE_TTL_STANDARD`), so such a row can be served for at most that long after the change lands, and the commit time bounds it. |
| R8 | **Rendering** | The withheld state reaches the reader on the row itself: the table shows the row marked and the reason line under it; `--json` carries `change_pct` null, `change_basis`, `prev`, `prev_quote`, `roll_check`. A vendor string printed to the terminal (the underlying symbol the vendor names) is restricted to symbol characters. |

## Design choice, stated so a reader can attack it
- **Detector:** two previous-close figures from two vendor endpoints (chart series; quote summary). Agreement is the test. It needs no knowledge of which month the continuous ticker tracks, so it works for Brent, whose month the vendor's names do not give.
- **Direction:** fail closed. A false alarm withholds a true change, loudly. A miss prints a wrong change, silently. The tolerance is therefore tight: 0.01% of the chart figure.
- **Cost:** one extra vendor request per future whose change would otherwise be published (about 0.4 to 0.8 s each, measured on seven tickers).
- **Not done here, on purpose:** naming Brent's contract from the vendor's `underlyingSymbol` field. On the measured morning that field said BZH27 while the same record's expiry date was still February's; one unverified vendor field is not an identity (the price-match with a negative control in `contract_probe()` is). The field is printed only inside the withheld reason, marked unverified.

## Known limits, stated before use
- **Both endpoints wrong the same way is not caught.** If the quote endpoint and the chart both carried the old month's close under a new month's price, the figures would agree and the change would print. Not observed; not excluded.
- **The window between a contract's settlement (about 14:30 ET for energy) and the 17:00 ET session end is unmeasured.** If the quote endpoint moves its previous close to the new settle before the chart does, the check will withhold true changes in that window (loud, safe). To be measured on the first live afternoon and recorded here.
- **A vendor quote-summary outage withholds every future's change** while it lasts (prices still print).
- The level of a continuous ticker during a roll is still the vendor's choice of month; this change concerns the day-change only. Brent's level stays labelled `contract: UNKNOWN`.

## Measured after the edit, 2026-12-04 11:23 ET: the defect is the whole December roll, not Brent
Fourteen continuous tickers run live through the repaired tool. Six are withheld, and each was checked against its dated contracts on the same vendor (read-only): in every case the continuous ticker's last price equals the MARCH contract's, its chart previous close equals the DECEMBER (or February) contract's close, and the quote-endpoint figure equals March's own previous close.

| Continuous | Last | Chart previous close = | Quote previous close = | Change the tool printed before | Change on the one contract |
|---|---|---|---|---|---|
| BZ=F | 87.98 | 92.94 = BZG27 | 90.27 = BZH27 | −5.3% | −2.5% |
| ZC=F corn | 462.00 | 450.00 = ZCZ26 | 465.00 = ZCH27 | +2.7% | −0.6% |
| ZW=F wheat | 585.50 | 561.50 = ZWZ26 settle | 589.50 = ZWH27 | +4.3% | −0.7% |
| SI=F silver | 45.98 | 45.926 = SIZ26 | 46.383 = SIH27 | +0.1% | −0.9% |
| HG=F copper | 5.656 | 5.618 = HGZ26 | 5.6955 = HGH27 | +0.7% | −0.7% |
| ZN=F ten-year note | 105.984 | 105.641 = ZNZ26 | 105.500 = ZNH27 | +0.33% | +0.46% |

Published unchanged because the two figures agree: CL=F, GC=F, NG=F, HO=F, RB=F, 6E=F, ZS=F. (ES=F was withheld by the older quote/chart price rule, a tick apart; not this check.)

**A second thing the check trips on, found the same minute:** a thin DATED contract whose chart close is a last trade and whose quote figure is a settlement (ZWZ26.CBT, volume 2: 564.5 against 561.5). The change is withheld there too, which is the safe direction, and the reason text names both causes instead of calling every disagreement a roll. It has a test.

## Test file
`PROME/tools/tests/test_fetch_roll_prev_L1359.py`. No network. The existing fetch suites' fake vendor gains a quote endpoint so they keep testing what they tested.

## State after the edit, 2026-12-04 11:24 ET (PROME prome-8d): IMPLEMENTED · TESTED by its author · NOT independently verified
- **Files:** `FORGE/tools/market-data/fetch.py` (the check in `price_fetch`, `roll_prev_check`, `_quote_prev_close`, the as-of mark `⚠roll?`); `FORGE/tools/market-data/dashboard.py` (its own label for the withheld state, so it is not called a prior-bar gap); `PROME/tools/tests/test_fetch_evening_bar_L462.py` (the fake vendor gains a quote endpoint that agrees by default).
- **Suite:** count with `grep -c 'def test_' PROME/tools/tests/test_fetch_roll_prev_L1359.py`; it and the four older fetch suites pass under the repo virtualenv.
- **The suite was falsified:** 17 deliberate breaks (the withhold not applied, the tolerance loosened to 5%, a failed check read as a pass, a disagreement published, the quote figure used as the new base, non-futures checked, the dashboard showing the cross-contract move, and so on), run in a throwaway copy with a passing baseline; all 17 caught.
- **Five categories:** ordinary R1 · overlap R5 · wrong owner R4 · missing information R3 · concurrent activity R7 (N/A, with the cache neighbour bounded at 120 seconds).
- **Not established:** the 14:30 to 17:00 ET window (limit above); behaviour on a quote-summary outage in the field (tested with a fake only); whether any desk tool parses the table's Change cell and breaks on `N/A` for a future (the `N/A` form already existed for evening bars).
- **Owed:** one independent read before this is called fixed (a shared tool, a recurring defect).

## State after read 1, 2026-12-04 11:33 ET (PROME prome-8d): IMPLEMENTED · TESTED · INDEPENDENTLY VERIFIED as committed at f366c2c985
The reader found no blocking defect and no path that restores or leaks a withheld change. Nothing was edited after the read, so the verified text is the committed text.

### Declared residue from read 1 (minor findings NOT fixed; dated 2026-12-04 11:33 ET)
- M1: a gap between 0.010% and 0.015% prints in the reason as "0.01% apart", which reads as inside the tolerance. The two figures beside it are right.
- M2: a quote figure that arrives as a Decimal, a numeric string or a numpy 32-bit number is treated as unusable and the change is withheld, with a reason that says the endpoint gave no usable figure. The vendor sends plain numbers today.
- M3 (older than this repair): a future whose chart previous close is zero or missing shows N/A with no reason line.
- M4: a product with a negative or zero previous close (a spread) is always withheld. Before the repair it printed a sign-inverted change. None is in the fleet's lists today.
- M5: the dashboard's JSON still carries the chart previous close beside a null change and the roll flag, so a consumer that recomputes value minus previous gets the cross-contract move. Same shape as the older evening-bar withhold.

### Limits added by read 1
- **Agreement does not prove one contract.** If the quote endpoint's previous close lagged the roll exactly as the chart's does while the last price was already the new month, the two would agree and the false change would print. Not observed. The reader names a free third figure that would catch it: the quote endpoint's own last price against the chart's. Not built.
- **The tolerance is not tied to tick size.** On a coarse-tick or low-priced contract one tick between a last trade and a settlement exceeds 0.01% (natural gas near 3.6: one tick is 0.028%; ten-year and bond futures: about 0.015%), so such a product can be withheld on an ordinary day. Loud and safe; to be watched, not assumed.
- **Only the roll day is withheld.** The next day the chart's previous close has caught up and the change prints, correctly, with no note that the history behind it changed month.
- **Desk scripts that read the vendor directly are not covered** (the reader names CARL's, BRENT's and REGINALD's threshold scripts). BRENT re-keyed its own Brent rows to a named contract the same day (3694751b50).
- Seen live by the reader, older than this repair: ZT=F never publishes a change because its price fails the older quote/chart price match by a rounding of its 1/128 tick.

## Live look 1 of the afternoon window, run 2026-12-04 14:31:38 ET, recorded 2026-12-04 14:32 ET (`date`) by PROME prome-8d (second context 0279db6f, desktop)
A measurement, appended; it changes no claim or instruction above. Raw output: `PROME/reports/2026-12-04_fetch-roll-live-look-1431.json` (`fetch.py price ... --json`, sixteen tickers, vendor, read-only).

| Ticker | Last | Chart previous close | Quote previous close | roll_check | Change |
|---|---|---|---|---|---|
| BZ=F | 91.69 | 92.94 | 92.94 | agree | −1.34% |
| BZG27.NYM (February) | 91.69 | 92.94 | 92.94 | agree | −1.34% |
| BZH27.NYM (March) | 88.80 | 90.27 | 90.27 | agree | −1.63% |
| CL=F | 83.21 | 84.36 | 84.36 | agree | −1.36% |
| NG=F | 3.586 | 3.659 | 3.659 | agree | −2.00% |
| HO=F | 3.4644 | 3.5901 | 3.5901 | agree | −3.50% |
| RB=F | 2.4662 | 2.5128 | 2.5128 | agree | −1.85% |
| GC=F | 3811.7 | 3770.9 | 3770.9 | agree | +1.08% |
| ZS=F | 1258.0 | 1262.0 | 1262.0 | agree | −0.32% |
| 6E=F | 1.0833 | 1.0821 | 1.08215 | agree | +0.11% |
| ES=F | 7318.0 | 7415.5 | 7415.5 | agree | −1.31% |
| ZC=F | 460.0 | 450.0 | 465.0 | disagree | withheld |
| ZW=F | 583.0 | 561.5 | 589.5 | disagree | withheld |
| SI=F | 46.53 | 45.926 | 46.383 | disagree | withheld |
| HG=F | 5.6695 | 5.618 | 5.6955 | disagree | withheld |
| ZN=F | 105.88 | 105.641 | 105.5 | disagree | withheld |

- **The feared false withhold was NOT observed:** all five energy tickers agree and publish. ⚠️ The look ran about one minute after the nominal 14:30 ET energy settlement, so it does not show whether the vendor had posted the new settles; the limit "the 14:30 to 17:00 ET window is unmeasured" is only PARTLY measured. A second read-only look later in the window (planned beside the levels-page build, after 16:30 ET) would close it.
- **New observation, not a defect of the check: the vendor's continuous Brent ticker changed month twice in one day.** At 11:17 ET `BZ=F` carried the March price (87.90, BZH27) against February's previous close; at 14:31 ET it carries the February price (91.69 = BZG27) and February's previous close, so the two figures agree and the change (−1.34%) is published and is right for February. The check behaved as designed at both times (withheld the cross-contract change, published the one-contract change). It confirms the standing limit above: the LEVEL of the continuous ticker is the vendor's choice of month and can move between contracts within a session, about $2.9 apart today. Desks that need Brent's level use a named contract (BRENT re-keyed its rows the same day, 3694751b50).
- The five withheld rows are the same December rolls measured at 11:23 ET; corn, wheat, silver, copper and the ten-year note are still withheld, as designed.

## Live look 2 of the afternoon window, run 2026-12-04 16:57:48 ET, recorded 2026-12-04 16:58 ET (`date`) by PROME prome-8d (second context 0279db6f, desktop)
A measurement, appended; it changes no claim or instruction above. Raw output: `PROME/reports/2026-12-04_fetch-roll-live-look-1657.json` (the same sixteen tickers and command as look 1, vendor, read-only).

| Ticker | Last | Chart previous close | Quote previous close | Session | roll_check | Change |
|---|---|---|---|---|---|---|
| BZ=F | 91.46 | 92.94 | 92.94 | day | agree | −1.59% |
| BZG27.NYM | 91.46 | 92.94 | 92.94 | day | agree | −1.59% |
| BZH27.NYM | 88.62 | 90.27 | 90.27 | day | agree | −1.83% |
| CL=F | 83.05 | 84.36 | 84.36 | day | agree | −1.55% |
| NG=F | 3.555 | 3.659 | 3.659 | day | agree | −2.84% |
| HO=F | 3.4561 | 3.5901 | 3.5901 | day | agree | −3.73% |
| RB=F | 2.4589 | 2.5128 | 2.5128 | day | agree | −2.15% |
| ZS=F | 1258.0 | 1262.0 | 1262.0 | day | agree | −0.32% |
| 6E=F | 1.0832 | 1.0821 | 1.08215 | day | agree | +0.09% |
| GC=F | 3814.1 | 3770.9 | — | unverified | not-run | withheld |
| ES=F | 7294.5 | 7415.5 | — | unverified | not-run | withheld |
| ZN=F | 105.92 | 105.64 | — | unverified | not-run | withheld |
| ZC=F | 460.0 | 450.0 | 465.0 | day | disagree | withheld |
| ZW=F | 583.0 | 561.5 | 589.5 | day | disagree | withheld |
| SI=F | 46.4 | 45.93 | 46.383 | day | disagree | withheld |
| HG=F | 5.666 | 5.618 | 5.6955 | day | disagree | withheld |

- **The feared false withhold was NOT observed at the end of the window either.** About 2 hours 27 minutes after the nominal 14:30 ET energy settlement and before the 17:00 ET break, all five energy tickers and both dated Brent contracts still agree and publish: the vendor's two previous-close figures both still name the 12/03 settlement (prior bar 2026-12-03), last trades about 10 to 12 minutes old. With look 1, the limit "the 14:30 to 17:00 ET window is unmeasured" is now measured at both ends on one day. One day is one observation, not a guarantee for other days.
- **The four December-roll rows (corn, wheat, silver, copper) are still withheld by the roll check, as designed.**
- **Three rows are withheld by the OLDER session check, not by the roll check (roll_check `not-run`, nothing published, nothing to protect):** GC=F, ES=F and ZN=F read `session unverified: quote/chart price mismatch`. For gold (3814.10 against 3814.7) and the S&P future (7294.5 against 7295.5) the two endpoints differ by real ticks in a moving market. ⚠️ For the ten-year note the two figures are 105.921875 and 105.922: the same price, one of them rounded to three decimals. That is a false withhold of the session check on a rounding difference. It fails in the safe direction (it withholds a change, it never publishes a wrong one). NOT repaired here (the two-correction stop tripped this session: narrow, reviewed edits only); registered as DOCKET line 1451 with acceptance conditions owed before any edit.
