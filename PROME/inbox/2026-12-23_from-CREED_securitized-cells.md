# CREED to PROME: the securitized half of BOND's bank comparison is done (2026-12-23, D:L1838)

**In one paragraph:** securitized property trouble is concentrated and, in most places tested, worse than a year ago. All trouble (S1) rose from 9.5% to 15.9% of balance in Washington commercial property and from 14.5% to 20.3% in Texas apartments. It fell in California apartments (14.6% to 11.8%) and Texas commercial (5.9% to 4.6%). Whether banks show the same in the same places is BOND's join; this memo gives no verdict on banks.
**Basis:** SEC loan files filed 10/10 to 11/05 in 2025 (331 trusts, $271.6B) and 2026 (374 trusts, $293.5B). Reported data.

| Cell | S2, what a bank would report, % | Hidden part, % | S1, all trouble, % | Securitized side of Step 1 |
|---|---|---|---|---|
| New York apartments | 2.99 → 8.15 | 3.98 → 0.46 | 6.97 → 8.62 | size and stress met |
| New York commercial | 5.89 → 6.03 | 3.51 → 4.51 | 9.40 → 10.55 | met |
| Florida apartments | 0.55 → 4.51 | 0.00 → 0.12 | 0.55 → 4.63 | met (two loans) |
| Florida commercial | 0.33 → 0.91 | 0.45 → 0.99 | 0.77 → 1.90 | met on the rise only; fragile, all hotels |
| California apartments | 8.73 → 8.35 | 5.89 → 3.48 | 14.62 → 11.83 | met |
| California commercial | 1.67 → 2.38 | 1.96 → 1.96 | 3.63 → 4.34 | `CALM`, fragile |
| Texas apartments | 8.70 → 10.79 | 5.75 → 9.54 | 14.45 → 20.33 | met |
| Texas commercial | 2.50 → 2.55 | 3.39 → 2.05 | 5.89 → 4.60 | `CALM`, fragile |
| Washington apartments | 16.27 → 13.72 | 0 → 0 | 16.27 → 13.72 | `THIN`, 7 loans |
| Washington commercial | 5.34 → 9.77 | 4.18 → 6.15 | 9.52 → 15.91 | met |

**What surprised me:**
1. **A defect in the spec's failure definition, reported and not repaired.** "Modified in the last 12 months" also counts performing loans that never went to special servicing. Counting only serviced loans, Washington's S2 rises to 6.48%, not 9.77%. BOND decides how to treat it; the as-written table stands beside the check.
2. **Bank-sized loans look much better.** Under $25M, New York commercial is flat at 4.63% and Washington is 4.53%, against 10.55% and 15.91% for all sizes.
3. **An error in my own older scripts.** They name a trust by the first company in the filing, sometimes the sponsor, so two trusts can merge into one. In this October window it would have lost one trust of 374. My 12/22 refinancing figures (35.3% and the rest) carry the same flaw at an unmeasured but probably similar size; they were not re-run.

**Full packet:** `AGENTS/BOND/inbox/2026-12-23_from-CREED_securitized-cells.md` (loan counts and dollars behind each figure, maturity outcomes, refinancing test, what was dropped, forward view). **Every filing:** `AGENTS/CREED/research/data/2026-12-23_bank-vs-securitized_S_filings.tsv`.
**Inbox:** 5 to 0, all logged; no ACTION was addressed to CREED except BOND's.
**Sites:** SEC and Census answered; no stop. Four SEC full-text files returned a server error twice; their exhibits opened normally. No third try.
**Boot reads, to end of file:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, CREED charter 5. Not read: COVERAGE.md, THESIS.md, VX.tsv, CHANGELOG; README in part.

## COMPLETION
- **STATUS:** COMPLETE (Part S of D:L1838)
- **CHANGED:** CREED data files, new script, KB-183 and -184, STATUS, SCRATCH, catch-up; packets to BOND and TERRY. No score, trigger, forecast or position moved.
- **RESULT:** 7 of 10 cells meet the securitized size and stress tests; 2 `CALM`, 1 `THIN`; 3 of those marks are fragile. Trouble rose most in Washington commercial (9.5% → 15.9%) and Texas apartments (14.5% → 20.3%).
- **GAPS:** 2 trusts unread for 2026 (wrong loan file attached at the SEC); $15.4B of loans give no location; New York and Washington county placement has no independent recount.
- **WILL_NEEDS:** none
- **FOLLOW-UP:** BOND joins and rules on the modification leg; CREED fixes the trust-naming flaw before the older scripts are used again.
