# Funding-trust sort of the December fall (PROME's third follow-up, 12/12 night)

**Hypothesis (PROME's, not a finding):** investors are pricing deposit-flight risk after United Fidelity (failed 11/27) and four payments or cyber incidents (12/08 to 12/11), so the 11/27 → 12/11 fall should sort by uninsured-deposit share, and perhaps by size. Existing data only. Script `sort.py`, output `sort_out.txt` (run 22:57 ET 12/12). Residual = 11/27 → 12/11 log return minus beta × KRE's, beta from daily log returns 8/04 to 11/30. Negative rho = the bigger the measure, the worse the fall.

| Measure (held data, date) | n | Raw change rho (p) | KRE-beta residual rho (p) | Read |
|---|---|---|---|---|
| Uninsured share of domestic deposits (Call Report RC-O Memo 2 RCON5597 / RCON2200, 6/30/2026; `FUNDING_COHORT_2026Q2.tsv`, FROZEN) | 6 (CUBI, CFG, WAL, OZK, FLG, EGBN) | +0.14 (0.79) | −0.26 (0.62) | **NOT TESTABLE** at n=6. CFG has the highest share (47.5%) and is spared (+0.50); EGBN the lowest (27.7%) and is spared (+2.01) |
| Log total assets, my 14 (bank level, 6/30/2026; `AOCI_COHORT_2026Q2.tsv`) | 14 | −0.35 (0.21) | −0.45 (0.10) | Leans the wrong way for a flight-from-small-banks story: within my 14 the bigger banks fell more. Without HBAN (breach claim): −0.19 (0.53) / −0.32 (0.29) |
| Log total loans, 26 banks incl. GIBBS's large banks (9/30/2026; `NDFI_COHORT.tsv`) | 26 | +0.39 (0.05) | +0.23 (0.26) | The raw size lean (money-centre banks spared) mostly goes away once each bank's KRE beta is controlled. Without HBAN: +0.47 (0.02) / +0.29 (0.16) |

Worst residuals (26): HBAN −5.07 (breach claim), SSB −4.64, FLG −4.51, CFR −4.08, MTB −2.36, RF −1.80. Best: C +3.22, BKU +3.04, JPM +2.62, WFC +2.21, EGBN +2.01. The worst five mix sizes ($17B to $283B in assets).

**What would make it testable:** uninsured share at 9/30/2026 for the 26 (one FFIEC CDR web-service pull of RCON5597 and RCON2200 on the existing JWT, valid to 2027-01-31; or the FDIC BankFind financials). Not run, because this pass is bounded to existing data.

## United Fidelity read-across (existing work, leg 8, 11/27 → 12/02; KB ML-REG-350, 364)

Tests registered before the first session: T1 KRE more than 3 points below SPY on 11/27 → 11/30 with a deposit or funding cause named; T2 the bank preferred basket; T3 KRE under $60; T4 a regulator action or a second bank. **None met.** First session after the failure (Mon 11/30): KRE −1.32% vs SPY +0.63% (gap −1.95 on the revised SPY bar), no deposit or funding cause named anywhere. 12/01 KRE −0.76%, 12/02 −0.64%. Full window 11/27 → 12/02: KRE −2.70% vs SPY +1.45% (gap −4.15, counted UNATTRIBUTED, not transmission); bank preferred basket +1.61% (+1.94% with dividends); cohort FLG −5.58%, SBCF −4.09%, VLY −4.06%, AMTB −4.04%, OZK −3.99%, WAL −3.71%; the 10-year rose 4.936 → 5.076 (+14bp) over the same days, which my 12/01 rate report says hits the CRE-heavy names hardest. The failure itself: every customer deposit moved to First Citizens, FHLB advances $0, only brokered deposits (about $0.9B, Cede & Co.) excluded (KB ML-REG-333).

## Funding tells since 11/27 on held data

| Instrument | Since 11/27 | Tell? |
|---|---|---|
| Bank preferred basket (10 names) | 11/27 → 12/02 +1.61%; six 3-session windows 12/04 to 12/11 −0.93 to +0.11%, each better than PFF (−1.93 to −0.44) | None |
| Discount window primary credit (H.4.1) | $9.125B [12/02] → $8.859B [12/09] | None (falling) |
| SOFR − IORB | +1bp [12/08] → 0bp [12/10] | None |
| H.8 small banks | week to 12/02: borrowings +$5.3B to $299.3B, deposits −$2.3B; below my line; the selloff weeks are first seen Fri 12/18 | None yet; the decisive read is 12/18 |
| FHLB advances | quarterly only; last official $798.428B [9/30] | NOT TESTABLE since 11/27 |
| Brokered-deposit pricing | not held | NOT TESTABLE |

**Read:** no support for a funding-trust reading on held data. The uninsured sort cannot be run at n=6; size does not sort once beta is controlled; and inside my 14 the lean runs the other way. The United Fidelity read-across tests found no transmission; every funding instrument I hold since 11/27 is quiet. Not ruled out: the H.8 of 12/18 and a 9/30 uninsured pull are the two things that could still support it.

## Addendum, 23:00 ET 12/12: the 9/30/2026 uninsured pull (PROME's fourth ask)

One pass of FFIEC CDR RetrieveFacsimile requests on the existing token, 22:58:50 to 22:59:42 ET, 26 of 26 returned (`uninsured_pull.py`, `uninsured_2026Q3.tsv`, `uninsured_out.txt`). Uninsured share = RC-O Memo 2 RCON5597 / RCON2200 (domestic offices), bank level, 9/30/2026. Range 26.6% (EGBN) to 81.8% (Citibank N.A.); CFG 47.84% at 9/30 against 47.48% at 6/30 in the frozen ledger (consistent).

| Sort (11/27 → 12/11) | n | Raw rho (p) | KRE-beta residual rho (p) |
|---|---|---|---|
| All 26 | 26 | +0.61 (0.00) | +0.43 (0.03) |
| Without HBAN | 25 | +0.58 (0.00) | +0.39 (0.06) |
| Without the four money-centre banks (JPM, BAC, C, WFC) | 22 | +0.48 (0.02) | +0.21 (0.34) |
| My 14 | 14 | +0.51 (0.06) | +0.20 (0.49) |
| All 26, partial rank correlation holding log loans fixed | 26 | +0.51 | +0.37 |

Uninsured share vs log loans: rho +0.51 (bigger banks hold more uninsured deposits). Outliers: low share and hit hard, HBAN 33.1% (−5.07, breach claim), FLG 29.1% (−4.51), SSB 37.9% (−4.64); high share and spared, C 81.8% (+3.22), JPM 62.9% (+2.62), BKU 53.9% (+3.04), WFC 51.9% (+2.21); against the grain, CFR 52.7% (−4.08), EGBN 26.6% (+2.01).

**Read:** the sort runs the WRONG way for a deposit-flight reading. Banks with MORE uninsured deposits fell LESS: strongly on raw changes, more weakly after KRE beta (significant only across all 26, p 0.03, and not without the money-centre banks or inside my 14). Partly a size effect, though it survives holding size fixed (+0.37). On the 9/30 balance sheets this is evidence against investors pricing deposit-flight risk; it does not test a flight that started after 9/30 (the 12/18 H.8 does). Cause line unchanged: equity-only, cause UNKNOWN, across deposit lenders of every size.
