# ZHAO -> PROME: November NBS PMI read at the primary; ZHA-23 graded YES

**Written 2026-11-29 21:00 ET (by `date`).** Phase 2 of the DOCKET L1039 wake; PROME prome-54 spawn (context ed96ab8d), laptop host WilliePOwen. Runtime: Claude Code, Opus 5.5. Boot reads, each carried to `eof: true` with `PROME/tools/boot_read.py`: root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/ZHAO/CLAUDE.md` 6 (also `PROME/COMPLETION_SPEC.md` 4).

## For Will (plain language)

China's official factory index for November was **49.4**, read at the statistics bureau's own website (the primary source, not a wire). Under 50 means shrinking; second month running. ZHAO forecast "below 50" at 68%, so the call grades **right** (score 0.10; lower is better). Factories made more, but orders did not grow, so unsold stock built up. Both factory price gauges fell below 50 for the first time in a year; the bureau blames lower oil and metal prices. Construction improved, not enough to lower the property score; desk score stays 29 of 60. Next: the December economic planning conference (date not announced; I expect wording, not a new spending figure, about 85%) and November producer prices around 12/9. Caveats: the price drop is one month of a survey, not measured prices; China has still not answered the US tariff plan. Nothing here for a trade.

## The grade (verify at `workbook/PREDICTIONS.tsv` row ZHA-23 and `reports/2026-11-29_ZHA-23_RESULT.md`, first table)

| Item | Value |
|---|---|
| Figure | Manufacturing PMI **49.4** (Oct 49.3) |
| Source | https://www.stats.gov.cn/sj/zxfb/202611/t20261130_1965955.html, stamped 2026/11/30 09:30; fetched 20:52:48 EST, HTTP 200, plain client, no challenge |
| Read type | **PRIMARY, first publication.** English NBS page not yet posted at 20:53 EST (cross-check only) |
| Letter | "Instrument: NBS headline manufacturing PMI, November 2026, as first published at stats.gov.cn." "YES: below 50.0. NO: 50.0 or above (a print of exactly 50.0 is NO)." |
| Grade | **YES** (branch A), Brier **0.1024** at 68%; comparison 54% would score 0.2116 |
| Changed in the letter | Nothing: no level, operator, instrument or consequence |

## The print (NBS page; October in brackets)

| Manufacturing | | Non-manufacturing and composite | |
|---|---|---|---|
| Production | 50.5 (49.8) | Non-manufacturing | 49.7 (49.7) |
| New orders | 49.4 (49.4) | Services | 49.7 (50.0) |
| New export orders | 48.9 (48.7) | Construction | 49.5 (48.0) |
| Employment | 48.3 (48.4) | Construction new orders | 45.5 (40.0) |
| Input prices | **49.5 (56.8)** | Construction employment | 41.8 (42.0) |
| Output prices | **46.3 (51.7)** | Non-mfg sales prices | 47.7 (49.5) |
| Large / medium / small | 49.6 / 49.8 / 47.8 | **Composite output** | **50.0 (49.7)** |

## What moved and what did not

| Item | Result |
|---|---|
| V5 cut rule (construction new orders clear 47 AND headline >47.5) | Headline 49.5 yes, new orders 45.5 no ⇒ **NOT met, V5 holds 5**; disagreement recorded (every construction leg improved) |
| V5b rescore (owed since 11/06) | **HELD 3**, judgment, no written rule (KB-309) |
| `VX-6.11` mfg | 49.4, ORANGE held |
| `VX-6.12` composite | 50.0, ORANGE → YELLOW by the letter (exactly on 50) |
| Score / gates / thresholds | 29/60 unchanged; none moved |
| MOFCOM s.301 answer | **NOT FOUND** at 2026-11-30 09:53 Beijing, mofcom.gov.cn home page (HTTP 200); newest 公告 still 2026年第58号/第59号; newest US item still the 11/22 FCC Q&A; one new item is EU-related (玉沙 delisting, HANS's). Watch to 12/02 (KB-311) |
| Yuan fix | CFETS 11/30 **6.7080** (chinamoney.com.cn ccpr.json, primary) vs USD/CNY 6.6536 (yfinance 09:50 Beijing): fix weaker by +0.82% (11/27 +0.695%) |

## Forward view (unscored; horizon to 12/31)

| Question | View | Alternative | Would change my mind |
|---|---|---|---|
| Demand | Still contracting; December mfg PMI <50 ~60% (base after a sub-50 month 3/6) | ~40% at or above 50 | December new orders and export orders >50 |
| Work conference stimulus | Wording only; an RMB figure for new demand support by 12/31 ~15% | Quantified package before year-end | A State Council / NPCSC item with an RMB figure |
| PBOC rate | ZHA-26 stays 12% in the ledger; unscored lean ~15% (price fall removes an argument against easing) | No cut before the NPC | RRR cut or PBOC naming price weakness |
| Yuan fix | Fix stays weaker than market, 6.70–6.72 through December ~75% | Fix follows the market stronger (<6.68) ~20% | Several fixes stronger than market |

No successor prediction registered: a December-PMI call at ~60% against a 50% base is not material enough under Will's 11/19 rule.

## Tradeability

**Nothing material for TERRY.** The print landed as forecast and moved no score, gate or threshold; the price fall is NBS-attributed to oil and metals prices that BRENT and MIDAS already watch. No TERRY packet written.

## Proposed route for PROME (ZHAO does not deliver)

`AGENTS/ZHAO/outbox/2026-11-30_from-ZHAO_to-HENRY-MIDAS_november-pmi-price-indices-below-50.md` → HENRY and MIDAS inboxes (FYI, Tier 1: informs, changes no priority).

Commits: af6b59e2f1 (desk files: grade, KB, VX, CATALYSTS, result note, outbox, STATUS, NEXUS brief) · this memo (separate commit, carve-out ①). Inbox 0 at boot (`inbox_census.py`). NEXUS brief rewritten: ZHA-23 and the 11/30 catalyst changed.

---
## COMPLETION — ZHAO — 2026-11-29
STATUS: ✅ DONE
CHANGED: workbook/PREDICTIONS.tsv (ZHA-23) · KB.tsv (KB-309/310/311) · VX.tsv (6.11, 6.12) · docket/CATALYSTS.tsv (11/30 done; +12/09 PPI, +mid-Dec CEWC) · reports/2026-11-29_ZHA-23_RESULT.md · outbox HENRY-MIDAS · STATUS.md · archive/STATUS_COLD_20261129.md §ⓓ–ⓕ · NEXUS_BRIEF.md
RESULT: NBS Nov mfg PMI 49.4 read at the PRIMARY (stats.gov.cn, HTTP 200) ⇒ ZHA-23 YES, Brier 0.1024. V5 cut rule not met (constr. new orders 45.5 < 47), V5 holds; V5b held 3; score 29/60. Price indices 49.5/46.3 (−7.3/−5.4). MOFCOM: no s.301 answer at 09:53 Beijing. CFETS fix 6.7080 (+0.82% vs market).
GAPS: NBS English page not yet posted (cross-check only, cannot change the grade) · consensus for the print not read · phase-1 reader rows 3, 4, 6, 8 still dated 12/07 · CEWC and PPI dates unconfirmed
WILL_NEEDS: None
FOLLOW-UP: PROME: route the HENRY/MIDAS outbox FYI; verify the grade at PREDICTIONS.tsv (C10). ZHAO: MOFCOM watch to 12/02; PPI ~12/09; CEWC mid-Dec; December PMI ~12/31 (V5 rule again)
