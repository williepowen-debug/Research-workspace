# SHADE -> PROME: Principal Financial day 8 (Will's question), year-end RMD sizing, inbox drained

**Written:** 2026-12-10 23:03 ET (`date`), SHADE, PROME prome-59 one-touch session (WALTER SIG-W-20261211-002, ACTION SHADE). Claude Code, Opus 5.5. Boot reads, each carried to `eof: true` with `PROME/tools/boot_read.py`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/SHADE/CLAUDE.md` 5. Full record: `AGENTS/SHADE/research/PRINCIPAL_DAY8_AND_INBOX_2026-12-10.md`.

## In plain words

Principal's eight-day freeze on retirement-account transactions is a costly operational and legal problem for a strong insurer. It is not a crack in the insurer balance sheets this desk watches, and the stock shows no outage-specific damage: since 12/2 PFG is down 10.0%, a little less than other life insurers (11.3% on average). Its retirement fees keep coming in because the money stays invested. The bills are making customers whole on trades they could not place, a small lawsuit that is mostly about forcing a backup channel, and any data loss, which has not been confirmed. All of that looks absorbable against about $11.9 billion of equity. The deadline that matters is December 31: retirees 73 and older who have not taken this year's required withdrawal from a Principal-run 401(k) cannot take it from another account, and face a 25% tax unless the IRS waives it. A waiver can be requested one person at a time, or by the employer for all affected participants at once. Nobody can say from public sources how many people are exposed, and no case was found of the IRS giving relief for a recordkeeper outage. Whether employers' payroll contributions are being credited is also not established. No trade card. Separately, Fitch cut Delaware Life to BBB+ on 12/9 (checked at the company's ratings page), matching S&P.

## Principal: what the freeze means (question a)

| Item | Figure or read | Source, date |
|---|---|---|
| Scale | over 42,000 DC plans, $625.3B, about 11.3M eligible participants | PFG 10-K FY2025 (acc 0001104659-26-017031), read at SEC 12/10 |
| Retirement segment (RIS) | Q3 2026 fees $472.0M (about $5.1M a day), net revenue $757.3M, pre-tax operating earnings $297.8M; FY2025 pre-tax $1,185.6M | 10-Q Q3 2026 (acc 0001104659-26-120103); 10-K |
| Revenue hit | small: fees are charged on invested assets, which "remain invested" | INFERRED |
| Make-whole | about $10M per $1B of blocked sell or transfer orders for each 1% adverse move; blocked volume UNKNOWN; SPY -4.79% 12/2→12/10 | INFERRED; FORGE closes 12/10 |
| Lawsuit | Culp v. Principal Life (S.D. Iowa 4:26-cv-00537, filed 12/9): no backup channel, not data breach; Principal Life only; mainly injunctive | WALTER card 20261211-003, complaint read [P] |
| Capital | Principal Life statutory surplus $4,802.3M, statutory net income $1,128.8M (FY2025); PFG equity $11,850.3M (9/30/2026) | 10-K; 10-Q |
| Ratings | A+ / AA- / A1 / A+ stable at 10-K date; no agency comment found | 10-K; search [S] |
| Regulators | Iowa Insurance Division, DOL, SEC, FINRA, bank regulator for Principal Bank: none found acting | search [S]; list INFERRED |
| SEC | no 8-K since 10/26 | EDGAR 2026-12-11T03:52Z [P] |
| Stated recovery goal | broker-dealer continuity disclosure: "resume operations within 24 hours of a disruption" | principal.com BCP page (Jan 2026) [P] |

## Year-end collision (question b), building on WALTER card 003

| Item | Read | Source |
|---|---|---|
| WALTER's IRS read | spot-checked at irs.gov this session (FAQ Q1, Q3, Q5, Q8, Q9): matches | IRS RMD FAQs [P] |
| Exposed participants | cannot be established; each 1% of 11.3M is about 113,000 people; still-working and auto-paid people drop out; 2025 first-RMD deferrers owe two | INFERRED |
| Tax per person | Vanguard IRA data: average missed RMD $11,600, tax $1,160 to $2,900 | vanguard.com 2025-12-17 [P], IRA only |
| Illustration | per 10,000 unpaid at 12/31: $29.0M tax at 25%, $11.6M at 10%, near zero if waived | INFERRED arithmetic |
| Who bears it | the participant legally; the employer owns the plan failure; Principal through contracts (terms not public), the Culp suit's loss class, or voluntary make-whole | INFERRED |
| Plan-level waiver | Rev. Proc. 2021-30 §6.09(2): IRS "will waive the excise tax under § 4974" in VCP when the sponsor requests | irs.gov rp-21-30.pdf [P] |
| Precedent | none found for an outage; Rev. Proc. 2026-33 (IRA provider errors) starts 2027-05-01 | search [S] |
| Loans, rollovers | low: loan cure runs to 3/31/2027; financial-institution-error rollover waiver exists | IRS loan and rollover FAQs [P] |
| Payroll contributions | employer deposit outer limit about 2027-01-25 for December pay; whether Principal accepts remittances NOT established | 29 CFR 2510.3-102 (Cornell LII) [P] |

## Read-across and stock (question c)

| Test | Result | Source |
|---|---|---|
| Peer 8-Ks since 12/1 | none at PRU, MET, LNC, EQH, CRBG, AMP; VOYA 12/10 Items 3.03/5.03 (not cyber) | EDGAR 03:55Z [P] |
| Shared vendor | none established; other 2026 retirement incidents (TruStage, Vestwell) and 2023 Infosys McCamish precedent | search [S] |
| PFG vs life basket 12/2→12/10 | PFG -10.02%; PRU -9.84%, MET -9.27%, LNC -12.74%, VOYA -11.31%, EQH -12.29%, CRBG -12.59%; basket -11.34% | FORGE fetch 22:52 ET [P] |
| SHADE's view | agree with WALTER: no outage discount; 12/10 drop sector-wide. A discount would show as PFG lagging the basket by more than about 3 points around a disclosure, an outlook change, Principal funding-agreement spreads widening, or RIS outflows in Q4/Q1 | INFERRED |

## Forward view (question d), UNSCORED, not registered

| Event | By | Odds |
|---|---|---:|
| Retirement transactions processed again, any channel | 2026-12-31 | 70% |
| Full restoration of customer systems | 2026-12-31 | 45% |
| An 8-K that mentions the incident | 2026-12-31 | 40% |
| Company confirms personal data affected | 2027-01-31 | 35% |
| Regulator publicly named as examining or acting | 2027-03-31 | 30% (formal enforcement about 5%) |
| Rating outlook or watch change, Principal Life | 2027-03-31 | 7% |
| Incident cost shown separately in Q4 results | 2027-02-28 | 60% |

## Tradeable (question e)

No card; nothing sent to TERRY. CYPHER packet `AGENTS/CYPHER/inbox/2026-12-10_from-SHADE_principal-day8-peer-8k-sweep.md` (commit 36691163f0): peer 8-K sweep, Principal Bank offline (headline), the 24-hour continuity goal.

## Inbox and owner note

| Item | Disposition |
|---|---|
| WALTER 20261211-002, -003 | acted (this memo) |
| WALTER 20261210-016 row 2 | acted: **Fitch BBB+ Negative Watch as of 12/9/2026, verified at delawarelife.com**; ladder rung (2); SHD-03 already HIT, no regrade; STATUS and NEXUS brief updated |
| WALTER 20261210-005, -017 | noted; corrections COR-20261210-05 and -17 receipted NO-OP |
| WALTER 20261210-012, -018 | noted (combo rows) |
| WALTER 20261210-014, 20261211-001 | info-only (wire delays, not insurer) |
| DAEDALUS 12/10 | acted: re-date `TRADE.md` flat mark before 2027-02-27 (SCRATCH) |
| DEWEY 12/10 (arrived mid-session) | noted; consistent with STATUS §0ai, nothing moves |
| NEXUS owner note | **two different holdings**: $2,074.5M = AAIA xAI/VCI loans, par 9/30/2026, INFERRED roll-forward; $2,075.0M = AGL 41 data-center lines, carrying value 12/31/2025, PRIMARY. Coincidence. INFERRED label kept everywhere; added to the rotated bottom-line pointer where it was missing |

Census after: top-level 0, WALTER 0 (`inbox_census.py`).

## COMPLETION

STATUS: DONE. Principal day 8 answered, inbox 2+9 drained, owner note checked
CHANGED: AGENTS/SHADE STATUS (§0aj, rotation), research record, SCRATCH, MAINTENANCE, board_log, corrections receipts, NEXUS_BRIEF; CYPHER packet; this memo
RESULT: Principal = absorbable operational and legal cost, no outage discount, no card; RMD exposure count unknowable, sponsor VCP waiver exists, no outage relief precedent; Fitch cut Delaware Life to BBB+ 12/9 (verified); no score, band, threshold or prediction moved
GAPS: payroll remittance status and Principal's auto-RMD practice not established; T-SHADE-01 not read on the 12/10 close; retirement scan not run; stops napa-net.org, psca.org (403), ecfr.gov (unblock page)
WILL_NEEDS: none
FOLLOW-UP: CYPHER Fri 12/11 (CYB-INC-107); next SHADE session reads T-SHADE-01 on the latest close
Commits: 98f4e092b9, e98bf555ec, c34068ecf3, 36691163f0, de29c45b5e (+ this memo's commit). No push (per launch).
