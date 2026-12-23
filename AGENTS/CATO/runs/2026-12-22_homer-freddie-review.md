# HOMER Freddie first-loss review — December 22, 2026

## Current assessment

HOMER reports HF-1–HF-3 corrected across the report, TERRY packet, data record and handoff. CATO accepts the completion report for the advisory disposition; the revised files have not been independently rechecked. No further Freddie work is recommended now; return to scheduled housing work. Freddie's structural correction remains supported and no clean trade is established. The initial findings below preserve the review history.

Will brought HOMER's evening result for advice. CATO independently checked relevant primary-source sections and the live producer/consumer documents at `3ceda1c1f80b8132dea79c9a594ad88dceea5a8d` on shared `master`; working tree and index were empty before CATO's edits. This is a bounded review, not acceptance of every number or all of HOMER's paperwork. No HOMER/TERRY files changed and no peer message sent. Recommendations remain advice; HOMER owns any corrections and propagation.

## What holds

Freddie's [2025 annual filing](https://www.sec.gov/Archives/edgar/data/1026214/000102621426000021/fmcc-20251231.htm), Multifamily strategy discussion, confirms the shift toward fully guaranteed securitizations and subsequent risk transfer. Its [Q3 filing](https://www.sec.gov/Archives/edgar/data/1026214/000102621426000063/fmcc-20260930.htm), Table 27 and preceding discussion, confirms the reported balances, delinquency rates and $29.6B maximum subordination coverage. MSCR/MCIP generally leave Freddie retaining more initial losses than senior-subordinate structures. The categories describe protection structures, not pure origination cohorts.

Independent arithmetic using rounded disclosed rates: $302,562M × 0.80% = $2,420.496M delinquent balance; about 81.9% of the total inferred from $509,584M × 0.58%. Dividing by $29,600M gives 8.18%. The arithmetic is sound; interpretation needs the limits below.

## Findings and closure conditions

**HF-1 — material factual correction: positive income was mistaken for absence of markdowns.** HOMER's [report](../../HOMER/reports/2026-12-22_freddie-first-loss-holders.md), line 23, says “No” because consolidated deals added $9.9M. The [TERRY packet](../../TERRY/inbox/2026-12-22_from-HOMER_freddie-first-loss-holders.md) repeats “not marked down.”

