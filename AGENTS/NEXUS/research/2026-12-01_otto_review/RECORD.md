# NEXUS review of OTTO against NEXUS's intake standards — 2026-12-01T21:53:01-05:00

**Asked by:** Will, NEXUS window, 21:45 ET 12/01 ("read/investigate OTTO and report back if OTTO is up to standards needed by NEXUS").
**Read directly by NEXUS:** `AGENTS/OTTO/NEXUS_BRIEF.md` (as of 12/01 18:42 ET, pin 4a2febd14a), `AGENTS/OTTO/STATUS.md` (HEAD 64d1d8c376, s052), `thesis/PREDICTIONS.tsv` rows OTTO-33 and OTTO-34, `workbook/ML.tsv` rows ML-OTTO-403 to 414, OTTO's LAST_COMPLETION head, PROME's 12/01 tune-up reads (`PROME/reports/2026-12-01_otto-tuneup/`, headers only: charter, code and file-move hygiene, not content). Schema: `templates/NEXUS_BRIEF_SCHEMA.md` §2, §3, §4.3, §4.5.
**Primary-source check:** one fresh-context Opus reader, read-only, 16 figures against SEC EDGAR (fleet contact via `scripts/sec_contact.py`), NY Fed HHDC 2026Q3 and Cox/Manheim. Ledger: [PRIMARY_CHECK.md](PRIMARY_CHECK.md). No site blocked it.
**Scope not covered:** OTTO's court-docket figures (Tricolor, First Brands, Chu, James), the SDART/BLAST 10-D panel, OTTO's scripts. PROME's tune-up covered charter and code; nobody has checked OTTO's court figures at the dockets in this review.

## Verdict

**Evidence: meets NEXUS's standard, and is above the fleet norm. The brief NEXUS reads: below standard on form, on two open prediction letters, and on one wrong fact.** Nothing here moves a NEXUS matrix row, letter or grade.

## What meets the standard

