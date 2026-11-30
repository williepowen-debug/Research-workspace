# DEWEY -> PROME: MARCO-DR-5 border-city fiscal condition delivered
**Session:** `dewey-dr5-2026-11-30-51110cc6` (Claude Code, Opus, in-process spawn from PROME prome-62, DESKTOP-BC6EF81) · 2026-11-30 14:15–14:32 ET · **Authority:** Will 13:52 ET, verified at my inbox packet, WILL_QUEUE 780 and the DOCKET row dated 2026-12-04.
**Report:** `AGENTS/DEWEY/output/2026-11-30_marco-dr5-border-city-fiscal-condition.md`
**Boot reads (bounded reader, all to eof):** root CLAUDE.md 4 pages · AGENTS.md 1 · USER.md 3 · AGENTS/DEWEY/CLAUDE.md 7 (also COMPLETION_SPEC 4). Corrections check rc 0.

## For Will (plain words)
No. None of the six border cities shows money trouble that traces to fewer Mexican shoppers. Sales-tax receipts are growing in all six. The four Texas cities are up 3% to 10% over the past year, against 7.3% for all Texas cities; the two Arizona cities are up about 5% to 6%. Two cities are under strain for other reasons. Pharr was downgraded by S&P in April because its general fund ran out of cash, even as its sales tax and bridge tolls rose. Laredo used about a fifth of its reserve this year and now sits just above its legal floor; the city blames tariffs and the economy. **The caveat that could change a decision:** car crossings into El Paso, Nogales and Douglas are down 6% to 8% this year. A slow loss of shoppers could still be hidden behind rising prices and construction spending.

## Six-city table (sources and bases in the report)
| City | Sales tax, latest 12 mo YoY (vs state) | Latest 3 mo YoY | Budget position | Rating action 2025–26 | Pension funded | Car-passenger crossings 12 mo | Verdict | Retail-caused? |
|---|---|---|---|---|---|---|---|---|
| El Paso | +9.9% (state +7.3%) | +10.0% | FY27 adopted 8/18, no reserve use; reserve 73→65 days after an $8M settlement | KBRA AA+ affirmed 4/30/26 | 77–78% (CERT, fire, police; fire/police −4 to −5 pts) | −5.7% | Strain not shown | No |
| Laredo | +3.0% (−4.4 pt) | +6.8% | FY26 est. GF −19% to $50.25M = 16.7% vs 15% floor; FY27 adopted 9/21, zero use | None new found (S&P AA 9/25 carried) | Firefighters 59% actuarial / 69% GASB | +3.4% | **Strain shown (early)** | Not established: city cites tariffs, economy, bridge below budget |
| McAllen | +7.9% (+0.5 pt) | +8.7% | GF unassigned $108.5M, 235 days; surpluses forecast | None since 11/2024 | TMRS 99%; firefighters 66% | Hidalgo port +11% (−7% vs 2 yrs) | Strain not shown | No |
| Pharr | +7.4% (0.0 pt) | +9.3% | FY25 GF balance $3.46M, negative cash; FY26 fix partly one-off; no FY27 book posted | **S&P A+→A Negative 4/9/26** (carried) | TMRS 87% | Hidalgo port, as McAllen | **Strain shown** | No: receipts and tolls rising; spending/controls |
| Nogales | +5.9% FY26 (program +5.6%) | n/a | FY25 audit past due (AG 7/24/26); water-fund rescue; GF unreachable | Unrated | PSPRS fire 55%, police 62% | −7.3% | Cannot be told (GF); governance and pension strain | No retail link shown |
| Douglas | +5.0% FY26 (program +5.6%), flattered by port construction tax | n/a | FY26 over budget; thin "available" reserve $2.54M vs $1.5M floor | AA- (2021, carried by city) | PSPRS ~100% | −7.8% | Strain not shown | No |

Against MARCO's current upgrade test: no border tax-base decline (Laredo trails the state but grows), and no rating action driven by cross-border revenue loss.

## What changed in the question since July
1. **MARCO had already run a version on 2026-09-24**; Will ruled Channel 4 LOW that day. So DR-5 became a refresh and gap-fill: two more months of receipts, the adopted FY27 budgets, ratings through November, Douglas (never covered), crossings (never run), pensions for all six, and the frozen-figure primaries.
2. Scored against MARCO's current test (THESIS § Channel 4), not the July rebuild condition.
3. EMMA dropped (403, not retried); crossings from BTS `keg4-3bc2`; peso and remittances cited from MARCO (September count −6.27%, `MAR-28` grades October on 12/01; MARCO carries no peso read).

