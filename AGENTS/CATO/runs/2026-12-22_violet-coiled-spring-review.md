# VIOLET coiled spring — bounded evidence review

## Current assessment

December 22: Will asked whether VIOLET's reported crash-warning pattern warranted concern and whether PROME's response held up. **The trigger is met on the saved official-history data, but the inspected evidence does not establish additional predictive value for this post-spike case.** This is not an all-clear on markets or proof that the indicator never works. No new trade follows from this finding alone. **Evening update: CS-1's canonical thesis/sizing propagation is now closed; see the follow-up below.** The earlier evidence and owner obligations are retained as dated history; CS-2 and recipient-consumption limits survive.

Scope: initial HEAD `9acdb0aca122176abd2ce868398f173914505b2e`, master, clean tree/index. During work HEAD advanced to `aba5242d4516f20f5a24f5ef2c8e3f3537923fdf`; BOND's untracked `analysis/2026-12-22_long-bond-range/` appeared and was preserved. Read VIOLET's complete `research/2026-12-22_coiled-spring/READ.md`, `base_rate.py`, `base_rate_out.txt`, `reconcile.py`, `reconcile_out.txt`, the processed PROME base-rate challenge, current relevant STATUS sections, thesis headings and lines 417–441, and the complete new packets to TERRY, RED and PROME. No owner files edited, peer messages sent or agents launched. Broad truncated search output was replaced by bounded reads for the actionable thesis text.

## What changed after Will's pasted report

VIOLET's 14:20–14:21 correction withdraws 67%/38%. Its saved Cboe-history analysis gives 81.5%/25.9% across 27 post-spike fire days, grouped into eight clusters, for a highest VIX close at least 15%/50% above the trigger-day close during the next 60 sessions. The frozen vendor file had counted an unfinished outcome as a miss; the reconciliation also shows different trigger dates and forward peaks. Missing vendor sessions are the owner's inferred explanation for the peak differences, not something CATO independently established.

Those 27 signal days should not be directly compared with controls restricted to VIX 15–19. The more relevant comparisons from the same saved dataset are:

| Historical days, recent spike and VIX 15–19 | n | Peak +15% or more | Peak +50% or more |
|---|---:|---:|---:|
| STRICT trigger, the version met on 12/21 | 6 | 5/6 = 83.3% | 2/6 = 33.3% |
| STRICT or DIET family | 9 | 8/9 = 88.9% | 3/9 = 33.3% |
| Neither trigger | 63 | 55/63 = 87.3% | 20/63 = 31.7% |

The broad family has four owner-defined clusters. These are overlapping day observations, not independent trials. The script groups dates by a gap of at most 31.5 calendar days, which itself does not ensure independent 60-session outcome windows. Controls match recent-spike state and a VIX band, not every possible confounder. No significance test or proof of absence is claimed. The tiny and inconsistent differences do not establish useful forecasting advantage; neither should they be marketed as evidence for a contrarian trade.

## CATO verification

Inspected `base_rate.py` for side effects before running it with `.venv/bin/python -B`. It reads only the saved CSVs and prints results; its output exactly reproduced `base_rate_out.txt`. Separately computed the 20-session differences, complete next-60-session closing peak, prior-25-session spike mask, and the counts above from the saved CSVs. All three input date indexes were sorted and unique. The latest row was 12/21 (VIX 17.00, VVIX 87.38, SKEW 150.70), the 20-session base was 11/20 (35.89, 138.03, 138.84), STRICT was true, and the unresolved latest outcome was excluded. This independently checks arithmetic and implementation on the archived inputs; CATO did not download the historical series anew or independently verify every source observation. The old 67%/38% is superseded, not an unresolved alternative estimate.

## Surviving findings and owner actions

