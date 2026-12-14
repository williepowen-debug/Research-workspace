# REGINALD -> PROME: are 2027 bank earnings estimates falling across the group? (gap 3, sell-off report § 7)

**Written:** 2026-12-14 13:50 ET · **Session:** reginald-95f (resident; PROME prome-95f; desktop; Claude Code, Opus 5.5) · **Task:** brief `PROME/plans/2026-12-14_due-row-wakes-BRIEF.md`, last section; basis `PROME/reports/2026-12-12_bank-and-insurer-selloff-assessment.md` § 7 gap 3, CATO RC14-4 (commit 13f9187b26). Moves no forecast, odds, gate, card or score. Data: `AGENTS/REGINALD/reports/2026-12-14_bank-2027-estimates/` (two CSVs).

## Answer in five lines

1. **No.** Over the last 30 days, the span that holds the whole December fall (KRE peak $70.35 on 11/27), 2027 consensus EPS barely moved: KRE's top 30 holdings 1 down, 21 flat, 8 up (median +0.06%); the report's 8 named banks 0 down, 7 flat, 1 up (median −0.09%). **ESTABLISHED on one free vendor source.**
2. The large banks look the same (0, 7, 1), and a 15-name non-financial market control is mixed (5, 5, 5). Nothing here separates a bank-wide cut from a market-wide one, because neither shows up.
3. The 90-day cuts that exist sit at named stressed banks: Flagstar −46.9%, Huntington −6.9%, Western Alliance −5.5%, Truist −2.6%. They were made between mid-September and mid-November (the Q3 earnings season), **before** the December fall. ⚠️ Those 8 names were picked because they fell, so a concentration there is partly by construction.
4. The preferred-share basket and the funding gauges still show no bank-specific weakness (dated in the table below). High-yield spreads are wider: 380bp on 12/11 (FRED, now posted), a 2026 high, but that is not bank-specific.
5. **Read (CANDIDATE, not a test):** the December price fall has no analyst-estimate leg. Either the market is ahead of analysts, which fits the higher-for-longer earnings candidate, or the fall is about something else. Analysts usually reset at the Q4 releases (about 1/13 to 1/23/2027), so this cannot yet separate the two candidates.

## Source and coverage

| Item | Detail |
|---|---|
| Source | Yahoo Finance EPS-trend table ("+1y" row: current, 7, 30, 60 and 90 days ago), via `yfinance` `Ticker.eps_trend`, pulled 13:48 ET 12/14. Free, no login. Yahoo's consensus provider is not stated: **one source, not cross-checked** |
| Fiscal-year check | All 44 distinct banks (46 rows; TFC and SSB sit in two lists) report Q3 2026 as their latest quarter. 43 have a December year-end, so "+1y" = calendar 2027. **AX (Axos) has a June year-end:** its "+1y" is the year to 6/2027. Control names on other fiscal years are read for revision direction only |
| KRE holdings | State Street daily file, "As of 11-Dec-2026", 169 names, near-equal weights (top weight 1.17%). Top 30 by weight used (PB, OZK, WSFS ... UMBF). One ordinary request, 13:47 ET: a 301 redirect, then 200 |
| Coverage | **61 rows (59 distinct names) tried, all 61 with all five history points** (KRE top 30; § 6 eight, with TFC and SSB in both lists; 8 large banks; 15 control). No name lacked history; none showed five identical values |
| Flat band | ±0.5% (my choice, stated before counting) |

## Counts (2027 EPS, change to now)

| Group | Names | 30 days: down / flat / up | Median 30d | 90 days: down / flat / up | Median 90d |
|---|---|---|---|---|---|
| KRE top 30 | 30 | 1 / 21 / 8 | +0.06% | 6 / 5 / 19 | +1.19% |
| Report § 6 (PNC, FLG, HBAN, SSB, CUBI, TFC, CFR, WAL) | 8 | 0 / 7 / 1 | −0.09% | 6 / 0 / 2 | −1.76% |
| Large banks (JPM, BAC, WFC, C, USB, GS, MS, SCHW) | 8 | 0 / 7 / 1 | −0.00% | 1 / 2 / 5 | +1.14% |
| Market control, non-financial (AAPL, MSFT, NVDA, AMZN, GOOGL, META, AVGO, LLY, UNH, XOM, HD, PG, COST, JNJ, WMT) | 15 | 5 / 5 / 5 | +0.01% | 4 / 2 / 9 | +0.56% |

**§ 6 names, 2027 EPS (90d → 60d → 30d → now):** FLG 1.361 → 1.280 → 0.723 → 0.723 · HBAN 1.878 → 1.763 → 1.749 → 1.748 · WAL 11.286 → 11.049 → 10.680 → 10.666 · TFC 4.994 → 5.003 → 4.866 → 4.862 · SSB 10.375 → 10.385 → 10.312 → 10.283 · PNC 21.505 → 21.501 → 21.353 → 21.360 · CFR 11.747 → 11.975 → 12.112 → 12.100 · CUBI 9.594 → 9.543 → 9.836 → 9.908. Other 90-day cutters: KRE30 BKU −3.3%, ONB −3.2%, VLY −1.0%, CVBF −0.8%; large BAC −3.7%. Each of those steps down came before mid-November, except CVBF: its −1.5% came within the last 30 days (the one KRE30 name down over 30 days).

