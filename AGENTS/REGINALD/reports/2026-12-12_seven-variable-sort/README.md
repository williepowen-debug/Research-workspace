# Why some banks fell worse, 11/27 → 12/11 (Will's instruction 23:14 ET 12/12, via PROME)

Huntington's breach claim is set aside (known). Part A: two names with no desk. Part B: seven sorting variables fixed by PROME before any result; definitions written into `sort7.py`'s header before the run (23:15 ET). Data `sort7_data.tsv`, output `sort7_out.txt`. Residual = log return minus beta × KRE's, beta from daily log returns 8/04 to 11/30.

## Part A: SouthState (SSB, residual −4.64) and Cullen/Frost (CFR, −4.08)

**EDGAR (submissions JSON read 23:16 ET 12/12, issuer names confirmed in the response):** neither company has any filing dated 11/27 to 12/12: no 8-K, no conference deck, no Form 4, no 13D/G. SSB's latest are a 13G and Form 4s of 11/02 to 11/09; CFR's a 13G of 11/10 and its Form 25 / 8-A12B of 11/09 (listing transfer, below).

| | SouthState (SSB) | Cullen/Frost (CFR) |
|---|---|---|
| When the gap opened (daily residual to KRE, beta 0.91 / 0.82) | Steadily, every session but 12/04 (−0.0 to −0.9 a day), then **12/11 −1.43** on 1.73M shares (2.3× its Aug–Nov average of 0.74M); 12/03 −0.89 on 1.23M. Volume ran 1.6× average from 12/07 | In two days: **12/03 −2.13** and **12/09 −1.95** (the hike day, when the 10-year fell), plus 11/30 −0.78; partly offset 12/02 +1.85, 12/04 +1.11, 12/11 +0.62. Volume near normal until 12/11 (1.6×) |
| Analyst actions (aggregator pages via search, secondary) | JPMorgan target $120 → $115, Overweight kept (12/01); Morgan Stanley initiated Equal Weight, $127 (about 11/23); no December downgrade found | Jefferies target $170 → $160, Hold kept (12/01); KBW downgrade to Market Perform 11/02 (before the window); no December downgrade found |
| Index / ETF / listing | none found | **Moved its primary listing from NYSE to the Texas Stock Exchange, trading there from 11/12** (company release and Form 25 / 8-A12B, before the window). Whether every index provider treats TXSE listings as eligible: NOT ESTABLISHED (one secondary says the major providers updated their rules; not verified at S&P or FTSE Russell). A deletion at the December rebalance (effective after the 12/18 close) would mean forced selling into it: a LEAD, UNTESTED |
| Insider sales, holders | no Form 4 in the window; a secondary cites $7.7M of insider sales over the 12 months to 12/07 (not in the window) | no Form 4 in the window |
| Deal news, borrower or property, regulator, local press | nothing found (12/09 press release is awards); Trefis notes 8 straight down days (descriptive) | nothing found |
| Verdict | **NOT ESTABLISHED.** No name-specific event on the record; the pattern is steady selling with a heavy-volume last day | **NOT ESTABLISHED.** The listing move is the only name-specific fact and it predates the window; its index consequence is the one lead to check |

No site challenged or refused in this pass (EDGAR via the desk's SEC client; web search only).

## Part B: seven variables, 26 banks

| Variable (9/30/2026 Call Report unless stated) | Raw rho (p), n=26 | Residual rho (p), n=26 | Without HBAN, n=25 raw / residual |
|---|---|---|---|
| (1) Noninterest-bearing deposits / deposits | +0.09 (0.67) | −0.04 (0.84) | +0.03 / −0.10 |
| (2) CRE (construction, multifamily, non-owner-occupied, RCON2746) / total capital | **−0.48 (0.01)** | −0.31 (0.12) | **−0.55 (0.00)** / −0.36 (0.08) |
| (3) Securities (HTM + AFS) / assets | +0.41 (0.04) | +0.24 (0.25) | +0.38 (0.06) / +0.18 |
| (4) Consumer loans (RC-C item 6) / loans | +0.31 (0.13) | +0.13 (0.53) | +0.39 (0.05) / +0.19 |
| (5) Price change 12/31/2025 → 11/27/2026 | −0.10 (0.63) | −0.08 (0.70) | −0.23 / −0.20 |
| (6) Short interest % float, 11/30 settlement | NOT TESTABLE: held for n=1 (OZK 17.4%, KB-OZK-286) | — | — |
| (7) Southeast / Florida HQ flag (SSB, SBCF, BKU, AMTB, TFC, RF, FHN) | +0.01 (0.98) | −0.05 (0.80) | −0.04 / −0.10 |

Negative rho = more of the measure, worse fall. Outliers against variable (2): high CRE and hit hard FLG 329% (−4.51), SSB 282% (−4.64), VLY 320% (−1.68); high CRE and spared EGBN 246% (+2.01), OZK 264% (+0.75), BKU 203% (+3.04); low CRE and hit hard HBAN 92% (breach), CFR 130%, MTB 133%.

**Read:** only CRE concentration sorts, and mostly on raw changes: after each bank's KRE beta it weakens to −0.31 (p 0.12; −0.36, p 0.08 without HBAN), consistent with my 12/01 finding that CRE-heavy banks carry more rate beta. No tax-loss signature (year-to-date losers did not fall more), no deposit-mix, Southeast or securities effect after beta.

**Patterns noticed, UNTESTED (not an eighth variable):** several of the hardest-hit had been year-to-date winners (CFR +15.5%, SSB +9.0%, VLY +22.2%, CUBI +12.6%), a possible profit-taking pattern that variable (5) does not pick up across all 26; CFR's two worst days (12/03, 12/09) may be days the 10-year fell, which would hurt an asset-sensitive bank with 37% of assets in securities.