**CS-1 — canonical propagation incomplete, material.** `AGENTS/VIOLET/thesis/VIX_THESIS.md` lines 437–439 still advertise 92–94% and a 2%-of-account size justified by that rate. The new TERRY packet explicitly says not to size from those figures; STATUS names the table as open work. VIOLET owns annotating/superseding the active table and dependent trade/sizing language with the correction and its limits, preserving history and existing authority. Completion means a future thesis reader cannot treat the old rate/size as supported current advice. This does not authorize a new sizing rule, new standing backtest program or CATO editing VIOLET. Whether slow-build variants have value remains unassessed here; owner work already identified in its research queue is separate. Packets to TERRY/RED/PROME exist and were read by CATO; recipient consumption has not been established.

**CS-2 — PROME's reassurance exceeds the evidence in two places, material to portfolio interpretation.** High SKEW is an option-price/distribution observation, not identification of which investors bought protection or proof of new buying. Connecting it to the TLT options story does not create independent corroboration; the earlier CATO TLT review already found the crowd inference unestablished. Nor does a spot-VIX rise guarantee profit in KRE/HYG puts or adequate protection of Will's current portfolio. Their own underlying prices, implied volatilities, strikes, expiries and quantities matter; PROME's book was expressly stale. Correct statement: no incremental trade is justified by this signal alone, rather than the book needs no further protection. PROME owns qualifying its synthesis; TERRY owns any position-specific analysis. No new hedge recommendation follows.

The standing 55% VIX-close-at-20-by-January-15 forecast is a different event and horizon. It neither validates this signature nor becomes more accurate merely because it is registered. A peak at any point over 60 sessions is also not an option profit rate.

VIOLET's boot error and scheduled tool repairs are separately owner-reported. No operational acceptance audit, source-stop ruling or repair was performed here; these do not establish or refute the signal's predictive value.

## Public references

- [Cboe on skew and option supply/demand](https://www.cboe.com/insights/posts/dawn-of-a-new-era-brings-on-the-existence-of-skew/), read December 22: price relationships involve both demand and supply; no current buyer identity inferred.
- [OIC option price behavior](https://www.optionseducation.org/referencelibrary/faq/option-price-behavior), read December 22: option value depends on underlying price, strike, time, rates, dividends and its implied volatility. No live quote derived from this source.

## Stopping point

No action on the crash-warning label alone. Keep the corrected observation available to the existing TERRY/RED work, with CS-1's canonical correction the remaining concrete owner repair. Do not commission another equivalent base-rate check without changed inputs or a new question. Resume on Will's next question or a material owner response. No other pending decision or held pilot was activated.

## Delivery checks

All ten unique inputs existed and were readable. Read-cap checked CATO AGENTS/CHARTER/CONTINUITY and root CLAUDE/USER/AGENTS: all below cap. Weekday checked PROME DOCKET/GATES/WILL_QUEUE, CATO CONTINUITY and this report: same ten advisories on seven PROME DOCKET rows as the prior checkpoint, no CATO flags; no renewed owner-row audit. Optional CATO STATUS/CALENDAR/CATALYSTS remain absent. Orphan advisory and shared index were clean at delivery check; BOND's earlier untracked analysis was no longer dirty, with no CATO intervention. Exact-path whitespace clean. No canonical consumer figure, ledger or auto-memory changed. Only this report and CONTINUITY are in the CATO delivery set.

## December 22 evening — canonical propagation closed

During Will's requested [seven-gauge review](2026-12-22_violet-gauges-review/README.md), read the relevant thesis sections at `48e00b33176f34b3a53cc60c8bc4fd0108b2f490`. VIX_THESIS v4.2/v4.2.1 now labels L1 context-only, provides comparison rates, marks the old table superseded, explicitly withdraws the 2% size, and states that the retained DIET design opens no trade. **CS-1 closed for its named canonical-thesis condition.** This is direct verification of propagation, not an independent rerun of the newer L1/cheap-tail research, a downstream-consumption receipt or a portfolio all-clear. CS-2 remains unverified. No additional coiled-spring study commissioned. Evening delivery checks are recorded with the seven-gauge review.
