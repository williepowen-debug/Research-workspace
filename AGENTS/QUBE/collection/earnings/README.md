# 4E — Earnings calendar for QQQ's largest holdings (SET 4, topic 8)

**Status:** RULES ONLY. Committed before any table; the commit is the timing receipt.

## Rule
- **Names:** the 25 largest QQQ holdings by A2's drift-estimated weight (`2026-12-02_A2_holdings/holdings_nport.csv`, column `w_est_now_pct`: N-PORT 9/30 shares x 12/01 close, an ESTIMATE). Alphabet's two classes count as one company. Anthropic (predicted to enter 12/21 at about 1.5%, `reconstitution/2026-12/`) is listed beside the 25 with its own label, not in the totals.
- **Date wanted:** each company's next quarterly results release after 2026-12-03 (for calendar-year companies that is Q4 2026; for off-calendar companies it is their next fiscal quarter), with before-open or after-close where given.
- **Labels, one per name:**
  - CONFIRMED: the company's own release or SEC filing names the date (cited, with its date).
  - ESTIMATED (vendor): a market-data calendar shows the date and the company has not confirmed it (vendor named).
  - ESTIMATED (pattern): the date last year's same quarter fell on, moved to the same weekday; said so.
- **The session it moves:** an after-close report moves the NEXT session; a before-open report moves the same session. The table by day uses the session moved.
- **Table by session:** number of companies whose results land on that session, and their summed weight (A2 estimate, in %). The three heaviest sessions are named, and each is marked before or after QUB-01's resolution (the Fri 2027-01-15 close).
- **Sources:** company investor-relations pages and SEC EDGAR (with the declared contact string). A site that refuses or challenges automated access is a stop for that site, named; the name then falls back to the next label. Nasdaq's public earnings-date endpoint (api.nasdaq.com) is the vendor calendar.
- **Reading:** descriptive. QUBE's 3B event-day study (`events/`) already found MSFT and AMZN earnings sessions probably move QQQ more than ordinary days, and NVDA and MU earnings do not; nothing here re-tests that.

## RESULTS

**Run:** 2026-12-03, fetches 09:38 to 09:44 ET, build 09:46:51 ET (`date`). Built by a QUBE helper session; nothing above this heading was changed. **Not committed** at this write.
**Files:** `CALENDAR.tsv` (one row per company, Anthropic last); `out/build_output.txt` (the printed tables); `out/edgar_results_8k.txt` (every results 8-K since 2025 with its EDGAR acceptance time); raw responses whole under `out/raw/` (`nasdaq/`, `edgar/`, `pages/`), each folder with a `MANIFEST.tsv` (url, client, status, read time, sha256, bytes).
**Rebuild, from the repository root:** `.venv/bin/python -I AGENTS/QUBE/collection/earnings/scripts/fetch_nasdaq.py symbols`, then `... fetch_nasdaq.py calendar`, `... fetch_edgar.py`, `... fetch_pages.py`, then `.venv/bin/python -I AGENTS/QUBE/collection/earnings/scripts/build.py > AGENTS/QUBE/collection/earnings/out/build_output.txt` (the build is offline).

**How each piece was read.** Weights: A2's drift estimate (an ESTIMATE, N-PORT 9/30 shares x 12/01 close); the 25 names hold 72.95% of the fund on it. Vendor: Nasdaq's earnings-date endpoint for each name and its per-day earnings calendar for every weekday 2026-12-04 to 2027-03-31 (Nasdaq names Zacks as its vendor); the two agree on every name. Pattern: last year's same-quarter results date (the 4th most recent results 8-K on EDGAR) plus 52 weeks, so the same weekday. Timing: from the company page where it was read, else the vendor's time field, else inferred from the EDGAR acceptance times of the company's last four results 8-Ks (the 8-K time is the filing's, and a release can come a little before it). Session moved: after-close moves the next NYSE session; before-open moves the same session (NYSE holidays from the page QUBE saved for 3B: 12/25, 1/1, 1/18, 2/15, 3/26).

