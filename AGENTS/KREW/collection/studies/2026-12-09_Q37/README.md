# Q37: FINRA-venue short-sale share of KRE volume on the break (run 2026-12-09 00:5x ET)

Defined first: `collection/QUESTIONS.md` § Q37, 4dbb137fd1 (00:49 ET), before the four new files were fetched (PROME overnight round 1, K4). Files 12/03, 12/04, 12/07, 12/08 fetched 00:49 ET by `../../2026-12-02_regsho-daily/fetch.sh` (rows and sha256 in that folder's `kre_rows.txt`, `files.tsv`). Script `q37.py`, output `RESULT.txt`, table `daily.csv`.

**LABEL: SHORTS-LEAN, by a thin margin.** 12/03 short share 75.3% against the year's 23 down days of −1.5% or worse (median 66.3%; 25th 59.1%, 75th 73.6%): its 78th percentile.

| Day | KRE | FINRA-venue volume (share of Yahoo) | Short share | Percentile, all days / down days |
|---|---|---|---|---|
| 12/02 | −0.64% | 2.10M (20.9%) | 62.5% | 30 / 39 |
| **12/03** | −2.09% | 11.11M (23.4%) | **75.3%** | 80 / 78 |
| 12/04 | −0.37% | 7.97M (28.8%) | 54.6% | 11 / 13 |
| 12/07 | −1.57% | 6.01M (34.3%) | 68.9% | 57 / 70 |
| 12/08 | −0.14% | 11.35M (32.9%) | 79.8% | 90 / 96 |

Year median 67.5% (all days); up days of +1.5% or more 72.0%.

**What it can and cannot say.** On the break more of the off-exchange selling was flagged short than on a typical down day, which leans toward new short selling (or market makers shorting into buyers) rather than only holders selling; the next day it was unusually low. But the margin over the cut is 1.7 points on 23 comparison days, the files cover a quarter of KRE's volume, and most ETF short-sale volume is market makers, so it cannot name who sold. It is consistent with the heavy put and short positioning already on the record (OBS-KRW-079, -104, -108), not proof of it. One vendor-free source (FINRA) for the share; Yahoo for total volume. Moves no odds line (rung 3).

**For K6 (the 12:26 ET 12/08 block, OBS-KRW-106):** FINRA's venues reported 11.35M KRE shares in total for 12/08, so the 19.95M print was **not** reported off-exchange that day; it was an exchange print, a late report, or a vendor artifact (Yahoo's own daily bar already left it out).
