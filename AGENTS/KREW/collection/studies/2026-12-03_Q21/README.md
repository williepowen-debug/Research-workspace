# Q21 — from 12–16% under the one-year high, a further 10.5% fall within 19 sessions (run 2026-12-03 17:56 ET)

**Rule:** `collection/QUESTIONS.md` § Q21, committed 82b4fc1f0d at 17:54:59 ET before any conditional outcome. Script `run.py` (one loader fix: DEWEY's `load_ff` returns a list; no figure had been produced). Output `RESULT.txt`, `episodes.csv`. Data: Ken French "Banks" equal-weighted daily total returns 1926-07-01 to 2026-09-30 (DEWEY's folder, read only); KRE unadjusted closes for the descriptive line.

| Period | Episodes | Further −10.5% within 19 sessions (A) | All days | Difference | Exact binomial p |
|---|---:|---:|---:|---:|---:|
| TEST 1927–1989 | 54 | **16.7%** (9) | 5.2% | **+11.5 pts** | 0.002 |
| HOLDOUT 1990–2026 | 30 | **10.0%** (3) | 2.7% | **+7.3 pts** | 0.047 |
| KRE 2007–2026 (descriptive) | 36 | 16.7% (6) | 12.4% | +4.3 pts | 0.28 |

**Label: TESTED, INFORMATIVE** by the desk's rule (+5-pt bar, holdout same sign at half the size). Under the stricter standard DEWEY cites (t about 3, pending Will), TEST passes (z 3.8) and HOLDOUT does not (z 2.5).
**Descriptive:** a further 3.0% fall within 19 sessions (B): 44% and 40% against 25% in the bank series, but 50% against 54% in KRE (no lift). A 30% drawdown within 63 sessions (C): 15% and 10% against 11% and 7%; KRE 14% against 24%.
**Read:** a bank-stock drawdown of 12–16% has been followed by a large further fall within a month about 3 times as often as an ordinary day. The holdout's 3 hits are 1998 (LTCM), 2020 (Covid) and 2023 (SVB): event-driven. In KRE's own 20 years the lift is smaller and not significant on 36 episodes.
**Limits:** an equal-weighted portfolio of all US banks is calmer than KRE (median episode volatility about 15 against KRE's 19.4 on 12/03), so a 10.5% fall is a bigger move for it; the rates here are not KRE's odds. The 1930s are in TEST. Overlap: de-clustered 63 sessions apart.