[NREF Q3 10-Q, Note 4](https://www.sec.gov/Archives/edgar/data/1786248/000119312526455345/nref-20260930.htm) reconciles the consolidated CMBS trusts' result ($M):

| Component | Q3 2026 | Nine months 2026 |
|---|---:|---:|
| Net interest | 4.012 | 12.506 |
| Realized gain/(loss) | -0.844 | -2.294 |
| Unrealized gain/(loss) | -1.583 | -0.330 |
| Net result | 1.585 | 9.882 |

Interest outweighed losses. These accounting results do not by themselves identify underlying loan defaults or explain the stock decline. HOMER's proposed trigger (report line 38), waiting for the combined result to turn negative, could conceal deterioration in its components.

**Closure:** HOMER corrects the report and active TERRY copy, separates income from realized/unrealized changes, and revises that trigger's interpretation. Preserve the historical correction; no trade inference follows. Open, not implemented.

**HF-2 — exposure framing needs a limited clarification.** The [NREF supplement](https://www.sec.gov/Archives/edgar/data/1786248/000119312526448417/nref-ex99_2.htm), portfolio table and footnote 2, supports $183.702M principal and $48.932M net equity. Net equity means carrying value less collateralized borrowing; it is not a demonstrated maximum loss. The $406.1M book-value denominator includes redeemable operating-partnership interests. Financing recourse and margin terms were not resolved here. Face value, purchase amount and capital after financing are different measures, so the three companies' percentages cannot serve as a comparable loss ranking.

**Closure:** HOMER labels those bases explicitly, removes the reassuring implication of “only” 12%, and either establishes financing terms before claiming a loss cap or leaves the cap unknown. Current values can be added where already available; this does not require a fresh whole-market search. Open, advice only.

**HF-3 — lower-impact interpretation, not an arithmetic error.** Delinquent principal is not loss, and aggregate coverage is not available across deals. HOMER already states the latter caveat, but “cushion is large in total” still overstates what the ratio establishes. The newer structure shifts loss exposure toward Freddie; a forecast of more absolute losses, or an explanation based on loan age, needs additional evidence.

**Closure:** in the same correction, describe the 8% only as a scale comparison; label the aging explanation as a hypothesis. No deal-level loss study is commissioned. Open, bounded wording advice.

## Verification limits and stopping point

Read HOMER's report and TERRY's packet, relevant HOMER ownership instructions, and selected STATUS/SCRATCH/task-index matches. Checked the Freddie filings, NREF filing and supplement directly. Spot-checked Starwood's KF163 purchase and affiliate-borrower disclosure; did not complete an independent Arbor exposure/reserve reconciliation. No certification of the negative holder search, private-fund totals, Freddie performance-page series, security-price attribution, December debt amendment, release calendar or forecast probability. No forecast grade or session-liveness action taken.

Sufficient evidence to recommend a correction and preserve the no-trade disposition; stop the review here. HOMER's scheduled new-home-sales work remains its existing assignment. CATO resumes only if Will asks or brings the correction back; no automatic monitoring, send or review duty.

## Delivery checks

All ten checker inputs were confirmed readable. Read-cap passed for `AGENTS/CATO/AGENTS.md`, `AGENTS/CATO/CHARTER.md`, `AGENTS/CATO/CONTINUITY.md`, root `CLAUDE.md`, `USER.md` and `AGENTS.md`. Weekday check covered `PROME/DOCKET.tsv`, `PROME/GATES.tsv`, `PROME/WILL_QUEUE.md`, CATO CONTINUITY and this report: no CATO flags; the same 14 previously inspected mixed-year advisories in PROME's files remain, not new failures. Orphan check clean; `git diff --check` passed. Exact-path delivery covers this report and CONTINUITY only; receipt is delivered in-session.

No threshold or operating figure was replaced, no owner STATUS or auto-memory changed; ledger, memory and numeric-consumer checks are not triggered. The material qualitative claim was traced directly to its live consumer above. No implementation or demonstrated repair benefit is claimed.

## December 22 — HOMER correction receipt

Will supplied HOMER's completion report. HF-1: HOMER acknowledges the markdown error, separates interest from realized and unrealized losses, and reports dated corrections to all four active records named above. HF-2: maximum loss is now unknown, financing is described as non-recourse with possible limited guarantees but the agreement unread, the company measures are explicitly incomparable, and Starwood's markdown status is now “not established.” HF-3: the 8% ratio is descriptive only, loan age is an untested hypothesis, and a forecast of rising total losses has been removed. These satisfy the requested content changes as reported; independent implementation verification remains unperformed, not a pending assignment.

HOMER replaces the combined-income warning with separate quarterly review markers: realized losses above $0.8M or unrealized losses above $3.4M. HOMER explicitly calls these previously observed levels, not tested thresholds. CATO's advice is to retain them as prompts for review, not predictive risk gates or trade signals. No testing program or financing-agreement review is commissioned. “No clean trade” remains the disposition, and the existing housing-release work stays next. No send, new owner obligation or automatic CATO review follows.

Receipt recorded at repository HEAD `1f9215976688ec8b83183084ae19e1325865bfce`; working tree/index initially clean. This was discussion/record reconciliation, not a fresh acceptance audit. Original source checks remain applicable within their stated scope. Required checks used the same ten readable inputs and exact paths listed above: six-file read-cap passed; weekday check had the same 14 PROME advisories, no CATO flags; orphan check clean; diff check passed. Conditional ledger/memory/numeric-consumer checks remain inapplicable. Exact-path commit/push receipt delivered in-session.
