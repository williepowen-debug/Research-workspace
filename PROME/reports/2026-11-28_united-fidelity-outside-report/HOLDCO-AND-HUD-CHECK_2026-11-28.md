# Holding-company filings and the government-insured property list: PROME's check

**Written:** 2026-11-28 23:07 ET (`date`), PROME (context `6f71e6dc`). **Checks:** `ASSISTANT-RESULTS-2_as-received.md` beside this file (Will's separate assistant session, pasted 23:05 ET 11/28). **Sources read by PROME:** the two 9/30/2026 holding-company filings Will downloaded from the FFIEC National Information Center for Pedcor Financial, LLC (RSSD 3848931), `FRY9C_3848931_20260930.csv` and `FRY9LP_3848931_20260930.csv` in his Windows Downloads folder (not copied into the repository); the assistant's list of 71 government-insured properties at `/home/willi/research_notes/United Fidelity Bank failure research/pedcor_birge_held_hud_insured_properties.csv` (not copied); our sample `PROME/reports/2026-11-11_united-fidelity-follow-up/G-matched-properties.csv`.

## Figures read at the filings ($ thousands as filed)

| Item | Filing cell | Value | Token |
|---|---|---|---|
| Consolidated total assets | BHCK2170 | 6,196,573 | VERIFIED |
| Subordinated notes and debentures, consolidated | BHCK4062 | 196,605 | VERIFIED |
| Subordinated notes payable to trusts issuing trust preferred | BHCKC699 | 61,590 | VERIFIED |
| Other borrowed money, consolidated | BHCK3190 | 69,341 (11,772 within a year, 57,569 beyond) | VERIFIED |
| Noncontrolling interests | BHCK3000 | 126,569 | VERIFIED |
| Capital ratios, consolidated | BHCAP793, 7206, 7205, 7204 | CET1 5.00%, tier 1 6.61%, total 9.04%, leverage 6.07% | VERIFIED |
| Standby letters of credit issued by another party on the bank's behalf | BHCK6562 with its text cell | 228,569 | VERIFIED |
| Nine-month other noninterest income items | BHCK8562 to 8564 | development fees 10,422; change in fair value of derivatives 45,125; pass-through income on partnership investments 26,602 | VERIFIED |
| Interest-rate contracts not held for trading, notional | BHCK8725 | 1,235,597 | VERIFIED |
| Nine-month net loss; provision | BHCK4340; BHCK4230 | −232,588; 287,175 | VERIFIED |
| Top company alone: cash; subordinated notes; notes to trust-preferred subsidiaries; total assets | BHCP5993; BHCP4062; BHCPC255; BHCP2170 | 100; 4,480; 12,000; 300,192 | VERIFIED |

Not read by PROME: the June filings, the $35M third-quarter share of the derivative gain, the $154M derivative gain, the owners' $8.5M of new equity, the nine non-bank subsidiaries.

## How this sits against our record

1. **REGINALD's "about $114M" is documented in our own file and is a narrower perimeter.** `PROME/reports/2026-11-11_united-fidelity-follow-up/D-parent-paper-holders.md` item 1: Fidelity Federal Bancorp sold $113.75M face of holding-company subordinated notes since 2018 ($30M + $23.5M + $35M + $25.25M). The outside report's "not found" is answered there. The $196.6M is the whole group's consolidated figure at the top company and includes the bank's own $26.9M.
2. **Like for like, about $110M of junior debt in the group is not identified in our record.** Subordinated notes outside the bank: 196.6 − 26.9 = $169.7M against $113.75M known, a gap of about $56M. Trust-preferred notes: $61.6M against the $8M (2004 and 2005 trusts) we knew, a gap of about $54M. INFERRED arithmetic; which company in the chain owes each piece is UNKNOWN, as is whether the sister bank's parent is inside this consolidation. The organization hierarchy would settle both.
3. **The $228.6M of letters of credit is NOT new.** DEWEY reported it on 11/28 from the bank's own Call Report (`AGENTS/DEWEY/output/2026-11-28_sponsor-creditors.md`: letters of credit issued by another party, "most likely FHLB Indianapolis", on the bank's behalf). What they secure is still unknown.
4. **Capital conflict not resolved.** The consolidated ratios match the bank's own filing, as the assistant says.

## Overlap check the assistant asked for

Our 32 rows against the 71 insured properties, by property name, by city and by street number: **no firm overlap.** Zero street-number matches; no insured property in Noblesville, Westfield, Naples, Angola or Denver, Colorado. Name-word hits are coincidences (South Emerson Hill is in North Carolina).

One possible overlap, weak: the insured list has CARMEL CITY CENTER I (Carmel, Indiana) and our sample has a tract-level row for the Carmel City Center tract ($122.81M of bank originations, weak grade, owners Village Capital Corp, Pedcor Housing Corp and CCC entities; our file notes the 2025 loans there "look like refinances of the 2022 loans"). Whether a bank loan sits on the insured building is UNKNOWN. Also on both the insured list and our county parcel lists, with no bank loan matched: The Maxwell Apartments, Regency Park (Indianapolis) and Cumberland Crossing (Fishers).

**Limit of the list:** it was built from the management company's name, so a group property run by an outside manager would be missed, and debt coverage is reported for 14 of 71 only.

No trade recommendation. No level, gate, grade or card moves on this file.

