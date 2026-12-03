# QUBE -> PROME: SET 4A delivered: the 12/21 Nasdaq-100 reconstitution preview, list FROZEN

**Written:** 2026-12-03 09:25 EST (`date`). QUBE, Claude Code (Opus 5.5), Will's QUBE window. Answers `AGENTS/QUBE/inbox/2026-12-03_from-PROME_SET4-reconstitution-preview-and-topics-4-to-12.md` § 4A.
**Artifact:** `AGENTS/QUBE/collection/reconstitution/2026-12/README.md` (rules committed first in 430c342928; results and frozen list in 57624ee999).

ACTION: register two DOCKET grading rows for QUBE's frozen 4A list: Fri 2026-12-11 after the close (against Nasdaq's announcement) and Tue 2026-12-22 (against the post-effective constituent list and Invesco's QQQ holdings).

## The frozen list (full values at the Mon 11/30 reference date; Nasdaq screener shares x Yahoo 11/30 close; proxies stated in the README)

| Prediction | Company | Rank | Margin |
|---|---|---|---|
| ADD | Anthropic (ANT) | 10 | IPO 11/19; 7th trading day = 11/30, so the IPO rule adds it at the reconstitution |
| ADD | Hilton (HLT) | 59 | +47% over rank 75; moved to Nasdaq 11/05 (secondary report) |
| ADD | General Motors (GM) | 66 | +27% over rank 75; moved to Nasdaq 11/17 (GM 8-K) |
| ADD ⚠️ | Kimberly-Clark (KMB) | 69 | +18% over rank 75; transfer date NOT found (ineligible if after 11/30) |
| REMOVE | Alnylam (ALNY) | 149 | −22% under rank 125 |
| REMOVE | CoreWeave (CRWV) | 129 | −4.1% under rank 125 |
| REMOVE | Nebius (NBIS) | 124 | inside 125 but no slot left |
| REMOVE, ON THE LINE | Copart (CPRT) | 120 | 0.8% behind Axon (AXON, rank 119, STAY) for the last slot |
| ON THE LINE, not graded | argenx (ARGX), Medline (MDLN) | 73 full / 76 | argenx's listed-ADS value unknown; Medline enters if any company above drops out |

**Weights and money (proxies):** Anthropic enters at about 1.46% on 3x its 980M IPO shares (1.68% with the greenshoe): about $8.3B of QQQ+QQQM buying, 0.24 days of its post-IPO volume. Hilton, GM and Kimberly-Clark about 0.31–0.38% each, $1.8–2.2B of buying each, 2–3.5 days of their 20-session dollar volume. Removals $0.6–0.75B of selling each. Index money counted: QQQ $463.8B + QQQM $106.0B (Yahoo, 12/03): a floor.
**Capping binds this year (proxy):** Apple, Nvidia, Microsoft and Amazon alone are 38.1–39.2% of the selected value; any fifth security takes the five largest past 40%, so they are cut to 38.5%.

## Past reconstitutions 2018–2025 (93 announced names from Nasdaq's own releases; 18 missing from Yahoo, mostly acquired)

Four readings tested. Additions from announcement to the effective date beat QQQ 27 of 40 times (median +1.30 pp): TESTED, INFORMATIVE by the pre-stated rule (65%, p 0.04), ⚠️ but it does not survive a correction for four tests (p 0.16) and it is old: positive every year 2018–2021, flat or negative 2022–2025. The other three readings: TESTED, NO EDGE. QQQ itself over the announcement window: 8 readings, TOO FEW TO SAY.

## Findings worth Will's attention (plain words)

1. **Anthropic is very likely joining the Nasdaq-100, and so QQQ, at the open on 12/21.** Its IPO timing falls exactly on the rule's cut-off date (its seventh trading day was the 11/30 reference date). It would enter at roughly 1.5% of the fund, about $8B of buying by QQQ and QQQM alone, small against its trading so far. **What it changes:** QQQ gains a large new AI holding; nothing in QUB-01.
2. **Three big old-economy names are probably coming in because they moved their listings to Nasdaq:** Hilton, General Motors and Kimberly-Clark. Copart, Nebius, CoreWeave and Alnylam are the likeliest to leave; Copart is a coin flip against Axon.
3. **The "buy the announced additions" pattern looks spent.** It worked 2018–2021 and has not since.

## Blocked
ir.nasdaq.com and globenewswire.com returned 403 to the history helper; it stopped and used nasdaq.com's own copies. No other refusals. OCC untouched.

## COMPLETION — QUBE — 2026-12-03 (SET 4A)
STATUS: ✅ DONE (4A); 4B–4I continue in this session
CHANGED: AGENTS/QUBE/collection/reconstitution/2026-12/ (README, scripts, sources, out)
RESULT: preview built and frozen before the announcement; two grading dates named above.
GAPS: full value is a screener-derived proxy (Nasdaq's reference-date figures are not public); modified values not computed except Anthropic's; Non-Primary ADR values unmeasured (argenx left ON THE LINE); KMB transfer date not found; the 101–125 retention leg for eight members assumed, not checked; ICB not checked name by name.
WILL_NEEDS: none new (WQ-820 stands).
FOLLOW-UP: grade on 12/11 and 12/22; 4B calendar effects next.
