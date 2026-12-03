# SET 5B — Q4 2026 earnings calendar for KRE's holdings: RULES

Written 2026-12-03 09:28 ET and committed before any table in this folder was built. The commit is the timing receipt. A rule changed after a table exists is a new rule and says so.

## Names

1. **KRE holdings:** the 30 largest rows by `Weight` in `AGENTS/KREW/collection/rebalance/2026-12-18/source/holdings-daily-us-en-kre.xlsx` (State Street, "As of 02-Dec-2026", sha256 0fbeb494ea9f2078945121b259c31ccb4b93614f1b8ab802e4a1bc927fa0a0e1), read with `pd.read_excel(path, header=4)`, columns Name, Ticker, Weight. Rows whose Ticker is "-" or blank, or whose Weight is blank, are skipped. Weight is the file's percent of fund, used as printed.
2. **Large banks (listed separately):** JPM, BAC, WFC, C, USB, PNC. None is in the holdings file; they never enter the KRE count or the weight sum.

## Data

- SEC EDGAR only, with the fleet's declared contact header (`scripts/sec_contact.py`, `sec_ua()`); sequential requests at least 0.2 s apart. Ticker to CIK: `https://www.sec.gov/files/company_tickers.json`. Filings: `https://data.sec.gov/submissions/CIK##########.json` (and an older page it lists, only if the recent block does not reach back to 2026-01-01).
- Company investor-relations pages or press releases, by a plain request, only to find an announced Q4 2026 date (or a Q4 2025 date for a company that does not file with the SEC). A site that refuses or challenges automated access (HTTP 401/403/429, CAPTCHA, bot page) is stopped for the rest of the build: no retry, no other identity, no proxy. The refusal is listed in the README.
- Nothing paid. Every saved source goes in `source/` with its path, sha256 and bytes in `MANIFEST.tsv`.

## Q4 2025 actual release (every name)

- The earliest 8-K or 8-K/A whose `items` field contains 2.02, accepted between 2026-01-01 and 2026-03-15 ET, under the company's current CIK. If that CIK has none (a merger successor or a renamed filer), the predecessor filer's CIK is used and the row says so.
- EDGAR's `acceptanceDateTime` is read as UTC and converted to Eastern time (found in SET 3B, `collection/events/README.md`); this build re-checks it against one saved EDGAR filing index page and stops if the two disagree.
- A company with no such 8-K on EDGAR (for example a bank that files its reports with its banking regulator, not the SEC) gets its Q4 2025 date from its own release page if reachable; otherwise its Q4 2025 date is UNKNOWN.

## Session rule

A release accepted (or stated as issued) before 16:00 ET counts on that day's session; at or after 16:00 ET, on the next session. A release on a non-trading day counts on the next session. NYSE full-day closures used: 2026-01-01, 2026-01-19, 2026-02-16, 2027-01-01, 2027-01-18, 2027-02-15 (New Year's Day, Martin Luther King Jr. Day, Washington's Birthday). The session, not the release day, is what the by-day table counts.

## Q4 2026 date: status definitions

- **CONFIRMED:** the company's own release, investor-relations page or an SEC filing states the Q4 2026 release date. Cited with URL and the time it was read. If the source gives a time or says before the open / after the close, the session rule uses it; if it gives no time, the session uses last year's release time and the row says so.
- **ESTIMATED:** last year's pattern, not an announcement. Take the ET date of the Q4 2025 release (above), its weekday and its ordinal in its month (the nth such weekday of that month); the estimate is the nth same weekday of the same month in 2027, at the same clock time. If that weekday has no nth occurrence, the last one is used and the row says so. Then the session rule.
- **UNDATED:** no announcement and no Q4 2025 date found. Listed in the per-name table, counted on no day, and named in the README.

## What is counted

- **Per-name table** (`per_name.csv`): ticker, name, weight, Q4 2025 8-K accession, its ET date and time, its session, the Q4 2026 release date, its session, status, source.
- **By-day table** (`by_day.csv`): one row per session that has at least one KRE name or large bank in it: number of KRE names (top 30) whose Q4 2026 session falls there, their summed Weight, their tickers, and the large banks on that session in a separate column (not counted, not summed).
- **Three heaviest days:** the three sessions with the largest summed Weight; ties by larger count, then the earlier date.
- Also kept for comparison: the same by-day table for the Q4 2025 actual sessions (`by_day_q4_2025.csv`), weights still from the 2026-12-02 file.

## Limits written before building

- An estimate is a pattern, not an announcement; companies move dates.
- Weights are as of 2026-12-02 and change at the 2026-12-18 rebalance (names may enter or leave the top 30).
- This is a calendar of dates. It says nothing about what any release will contain, nor about KRE's move on those days.

## Amendment 1 (2026-12-03 09:35 ET, written AFTER the first by-day table existed; it says so)

**What happened.** The first build used the committed ESTIMATED mapping (the nth same weekday of the month). January 2026 began on a Thursday and January 2027 begins on a Friday, so that mapping moved every Thursday and Friday release one week later than the Monday-to-Wednesday releases of the same 2026 week: the 2026 week of January 19-23 was split across two 2027 weeks. That is an artifact of where January 1 falls, not a company pattern, and it also departs from the task's wording ("same weekday and week of January").

**New rule (primary from now on).** ESTIMATED = the same weekday in the same calendar week of the month: weeks run Monday to Sunday and week 1 is the week holding the 1st of the month. For a 2026 to 2027 January mapping this equals the same weekday 364 days later (it keeps Martin Luther King Jr. Day weeks aligned: 2026-01-19 and 2027-01-18). If the target day falls outside the month, the same weekday 364 days later is used and the row says so. Clock time and the session rule are unchanged.

**What is kept.** The rule-1 result is not deleted: `per_name.csv` carries its session in `q4_2026_session_rule1`, `by_day_rule1.csv` is its by-day table, and the README reports its three heaviest days beside the primary ones. The selection of the Q4 2025 release is also clarified after seeing the data: an item 2.02 8-K whose exhibit only announces the release date (WesBanco, 2026-01-05) is not the release and is skipped; the build names it.
