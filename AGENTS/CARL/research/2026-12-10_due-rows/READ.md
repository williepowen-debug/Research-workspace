# CARL due-row read, Thursday 2026-12-10

**Session:** CARL, Claude Code, Opus 5.5, spawned by PROME prome-82 (brief `PROME/reports/2026-12-10_thursday-due-rows/BRIEF.md`). Rows: D:L1275 (CARL wake, re-dated to 12/10 for CPI, Z.1 and claims), D:L861 (CRL-32 DFA cohort read), CARL docket rows dated 12/09 and 12/10.
**Primary pull:** BLS public data API v1 (api.bls.gov), 25 CPI series, 2026-12-10 09:05 ET, generic browser client name, no identity; raw file `bls_api_cpi_2026-12-10.json` beside this note (sha256 35f82b124f74714bd6539c1720b2ad78bb4cd6273a69aa63d746fdb6c2caa515). All percentages below are CARL arithmetic on the published index levels, not BLS's rounded release figures (www.bls.gov is a stopped site).

## 1. November CPI: the five things that matter for households

| Series | Nov 2026 index | m/m | y/y | Note |
|---|---|---|---|---|
| All items SA | 337.196 | −0.083% | | Oct +0.350% |
| All items NSA | 336.040 | | +3.677% | vs Nov-2025 324.122 |
| Core SA | 340.732 | +0.245% | | Oct +0.296%; 3-month annualized 3.56% |
| Core NSA | 339.968 | | +2.888% | |
| Gasoline SA | 347.809 | −8.584% | | Oct +1.038% |
| Energy SA | 324.690 | −4.558% | | |
| Food at home SA | 324.625 | +0.648% | +3.06% (NSA) | Oct +0.443%; NSA m/m only +0.215% |
| Food NSA (CRL-10 instrument) | 353.273 | +0.259% | **+3.381%** | bar >4.0% |
| Beef and veal NSA | 518.821 | +0.624% | +3.298% | Oct +0.585%; July peak 522.219 |
| Shelter SA | 434.992 | +0.408% | | rent +0.217%, OER +0.260% |
| Services less energy SA | 451.759 | +0.336% | | |
| Core goods SA | 168.439 | −0.114% | +0.70% | used cars −1.567% |
| Medical care SA | 595.470 | −0.034% | +1.62% (NSA) | hospital services NSA y/y +5.66% |
| CPI-W SA | 330.057 | −0.272% | +3.617% (NSA) | wage-earner basket |

Every figure WALTER (SIG-W-20261210-003) and PROME (brief) quoted matches the index levels to the third decimal.

