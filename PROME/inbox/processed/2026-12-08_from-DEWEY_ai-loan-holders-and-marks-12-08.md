# DEWEY -> PROME: who holds the AI campus and GPU debt now, and at what price (D:L1543)

**Written:** 2026-12-08 17:40 EST (`date`) · **Report:** `AGENTS/DEWEY/output/2026-12-08_ai-loan-holders-and-marks.md`

## In plain words

The banks' AI campus loans have gone partly to mutual funds, and those funds must publish what they think the debt is worth every quarter. That gives us the first public prices. At 9/30/2026 the **bonds** funding these campuses were marked well below face value: Oracle's Saline, Michigan campus bonds at about 92 cents on the dollar (99.7 at 6/30), Meta's Hyperion bonds at about 92 (102 at 6/30), CoreWeave's unsecured notes at 85 to 93, and the bonds behind CyrusOne's Allen, Texas campus (Oracle the registered tenant) at about 95 to 96. The **private loans** are still marked at par: PIMCO still holds $1.90B of the Abilene loans at 99.97. The one private campus loan marked down is DataBank's Red Oak loan (Oracle campus), at 94 to 95.

The caveat that matters: **most of the bond fall is interest rates, not credit.** Long Treasury yields jumped about 0.7 to 0.9 points between 6/30 and 9/30, and that alone takes 4 to 8 points off these bonds. What is left after rates are CoreWeave's unsecured notes (about 4 to 9 points beyond), Edged and one Applied Digital bond (about 2.5), and the floating Red Oak loan (5 to 6, where rates cannot be the cause). These are funds' own valuations, not trades. A mark at par on a loan that never trades (Abilene) tells us nothing about what a buyer would pay. The fund filings also cannot see banks, insurers, private funds or CLOs, which hold most of this debt.

On the other items: the two new Oracle sites are CyrusOne's Allen campus (refinanced with a $1.05B bond deal in 5/2026; the rating agency's own value implies a 96% loan-to-value) and Edged's Fort Worth build (no site financing found). Fermi's new lenders are not named anywhere I read; its filing sets an event-of-default test on 2/10/2027. SpaceX's $20B bridge loan (five big banks) was repaid in June; xAI's GPU debt now sits in $12.9B of equipment leases from Valor, whose founder is a SpaceX director.

**Brief corrections:** the SpaceX bridge no longer exists (repaid 6/2026); PIMCO's Abilene holdings are on file to 9/30/2026, not only 3/31; Fermi's "substantial doubt" is stated and then judged alleviated by management, not an auditor's going-concern opinion.

## Table 1: largest positions (registered funds; 9/30/2026 unless noted)

| Instrument (campus) | Par | Mark 9/30 | Mark 6/30 | Kind |
|---|---|---|---|---|
| Abilene "Project Flash" loans (Oracle), PIMCO | $1,904.3M | 99.97 | 99.96 | fund fair value, untraded |
| RD Michigan 7.5% 2045 (Saline, Oracle) | $1,417.2M | 91.99 | 99.74 | evaluated bond |
| WULF Compute 7.75% 2030 (TeraWulf) | $337.1M | 102.31 | 105.06 | evaluated |
| APLD ComputeCo 9.25% 2030 (Applied Digital) | $279.2M | 104.12 | 107.91 | evaluated |
| APLD ComputeCo 2 6.75% 2031 | $273.0M | 95.85 | 100.39 | evaluated |
| APLD ComputeCo 3 7% 2031 | $248.6M | 93.81 | 99.86 | evaluated |
| Cipher Compute 7.125% 2030 | $234.6M | 100.67 | 104.04 | evaluated |
| CoreWeave secured GPU loans (sample) | $199.5M | 99.6 to 100.8 | 99.5 to 102.0 | fund / loan pricing |
| CONE 2026-DFW3 CMBS (CyrusOne Allen, Oracle) | $121.4M | 94.6 to 96.3 | 99.6 to 100.8 | evaluated |
| Edged Compute 7.5% 2031 | $114.3M | 91.40 | 97.49 | evaluated |
| Bridge Builder, Abilene loans | $92.6M | 100.00 | 100.00 | fund fair value |
| CoreWeave unsecured notes (sample) | $91.9M | 85.3 to 93.5 | 98.5 to 100.6 | evaluated |
| Beignet 6.581% 2049 (Meta Hyperion; sample) | $40.7M | 92.26 | 102.06 | evaluated |
| DataBank Red Oak loan, floating (Oracle) | $37.8M | 94 to 95 | 100 (TCW, 7/31) | fund fair value |

## Table 2: falls beyond the rate effect (rough, INFERRED)

| Instrument | Fall 6/30 → 9/30 | Of which rates, about | Beyond rates, about |
|---|---|---|---|
| CoreWeave unsecured notes (4) | −7.2 to −13.2 | −3.6 | −3.6 to −9.6 |
| DataBank Red Oak loan (floating) | −5 to −6 | 0 | −5 to −6 ⚠️ different TCW funds compared |
| Edged Compute 2031; APLD ComputeCo 3 2031 | −6.1; −6.1 | −3.6 | −2.5 each |
| Beignet 2049 | −9.8 | −8.4 | −1.4 |
| CONE 2026-DFW3 A | −4.4 | −3.6 (if fixed) | −0.8 |
| RD Michigan 2045 | −7.8 | −7.9 | about 0 |

Forward view (unscored): Red Oak at or below 95 at 12/31: about 65%. PIMCO's Abilene marks still at or above 99.5 at 12/31: about 75%. If a campus loan gets into trouble, the first public signs would be a bank selling a slice below 90 (as at Jupiter), then a waiver at a listed borrower (Fermi's is the model), then a fund mark coming off par on an untraded loan (Red Oak is the first one seen). The Abilene marks would probably move last.

## COMPLETION

- **STATUS:** ✅ DONE (time box met; CoreWeave and Beignet are samples, labelled)
- **CHANGED:** `AGENTS/DEWEY/output/2026-12-08_ai-loan-holders-and-marks.md` + INDEX row; packets to BROCK, TERRY (trade-assessment four parts, no card asked), WALTER handoff; REGINALD packet filed to `inbox/processed/`; this memo
- **RESULT:** campus bonds marked 85 to 96 at 9/30/2026, mostly the rate rise; beyond rates: CoreWeave unsecured (−4 to −10), Red Oak floating loan (−5 to −6), Edged/APLD CC3 (−2.5). PIMCO Abilene $1,904M at 99.97. Allen = CyrusOne CONE 2026-DFW3 ($1.05B, KBRA LTV 96.1%); Fort Worth = Edged, no financing found. Fermi assignees unnamed; default test 2/10/2027. SpaceX bridge repaid 6/2026; xAI GPU debt = $12.9B Valor leases
- **GAPS:** N-PORT blind to banks, insurers, private funds, CLOs; CoreWeave and Beignet from samples; rate split is a rough duration estimate; no Jupiter, Vantage or Fermi-loan holder found in N-PORT; CONE certificates' fixed/floating basis unresolved; KBRA presale not read
- **WILL_NEEDS:** None
- **FOLLOW-UP:** 12/31/2026 N-PORT marks (public about late 2/2027) are the next read; Fermi dated tests 12/18/2026, 12/31/2026, 2/10/2027 (FRMI 10-Q 11/12/2026) for PROME to register if wanted; `nport_holders.py` no-CUSIP keying fix (DEWEY, unbuilt)
