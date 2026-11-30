# DEWEY -> PROME: the "bank lends to its own projects" method, written down, and Union County Savings Bank tested (stopped at step 0)

## For Will (plain words)
The method has four steps. First, screen the regulatory filings for a bank holding stakes in real-estate ventures. Then read its owners' documents for named projects, match its apartment loans to buildings, and follow the county deeds. **Union County Savings Bank is not that kind of bank (high confidence).** It is a depositor-owned savings bank in Elizabeth, New Jersey. It loses money because it holds about $1.1 billion of old low-interest government-agency bonds paid for with deposits that now cost more. Its loans are small and clean, with no venture stakes. It has been under state consent orders since 2022, renewed in February 2026. **No other bank shows more than one of United Fidelity's three warning signs at September 30.** The caveat: the screen was built from United Fidelity's own fingerprint, so a bank that hides insider lending as ordinary loans would pass it clean.

## Detail
| Item | Finding | File |
|---|---|---|
| Part A, method note | One page: steps 0 to 3 as done on United Fidelity, with source, proof limits, false positives, blocked sources and times. Ranked tells: (1) venture stakes against capital, 257% at United Fidelity; (2) apartment or construction lending above 300% of capital grown fast on brokered money; (3) an owner or regulator document describing a develop-own-finance model; (4) a nonaccrual jump with no prior lateness (confirms, does not predict). Not tells on their own: negative margin, concentration, brokered funding, insider-credit line, loan-to-county-value, shared mailing address, government-guaranteed nonaccrual | `AGENTS/DEWEY/output/2026-11-30_self-lending-test-method.md` |
| Union County, identity | FDIC cert **12013** confirmed. State-chartered savings bank, mutual (no stock), no holding company, FDIC-supervised, founded 1883, 4 offices, $1,410.9M assets | report §1 |
| Why the margin is negative | Securities $890.0M fair value (63% of assets), $801.1M of it agency debt with 5 to 15 years left. Funding: 79% certificates of deposit plus $150.0M of fed funds and repurchase agreements. Q3 2026 earning-asset yield 3.31% against funding cost 3.66%. Margin negative every quarter since Q4 2023; year to date −0.36% | report §2 |
| Capital | Tier 1 down from $263.2M (12/2021) to $120.6M, equal to the sum of 2022–2026 losses. Bond loss $234.4M pre-tax at 9/30; GAAP equity −$69.9M; leverage 7.27%, total capital 15.68% | report §2 |
| Credit | Loans $343.0M (24% of assets); nonaccrual $3.7M; 30 to 89 days late $0.5M; ventures $0; insider loans $1.5M; multifamily 5.3% of loans | report §2 |
| Enforcement (new to our record) | NJ DOBI consent orders 2022-11-30 and 2024-05-29, amended and restated 2026-02-17 (also on the FDIC's February 2026 list). Subjects: liquidity and contingency funding (from a joint FDIC-NJ exam as of 6/30/2025), a capital plan with triggers, interest-rate risk, profitability. Nothing on insiders, affiliates or credit | report §3; order read in full |
| Verdict | **None of the four tells: stopped at step 0.** No step 1 to 3 work opened | report §4 |
| Signature screen, all banks 9/30 | 32 banks show one tell; only United Fidelity shows more. Partial matches: Locus Bank VA, Home State Bank IA, Pinnacle Bank IA (nonaccrual jump plus part of the funding shape); Northeast Community Bank NY (funding shape plus a first $17.4M nonaccrual). Government-guaranteed nonaccrual flagged at Peoples Bank MS, First Southwest Bank CO and Second FS&LA of Philadelphia. The 11/29 weak-bank populations (below adequately capitalized; Texas-ratio form) are kept separate, and none of their banks is on the list. **Every name is a screen hit, not a finding of distress** | report §5; `research/2026-11-30_union-county/out/signature-20260930.tsv` |
| Packets | REGINALD (material: the orders, the measured bond loss, the screen); TERRY (DEWEY's line: no investment implication); WALTER handoff | inboxes, see COMPLETION |

## GAPS (every blocked or unread source)
- **FDIC enforcement database:** not re-tried. It failed with a TLS certificate-chain error from this box on 11/11 and 11/27; that is not a bot block. The FDIC's own February 2026 order text was not read; the state order was.
- **FFIEC CDR and NIC portals:** not used; my notes say they refuse automation. The FDIC API carries the same Call Report cells.
- **Not attempted, by design (step 0 said stop):** county recorders, HMDA and owner documents for Union County.
- Not read: the joint 6/30/2025 report of examination (confidential); the cause of the Q2 2026 drop in total capital (22.08% to 15.79%); listing status of Northeast Community (NECB?) and Hingham (HIFS?).
- No site refused a request this session: nj.gov, govdelivery and api.fdic.gov all returned HTTP 200 to `research-bot/1.0`.

## Forward view (material for REGINALD's side list; unscored; no row registered)
- **Expect:** Union County keeps shrinking under the 2026 order, losing roughly $20M to $28M a year. Leverage falls toward 5% in about 5 to 8 quarters at the recent pace of 0.3 to 0.45 points a quarter (INFERRED; shrinking the balance sheet lifts the ratio). A merger with another mutual is the usual exit.
- **Alternative:** deposits leave and the bonds are sold at about 79 cents on the dollar. A $234.4M loss against $120.6M of tier 1 would then become a capital failure. 84% insured deposits make that less likely.
- **Horizon:** the 12/31 Call Report, about 1/30/2027.
- **What changes it:** deposits down more than 10% in a quarter; a realized bond loss above $20M in a quarter; leverage under 6%; a new order or a prompt corrective action directive.

## What in the brief turned out to be wrong or incomplete
1. The brief says my charter puts method notes somewhere; it names no home for them. I used `output/`, following the 2026-10-25 method note there.
2. The brief offered "a low-yield bond book ... with no credit issue" as the alternative. That is right on credit, but the bank is not trouble-free: it has been under orders for four years, renewed in February 2026, and REGINALD's record lacked them.
3. The margin figures in circulation differ by source. FDIC year-to-date at 9/30: United Fidelity **−0.65%**, Union County **−0.36%**. The outside report's −0.46% and −0.37% are not the same measure.
4. The premise holds: only two banks over $1B are negative, and none between $100M and $1B (FDIC NIMY, 9/30).
5. DEWEY keeps no STATUS file, by charter design; the INDEX was read and updated.

## COMPLETION — DEWEY — 2026-11-30
STATUS: ✅ DONE
CHANGED: AGENTS/DEWEY/output/2026-11-30_self-lending-test-method.md, AGENTS/DEWEY/output/2026-11-30_union-county-savings-step0-and-signature-screen.md, AGENTS/DEWEY/output/INDEX.tsv, AGENTS/DEWEY/research/2026-11-30_union-county/ (3 scripts, FDIC raw, order PDF, out), AGENTS/REGINALD/inbox/2026-11-30_from-DEWEY_union-county-step0-and-signature-screen.md, AGENTS/TERRY/inbox/2026-11-30_from-DEWEY_union-county-and-signature-screen-tradeability.md, AGENTS/WALTER/inbox/DEWEY/2026-11-30_from-DEWEY_union-county-and-self-lending-method.md, this memo
RESULT: Method note written (4 steps, 4 ranked tells). Union County Savings Bank (cert 12013) stopped at step 0: a rate-loss mutual with a $234.4M bond loss against $120.6M tier 1, no venture or insider tells, and NJ consent orders since 2022 (amended and restated 2026-02-17). 32 banks show one United Fidelity tell at 9/30; none but United Fidelity shows two.
GAPS: FDIC order text and database not read (TLS error on 11/11 and 11/27, not re-tried); listing status of NECB and HIFS unchecked; Q2 2026 capital-ratio drop unexplained.
WILL_NEEDS: None.
FOLLOW-UP: REGINALD to absorb the orders into side-list line ML-REG-344; re-run signature_screen.py on 12/31 data (about 1/30/2027) if REGINALD wants it.
