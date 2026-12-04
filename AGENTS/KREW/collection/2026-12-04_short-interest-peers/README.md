# How unusual is KRE's short interest? Peers, fails to deliver, and Q29 (2026-12-04)

Will in KREW's window 13:59 ET: "I would like to do more research on how unique or unusual this highness of short interest is". Q29 was defined and committed (df89312b0e, 14:00 ET) before any peer data was fetched or any outcome read.

**Sources (read 2026-12-04 14:00 to 14:04 ET, sequential; `source/fetch_log.tsv`, `source/sec_ftd/fetch_log.tsv`):** FINRA consolidated short interest API (15 funds, settlements 2017-12-29 to 2026-11-13); State Street `navhist` shares outstanding (15 funds); Yahoo adjusted and unadjusted closes (outcomes cut at the 12/03 settled close); SEC fails-to-deliver half-month files 2025-01 to 2026-11a (2026-05a, 05b and 11b answered 404: not posted), KRE and KBE rows only, declared SEC contact. Scripts: `fetch.py`, `fetch_ftd.py`, `panel.py` (part A), `q29.py` (part C, as defined). Basis: REPRODUCED (one vendor per leg: FINRA, State Street, Yahoo, SEC).

## A. KRE against 14 SPDR funds (descriptive; `panel.csv`)
- Over 100% of shares is routine for the retail fund XRT (median 316%, 99.5% of readings at or above 100%) and common for biotech XBI (28.5% of readings) and oil producers XOP (25.7%); KRE 14.5%; never for the other 11 funds.
- KRE ranks 2nd to 6th of 15 by year (median rank 3 in 2026), never 1st (XRT is 1st on all 214 dates).
- Against its OWN history KRE is high: 11/13 reading 112.7% at its 94th percentile (prior-readings 90th percentile 104.6%), days to cover 5.4. The other bank fund KBE: 44.1% at its 93rd percentile; KBE's shares short rose from about 4M (April 2026) to 17-19M (June to September; days to cover up to 15.6) and fell to 10.5M by 11/13 while KRE's rose to 78M (10/15). The broad funds are LOW against their own history (SPY 6th percentile, XLI 5th).

## B. Fails to deliver (SEC; KRE and KBE)
KRE's average daily fails were 0.0 to 1.8M shares a month in 2025-2026, 0.0% to 2.9% of its short position (2026-02 and 03 the highest, 2.9% and 2.6%; November so far 0.2%). Most of the short position is settled borrowing, not failed delivery. Not shown: shorting by authorized participants that settles on time (it leaves no fail), and who holds the shorts.

## C. Q29 (as defined in `../QUESTIONS.md`; `q29_episodes.csv`)
**INCONCLUSIVE.** 231 de-clustered HIGH episodes across 15 funds: the next 19 sessions beat the fund's own drift by **+1.38 points, t +2.95** (bar 3). Held-back 2024 on: +2.27, t +3.68 (same sign, larger: that leg passes). Before 2024: +0.89, t +1.39. 63-session excess +2.01 (t +2.18), descriptive.
- KRE alone: 24 episodes, +3.37 points (one of them Feb 2020, −33.9); a further 3% fall within 19 sessions 8 of 24 (33%) against 56.7% of all days since 2019. Descriptive.
- KRE's 11/13 reading is HIGH by the rule (112.7% against 104.6%).
- **Post-hoc checks, after the label (not part of the grade):** against each period's own drift +1.35 (t +2.89); one value per calendar month (funds in one month are one market) **76 months, +1.56, t +2.01**; excluding 2020 +1.41 (t +3.52). The month-clustered t is the fairer measure of independence and is well under the bar.

**Reading:** high short interest in these funds has been followed by slightly better than normal returns, not worse: the direction of a crowded hedge unwinding. Not shown to the research standard; the cross-fund cases are far fewer independent observations than 231. Per the mapping fixed before the run, no odds line moves.
