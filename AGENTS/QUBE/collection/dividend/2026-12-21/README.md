# QQQ distribution, ex-date 2026-12-21: issuer source (Invesco)

Pulled by QUBE session qube-1667-4f8 under the client name 'QUBE research script' (the name collection/liquidity/scripts/pull.py sends), one request per URL, no retry. Endpoints are the ones the issuer's product page calls (collection/liquidity/sources/20261203T1432Z_invesco_QQQ_product_page.html).

| File | URL path (host dng-api.invesco.com/cache/v1/accounts/en_US/shareclasses/46090E103) | Read (ET) | HTTP | sha256 |
|---|---|---|---|---|
| (none) | /distributions?idType=cusip&productType=ETF | 16:03 | no reply (curl 000; network error, not a refusal) | — |
| invesco_funddetails.json | ?expand=nav&idType=cusip&variationType=fundDetails&productType=ETF | 16:04 | 200 | 11959d8ca05188a875692aa1380f3a8b1428ec79c491f33476f21852b355e1e1 |
| invesco_distribution.json | /distribution?idType=cusip&productType=ETF | 16:04 | 200 | e592740478de5b67745a864dc14bcd7555b39156cbaa329bad37f2c9b3be17c2 |
| invesco_prices_1615.json | /prices?idType=cusip&variationType=priceListing&productType=ETF | 16:15 | 200 | 87c29895704b7e28c6cd2fe26ce328f6f988da4a711c223497c19a433b9941c4 |

**Result (REPORTED-ONLY, the issuer):** exDate 2026-12-21, recordDate 2026-12-21, payDate 2027-01-11, distributionAmountPerUnit 1.18121 (ordinary income 1.18121; capital gains 0). Prior four: 0.75143 (9/21), 0.81349 (6/22), 0.73282 (3/23), 0.79408 (2025-12-22). The prices file is effective 2026-12-18 (closingPrice 677.90, NAV 677.57021): it confirms the 12/18 base, not the 12/21 close. Yahoo's daily bar carried no 12/21 dividend at 16:15 ET; QUBE's closes are unadjusted.

Written 2026-12-21 16:34 EST (`date`).
