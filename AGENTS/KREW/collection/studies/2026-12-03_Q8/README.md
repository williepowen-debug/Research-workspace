# Q8 — KRE down 3%+ on a day the market holds and yields fall: what followed (run 2026-12-03 09:44 ET)

**Definition:** `collection/QUESTIONS.md` § Q8, committed **e9141990b3 before this run**, prompted by 12/03's intraday move (OBS-KRW-025). Data: KRE and SPY from Yahoo with dividends (to 12/02); FRED DGS10 (to 12/01). Output: `OUTPUT.txt`, `arms.csv`.

| Arm | Episodes (days) | KRE 5 sessions | KRE 21 | KRE 63 | Up at 21 | KRE−SPY 21 | KRE−SPY 63 | 5%+ further fall within 21 |
|---|---|---|---|---|---|---|---|---|
| SPLIT: KRE −3%+, SPY better than −1%, 10Y flat or down | 44 (52) | +1.6% | **+1.6%** | +1.4% | 57% | +0.9 | +0.5 | 40.9% |
| MARKET: KRE −3%+, SPY −1% or worse | 105 (206) | +0.2% | +1.1% | +3.3% | 55% | −0.2 | −1.0 | 48.6% |
| RATES: KRE −3%+, SPY better than −1%, 10Y up | 20 (22) | +2.6% | +3.5% | +0.5% | 70% | −0.3 | −7.6 | 50.0% |
| DRIFT: every day | 5,080 | +0.1% | +0.7% | +1.1% | 54% | −0.6 | −1.7 | 38.7% |

**Reading: TESTED, NO EDGE** (44 episodes). The 21-session median differs from MARKET by +0.46 pts and from DRIFT by +0.89; the bar was 3 for both.

**Plain words:** a day when regional banks fall hard on their own, with the market steady and yields down, is not rare: 44 times since 2007. On average such a day did not tell what KRE would do over the next month. A further 5% fall followed about as often as on any day (41% against 39%). The episodes include the real bank-stress days (3/13/2023, SVB, −12.3%; 2008), and those did not stand apart in the median either.

**Today:** 12/03 qualifies only if its settled close meets all three conditions; FRED posts the 12/03 yield on 12/04. It is in no count. One vendor for prices. Overlapping windows are possible within 63 sessions. Descriptive of KRE's own record; it says nothing about bank condition (REGINALD's).

Rebuild: `.venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-03_Q8/run.py`.
