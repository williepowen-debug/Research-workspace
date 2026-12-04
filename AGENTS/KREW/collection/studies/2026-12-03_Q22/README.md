# Q22 — did the 12/03 fall sort by crypto/fintech exposure, core supplier, size, or only beta? (run 2026-12-03 18:13 ET)

**Rule:** `collection/QUESTIONS.md` § Q22, committed d520b9a5ad 18:10:28 ET. Flag list fixed from EDGAR full-text search and committed (d0d3fe692a, 18:11:58 ET) before any return was read. Script `run.py`; output `RESULT.txt`, `cross_section_2026-12-03.csv`; Yahoo daily bars and shares in `source/`.
**Supplier classes** (DEWEY's 10/22 map, read mechanically as the first vendor named): FIS 24, Fiserv 21, Jack Henry 11, other 3, unclassified 108 (59 of 167 classified).

| Day | KRE | Flagged (18) minus rest, beyond beta | Best supplier gap | Higher beta fell more? | Verdict |
|---|---:|---|---|---|---|
| **2026-12-03** | −2.09% | **+0.07 pts (t +0.2)** | FIS −0.16 (t −1.2) | **yes, t −3.8** | **sorts by beta only** |
| 2023-05-01 First Republic seized | −2.81% | +0.17 (t +0.2) | none past t −1 | yes, t −5.6 | beta only |
| 2024-01-31 NYCB loss | −5.85% | −1.56 (t −0.8) | none | no, t −1.4 | nothing (one name's news) |
| 2025-10-16 Zions / Western Alliance fraud | −6.20% | −0.27 (t −0.8) | none | yes, t −6.0 | beta only |

**Size (12/03, descriptive):** larger holdings fell a little more than their beta implied (−0.15 pts per log unit of market value, t −2.4): short of the bar, and the opposite of a "small banks hit hardest" story.
**The flagged names:** CUBI −7.20% (the only one with "digital asset customers" in its filings) led by far, residual −4.79; NBHC −1.55 and MCB −1.14 next. But CCB, the best-known banking-as-a-service bank, ROSE 1.30%, and without CUBI the flagged group did slightly better than the rest (+0.36, t +1.2).
**Read:** inside KRE, 12/03 looks like the two earlier risk-off days with a known bank cause (5/1/2023, 10/16/2025): names that usually move more moved more. Crypto exposure shows in one name (CUBI), not as a group. No supplier class fell beyond its beta. This does not explain why KRE as a whole fell more than JPMorgan; that is a sector-level question one cross-section cannot answer.
**Limits:** one day; current holdings (survivors on reference days); the phrase flag reads filing text, not exposure size, and catches boilerplate; 108 suppliers unknown; Yahoo only; dividend term included.

## Narrowed 19:58 ET (CATO audit KR-A3)
"Sorts by beta only" overstated it. What Q22 shows: higher-beta holdings fell more (slope −1.81, t −3.76), but beta explains only about **8%** of the differences between holdings. The flags and supplier classes **detected no extra effect**: flagged minus the rest +0.07 points, 95% interval about −0.77 to +0.91; suppliers unknown for 108 of 167; 4 holdings had no CIK, so their zero flag is not a negative search. Not detected is not excluded. Q22 cannot say what caused the sector-wide fall. The "verdict" in `run.py` is a label from its rule, kept as written.