### Per name (session moved = the session the result lands on)

| # | Company (ticker) | Weight | Next results | Timing | Session moved | Label |
|---|---|---|---|---|---|---|
| 1 | Apple (AAPL) | 8.68% | Thu 2027-01-28 | after close, inferred | Fri 2027-01-29 | ESTIMATED (pattern) |
| 2 | Nvidia (NVDA) | 6.40% | Wed 2027-02-24 | after close, inferred | Thu 2027-02-25 | ESTIMATED (pattern) |
| 3 | Microsoft (MSFT) | 5.98% | Wed 2027-01-27 | after close, inferred | Thu 2027-01-28 | ESTIMATED (vendor) |
| 4 | Alphabet (GOOGL + GOOG) | 5.76% | Wed 2027-02-03 | after close, inferred | Thu 2027-02-04 | ESTIMATED (pattern) |
| 5 | Amazon (AMZN) | 4.80% | Thu 2027-02-04 | after close, inferred | Fri 2027-02-05 | ESTIMATED (pattern) |
| 6 | Micron (MU) | 3.86% | Thu 2026-12-17 | after close, vendor | Fri 2026-12-18 | ESTIMATED (vendor) |
| 7 | Tesla (TSLA) | 3.78% | Wed 2027-01-27 | after close, inferred | Thu 2027-01-28 | ESTIMATED (vendor) |
| 8 | AMD (AMD) | 3.54% | Tue 2027-02-02 | after close, inferred | Wed 2027-02-03 | ESTIMATED (pattern) |
| 9 | Meta (META) | 3.26% | Wed 2027-01-27 | after close, inferred | Thu 2027-01-28 | ESTIMATED (vendor) |
| 10 | Walmart (WMT) | 2.90% | Thu 2027-02-18 | before open, inferred | Thu 2027-02-18 | ESTIMATED (pattern) |
| 11 | SpaceX (SPCX) | 2.76% | Tue 2027-01-19 | after close, inferred from 2 reports | Wed 2027-01-20 | ESTIMATED (vendor) |
| 12 | Broadcom (AVGO) | 2.75% | Wed 2026-12-09 | after close (vendor and 8-K history; not read on the company page) | Thu 2026-12-10 | **CONFIRMED** |
| 13 | Costco (COST) | 2.23% | Thu 2026-12-10 | after close (call 2:00 pm PT, from the page) | Fri 2026-12-11 | **CONFIRMED** |
| 14 | Palantir (PLTR) | 1.94% | Mon 2027-02-01 | after close, inferred | Tue 2027-02-02 | ESTIMATED (pattern) |
| 15 | Cisco (CSCO) | 1.87% | Wed 2027-02-10 | after close, inferred | Thu 2027-02-11 | ESTIMATED (pattern) |
| 16 | Intel (INTC) | 1.54% | Thu 2027-01-21 | after close, inferred | Fri 2027-01-22 | ESTIMATED (pattern) |
| 17 | Palo Alto Networks (PANW) | 1.51% | Tue 2027-02-16 | after close, inferred | Wed 2027-02-17 | ESTIMATED (pattern) |
| 18 | Applied Materials (AMAT) | 1.28% | Thu 2027-02-11 | after close, inferred | Fri 2027-02-12 | ESTIMATED (pattern) |
| 19 | Texas Instruments (TXN) | 1.26% | Tue 2027-01-26 | after close, inferred | Wed 2027-01-27 | ESTIMATED (vendor) |
| 20 | Lam Research (LRCX) | 1.21% | Wed 2027-01-27 | after close, inferred | Thu 2027-01-28 | ESTIMATED (vendor) |
| 21 | Netflix (NFLX) | 1.19% | Tue 2027-01-19 | after close, inferred | Wed 2027-01-20 | ESTIMATED (vendor) |
| 22 | Amgen (AMGN) | 1.18% | Tue 2027-02-02 | after close, inferred | Wed 2027-02-03 | ESTIMATED (pattern) |
| 23 | Linde (LIN) | 1.13% | Thu 2027-02-04 | before open, inferred | Thu 2027-02-04 | ESTIMATED (pattern) |
| 24 | CrowdStrike (CRWD) | 1.12% | Tue 2027-03-02 | after close per last year's same quarter; its latest report was before the open | Wed 2027-03-03 (Tue 3/2 if before the open) | ESTIMATED (pattern) |
| 25 | Gilead (GILD) | 1.01% | Tue 2027-02-09 | after close, inferred | Wed 2027-02-10 | ESTIMATED (pattern) |
| beside | Anthropic (ANT) | about 1.46% predicted from 12/21 (not A2; not in totals) | no date | none | none | NO DATE: none of the three labels can be given |