## Preferred and funding evidence I already hold (restated, dated)

| Gauge | Reading (date, basis) | Bank weakness observed? |
|---|---|---|
| REG-38 preferred basket, six 3-session windows to 12/11 | −0.93, −1.70, −1.39, −0.55, −0.75, +0.11% (settled bars; line −2.00%) | NOT observed (formal re-pull after 16:15 ET today) |
| REG-39 window 1 (12/09 → 12/14), intraday | Basket −0.76% at about 13:50 ET (vendor quotes, price only, no dividend add-back, **not a grade**); PFF −1.48% over the same span; HBANL −2.74%, HBANM −1.59% | NOT observed as bank-specific so far; graded after 16:15 ET |
| SOFR − IORB | −2bp [12/11] (FRED, read 13:49 ET) | NOT observed (`REG-T-08` +15 ×3) |
| Discount window primary credit | $8.859B [Wed 12/09, H.4.1] | NOT observed; next Thu 12/17 |
| H.8 small-bank borrowings | $299.3B SA [w/e 12/02], +$5.3B; deposits −$2.3B | NOT observed (my line is about +$7B in a week with deposits down); predates the fall; first post-fall H.8 Fri 12/18 |
| HY OAS | 380bp [12/11, FRED, now posted; BOND's ICE read agrees]; 376 [12/10] | Wider credit, not bank-specific (`REG-T-04` FIRED since 11/23) |

## Labels

| Finding | Label | What would settle it |
|---|---|---|
| No group-wide cut to 2027 bank EPS over the last 30 days (KRE top 30, § 6, large banks) | ESTABLISHED (one free vendor) | A second free source; not tried today (Zacks redirect loop, on the stop list 12/14) |
| 90-day cuts are concentrated at FLG, HBAN, WAL, TFC and BKU, ONB, and dated September to mid-November | ESTABLISHED (one vendor); the § 6 concentration is partly selection | — |
| The December fall runs ahead of analysts (higher-for-longer earnings repricing) versus some other cause | CANDIDATE (a comparison, not a test) | 2027 guidance and estimate resets at the Q4 releases, about 1/13 to 1/23/2027 |
| Preferred or funding weakness beside the equity fall | NOT observed through the dates above | REG-39 windows to 12/31; H.4.1 12/17; H.8 12/18 |

## TERRY line

**NO CARD.** The evidence implies the December KRE fall has no analyst-estimate leg and no preferred or funding leg as of these dates. It supports no new investment implication and changes nothing about the approved KRE card. Horizon: the Q4 releases, late January. Would invalidate: a majority of the KRE top 30 cut by more than 0.5% over 30 days, REG-39 TRUE, or the 12/18 H.8 line. Unknown: whether analysts cut in January. Packet: `AGENTS/TERRY/inbox/2026-12-14_from-REGINALD_bank-2027-estimates-no-card.md`.

## Also

- **Tonight's script:** `reports/2026-12-14_after-close/grade_settled.py` runs both the REG-38 re-pull (its W38 holds the six windows) and REG-39 window 1. The 12/11 script is not run again (RC08-5). MEMORY item 0 now names the 12/14 script for both (it still named the 12/11 one for REG-38; fixed in this commit).
- **KRE intraday:** $62.135 at 13:49 ET (vendor quote; opened $63.44), $2.13 above `REG-T-01`'s $60, outside PROME's $1.00 wake band. Not a close.
- Broken or refused: none. The State Street file redirected (301) once, then answered.

## For Will

Analysts have not cut their 2027 profit forecasts for regional banks during this sell-off: across KRE's 30 biggest holdings, forecasts were flat to slightly up over the last month, the same as at the big banks. The cuts that exist are at a few already-troubled names (Flagstar, Huntington, Western Alliance, Truist) and were made in October and November, before the fall. So the stock prices are moving without the analysts. That could mean the market is ahead of them, which we would see when banks report in mid-January, or that the fall is about something other than earnings; this check cannot yet tell which.

## COMPLETION — REGINALD — 2026-12-14 (follow-up task; resident, not closed out)
STATUS: ✅ DONE
CHANGED: AGENTS/REGINALD/reports/2026-12-14_bank-2027-estimates/ (2 CSVs), MEMORY.md (item 0 script pointer), this memo, TERRY packet
RESULT: No group-wide 2027 EPS cut in 30 days (KRE top 30: 1 down/21 flat/8 up; § 6: 0/7/1; large banks 0/7/1; control 5/5/5); 90-day cuts at FLG, HBAN, WAL, TFC dated Sep–Nov; no preferred or funding weakness observed (dated)
GAPS: One source (Yahoo), provider unstated, no second-source cross-check; AX is on a June fiscal year
WILL_NEEDS: None
FOLLOW-UP: Re-run the same pull after the Q4 releases (about 1/13 to 1/23/2027); 16:03 ET ring, then the 16:15 ET grade (DOCKET L1623)
