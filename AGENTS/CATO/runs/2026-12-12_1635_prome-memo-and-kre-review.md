# PROME's operator memo and KRE execution handoff — bounded review

## Assessment and scope

Will supplied PROME's KRE order instructions, session-watch handoffs and December 12 operator-perspective memo and asked CATO to analyze them. Recommendation: correct the evidence supporting the approved choice and describe actual monitoring coverage before relying on either. Preserve Will's approval; no replacement trade, rule change, automated monitor, owner repair or message is authorized by this review.

Inspected shared revision `0091e1d2d1c543967ef9081d7183067ee388e553`, clean on entry. Read the KRE card's terms, valuation and alternatives addenda; ruling WQ-900 F; KREW/QUBE watch packets and their shared memory; WQ-903 options and PAPER_BOOK_DESIGN relevant sections; CALIBRATION.tsv; WQ-904 proposal; selected queue/docket entries and root Git protocol. Read the alternatives script in full, last changed at `776434efe7`. Independently reproduced its final fill comparison with equivalent vectorized normal-CDF arithmetic, then varied one bound. Source quotes and broker positions were not independently re-fetched; no live execution, session-watch test, complete pricing-model validation or full-fleet audit. Prices below describe the supplied historical records, never current trading quotes.

## MF1 — material: the 75% fill claim models eligibility outside the approved range

`AGENTS/TERRY/research/2026-12-12_row900-alternatives/alternatives.py:94` admits order 2 when `paths < 61.99 * 1.01`, i.e. below $62.6099, instead of the approved ceiling $61.99. Line 81 repeats that mask. The final comparison also prices options at `hi = paths * 1.006` while checking range/colour on `paths`; these are not one observed eligible instant. A prior below-level close is tested with a cumulative history mask, not a complete execution mechanism. No full approval-void/exit-path implementation is established here.

Same seed, same 4,000 paths per scenario, same quote-cost and volatility assumptions:

| Scenario | Owner order 1 | Owner order 2 | Owner either | Only tighten order-2 close ceiling: order 2 | Only tighten ceiling: either |
|---|---:|---:|---:|---:|---:|
| Zero drift, 20% volatility | 49.30% | 46.45% | 76.00% | 21.55% | 64.05% |
| KREW-consistent drift, 20% volatility | 48.725% | 45.625% | 74.90% | 21.50% | 63.325% |

The owner-mask values reproduce the saved final output to its displayed rounding. The second pair is **a one-bound sensitivity, not corrected fill forecasts**: it leaves the high-price proxy, asynchronous eligibility checks and remaining model assumptions intact. The practical claim is that approximately 75% does not model the written terms faithfully; neither 75% nor the sensitivity should be represented as a calibrated likelihood of Will obtaining a broker fill.

Owner/action: TERRY should correct or withdraw the approximately 46%/75% figures, test the same-time range/colour/debit conditions and approved invalidation semantics, and state remaining approximation limits. PROME should correct its affected recommendation/brief mirrors and bring any materially changed recommendation to Will. No claim that the corrected choice must be rejected; Will's recorded approval remains his. Closure: owner result maps the model to the actual terms and replaces unsupported claims, or explicitly withdraws those figures.

Evidence: [reproduction](2026-12-12_1635_kre-fill-sensitivity.py), [output](2026-12-12_1635_kre-fill-sensitivity.txt). These are CATO checks, not TERRY repairs or independent acceptance of a repaired model.

## MF2 — material: a watch assignment is not demonstrated monitoring coverage

Both `AGENTS/{KREW,QUBE}/inbox/2026-12-12_from-PROME_approved-*-session-watch.md` request a live check at a Will-opened session and another if state changes while the window is open. Neither establishes an accepted checking interval, a running repeated check or an observed alert. PROME's quoted message acknowledges neither recipient had read its packet. The memory `memory/auto/user_opens_krew_and_qube_each_market_day.md` correctly says verify liveness before reliance. Will's actual words are only: “Normally I open KREW and QUBE each day market is open.”

