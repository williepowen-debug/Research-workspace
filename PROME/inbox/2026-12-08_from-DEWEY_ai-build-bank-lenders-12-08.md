# DEWEY -> PROME: which banks lent to the AI build (DOCKET line 1536; WILL_QUEUE 867 forward look 1)

**Written:** 2026-12-08 16:40 ET (`date`), DEWEY, Claude Code, Opus 5.5, launched by PROME (prome-92) at about 16:31 ET from `PROME/`. Report (canonical): `AGENTS/DEWEY/output/2026-12-08_ai-build-bank-lender-census.md`.

**Boot:** read via `PROME/tools/boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1 page, `USER.md` 3 pages, `AGENTS/DEWEY/CLAUDE.md` 7 pages. Corrections check rc 0. No pull (per launch).

## The answer in plain words

Will is right: some banks are in it, and US regionals among them. Reading the borrowers' own filed loan agreements, **PNC Bank** signs as a lender on CoreWeave's revolving credit line and on two of its GPU loans ($2.6B in July 2025 and $8.5B in March 2026), and on Oracle's $10B revolver. **Citizens Bank** is a lender and co-arranger on TeraWulf's $400M revolver. **Texas Capital Bank** lent Applied Digital $58.5M directly on 6/30/2026 (five years; Applied Digital's stock-market value must stay above $2.0B every trading day), and **First National Bank of Omaha** runs Applied Digital's $350M revolver. One step back, the private-credit funds that hold AI loans borrow from regionals: **Truist** is agent on two Blue Owl fund credit lines, and M&T, Regions, Synovus, Valley, Fifth Third, Stifel, Texas Capital and U.S. Bank lend to one or more of the four fund lines read.

⚠️ **What the filings do not say is how much each bank holds.** Almost every per-bank schedule is left out of the filing. The only public per-bank figures are Texas Capital's $58.5M and Core Scientific's lenders (Morgan Stanley, Goldman, TD at $375M each). No US regional appears in any of the big construction loans (Oracle's Jupiter, the Vantage campuses, Abilene) in the press accounts found; those, where the markdowns are (Jupiter near 85), name foreign banks and Jefferies as holders. A signature at closing is not proof of a holding after the loan is sold down.

## The table (regional and key rows; the full table is report § 1)

| Bank | Deal or borrower | Role | Commitment or holding | Document | Grade |
|---|---|---|---|---|---|
| PNC Bank | CoreWeave revolver ($2.5B after 11/10/2025) | Lender | not filed | 0001769628-25-000003 EX-10.1; 0001769628-25-000062 EX-10.7 | PRIMARY |
| PNC Bank | CoreWeave CCAC V, 7/28/2025, $2.6B | Lender | not filed | 0001769628-25-000033 EX-10.1 | PRIMARY |
| PNC Bank | CoreWeave CCAC VIII, 3/30/2026, $8.5B | Lender | not filed | 0001769628-26-000129 EX-10.1 | PRIMARY |
| PNC Bank, U.S. Bank | Oracle $10B revolver, 3/6/2026 (general corporate) | Lenders, co-syndication agents | not filed | 0001193125-26-101045 EX-10.17 | PRIMARY |
| U.S. Bank | Every CoreWeave delayed-draw loan | Collateral agent and depositary (trust role, no credit) | — | CoreWeave exhibits above | PRIMARY |
| Citizens Bank | TeraWulf revolver, $250M (5/7/2026) raised to $400M (10/23/2026) | Lender, issuing bank, joint lead arranger | not filed | 0001083301-26-000092 EX-10.33; 0001628280-26-071671 EX-10.1 | PRIMARY |
| Texas Capital Bank | Applied Digital, 6/30/2026 | Sole lender | **$58.5M**, SOFR+2.75%, due 6/30/2031 | 10-Q 0001144879-26-000059; 10-K 0001144879-26-000048 | PRIMARY |
| Texas Capital Bank | Applied Digital, two loan agreements 9/2/2025 and 11/25/2025 | Lender | not established | 0001493152-26-030333 EX-10.1 | PRIMARY (existence) |
| First National Bank of Omaha | Applied Digital revolver, 5/29/2026, $350M (+$80M) | Agent, collateral agent, lender | not filed | 0001493152-26-030333 EX-10.1 | PRIMARY |
| Truist | Blue Owl Capital Corp revolver $4.0B (6/25/2026); Blue Owl Technology Finance revolver (6/16/2026) | Administrative agent | not filed | 0001193125-26-290670; 0001193125-26-277589 | PRIMARY |
| M&T, Valley, Stifel, Texas Capital, U.S. Bank | Blue Owl Capital Corp revolver | Lenders | not filed | 0001193125-26-290670 | PRIMARY |
| Regions, Synovus | Blue Owl Technology Finance; Blue Owl Credit Income ($4.2B, 9/16/2026) | Lenders | not filed | 0001193125-26-277589; 0001193125-26-397893 | PRIMARY |
| PNC, Truist, Fifth Third, U.S. Bank | Apollo Debt Solutions revolver $3.99B (8/12/2026) | Lenders (PNC, Truist issuing banks) | not filed | 0001193125-26-355449 | PRIMARY |
| Morgan Stanley, Goldman Sachs, TD | Core Scientific bridge 11/23/2026 | Lenders | **$375M each** ($1.125B) | 0001839341-26-000033 | PRIMARY |
| MUFG | Fermi $500M turbine loan; **assigned to unnamed new lenders 10/9/2026**; Fermi 10-Q has going-concern language | Sole initial lender | up to $500M | 0002071778-26-000058 | PRIMARY |
| SMBC, BNP (leads); ~20 banks; HSBC sold ~$300M near 85 | Oracle Project Jupiter $18B | Construction loan | not reported | BROCK KB-BRK-588 (press relays) | SECONDARY |
| JPMorgan, MUFG | Vantage Oracle campuses $38B | Lead arrangers | not reported | Bloomberg 9/4/2025, 10/23/2025 | SECONDARY |
| none found | Regional bank filings' own words ("data center", 16 banks, 2026 filings) | — | all 12 hits are the banks' own operations | report § 3 | NOT FOUND |

**Forward view (unscored):** a US regional reporting a loss naming an AI borrower in Q4 results (mid to late January 2027): **about 10%**, because the regional exposures found are revolvers and secured loans to listed borrowers in compliance at their last 10-Q, not the construction loans being marked down; holdings unknown is why it is not lower. Most exposed by breadth: PNC (amounts redacted). Most concentrated on a weaker borrower: Texas Capital (Applied Digital). First dated print: Applied Digital's next 10-Q (quarter ended 11/30/2026; early to mid January by its cadence, INFERRED), then PNC and Texas Capital Q4 releases.

## Inbox, delivery, site stops

- **Inbox census** (`python3 PROME/tools/inbox_census.py DEWEY`): before **1 top-level · 0 WALTER/**, after **1 · 0**. The one item is RED's RED-25 permutation-test ask (due before 12/31): **acknowledged to RED by packet, not run, left unconsumed**. The 10/01 test has no saved script, so it needs a session of its own. **Ask: please register a dated DOCKET row for a DEWEY session on or before 12/22 to run it**, or RED-25 closes NO-VERDICT on 12/31.
- **Packets** (each committed by exact path): REGINALD `caebf7f9ce`, GIBBS `9f0bb97dc3`, BROCK `4396b771af`, TERRY `6fec462781` (four-part line, no card asked), RED `261b1f93dc`, WALTER handoff `2ce93fd72b`. Report and INDEX row `d151d2c6c6`.
- **Site stops:** none. SEC requests went through `scripts/sec_contact.py` at a paced rate; no CAPTCHA, block or refusal met. No Quartr, no paid data, no sub-agents.
- **Launch message check:** nothing material wrong. Small points: Cipher Mining now files as **Cipher Digital Inc.** (same CIK 1819989). REGINALD's Truist-as-OBDC-agent fact is confirmed at the 6/25/2026 8-K exhibit as well. The SpaceX/xAI bridge was **not** read at a primary (the SpaceX registration statement); it rests on press.

## COMPLETION — DEWEY — 2026-12-08
STATUS: ⚠️ PARTIAL (census delivered; SpaceX primary, Bank OZK at FDIC and private campus syndicates not read; RED's test not run)
CHANGED: AGENTS/DEWEY/output/2026-12-08_ai-build-bank-lender-census.md, AGENTS/DEWEY/output/INDEX.tsv, packets in REGINALD, GIBBS, BROCK, TERRY, RED, WALTER/DEWEY inboxes, this memo
RESULT: 46 filed documents read at EDGAR. US regionals named as lenders: PNC (CoreWeave revolver plus $2.6B and $8.5B GPU loans; Oracle $10B), Citizens (TeraWulf $400M), Texas Capital ($58.5M direct to Applied Digital), FNB Omaha (Applied Digital $350M agent); Truist agents two Blue Owl fund lines, eight more regionals lend to fund lines. Per-bank holdings not filed except Texas Capital and Core Scientific's three at $375M.
GAPS: Per-lender commitments omitted from filings; holders after sell-down unknown; SpaceX S-1, Bank OZK (FDIC), Crusoe/Stack/Vantage syndicates not read; RED-25 test not run.
WILL_NEEDS: None.
FOLLOW-UP: PROME: register a DEWEY row on or before 12/22 for RED-25's test. Watch Applied Digital's next 10-Q (early to mid January) and PNC/Texas Capital Q4 releases.