## Addendum 2026-11-28 23:18 ET (`date`): year-by-year filings, the hierarchy, and four points where our record differs from the assistant's addendum

Prompted by Will's third paste (23:17 ET 11/28, `ASSISTANT-RESULTS-3_as-received.md`). Read by PROME at the six FR Y-9C files for 12/31/2021 to 9/30/2026 and at `hierarchy.csv`, all in Will's Windows Downloads folder (not copied into the repository).

| Consolidated, $M | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (9 mo.) | Cell |
|---|---|---|---|---|---|---|---|
| Total assets | 3,159.5 | 5,964.9 | 6,640.7 | 6,642.1 | 6,566.3 | 6,196.6 | BHCK2170 |
| Real-estate venture investments | 463.9 | 650.5 | 841.6 | 987.8 | 1,031.1 | 1,040.9 | BHCK3656 |
| Subordinated notes | 127.3 | 204.2 | 215.0 | 215.6 | 201.2 | 196.6 | BHCK4062 |
| Notes to trust-preferred trusts | 61.5 | 61.5 | 61.5 | 61.5 | 61.6 | 61.6 | BHCKC699 |
| Net interest income | 39.5 | 59.0 | −25.0 | −60.1 | −51.5 | −33.1 | BHCK4074 |
| Pass-through income on partnership investments | 9.5 | 69.7 | 68.7 | 98.5 | 73.7 | 26.6 | BHCK8564 |
| Net income to the holding company | 28.6 | 168.8 | 26.7 | 19.8 | −30.6 | −232.6 | BHCK4340 |
| Interest on subordinated notes | not read | not read | not read | 16.0 | 15.8 | 11.5 | BHCK4397 |

All VERIFIED at the cells; the assistant's table matches. Also VERIFIED: the 2024 gain on sale of real-estate investments ($45.0M) and the derivative marks (+$63.9M 2022, −$29.6M 2025, +$45.1M 2026). Not read by PROME: the bank's dividend history, the $173M of capital the parent put into the bank, the $167M of unrealized securities losses, the cross-bank screen.

**Hierarchy (VERIFIED at the file, 36 entities):** Pedcor Financial, LLC, then Pedcor Financial Bancorp, then Fidelity Federal Bancorp, then the bank and its five subsidiaries. Ten statutory trusts dated 2002 to 2006: two under the top company, six under Pedcor Financial Bancorp, two under Fidelity Federal Bancorp. Pedcor Assurance Company (Burlington, Vermont) sits under Fidelity Federal Bancorp. **No sister bank and no American Capital Bancorp appear**, so the debt figures above are this chain's alone: that closes the perimeter question in point 2 of this file. The trust-preferred debt is all from 2002 to 2006 and unchanged since 2021; about $88M of subordinated notes was added in 2022 and 2023.

**Where our record differs from the assistant's addendum**

1. **Pedcor Assurance as the seller of the credit protection is already documented, not an inference.** `PROME/reports/2026-11-11_united-fidelity-follow-up/C-properties-borrowers.md` finding 13 and `F-why-one-quarter.md` § 2: AM Best (2026-03-25, VERIFIED there) says Pedcor Assurance "previously wrote a fair amount of credit derivatives to support its parents' banking operation", discontinued in Q3 2024. The protection was intra-group, so it never moved risk outside the owners.
2. **The debt per unit figures ($335,000 at Northlake, $321,000 at Emerson) are not safe**, and the caveat about recorded mortgages is on the wrong basis: our debt is federal lending-disclosure originations by census tract (`BH-NAME-CHECK_2026-11-28.md` addendum). Naples ($144,000) stands. DEWEY's county-record session of tonight is testing this.
3. **"$114M: superseded, found and larger"** mixes perimeters: $113.75M is four note issues of Fidelity Federal Bancorp, documented in our `D-parent-paper-holders.md`; $196.6M is the chain's consolidated total including the bank's $26.9M.
4. **Its open question 6 is answered:** no firm overlap between the 32 rows and the 71 insured properties (this file, above).

**HOMER's "about 42% or more" now reproduces as a floor (the assistant's arithmetic, re-run by PROME):** asset shortfall $2.22B (FDIC cost plus the bank's equity) to $2.6B (the buyer's discount), less the assistant's $167M of securities losses (not read by PROME), against $3.05B of net loans and $1.03B of real-estate ventures. If the ventures are worth nothing the loans lose 33% to 46% (superseded 2026-11-30: 33% to 45%); if the ventures hold half their value, 50% to 63% (superseded: 50% to 62%); if all of it, 67% to 80% (superseded: 67% to 79%). INFERRED. [Added 2026-11-30: the three upper ends were recomputed on First Citizens' exact discount of $2.565B; `PROME/reports/2026-11-30_united-fidelity-final/WRITEUP.md` line 44.] This supersedes the outside report's "not reproduced" and the "11.7% to about 84%" bounds PROME relayed to HOMER and REGINALD at 22:33 ET. Limits: the discount includes the buyer's margin, balances may have moved before closing, and the FDIC's cost is a closing-day estimate.

**New open question, not in our record:** who funded about $16M a year of interest on the subordinated notes after the bank stopped paying dividends (the assistant's statement, not read by PROME), with $0.1M of cash at the top company and every payment needing the Federal Reserve's approval since June 2024.