Therefore “that closes the gap” and “your daily windows cover it” overstate the demonstrated result. An idle open window is not evidence of continuing price observations. The packets delegate underlying-price checks only; broker spread pricing, orders and cancellation remain Will's, and named-event voids remain dependent on other desks.

A Day limit order controls lifetime and price, not the underlying's colour or range. Cancelling after a change can race execution. SEC Investor.gov describes Day orders and requires confirming cancellation; it does not establish broker-specific conditional support. Sources: [order types](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14), [online investing](https://www.investor.gov/introduction-investing/getting-started/investing-your-own/online-investing), accessed December 12. No new order type presumed supported.

Owner/action: PROME and recipients should report what checking actually occurs and when it stops; TERRY should describe the residual order/cancellation limitation. Closure: usable, accepted coverage stated honestly, or explicit episodic/manual coverage. This does not propose unattended automation or a new permanent monitor.

## MF3 — material explanation mismatch: expiry payoff, managed exits and event odds

The $295/$255 gains are the $4 spread's theoretical expiry maxima at entry debits $1.05/$1.45, before costs. The approved F exit sells each unit when the bid reaches $2.50 and requires exit by January 14 at 15:00 ET. At exactly $2.50 proceeds, the profits at those entry caps are $145/$105, $250 together, before costs. A gap can produce a different exit, so these are target-level arithmetic, not guaranteed gains or absolute managed-profit ceilings. Label theoretical maxima separately from the planned realization. [OIC bear put spread](https://www.optionseducation.org/strategies/all-strategies/bear-put-spread), accessed December 12, supports the expiry-payoff distinction.

The card's approximately 33% means a January 15 close at/below $60.95 under a specified modeled distribution. It is not probability of profit under the actual entries, harvest and time stop, and not order 2's break-even event ($60.55 at its cap). The script's fair-value tables average terminal payoff, not the approved managed exit policy. A single probability at one threshold cannot alone determine a spread's expected payoff; the rest of the distribution matters. “Fair” here is conditional model valuation, not established investment edge.

Owner/action: TERRY/PROME should preserve those distinctions in the operator explanation. No full new valuation program required merely to disclose the limit. Small explicit arithmetic residue: the card twice calls $250 the same as the original two-unit choice; that choice is $210 at two $1.05 debits. $250 is the stated risk unit, not the same cost. Correct the comparison at next owner touch.

## MF4 — material: proposed learning conflates different questions

CALIBRATION.tsv currently has 21 records, 13 with graded_date and outcome populated. This is a record inspection, not verification of their events or a calibration verdict. CAL-0020 locks 45% for an eligible KRE spread being offered by December 31; it expressly grades the trigger, not trade profitability. The card's 33% expiry event is a different claim. The second order's fill estimate is explicitly unregistered. QQQ CAL-0018 and the old CoreWeave CAL-0010 already have outcomes; the current CoreWeave follow-through uses February options, while its trigger forecast resolves December 31. “First graded cards by mid-January” is therefore ambiguous and should name the exact claims/outcomes intended.

WQ-903 proposes an immediate paper entry without colour, range or cap conditions. That is a prospective comparison of entry policies, not proof that a stated 33% occurs 33% of the time. It changes several conditions together; it cannot isolate which caused a difference. Its honest usefulness is to preserve examples of what waiting saved/cost under specified paper-fill and exit conventions. It does not start a previously absent grading capability. Existing design explicitly has small-sample limits. Ten closed pairs are a local threshold, not evidence of statistical sufficiency or independence.

Owner/action: TERRY/PROME should state what each existing record measures and use it for that question. No reopening historical forecast report 1, no new parallel scorecard, and CATO's forecast pilot remains held. The 28/30 price-view statistic likewise comes from a bounded page/ledger inventory, not proof that 28 instruments have no useful research; WQ-904 already allows “no lean.”

## MF5 — unresolved approval wording: first eligible session versus repeated chances

