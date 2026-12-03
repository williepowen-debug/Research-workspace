# SET 5B — Q4 2026 earnings calendar for KRE's holdings (built 2026-12-03 ET)

**Rules:** `RULES.md`, committed 89b7b1c012 before any table was built, plus its **Amendment 1** (2026-12-03 09:35 ET), written AFTER the first by-day table existed and labelled so (see "Rule change" below).
**Result label:** Q4 2025 dates reproduced from SEC EDGAR filings (one source, the filer's own 8-K acceptance time). Q4 2026 dates: CONFIRMED rows quote the company's own page; ESTIMATED rows are last year's pattern, not an announcement. A calendar only: it says nothing about what any release will contain or how KRE will move.

## Inputs

- Holdings: `AGENTS/KREW/collection/rebalance/2026-12-18/source/holdings-daily-us-en-kre.xlsx`, State Street, **As of 02-Dec-2026** (sha256 0fbeb494...a0e1, checked by `build.py`). The 30 largest rows by Weight sum to **33.932%** of the fund.
- Large banks, listed separately and never in a count or weight sum: JPM, BAC, WFC, C, USB, PNC (none is a KRE holding).

## Results in plain words

**Status counts.** KRE top 30: **1 CONFIRMED** (Truist), **29 ESTIMATED**, 0 undated. Six large banks: **3 CONFIRMED** (JPM, C, USB), **3 ESTIMATED** (BAC, WFC, PNC). As of 2026-12-03 most regional banks have not yet announced January dates; they usually do so in late December or early January (WesBanco announced its Q4 2025 date on 2026-01-05).

**Three heaviest days (by summed KRE weight, primary rule):**

| Session | KRE names | Summed weight | Names | Status |
|---|---|---|---|---|
| Wed 2027-01-20 | 8 | 8.972% | WTFC OZK NIC TFC FNB ONB BKU ZION | 1 confirmed (TFC), 7 estimated |
| Fri 2027-01-22 | 6 | 6.881% | EBC GBCI EWBC ASB COLB SSB | all estimated (all six released after 16:00 ET on Thursday last year) |
| Thu 2027-01-21 | 5 | 5.700% | UBSI PNFP TXCP FULT AUB | all estimated |

Those three sessions hold 19 of the 30 names (21.553% of the fund). Last year the same pattern held one year earlier: Wed 2026-01-21 (8 names, 8.972%), Fri 2026-01-23 (6, 6.881%), Thu 2026-01-22 (5, 5.700%) (`by_day_q4_2025.csv`). That agrees with SET 3B's regional peak session for Q4 2025, 2026-01-23, which counted names (not weight) among the top 20 of the 2026-12-01 file.

**Full by-day table (primary rule, `by_day.csv`):**

| Session | KRE names | Weight | Large banks the same session |
|---|---|---|---|
| Wed 2027-01-13 | 1 (UCB) | 1.189% | BAC, WFC (both estimated) |
| Thu 2027-01-14 | 1 (HOMB) | 1.134% | JPM, C (both confirmed) |
| Fri 2027-01-15 | 1 (RF) | 1.079% | USB (confirmed), PNC (estimated) |
| Tue 2027-01-19 | 1 (BOKF) | 1.070% | |
| Wed 2027-01-20 | 8 | 8.972% | |
| Thu 2027-01-21 | 5 | 5.700% | |
| Fri 2027-01-22 | 6 | 6.881% | |
| Tue 2027-01-26 | 1 (WSFS) | 1.129% | |
| Wed 2027-01-27 | 2 (PB, WSBC) | 2.244% | |
| Thu 2027-01-28 | 2 (VLY, FIBK) | 2.324% | |
| Fri 2027-01-29 | 2 (ABCB, AX) | 2.210% | |

**The six large banks:**

| Bank | Q4 2025 release (EDGAR acceptance, ET) | Q4 2026 date | Status | Basis |
|---|---|---|---|---|
| JPM | Tue 2026-01-13 06:41 | Thu 2027-01-14, about 6:45 a.m. | CONFIRMED | JPMorganChase release 2025-05-21 (saved) |
| C | Wed 2026-01-14 10:21 (release itself about 8 a.m.) | Thu 2027-01-14, about 8 a.m. | CONFIRMED | Citigroup release 2025-09-12 (saved) |
| USB | Tue 2026-01-20 06:49 | Fri 2027-01-15, before the open | CONFIRMED | U.S. Bancorp release 2026-11-24 (saved PDF); it replaced an earlier 2027-01-19 date |
| BAC | Wed 2026-01-14 06:45 | Wed 2027-01-13 (estimate) | ESTIMATED | pattern; see the unverified note below |
| WFC | Wed 2026-01-14 06:28 | Wed 2027-01-13 (estimate) | ESTIMATED | pattern; site refused; see note below |
| PNC | Fri 2026-01-16 06:37 | Fri 2027-01-15 (estimate) | ESTIMATED | pattern; no company page with a Q4 2026 date found |

JPM's confirmed date (2027-01-14) falls inside the 2027-01-12 to 2027-01-15 window SET 3B gave from past January sessions (`collection/events/README.md`); it now has a company source.

## Dates seen in a web search but NOT verified on a saved page (not counted, for whoever updates this)

A web search on 2026-12-03 returned summaries of company releases that would change three rows. The company pages could not be saved (two sites refused, one is script-rendered), so these stay ESTIMATED in the tables:
- **RF (Regions, a KRE holding):** search summary of Regions' "Quarterly Earnings Release Dates for 2027" release says Q4 2026 results before the open on **Fri 2027-01-22**, a week later than the estimate (2027-01-15). If true, Fri 2027-01-22 becomes 7 names and 7.960%, still the second heaviest day; the three heaviest days are unchanged in order.
- **BAC:** search summary of its 2026-03-19 release says **Fri 2027-01-15** (estimate: 2027-01-13).
- **WFC:** search summary says **Thu 2027-01-14** (estimate: 2027-01-13).
These show the size of a pattern error: one week for RF, one to two days for the large banks.

## Rule change (Amendment 1), and the first-rule result

The committed ESTIMATED rule mapped a release to the nth same weekday of January 2027. Because January 2026 began on a Thursday and January 2027 begins on a Friday, it moved every Thursday and Friday release a week later than the Monday-to-Wednesday releases of the same 2026 week. Amendment 1 (primary) uses the same weekday in the same calendar week, which here equals the same weekday 364 days later. Twelve names move between the two rules (VLY EBC GBCI UBSI EWBC TXCP ASB COLB SSB ABCB AUB AX). Under rule 1 (`by_day_rule1.csv`, column `q4_2026_session_rule1`) the three heaviest days were Fri 2027-01-29 (8 names, 9.091%), Wed 2027-01-20 (8, 8.972%) and Thu 2027-01-28 (5, 5.728%). The amendment was written after that table was seen; it is a correction of a calendar artifact, not a tested choice.

Also clarified after seeing the data: WesBanco's 2026-01-05 item 2.02 8-K only announced its release date (exhibit saved in `source/`), so its 2026-01-27 16:37 filing is used as the release.

## Limits

- **An estimate is a pattern, not an announcement.** 29 of 30 KRE rows are estimates; companies move dates (USB moved its date on 2026-11-24; RF may be a week off, above).
- **Weights change at the 2026-12-18 rebalance**: the top 30 and every weight here are from the 2026-12-02 file. SET 5A's preview of that rebalance is in `collection/rebalance/2026-12-18/`.
- Sessions use the NYSE closures listed in `RULES.md` (typed in from the published holiday rules, not from a saved exchange page).
- For a release with no stated time (Truist gave only its 8 a.m. call time), last year's release time is used.
- The investor-relations search covered the six large banks, Regions, Truist and Bank OZK only; the other 27 regional names were not looked up for an announced date. No name was searched on a paid service.
- Bank OZK files its reports with its bank regulator, not on EDGAR; its Q4 2025 time (Tue 2026-01-20 16:05 ET) comes from its own release page.
- EDGAR's `acceptanceDateTime` is UTC; checked again here on two WesBanco filing index pages (both MATCH, `OUTPUT.txt`).
- Citigroup's Q4 2025 8-K was accepted at 10:21 ET; its release was at about 8 a.m. Either way the session is the same.

## Refused or unusable sites

| Site | URL | Response | Effect |
|---|---|---|---|
| newsroom.wf.com | Wells Fargo "Updates 2026 Earnings Release Date Information" | bot or challenge page in body (2026-12-03 09:31 ET) | stopped, not retried; WFC ESTIMATED |
| ir.usbank.com | U.S. Bancorp "Updated Schedule for 2027" | bot or challenge page in body (09:31 ET) | stopped; USB confirmed from the PDF on its file host s203.q4cdn.com instead |
| ir.regions.com | Regions "Quarterly Earnings Release Dates for 2027" | bot or challenge page in body (09:32 ET) | stopped; RF ESTIMATED |
| newsroom.bankofamerica.com | BAC 2026-03-19 release | not a refusal: the plain request returned an 837-byte script shell with no text | BAC ESTIMATED |
| ir.ozk.com | Bank OZK Q4 2025 release | first request timed out (network, not a refusal); the second succeeded | saved |

Refusal log: `source/BLOCKED.tsv`. The challenge bodies were not saved, so the detection (a challenge marker in the page) cannot be re-read; the sites were not retried either way.

## Files

| File | What |
|---|---|
| `RULES.md` | rules, committed before any table; Amendment 1 after |
| `fetch.py` | saves sources to `source/` (EDGAR with the fleet's declared contact header from `scripts/sec_contact.py`; IR pages with a plain request) |
| `build.py` | reads only `source/`; writes the CSVs; `OUTPUT.txt` is its printout |
| `per_name.csv` | one row per name: ticker, name, weight, CIK, Q4 2025 accession, ET time, session, Q4 2026 date, time, session, status, rule-1 session, source, notes |
| `by_day.csv` | primary by-day table (count, summed weight, tickers, large banks, confirmed/estimated split) |
| `by_day_rule1.csv` | same under the first committed rule |
| `by_day_q4_2025.csv` | Q4 2025 actual sessions, same weights |
| `MANIFEST.tsv` | path, sha256, bytes, URL, read time for every saved source, then the built files |

Rebuild from the repository root: `.venv/bin/python -I AGENTS/KREW/collection/earnings/fetch.py` (EDGAR), `... fetch.py ir` (company pages), then `.venv/bin/python -I AGENTS/KREW/collection/earnings/build.py > AGENTS/KREW/collection/earnings/OUTPUT.txt`. A saved source is never re-fetched; a refused site is never retried.