1. **The relief was fuel, and it was larger for wage earners.** CPI-W fell 0.27% on the month against 0.08% for CPI-U, because gasoline weighs more in the wage-earner basket. Pump prices kept falling into December (EIA regular $3.464 w/e 12/07 against a November weekly average of $3.820), so a second negative or flat headline month is the likely December print.
2. **The squeeze rotated to food and rent, it did not end.** Food at home +0.65% SA (second month at or above FERT's +0.4% transmission line; FERT owns that read and the two-print test, not graded here) and shelter +0.41%. ⚠️ Seasonal adjustment flatters food at home: unadjusted it rose 0.22%. FERT's packet (2026-12-10 09:07 ET, KB-FERT-178, commit 210c762d2c) agrees to the third decimal and adds the groups: produce +1.45, other food at home +0.95, cereals and bakery +0.50 (October 0.0), meats +0.35 (beef +1.37 SA, eggs −1.33), dairy −0.67; broad, not shown to be fertilizer; FERT's ruled November–January window stays OPEN and goes back to Will. Beef rose a second month (+0.58% October, +0.62% November NSA): **the first two-month beef price sign** under the D:L797 successor watch, still 0.65% under the July peak, and not attributable to screwworm on this data.
3. **Real hourly pay is negative for a third month.** Average hourly earnings +2.97% y/y November (38.10 vs 37.00, FRED CES0500000003) against CPI-U +3.68% ⇒ about −0.68% real; on CPI-W, the BLS real-earnings basis, about −0.62%. LABOR's 12/05 interpolation is replaced by the actual November figure (KB-CARL-673 asked for exactly this).
4. **Goods pipeline did not reach the shelf in November.** Core goods −0.11% SA with used cars −1.57%, while October import prices ex-fuel had risen +0.80% (KB-624). Counterevidence for combo:goods-price-pipeline this month; one month.
5. **CRL-10 (food CPI y/y >4.0% in Q4 2026): the November cell is 3.381%, not over the bar.** The only remaining cell, December, needs the food index at 357.547, a +1.21% NSA move in one month (2015-24 December mean +0.185%). CRL-10 stays at 1%; it resolves on the December print (mid-January, CONDITIONAL on federal funding). Not graded early.

**Rates and households:** the Fed raised 25bp to 4.00-4.25% on 12/9, 12-0, 2027 median 4.625 (HENRY read at federalreserve.gov, SIG-W-20261209-007). Card APRs reprice off prime, so revolving balances cost about 25bp more from this month. V12 un-fire count stays 0 of 2 (a hike is not an easing signal); V12 holds 5. HENRY owns the rates read and HEN-66.

**Forward view (unscored, Will 2026-11-19):** December CPI (mid-January if federal releases run) most likely shows headline flat to negative again on gasoline (about 70%), core 0.2-0.3%, so real hourly pay narrows toward zero in December but stays negative on a 12-month basis. The meaningful alternative (about 30%): core at or above 0.3% with shelter at or above 0.4% again, which together with the 12/9 hike would mean the household relief is only the fuel line. What would change this view: a December core print over 0.3%, a third month of food at home at or above +0.4% SA, or the pump price back above $3.60 by late December. No prediction registered: the material resolvable call (CRL-10) already exists.

## 2. Weekly claims (docket row, kill leg 1)

FRED ICSA (mirror of DOL; the DOL site itself refused this box, see §6): initial 193,000 w/e 12/05 (181,000 w/e 11/28); continuing (FRED CCSA) 1,661,000 w/e 11/28 (1,712,000 w/e 11/21). Initial claims have been under 220K every week since at least w/e 9/19 (12 weeks read). The full-thesis kill's leg 1 stays met, as it has been since summer (THESIS: leg 1 filters nothing, leg 2 is the whole kill); leg 2 (Page 14 card flow, two quarterly declines totalling ≥100bp) NOT FIRED. V6 holds 4. LABOR owns the data. Row rolled to 12/17 (CONDITIONAL on federal funding).

## 3. RED S49b premium-cohort discriminators (pre-registered 2026-10-01, docket row re-dated three times): GRADED

The rule (verbatim in the docket row): the premium leg counts as "converging downward" ONLY IF all three legs hold; any leg failing leaves the premium leg UNRESOLVED or reads as the K holding; never "converging" by default.

Leg 1 needs AXP billed-business growth to decelerate QoQ AND its net write-off rate to rise QoQ, alongside COF/SYF card NCO rising.

| Issuer | Q2 2026 | Q3 2026 | QoQ | Source |
|---|---|---|---|---|
| AXP billed business y/y | +9% ($455.8B) | +8% ($454.0B) | decelerated | KB-352 (Q2 release), KB-545 (Q3 8-K Ex.99.1) |
| AXP net write-off rate | 2.0% | 1.8% | **fell** | same |
| SYF NCO | 5.43% | 4.79% | **fell** | KB-537 (8-K) |
| COF domestic card NCO | 4.71% | 3.98% | **fell** | KB-537 (8-K) |

**Leg 1 FAILS** (write-offs fell at all three, not rose). Legs 2 and 3 (premium-retail comps; premium basket vs IGV) were not compiled and cannot change the verdict, since all three are required. **Verdict: the premium cohort is NOT converging downward on the pre-registered test.** It is not the strict "K holding" signature either (that needs COF/SYF rising while AXP is flat); all card books improved together in Q3. Narrative leg only: no CRL row, no score. Docket row pruned. ⚠️ AXP Q2 figures are from the company's 7/24 release as logged in KB-352, not re-read today.

## 4. Meritage Hospitality (Wendy's franchisee, Chapter 11, W.D. Mich., filed 2026-09-17)

Secondary sources only (NRN, QSR Magazine, Restaurant Business via web search 12/10; docket not read): court-allowed closures 20-60 through 11/13 as a cash-collateral condition; 33 closed by mid-October; latest undated report "at least 41"; Wendy's seeks to buy up to 163 of the 314 stores. First realized franchise-failure count: about 41 stores (about 13% of the system), secondary. combo:franchisee-failures, logged; moves nothing. Docket row pruned (context only, no threshold).

## 5. DOC-P10 and the DOC CPI-day refresh

DOC grades DOC-P10 on its own letter; CARL does not edit the DOC ledger. Measurement in hand since 11/25: real PCE health-care services +1.3% annualized Q3 (second estimate) vs total services +3.9%. November medical care CPI −0.03% m/m SA, +1.62% y/y NSA; hospital services +5.66% y/y NSA. The 12/10 row is folded into the 12/31 sub-desk cluster row (M73: a dossier desk cannot execute a dated obligation by itself).

## 6. Not done here

- **D:L861 Z.1 / DFA Q3 (12:00 ET today): PENDING.** Not released when this session closed; per the brief the session does not wait. Docket row kept at 12/10 12:00 ET with the frozen Q2 baseline (bottom-40 $25,799 +1.13% y/y; top-20 $346,261 +3.04% y/y).
- **New stop:** www.dol.gov returned an Akamai "Access Denied" page (HTTP 403) to the browser-style client name on the first request, `ui/data.pdf`, 2026-12-10 09:06 ET. Under root Blocked sites this is a stop for good: never contact again. Claims read via FRED.