WQ-900 F and card §8e say “first green session after a ... close under $61.99.” The later owner explanation interprets it as any qualifying session through December 31 and acknowledges a stricter reading. The identity that a green price below $61.99 follows a below-$61.99 prior close establishes a necessary condition; it does not settle what the operator meant by “first.” The repeated-session interpretation is not proven solely by arithmetic or a model written that way.

Owner/action: TERRY/PROME retain the ambiguity visibly and settle the intended opportunity window with Will if it affects an actual decision; do not silently expand authorization by interpretation. No CATO change to terms.

## MF6 — operator priorities and authority

PROME is right to foreground unproved estimates, stale position information and making a recommendation usable. A fresh relevant position confirmation is more directly useful than a broad new measurement system. However, graded odds are not a prerequisite to every useful, bounded idea: Will expressly said to surface promising ideas without proven edge and grade them later. A cash percentage from a dated account export does not establish unwanted inactivity or an objective to deploy cash.

The memo's “whether agents are unhappy” versus “whether they are right” tradeoff is an inference about Will's attention, not measured opportunity cost. His earlier question elicited a consequential discussion about option framing. No evidence establishes that abandoning it would have produced more useful research. “The one real improvement” also exceeds the inspected perimeter. “Most commits record decisions” measures neither time nor value; routing can be useful, and token cost can also become operator delay.

Agreement by two desks and no immediate money movement are insufficient grounds for delegating scoring-definition changes. They can change future signals, recommendations and obligations. Any actual delegation proposal should name the narrow decision class and consequences under existing authority; no generic grant recommended here.

The advice that Will must say “push” omits root CLAUDE's standing safe-push authority at closeout. An explicitly paused push would be different; no such instruction is supplied in this excerpt. Correct routine execution rather than create another permission request. The PJM, Gmail and weekly-audit priorities remain owner assertions; their underlying work was not audited here, and CATO neither waives the audit nor commissions catch-up work.

## Prior discussion and approval reconciliation

PROME's revised 23/26 count is owner-reported, not independently reproduced here. Earlier CATO inspection verified WQ-898's A → Will clarification → C sequence; neither first nor final recommendation agreement establishes quality. The extra counterargument card idea was withdrawn in Will's relayed PROME response; no replacement rule was authorized.

The December 11 uncertainty-proposal carry is superseded as to ruling status: WQ-896 A and WQ-898 C were approved and installation reported; final repaired implementation was not independently accepted by CATO. Starter trial B remains unapproved. WQ-900 F is now approved as recorded, with no order/fill evidenced by this review. Earlier findings retain their proposal/review scope; MF1–MF5 concern this later trade/memo episode. No unrelated approval resumed and no send performed.

## Delivery and checks

Stopping point: deliver the findings to Will and preserve the reproduction. Owner actions above are recommendations, not new assignments. CATO owes no implementation or continuing monitoring. No source model, card, owner packet, rule or queue edited. Follow-up should use changed owner evidence and the named counterexamples rather than repeat the whole review.

Validation: saved reproduction run with `.venv/bin/python` reproduced the original final comparison and the one-bound sensitivity above. All ten intended inputs were readable before check invocation. Weekday check passed on `PROME/DOCKET.tsv`, `PROME/GATES.tsv`, `PROME/WILL_QUEUE.md`, `AGENTS/CATO/CONTINUITY.md` and this report. Read-cap passed on the six actual startup paths: `AGENTS/CATO/AGENTS.md`, `AGENTS/CATO/CHARTER.md`, `AGENTS/CATO/CONTINUITY.md`, `CLAUDE.md`, `USER.md`, `AGENTS.md`. Orphan advisory clean; scoped whitespace check clean; shared staging empty. No missing optional CATO status/calendar/catalyst file was supplied. No ledger or memory-index condition triggered. No canonical price/threshold/forecast was replaced; sensitivity is explicitly not a new forecast, so no consumer replacement scan/send performed. Initial Git pull was sandbox-blocked on FETCH_HEAD, then the permitted escalated retry succeeded and reported current branch up to date. Publication receipt will be delivered in chat; no extra hash-only commit.
