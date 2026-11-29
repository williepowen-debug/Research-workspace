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