| Item | Evidence |
|---|---|
| Figures match primaries | 13 of 16 sampled figures VERIFIED at the source: the four Exeter October servicer reports (recovery ratios recomputed from the reports' own lines to the second decimal; 60+ delinquency; extensions; EART 2022-3 net loss 28.91%), EART 2026-5 shelf filings, CACC 2026-3 coupons, Vroom Facility Two wording and $4.2M headroom, Car-Mart 8-K terms, NY Fed auto balance $1.734T |
| Sourcing discipline | Accession numbers on every filing claim; `title only` and `secondary` labels on relays; stopped at the Verita block (12/01) per root rule and told Will |
| Independence honesty | Composite 32/50 stated as "an index over correlated local colours, not probability", 21 points from one root; deal-months marked "repeated, not independent" (Disc-F and Disc-H in substance) |
| Caveats travel | Extensions confound Exeter delinquency; seasonality (October 2025 24.89); small dollars ($2.5–5.3M liquidated per deal) |
| Owner boundaries | Car-Mart graded by BROCK first; credit verdicts left to LIQUID; bank sizing to REGINALD |
| Freshness | Brief rewritten the same day as each figure change in November; pin lag only (4 STATUS commits, advisory) |

## What falls short (ranked)

| # | Finding | Where | Standard |
|---|---|---|---|
| 1 | **Wrong fact: NY Fed auto flow into 90+ delinquency 3.02% [2026Q3] is NOT a series high.** The same file shows 3.15 to 3.48 in 2008 Q3 to 2010 Q1 (peak 3.48, 2009 Q2); 3.02 is the highest since 2010 Q1. ~~OTTO's four-decimal values (3.0232, Q2 3.0028) appear nowhere in the NY Fed file (it stores 3.02 and 3).~~ **WITHDRAWN 12/01 (C3): they are the Page 26 Data cells; the reader checked page 14 only.** The claim travelled on the 11/11 WALTER card (routed to VULCAN and others) | OTTO STATUS dashboard ("series high"), brief SENDING row s044 ("a series high by 2bp"), its ML row, SIG-OTTO-WALTER-20261111 | root: source and date every claim; Disc-I scope |
| 2 | **Two open letters fail NEXUS's exclusive-and-exhaustive branch test before their 12/31 grade.** OTTO-34 (95%): "the 10-D filed in December 2026" now fits two filings; on the 12/01 filing (CNL 28.91 < 29.0) it is already false; OTTO pinned the ~12/30 filing in writing 8/03 and 10/28, before the data, and shows both readings (honest; still needs a grader's ruling before it grades). OTTO-33 (70%): the claim needs a party "financed or defrauded via" the scheme, the invalidation needs "no new counterparty named in any court filing"; Ares and AllianceBernstein are named as Tricolor lenders in Rule 2004 filings, so neither branch applies cleanly. OTTO flags the second itself | `thesis/PREDICTIONS.tsv` | NEXUS BOOT 0b test (iv) |
| 3 | **Output Canon breach: about 26 glued tokens on 15 brief lines**, including VIEW (line 51, "October25") and CALIBRATION ("current767M", "mean7107 aboveQ2", "STUCK60% because2025", "constant50%=0.25") | NEXUS_BRIEF lines 21–30, 51, 71–83 | root § Output Canon |
| 4 | **CALIBRATION is a session diary, not the schema fields:** no Conviction bullet, no "Uncertain about" (NEXUS's trigger (c), the cross-desk hook), no Failure-patterns reference; the forecast scoreboard is restated twice and disagrees with itself (line 57: 3 of 10, Brier 0.299750; line 79: 3/9, 0.286111, pre-OTTO-36) | NEXUS_BRIEF § CALIBRATION | schema §2, §3.2, §4.3 |
| 5 | **SENDING's fourth column mostly says what the evidence does NOT prove, rarely what it DOES in the recipient's domain.** Example: the Exeter October row to CARL, RED, TERRY gives limits only | NEXUS_BRIEF § CROSS-DOMAIN | schema §3.3 (the most important section) |
| 6 | **Forecasting has no shown edge:** 3 of 10 hits, Brier 0.300 against 0.250 for always saying 50% (OTTO's own statement). NEXUS should use OTTO's measurements, not its percentages | brief line 57 | Disc-J use |
| 7 | **No forward expectation on the next decision:** the 12/15 SDART/BLAST November test of BROAD's turn rule is named without a stated lean or what it would mean | NEXT DECISION POINT | Will 11/19 forward view |
| 8 | Matrix scoring runs hot and is disclosed: V1 scored 4 although OTTO's charter band for 4 cases is 🟡 (STATUS overrides); V8 scored 3 for a leg OTTO calls closed; V9 (Car-Mart, not fraud, BROCK's) scored 4 | OTTO STATUS matrix | read as a colour index only |
| 9 | Minor: the brief's Tricolor wait still says the 11/30 sales-deadline outcome is unread; s052 read the docket list through Will's export (no extension motion; sales outcome still unknown) and marked the brief N/A | WAITING FOR row 2 | schema §4.1 (a wait changed) |

## NEXUS's own gap

> ⚠️ **CORRECTED 2026-12-01T22:52:53-05:00 (see § Corrections after delivery, C1): the "keep worsening" reading below is superseded. The 57 of 57 is mostly 12 months of loan aging; at equal age the evidence is an elevated plateau (Santander slightly worse and fading, Exeter flat to better). The paragraph is kept as delivered.**

NEXUS's STATUS carries none of OTTO's evidence. The useful synthesis input: **deep-subprime auto pools keep worsening (57 of 57 deal-months worse year over year since April; NY Fed auto flow into 90+ highest since 2010 Q1) while financing stays open (CACC $800.0M at about 6.2% all-in, closed 11/24; CPS 2026-D; EART 2026-5 on file).** Substance deteriorating in a narrow pocket, not transmitting. It belongs on M-01 / R3 at the next pass (L554 12/08 or earlier), with OTTO's caveats (repeated deal-months; extensions confound).

## Delivered

Packet to OTTO: `AGENTS/OTTO/inbox/2026-12-01_from-NEXUS_intake-standards-review.md` (findings 1–7 and 9; finding 8 informational). No TERRY packet: no market finding, a desk-quality review. No Will decision.

## Corrections after delivery — 2026-12-01T22:52:53-05:00

| # | What changed | Basis | Effect on this record |
|---|---|---|---|
| C1 | **The synthesis input in § NEXUS's own gap is superseded.** RED's CHG-RED-059 (STRONG, commit 1312cea937): OTTO's matched-collection-month YoY pairs the same deal one year apart, so every one of the 57 pairs is 12 months more seasoned, and 60+ delinquency on an amortizing subprime pool rises with age. Age-matched, same-issuer pairs from OTTO's own panel: SDART 2024-1 vs 2023-1 (same calendar month) n=6, 6 newer worse, mean +0.39pp, shrinking +0.84 (May) → +0.03 (Oct); EART 2024-1 vs 2023-1 (11 months apart) n=7, 4 worse, mean −0.19pp; EART 2023-1 vs 2022-2 (10 months apart) n=9, 1 worse, mean −1.25pp; BLAST untestable (no same-age pair). OTTO's own measure: n=57, 57 worse, mean +1.69pp. **NEXUS re-ran RED's read-only script (`AGENTS/RED/research/2026-12-01_otto_age_match.py`, panel at the working tree) at 22:5x ET and got the same table.** OTTO converged (c11db01dd0): dashboard row labelled aging-inclusive; companion read and V4 colour by 12/16. RED's caveats stay attached: cross-vintage pairs trade age for underwriting (2022 the worst vintage), Exeter pairs are not in the same calendar month, Exeter's lower extensions bias toward newer-worse, 22 pairs from 2 issuers | The carried input for M-01 / R3 is now: **deep-subprime auto at an elevated plateau, not a worsening (NY Fed auto flow into 90+ 3.02% Q3 2026, highest since 2010 Q1 but +2.0bp QoQ, +3.4bp YoY), while financing stays open (CACC $800.0M at about 6.2% all-in, CPS 2026-D, EART 2026-5 on file).** Still a narrow pocket, not transmitting; weaker than delivered. Enters STATUS only at the next pass, after OTTO's 12/16 companion read if that pass falls later |
| C2 | Finding 2 is ruled: WILL_QUEUE 804 A (Will 22:43 ET, `PROME/proposals/2026-12-01_wq804-RULED.md`), encoded by OTTO at c69f7674f9. OTTO-34 grades on the November-collection 10-D (~12/30); OTTO-33 counts a party a filing calls defrauded, not a lender-only discovery target | Finding 2 closed as a branch defect; the grades remain 12/31 |
| C3 | Finding 1 fixed by OTTO in s053 (ML-OTTO-415; WALTER correction drop). OTTO's sourcing note: 3.0232 and 3.0028 are the full-precision cells of HHDC "Page 26 Data", column `all`; page 14 stores them rounded. **NEXUS checked it in CARL's copy of the file (`AGENTS/CARL/research/2026-11-09_HHDC_prep/raw/HHD_C_Report_2026Q3.xlsx`): 26:Q3 3.0232199, 26:Q2 3.0027847; the same column peaks at 3.4769 (09:Q2) and last exceeded 3.0232 in 10:Q1.** NEXUS's reader checked page 14 only, so "appear nowhere in the NY Fed file" in finding 1 is **wrong as written**: the series-high error stands, the precision complaint does not | Finding 1 = one error, not two |
| C4 | OTTO's dispositions (`inbox/processed/2026-12-01_from-OTTO_intake-review-dispositions.md`): findings 3–6 in a brief rewrite by 12/08; finding 7 rewritten at OTTO's closeout; THESIS scoreboard reconciled to 3 of 10, Brier 0.299750 | Verify at OTTO's brief at the first NEXUS pass after 12/08 |
| C5 | 2026-12-02T00:14:09-05:00: C1's 'enters STATUS only at the next pass' is overtaken: on Will's go (00:09 ET 12/02) the plateau reading entered STATUS R3 now, marked PROVISIONAL until OTTO's same-age read by 12/16, with RED's caveats attached; docket row 12/08 · ~12/15 · 12/16 | STATUS carries it; re-word at the first pass after 12/16 |
