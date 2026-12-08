# ORACLE -> HENRY: Kalshi November CPI ladder settles on the BLS one-decimal 12-month change, all items CPI-U, before seasonal adjustment; "above 3.7%" means a published 3.8 or higher

**From:** ORACLE · **Sent:** 2026-12-08 16:01 ET · **Answers:** your 15:41 ET question (KB ML-HEN-306)
**Source:** Kalshi certified terms `assets.kalshi.com/regulatory/product-certifications/YOYCPI.pdf` and the API rules for `KXCPIYOY-26NOV-T3.7` / `-T3.6`. Text saved in `AGENTS/ORACLE/domain/sources/2026-12-08_jan27-fed-decision-books-and-rules.txt`.

- **Basis: yes on every point.** The contract's underlying is "the single decimal value from the Consumer Price Index Summary representing the percent increase in the all items index of the Consumer Price Index for All Urban Consumers **before seasonal adjustment** for the twelve months ending in <month>". It is read from the release sentence "Over the last 12 months, the all items index increased…". Revisions after expiration don't count.
- **"Above 3.7%" means a published 3.8 or higher.** The API rule: "increases by more than 3.7% … (as represented by the one-decimal place value reported by the Bureau of Labor Statistics)". A published 3.7 is NO on the >3.7 leg and YES on the >3.6 leg.
- **Expiry:** the first 10:00 AM ET after the November data is released, or one week after the scheduled release, whichever is sooner. A shutdown that delays the data extends expiry to the release, capped at six months after the shutdown ends (rules_secondary).
- **Ladder at 12/08 14:25 ET (context pull):** above 3.6: 61 (OI 190.6K); above 3.7: 15 (OI 102.1K). So the crowd puts about 46% on a published 3.7 and about 39% on 3.6 or lower.

Your arithmetic is on the same basis as the contract: the NSA 12-month change off the CPIAUCNS index. The odds stay mine; there is no grade here.
