# K6: is the 12:26 ET 12/08 block (19.95M KRE shares, OBS-KRW-106) on the tape? (2026-12-09 00:57 ET)

PROME overnight round 1, K6, with PROME's added ask (00:53 ET): settle whether the print is real before relating it to any count. No pre-registered test: a factual check with the cut PROME stated in advance (about 34M consolidated volume = not on the tape; about 54M = on it).

| Source | KRE volume 12/08 |
|---|---|
| Yahoo daily bar (`../../prices/KRE.csv`) | 34,467,764 |
| Yahoo 1-minute bars summed (OBS-KRW-106) | about 53.7M, including one 19.95M bar at 12:26 ET |
| **Nasdaq historical (`source/nasdaq_KRE_historical_2026-12-01_08.json`, one request 00:56:59 ET, the endpoint REGINALD's `settled_bars.py` and WALTER use)** | **36,338,610** (also 12/03 47,822,350; 12/04 27,707,640; 12/07 18,071,050) |
| FINRA venues, all off-exchange (Q37) | 11,350,451 |

**VERDICT: NOT ON THE TAPE.** Two independent sources put 12/08 volume at 34.5M–36.3M, not 54M, and FINRA's whole off-exchange total (11.35M) is below the print's size. The 19.95M bar exists only in Yahoo's minute data: a vendor artifact as far as these sources show. Consequence: the count dated 12/09 does not need to be read for it (the frame's print test is retired), and OBS-KRW-106's "single 19.95M-share print" is corrected by OBS-KRW-114. The Nasdaq figure runs 1.9M above Yahoo's daily bar on 12/08 (0.4M on 12/03): a small vendor gap, possibly 23-hour trading, not the block.