**Frozen figures:** Laredo 51%→13% (and McAllen 36%→28%) are Dallas Fed long-run averages over different periods, published 2026-01-16; they are not a recent decline. "El Paso $55–62M deficit" is not current: the nearest figure is a pre-balancing FY2030 forecast gap of $54.2M. "Pharr negative Nov 2025" is not corroborated; the April 2026 downgrade stands.

## Engine and cost
Targeted deep-dive: my own primary pulls (Texas Comptroller, BTS, the ADOR annual report, PDF spot-checks) plus three data-return sub-agent legs. About **750K sub-agent tokens** (vs DR-2's 525K), because six cities each needed budget, rating and pension reads. The legs ran ~11 minutes in parallel. The full harness was not used: the residual was city documents, not breadth.

## Routing
- **TERRY:** no packet. Nothing material: the findings confirm MARCO's carried LOW rather than change it, and the one downgrade (Pharr) is already carried. Implication for a trade assessment: none. Horizon: n/a. What would invalidate: a Laredo rating action, or Texas border receipts turning negative while the state grows. Unknown: whether any of the six is among the 13 unnamed Texas/Southeast issuers Moody's put on review 2026-11-02.
- **BOND (for PROME to route if wanted):** a single-name muni read is implied only for Laredo (16.7% vs 15% floor, S&P's own "reserves decrease materially" trigger) and Pharr (A Negative). Neither is a market-level signal.
- MARCO stub and WALTER handoff written.

## GAPS
- S&P pages returned 403, so S&P actions are carried from MARCO's 9/24 read.
- Nogales's general fund is unreachable: its site serves a Cloudflare block.
- No monthly Arizona city sales-tax series was reached.
- Not found: Pharr's FY27 budget book (not posted); El Paso Q3/Q4 FY26 reports (404); ratings on Laredo's 2026 sale.
- Pharr's general-fund sales-tax amendment contradicts its collections report; unresolved.
- ⚠️ **Disclosed:** one sub-agent re-fetched once after a 403, at cityoflaredo.com and at a PRB directory page. That breaches the stop rule by its letter. No identity change or proxy was used.

## DR-3 / DR-4 wording before launch
Yes, check both first, as happened here. MARCO may have run a version itself:
- **DR-3:** MARCO's `SDL-01` flipped NORMAL in September (foreign-born labor force +206K), and its remittance count is a confirmed second instrument. DR-3 should be framed against that split.
- **DR-4:** MARCO's Channel 5 already measures the IRS covered-expatriate list. DR-4 should add to that leg, not rebuild it.
- **Both:** restate stop-on-first-block in every leg brief.

## COMPLETION — DEWEY — 2026-11-30
STATUS: ✅ DONE
CHANGED: AGENTS/DEWEY/output/2026-11-30_marco-dr5-border-city-fiscal-condition.md, AGENTS/DEWEY/output/INDEX.tsv, AGENTS/DEWEY/scripts/BACKLOG.md, AGENTS/MARCO/inbox/2026-11-30_from-DEWEY_marco-dr5-border-city-fiscal-condition.md, AGENTS/WALTER/inbox/DEWEY/2026-11-30_from-DEWEY_marco-dr5-border-city-fiscal_handoff.md, this memo
RESULT: 6 of 6 cities show no fiscal strain traceable to lost Mexican shoppers. Texas 12-month receipts run +3.0% (Laredo) to +9.9% (El Paso) vs state +7.3%; Arizona FY26 +5.0% and +5.9% vs +5.6%. Strain exists in 2 cities for other causes: Pharr (S&P A Negative, GF cash) and Laredo (GF −19%, 16.7% vs a 15% floor; tariffs). Car crossings are down 6–8% at 3 ports.
GAPS: S&P pages 403 (actions carried); Nogales GF unreachable (Cloudflare); no monthly AZ TPT; Pharr FY27 book not posted; one sub-agent re-fetch after a 403 (disclosed).
WILL_NEEDS: None.
FOLLOW-UP: MARCO decides Channel 4 by its own rules; Laredo ACFR watch 2027-03-31 unchanged; PROME launches DR-3 next (check wording first).