**Sources of the CONFIRMED rows.** Costco: its investor site's event page "Q1 2027 Earnings Call", "December 10, 2026 02:00 PM PT", read on the page 2026-12-03 09:43 ET (raw saved). Broadcom: its main site's release 64841, whose page title reads "Broadcom Inc. to Announce Fourth Quarter and Fiscal Year 2026 Financial Results on Wednesday, December 9, 2026", read in the saved page 2026-12-03 09:44 ET; the release body is drawn by script and is not in the saved page, so the after-close timing rests on Nasdaq ("after market close") and on every Broadcom results 8-K of 2025 and 2026 being accepted after 16:00 ET, not on the company's text. Search snippets (not a page read) give the call at 2:00 pm PT.

**Why Micron is not CONFIRMED.** Micron announced on 2026-11-19 a call on Thu 12/17 at 2:30 pm Mountain (4:30 pm ET). QUBE has seen that text only in search snippets and republications (finviz, read by QUBE on 12/02). Micron's own site served QUBE a bot challenge on 12/02 (a full stop, not retried today), and GlobeNewswire, which carried the release, refused both the script and curl today. Under the rule the row can only be ESTIMATED (vendor); the date itself is very likely right, because the issuer's text and the vendor agree.

**Where the vendor adds nothing.** For Microsoft, Tesla, Meta, Texas Instruments, Lam Research and Netflix the vendor says its date is "derived from an algorithm based on a company's historical reporting dates", and each equals the pattern date. Those six rows are labelled ESTIMATED (vendor) as the rule orders, but they carry no more information than a pattern date. Only the Micron, Broadcom and Costco vendor dates are marked "expected" with a time of day. SpaceX's vendor date (Tue 1/19) looks like its Q3 date plus 13 weeks; two other calendars, seen only in search snippets, say Feb 2 and Feb 25. SpaceX has reported only twice, so there is no pattern date, and its row is the least certain of the ten largest.

### By session moved (count, summed A2 weight; C = CONFIRMED, v = vendor, p = pattern)

| Session | Companies | Weight | Names |
|---|---|---|---|
| Thu 2026-12-10 | 1 | 2.75% | AVGO (C) |
| Fri 2026-12-11 | 1 | 2.23% | COST (C) |
| Fri 2026-12-18 | 1 | 3.86% | MU (v) |
| Wed 2027-01-20 | 2 | 3.95% | SPCX (v), NFLX (v) |
| Fri 2027-01-22 | 1 | 1.54% | INTC (p) |
| Wed 2027-01-27 | 1 | 1.26% | TXN (v) |
| **Thu 2027-01-28** | **4** | **14.23%** | MSFT (v), TSLA (v), META (v), LRCX (v) |
| **Fri 2027-01-29** | **1** | **8.68%** | AAPL (p) |
| Tue 2027-02-02 | 1 | 1.94% | PLTR (p) |
| Wed 2027-02-03 | 2 | 4.72% | AMD (p), AMGN (p) |
| **Thu 2027-02-04** | **2** | **6.89%** | GOOGL (p), LIN (p) |
| Fri 2027-02-05 | 1 | 4.80% | AMZN (p) |
| Wed 2027-02-10 | 1 | 1.01% | GILD (p) |
| Thu 2027-02-11 | 1 | 1.87% | CSCO (p) |
| Fri 2027-02-12 | 1 | 1.28% | AMAT (p) |
| Wed 2027-02-17 | 1 | 1.51% | PANW (p) |
| Thu 2027-02-18 | 1 | 2.90% | WMT (p) |
| Thu 2027-02-25 | 1 | 6.40% | NVDA (p) |
| Wed 2027-03-03 | 1 | 1.12% | CRWD (p) |

