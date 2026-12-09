# Q23: QQQ after Fed decisions, by what the Fed did (run 2026-12-09 11:56 ET)

- **Question:** Will, QUBE window, 2026-12-09 11:55 ET. Definition: `collection/QUESTIONS.md` § Q23, committed 328998c406 before any outcome.
- **Inputs:** QQQ daily adjusted closes = Q20's saved frame (`../2026-12-08_Q20_fed-days/inputs/2026-12-08_refetch-2224ET/`, through 2026-12-07); meetings = Q20's `FOMC_DATES.txt` (its date-source caveat carries); target rate = FRED DFEDTAR and DFEDTARU, fetched 2026-12-09 11:55 ET (fredgraph CSV, HTTP 200), sha256 in `inputs/SHA256.txt`.
- **Run:** `.venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-09_Q23_fed-decision-type/q23.py` from the repository root; reads saved files only. Output: `output.txt`.
- **Result (rule as written):** HIKE n=38 TESTED, NO EDGE; CUT n=17 TOO FEW TO SAY; HOLD n=127 TESTED, NO EDGE. Strongest look: the day AFTER a hike, up 37% vs 55% on all days (z −2.26, under the 3 bar; both halves same sign, −21.8 and −15.1 points). Twelve looks were taken. Hold days themselves: up 63% vs 55% (z +1.79).
- **Caveats:** one vendor; QQQ only; the 2004 hikes have no 252-session depth (series starts 2003-12); the subsets (first hike, hikes 10%+ under the high) are descriptive, n=4 and n=12, the latter mostly 2022. The Fed read is HENRY's. REPRODUCED (one vendor).
