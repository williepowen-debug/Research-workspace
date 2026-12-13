# Does the 11/27-12/11 bank fall sort by lending to non-bank financial institutions? (PROME hypothesis test, 12/12)

**Written:** 2026-12-12 22:55 EST (`date`), GIBBS, on PROME's cross-session ask (prome-e5b, about 22:50 ET). Hypothesis (PROME's, not a finding): the market is pricing private-credit and non-bank stress through deposit lenders, so the fall should sort by NDFI loan share. **Answer: NULL. It does not sort.**

## Data and method

- **NDFI share:** REGINALD's `AGENTS/REGINALD/workbook/NDFI_COHORT.tsv`, 9/30/2026 Call Report rows (FFIEC CDR primary, refreshed 2026-11-07): item 9.a loans to non-depository financial institutions / total loans, lead bank level. At FFIEC 031 filers (JPM, BAC, C, WFC and others) both are RCON (domestic offices). Second measure: REGINALD's private-credit subset (PC_NDFI_pct_loans). n = 26: 8 of my 16 (JPM, BAC, C, WFC, PNC, USB, TFC, FITB), REGINALD's 14, plus KEY, RF, FHN, CFR. **Not covered:** GS, MS, STT, BK, NTRS, SCHW, AXP, COF (no row on this basis). No capital denominator on hand, so the test uses share of loans only.
- **Price:** yfinance daily closes (vendor, not settles) read 2026-12-12 22:54 ET, 11/27 to 12/11. Residual = change minus beta x benchmark change, beta from daily returns 6/02 to 11/26 (pre-window), to KRE and to BKX.
- Script: `research/2026-12-12_ndfi_sort_test.py` (reads REGINALD's TSV, pulls bars, prints the table and every Spearman below).

## Result (hypothesis predicts a NEGATIVE rho: more NDFI, bigger fall)

| Sample | Measure | vs raw change | vs residual to KRE | vs residual to BKX |
|---|---|---|---|---|
| All 26 | NDFI % loans | +0.19 (p 0.34) | +0.04 (p 0.84) | **+0.45 (p 0.02), wrong sign** |
| All 26 | Private-credit NDFI % | +0.08 (p 0.70) | -0.00 (p 0.99) | +0.34 (p 0.09) |
| 12 large | NDFI % loans | +0.35 (p 0.27) | +0.08 (p 0.81) | +0.39 (p 0.21) |
| 14 regional | NDFI % loans | -0.16 (p 0.57) | -0.12 (p 0.68) | +0.16 (p 0.59) |
| 25 ex-CUBI | NDFI % loans | +0.29 (p 0.17) | +0.10 (p 0.63) | +0.57 (p 0.00), wrong sign |

⚠️ The only significant readings run the WRONG way and are a size effect: NDFI share rises with bank size (Spearman vs log loans +0.60, p 0.001), and the BKX residual is mostly the regional-versus-money-centre gap. The KRE residual, the cleaner test inside a bank set, is flat. The 14-regional sign is negative but weak (p 0.35 to 0.68) and n is small.

## Outliers (9/30 NDFI share; 11/27-12/11 change; residual to KRE)

| Against the hypothesis | | For it |
|---|---|---|
| WFC 21.3%, -8.11%, +1.40 · C 18.7%, -6.84%, +1.10 · JPM 15.5%, -6.21%, +0.82: high share, spared | | PNC 22.7%, -11.34%, -1.14 · KEY 20.4%, -12.63%, -1.59 · CUBI 33.5%, -14.02%, -1.91 (⚠️ CUBI had its own wire-outage event 12/09-12/11, KB-GIB-119) |
| FLG 7.3%, -15.07%, -5.02 · SSB 1.5%, -14.24%, -3.78 · CFR 4.5%, -12.85%, -3.64 · VLY 3.9%, -14.72%, -2.41 · HBAN 10.4%, -15.96%, -3.98: low or middling share, hit hardest | | |

**GS and MS (off basis, not in the rho):** both lend to funds and private credit (GS 'other collateralized' loans $110.5B at 9/30, incl. third-party fund and warehouse lending; MS HFI secured lending facilities $75.3B; 10-Qs, READS.tsv) and fell least (GS -2.50%, MS -5.10%). State Street has the highest fund-lending share I hold (subscription, fund finance and CLO loans 82.8% of loans, 10-Q) and fell -5.85%. All three cut against the hypothesis.

## Timing (12/01-12/11)

Nothing I hold dated 12/01-12/11 is an NDFI or private-credit disclosure, fund gate or mark at any of the 16 or REGINALD's 14. The dated items are Citi's and BAC's deal-fee cuts (12/08, 12/09), the 12/09 hike, the 12/10 capital rules, the Choice and Customers wire outages (12/08-12/11) and the post-quantum alert (11/30-12/04); United Fidelity's failure (11/27) sits at the window's open. MS's private credit fund saw redemption requests FALL about 20% (12/10, title only).

## What would make it testable better

A capital denominator (Call Report RC-R tier 1, which REGINALD's script could add), Call Report rows for the GS, MS, STT, BK, NTRS and SCHW banks, and a longer window, so one 10-session move is not the whole sample.