### The three heaviest sessions, against QUB-01 (resolves at the Fri 2027-01-15 close)

| Rank | Session | Companies | Weight | Before or after 1/15 | Label basis |
|---|---|---|---|---|---|
| 1 | Thu 2027-01-28 | 4 (MSFT, TSLA, META, LRCX) | 14.23% | AFTER | all four vendor dates that equal last year's pattern |
| 2 | Fri 2027-01-29 | 1 (AAPL) | 8.68% | AFTER | pattern |
| 3 | Thu 2027-02-04 | 2 (GOOGL, LIN) | 6.89% | AFTER | pattern |

**None of the three heaviest sessions falls before the 1/15 close.** Only three of the 25 report inside QUB-01's window: Broadcom (moves 12/10), Costco (12/11) and Micron (12/18), together 8.85% of the fund. This part is robust: the earliest of the other 22 last year was Netflix on 2026-01-20, so another name would have to report more than a week earlier than last year to land before 1/15. The ranking of the three heaviest is NOT robust: no late-January date is confirmed yet, and a one-day shift moves weight between sessions. If Apple reports Wed 1/27 instead of Thu 1/28 (one outside calendar QUBE saw on 12/02 said 1/27), Apple joins the 1/28 session and that session becomes about 22.9%.

### Counts by label

| Label | Names | Weight |
|---|---|---|
| CONFIRMED | 2 (AVGO, COST) | 4.99% |
| ESTIMATED (vendor) | 8 (MSFT, MU, TSLA, META, SPCX, TXN, LRCX, NFLX) | 23.30% |
| ESTIMATED (pattern) | 15 | 44.66% |
| Anthropic, beside | NO DATE | not in totals |

### Refusals and stops (every one)

| Site | Client | Result | What followed |
|---|---|---|---|
| investors.broadcom.com (release page) | WebFetch, then Python "QUBE research script" | HTTP 403 | curl once under WILL_QUEUE row 820 A: HTTP 403 "Access Denied". **Full stop for that site.** Read instead on www.broadcom.com (a different host), which served the page normally. |
| www.globenewswire.com (Micron's 11/19 release) | WebFetch, then Python | HTTP 403 | curl once under row 820: HTTP 403 "Access Denied". **Full stop.** Micron row stays ESTIMATED (vendor). |
| investors.micron.com | not requested today | served a bot challenge to QUBE on 2026-12-02 (3B) | full stop carried forward; not retried. |
| www.broadcom.com | Python, then curl | HTTP 200, the real page both times | **A false flag by the script, not a refusal:** the first version of `fetch_pages.py` searched the whole body for challenge words and matched a contact-form "captcha" string and Cloudflare's passive script, so it sent one curl request that row 820 did not call for. The check now reads only the page title; the correction is logged in `out/raw/pages/REFUSALS.tsv`. |

Nasdaq (110 requests) and SEC EDGAR (27 requests, declared contact read from the local setting and written to no file, at most 5 requests a second) refused nothing.

**Not done.** No company's late-January or February date is announced yet that QUBE found (grouped web searches 2026-12-03, snippets only; no IR page was opened for those names); each needs a re-check when companies announce, mostly in early January. Anthropic's first report date is unknown. The table uses A2's drift weights, not the post-12/21 weights.
