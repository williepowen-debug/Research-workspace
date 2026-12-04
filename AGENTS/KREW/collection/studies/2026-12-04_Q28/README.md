# Q28: weak bank stocks with widening credit against weak with calm credit

Rule: `collection/QUESTIONS.md` § Q28, committed 50d1b4aa42 (2026-12-03 20:43 ET) before any run. Run 2026-12-04 17:37 ET on Will's word in KREW's window ("ok go", 17:36 ET). Script `run.py`; output `RESULT.txt`; every episode `episodes.csv`. FRED series read 2026-12-04 17:37:13 EST into `source/` (BAA, LTGOVTBD, GS10, BAA10Y). Banks 1926-1985: DEWEY's Ken French equal-weighted folder, read only. KRE: `collection/prices/KRE.csv`, unadjusted closes.

## Result: NO EDGE

| | WEAK-WIDE (credit +20 bp or more) | WEAK-CALM | difference |
|---|---|---|---|
| Pooled | 44 episodes, further 3% fall 63.6% | 187 episodes, 56.7% | +7.0 pts, z +0.84 |
| S1 banks 1926-1985 | 32, 62.5% | 138, 56.5% | +6.0 |
| S2 KRE 2018-04 to 2026-11-06 | 12, 66.7% | 49, 57.1% | +9.5 |

Graded by the definition: 44 pooled WEAK-WIDE episodes (20 or more needed) and |z| under 2, so NO EDGE. The held-back check passed (both sources positive at half the pooled difference or more), but that does not lift a z of 0.84.

Descriptive only, not graded: a further 10.5% fall followed WEAK-WIDE more often (S1 31.2% vs 21.0%; S2 33.3% vs 10.2%, 4 of 12 against 5 of 49). Median 19-session return: S1 WW +1.65% vs WC +0.34%; S2 WW +2.22% vs WC +2.60%. The deep-fall gap is the thing to watch if credit widens; with 12 KRE cases it is not a finding.

## Where KRE stands now
KRE's 20-session return to the 12/04 settled close is -7.7% (WEAK); the Baa spread (BAA10Y) changed -2 bp over the 20 sessions to 12/03 (1.52%): CALM. KRE is in the WEAK-CALM state, where S2 shows a further 3% fall 57.1% of the time against 56.3% on all days.

## Mapping (fixed in the definition)
No odds line moves at the run (credit calm). NO EDGE: no conditional rung-2 rule enters THESIS.md § 3. Credit judgment stays LIQUID's and REGINALD's.

## Limits
S1's WEAK-WIDE cases are mostly 1930-1934 (one crisis, overlapping); monthly credit timing in S1, daily in S2 (not the same object); the 1953-04 splice; no deposit insurance before 1934; one vendor per source.
