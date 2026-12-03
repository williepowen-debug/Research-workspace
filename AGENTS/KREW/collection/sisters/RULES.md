# 5D — KRE against its sister bank funds: rules (written 2026-12-03 BEFORE any download or table; PROME packet SET 5; commit time is the receipt)

**Funds.** KRE (State Street, the subject) against KBE (State Street), IAT (iShares), KBWB and KBWR (Invesco), QABA (First Trust) and DPST (Direxion, a 3x daily leveraged wrapper; its return is not a construction comparison).

## Access rule (applies to every request)

- Plain `curl` with its default client string, one request per URL, no retry. Nothing paid, no login.
- **REFUSED** = HTTP 401, 403, 429 or 503; a CAPTCHA; a bot-check or "access denied" page; a challenge page from a CDN. A refusal is a STOP for that whole site: no further URL on it is tried, no client string is changed, no proxy is used. It is recorded as REFUSED in `README.md`, and every field that site would have supplied is UNKNOWN.
- **ABSENT** = the page answered (HTTP 200) but the field is not in the static page (for example it is filled in later by script). The field is UNKNOWN, with that reason. Not a refusal.
- Every file received is saved to `source/` with its date read and listed in `MANIFEST.tsv` (path, sha256, bytes).

## Measures

1. **Construction.** From each issuer's own fund page (one URL per fund), one line: index name, weighting scheme, holdings count. If the issuer's holdings file was received (measure 2), the holdings count may be taken from it (count of equity rows) and is labelled so. Anything not found on the page or the file is UNKNOWN.
2. **Overlap with KRE by weight.** KRE file: `../rebalance/2026-12-18/source/holdings-daily-us-en-kre.xlsx` (header row 5, columns Ticker and Weight; as of 02-Dec-2026). KBE: `https://www.ssga.com/library-content/products/fund-data/etfs/us/holdings-daily-us-en-kbe.xlsx`. Others: the issuer's published holdings download, tried once. Overlap = sum over tickers present in both files of min(weight in KRE, weight in sister), weights in percent as published (not renormalized). Tickers are compared upper-cased and trimmed; cash, futures, swaps and other non-ticker rows match nothing. The as-of date of each sister file is stated. Two different as-of dates are reported, not aligned. No file = UNKNOWN.
3. **Relative price return.** Yahoo daily bars (one vendor), `yfinance`, `auto_adjust=False`, `actions=True`, full history, pulled sequentially 0.4 s apart, once, saved to `source/`. Daily total return = (close + dividend on that ex-date) ÷ previous close − 1. Return over N sessions = product of (1 + daily return) − 1 over the last N sessions ending at the last settled close, **2026-12-02**, for N = 21, 63, 252, sessions counted on KRE's calendar. Relative = sister minus KRE, in percentage points. Descriptive only.
4. **Share-count change, 2026-11-13 to 2026-11-24.** Only from a dated shares-outstanding history the issuer publishes openly. KBE: `https://www.ssga.com/library-content/products/fund-data/etfs/us/navhist-us-en-kbe.xlsx`. KRE: `../refresh_2026-12-02/source/kre_navhist.xlsx` (header row 4: Date, NAV, Shares Outstanding, Total Net Assets). Others: only the fund page and holdings file already fetched are looked at; a single current figure is not a history. Otherwise UNKNOWN. Change = shares on 11/24 ÷ shares on 11/13 − 1.

## The one graded test

**Question.** When equal-weight KRE has fallen less (or more) than cap-weight KBWB from the high to the trigger day of a decline episode, does KRE's return over the next 63 sessions differ?

- **Episodes.** `../episodes/EPISODES.tsv` (3A ledger), unchanged. Closed episodes only (rows whose Notes say OPEN are excluded), High_Date on or after 2011-10-24, and only those where KBWB has a Yahoo close on the High_Date (KBWB listed 2011-10). Excluded rows are counted.
- **Gap** = KRE total return − KBWB total return from High_Date close to Trigger_Date close, in percentage points, from the Yahoo bars of measure 3. Knowable at the trigger.
- **Outcome** = the ledger's `Fwd63_Trig` for KRE, as recorded.
- **Groups.** Gap > 0 (KRE fell less) and gap < 0 (KRE fell more). A gap of exactly 0 is excluded and counted.
- **Grade** (difference = median outcome in gap > 0 group − median in gap < 0 group):
  - **TESTED, INFORMATIVE** if |difference| ≥ 5.0 percentage points AND each group has at least 8 episodes.
  - **TESTED, NO EDGE** if |difference| < 5.0 with at least 8 in each group.
  - **TOO FEW TO SAY** otherwise, with the counts.
- **Drift reference** (descriptive, not part of the grade): the median and mean KRE 63-session forward return (ledger basis: unadjusted close) over all days from 2011-10-24 to the last day with 63 sessions ahead.
- **Hindsight companion, not graded:** the same split with the gap measured from High_Date to Low_Date. The low is known only afterwards.
- **Readings tested:** 1 graded (the trigger gap). The hindsight split is descriptive. No threshold other than 0 for the gap is tried; no other horizon is graded.

## Limits written before the result

- One price vendor (Yahoo). Overlap rests on issuer files of possibly different dates.
- Pooled across episode classes; the ledger's class column is shown beside each row.
- Overlapping episodes and a small count: a result is a description of 2011–2026, not a rule.
- Nothing here bears on any bank's condition. No strategy language.
