# A2 — QQQ holdings and weights, dated (2026-12-02)

**Built:** 2026-12-02 21:26 ET by QUBE. **Rebuild:** `.venv/bin/python -I AGENTS/QUBE/collection/2026-12-02_A2_holdings/scripts/build.py [--accession <next N-PORT-P>]`.
**Sources:** (1) SEC N-PORT-P of Invesco QQQ Trust, Series 1 (CIK 1067839), accession 0001067839-26-000035, filed 2026-11-30, **report period end 2026-09-30**: every holding, value, % of net assets, shares (primary; two months old). (2) Nasdaq's public Nasdaq-100 constituent list (api.nasdaq.com), dated "Dec 2, 2026": members with FULL company market cap. (3) Yahoo closes for the drift estimate. ⚠️ **Invesco's own holdings endpoint refused automated requests (HTTP 406, empty body, 21:23 ET);** VULCAN's `tools/mag7.py` records the same refusal. Not retried, not worked around.

| Output | What | Basis |
|---|---|---|
| `holdings_nport.csv` | 104 N-PORT rows with ticker (100 matched), % of NAV at 9/30, drift-estimated weight now, Nasdaq full-cap share | N-PORT: REPRODUCED from primary; drift weight: ESTIMATE (N-PORT shares × latest close, renormalized over matched equities; ignores rebalances and membership changes after 9/30) |
| `constituents_nasdaq.csv` | today's 101 securities (100 companies) | REPORTED-ONLY (Nasdaq) |

**Read:** top-10 holdings 46.80% at 9/30, about 46.18% now (estimate). Chips (19 named makers and equipment, list in the script) 33.62% at 9/30, about 26.58% now: the chip selloff cut their share of the fund by about 7 points. Companies over 4.5% now (estimate): Apple 8.68%, Nvidia 6.40%, Microsoft 5.98%, Alphabet 5.76% (two classes), Amazon 4.80%.
**Caveats:** Nasdaq lists GOOG and GOOGL each at Alphabet's whole cap (counted once). Sandisk's vendor price stopped at 11/19 (stale; its drift weight uses it). Warner Bros. Discovery (0.33% at 9/30) is no longer on Nasdaq's list; Moderna is on the list and was not in the 9/30 report: membership changed after 9/30. **Fund weights are far from full-cap shares** (Micron 3.86% vs 1.93%; Apple 8.68% vs 13.17%): the index weights by Modified Market Capitalization, whose inputs are not held here.

## Manifest (sha256 at commit)

| File | Bytes | sha256 |
|---|---|---|
| `constituents_nasdaq.csv` | 12,250 | 5468a5a4f860e3fd71dec22223b2838c28e471b06ed0a5e8dc5d87b0deeb74cb |
| `holdings_nport.csv` | 18,886 | 9197df0b0021c11a5c385cd8a2ff417a03cc30aa0c9f1f22938b923e13176486 |
| `scripts/build.py` | 7,585 | bacb3213fa34d93c70a4ef03562a44ef40f7dbe7101def5876069c764105a002 |
| `sources/nasdaq_ndx_constituents.json` | 21,514 | 086be2fd36059b85962d3464aef5b44dd27ee18711403df0aaa079bb9748dc1b |
| `sources/nport_0001067839-26-000035.xml` | 116,286 | daae43a463f7108ff57ef0e3ade0b356a13d84069d792df784b2decf076de318 |
| `summary.txt` | 2,271 | b96f06d4b0b638010c6389dd7999978c2099ae285fadd7f8976be1328235c48d |
