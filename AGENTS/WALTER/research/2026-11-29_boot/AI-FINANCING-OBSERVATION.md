# ai-financing discovery query: WALTER's two-week observation (for DOCKET L1148)

Written 2026-11-29 by WALTER walter-3c (Claude Code, Opus 5.5), Sunday boot. Query: Research-Intake `scripts/newsweep_config.py` label `ai-financing`, deployed 8a4e1e5 (2026-11-14 12:32 ET). Window: every committed version of `data/2026-11-14` to `data/2026-11-28` news.json since the deployment (31 file versions from git history; lane days 11/14 to 11/28, 15 collection days, past the row's ten-day minimum). Method: titles only, deduplicated by exact title; classified by a keyword rule written before counting (below); BOARD grep for carding. No article body was read for this count.

## Counts

| Measure | Result |
|---|---|
| Unique titles labelled ai-financing | **106** (per lane day: 3 to 15; median about 6) |
| Distinct publishers (outlet names) | **50**; top: Yahoo Finance 11, TradingView 10, Seeking Alpha 6, Crypto Briefing 5, 24/7 Wall St. 5 |
| Financing-relevant titles (loan, debt, bond, financing, backstop, guarantee, prepayment, advances, LTV, bridge facility, fundraising, leverage, bankruptcy, chip-backed) | **54**, collapsing to about **15 distinct stories** |
| Equity commentary (price targets, stock moves, earnings recaps) | **41** |
| Off-topic hits | **11 (10%)**: AWS Lambda product posts 7 (the `Lambda` term), 'Volta Peptides' 1 (the `Volta` term), Bloom Energy stock 3 |
| False alerts | **0 by construction**: every row was NEW/normal; the feed has no WATCH_FOR phrase and raises no alert |
| Stale rows (over 7 days) | 0 |

## Distinct financing stories found (titles)

CoreWeave at least $4B high-grade loan (11/14 to 11/16, 11 titles; BOARD 20261114-009) · CoreWeave bonds rise after earnings · CoreWeave customer prepayments and shorter contracts (TechCrunch 11/18) · CoreWeave $2.1B customer advances above operating cash flow (11/24; not found by my BOARD search) · Nvidia neocloud loan guarantees contingent on customer financing; 'Bank of Nvidia' pulls back; Nvidia's $6.3B CoreWeave backstop and congressional scrutiny · co-founder Venturo bought $30M of CoreWeave bonds (11/19; not found by my BOARD search) · CoreWeave owes $47B (analysis) · SpaceX chip-backed debt above 8% vs CoreWeave under 6% · Applied Digital $300M senior secured bridge facility (issuer release) · GPU lenders want 50 to 60% loan-to-value, down from 80% (11/24; BOARD 20261123-012) · Firmus $3B private raise and about $1.5B bond after a pulled IPO (BOARD 20261117-006) · CoreWeave's $4.5B Meta-tied loan sale (11/25 to 11/28, 14 titles) and its 2031 bonds yielding about 18% · prediction-market bankruptcy odds 21% (ORACLE's domain) · credit commentary (Seeking Alpha 'credit risk is mispriced', Burry).

## Against the known positives

| Known positive | Result |
|---|---|
| CoreWeave debt stress | **Caught**, repeatedly and early: the $4B loan on 11/14 (the deployment day; PROME's 17:30Z pull found the lane held nothing on it before), the Meta-tied loan, the 18% bond yield, the LTV cut |
| Volta lender-exposure story | **Not testable in this window**: the October story predates deployment and no new Volta-lender headline appeared in the window that I found; the only 'Volta' hit was a peptide vendor (false) |

## Limits

- Titles only; a story whose title hides its financing content is not counted, and a title that names debt may be equity commentary in the body.
- 'Reached a BOARD card' is a grep result, not proof the card came from this feed; other lane labels and Will's drops carried some of the same stories. Whether the feed was the only source of any card was not checked.
- The issuer list is ten names as of 10/16; new borrowers (SpaceX chip-backed debt, Firmus) appeared anyway through generic terms.

## WALTER's recommendation (PROME decides keep, narrow or remove; class C7)

**Keep, and narrow two terms:** replace bare `Lambda` (7 of 11 off-topic hits) with a GPU-cloud-specific form, and qualify or drop bare `Volta` (1 hit, a peptide vendor). Signal-to-noise on titles is about half financing, half equity commentary, which matches the 10/16 design expectation. On the Korean-language and GPU-collateral searches parked on this read: the GPU-collateral angle already arrives through this query (LTV cut, chip-backed debt, SpaceX GPU bonds via the GPU_FINANCE_REVIEW lane); WALTER sees no case for a separate GPU-collateral search yet. The Korean-language search: no evidence either way from this window (one Chosunbiz item on SpaceX GPU bonds and one on Anthropic's rating arrived in English through other labels).
