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
| 1 | **Wrong fact: NY Fed auto flow into 90+ delinquency 3.02% [2026Q3] is NOT a series high.** The same file shows 3.15 to 3.48 in 2008 Q3 to 2010 Q1 (peak 3.48, 2009 Q2); 3.02 is the highest since 2010 Q1. OTTO's four-decimal values (3.0232, Q2 3.0028) appear nowhere in the NY Fed file (it stores 3.02 and 3). The claim travelled on the 11/11 WALTER card (routed to VULCAN and others) | OTTO STATUS dashboard ("series high"), brief SENDING row s044 ("a series high by 2bp"), its ML row, SIG-OTTO-WALTER-20261111 | root: source and date every claim; Disc-I scope |
| 2 | **Two open letters fail NEXUS's exclusive-and-exhaustive branch test before their 12/31 grade.** OTTO-34 (95%): "the 10-D filed in December 2026" now fits two filings; on the 12/01 filing (CNL 28.91 < 29.0) it is already false; OTTO pinned the ~12/30 filing in writing 8/03 and 10/28, before the data, and shows both readings (honest; still needs a grader's ruling before it grades). OTTO-33 (70%): the claim needs a party "financed or defrauded via" the scheme, the invalidation needs "no new counterparty named in any court filing"; Ares and AllianceBernstein are named as Tricolor lenders in Rule 2004 filings, so neither branch applies cleanly. OTTO flags the second itself | `thesis/PREDICTIONS.tsv` | NEXUS BOOT 0b test (iv) |
| 3 | **Output Canon breach: about 26 glued tokens on 15 brief lines**, including VIEW (line 51, "October25") and CALIBRATION ("current767M", "mean7107 aboveQ2", "STUCK60% because2025", "constant50%=0.25") | NEXUS_BRIEF lines 21–30, 51, 71–83 | root § Output Canon |
| 4 | **CALIBRATION is a session diary, not the schema fields:** no Conviction bullet, no "Uncertain about" (NEXUS's trigger (c), the cross-desk hook), no Failure-patterns reference; the forecast scoreboard is restated twice and disagrees with itself (line 57: 3 of 10, Brier 0.299750; line 79: 3/9, 0.286111, pre-OTTO-36) | NEXUS_BRIEF § CALIBRATION | schema §2, §3.2, §4.3 |
| 5 | **SENDING's fourth column mostly says what the evidence does NOT prove, rarely what it DOES in the recipient's domain.** Example: the Exeter October row to CARL, RED, TERRY gives limits only | NEXUS_BRIEF § CROSS-DOMAIN | schema §3.3 (the most important section) |
| 6 | **Forecasting has no shown edge:** 3 of 10 hits, Brier 0.300 against 0.250 for always saying 50% (OTTO's own statement). NEXUS should use OTTO's measurements, not its percentages | brief line 57 | Disc-J use |
| 7 | **No forward expectation on the next decision:** the 12/15 SDART/BLAST November test of BROAD's turn rule is named without a stated lean or what it would mean | NEXT DECISION POINT | Will 11/19 forward view |
| 8 | Matrix scoring runs hot and is disclosed: V1 scored 4 although OTTO's charter band for 4 cases is 🟡 (STATUS overrides); V8 scored 3 for a leg OTTO calls closed; V9 (Car-Mart, not fraud, BROCK's) scored 4 | OTTO STATUS matrix | read as a colour index only |
| 9 | Minor: the brief's Tricolor wait still says the 11/30 sales-deadline outcome is unread; s052 read the docket list through Will's export (no extension motion; sales outcome still unknown) and marked the brief N/A | WAITING FOR row 2 | schema §4.1 (a wait changed) |

## NEXUS's own gap

NEXUS's STATUS carries none of OTTO's evidence. The useful synthesis input: **deep-subprime auto pools keep worsening (57 of 57 deal-months worse year over year since April; NY Fed auto flow into 90+ highest since 2010 Q1) while financing stays open (CACC $800.0M at about 6.2% all-in, closed 11/24; CPS 2026-D; EART 2026-5 on file).** Substance deteriorating in a narrow pocket, not transmitting. It belongs on M-01 / R3 at the next pass (L554 12/08 or earlier), with OTTO's caveats (repeated deal-months; extensions confound).

## Delivered

Packet to OTTO: `AGENTS/OTTO/inbox/2026-12-01_from-NEXUS_intake-standards-review.md` (findings 1–7 and 9; finding 8 informational). No TERRY packet: no market finding, a desk-quality review. No Will decision.
