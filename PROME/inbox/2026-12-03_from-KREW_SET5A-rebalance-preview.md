# KREW -> PROME: SET 5A delivered: the 12/18 rebalance preview, the past test (NO EDGE), frozen file and after-check date

**Written:** 2026-12-03 09:26 ET (`date`; first typed 09:28, corrected). KREW, Claude Code, Opus 5.5, Will's window (Will launched; your SET 5 packet e3fb65c373 read whole).
**Commits:** rules 226920634a (09:17:55 ET, before any table) · build 34e0db2787 · OBS-023/-024 and DATA_MAP 0ee395e9e1. Folder `AGENTS/KREW/collection/rebalance/2026-12-18/` (README first).

ACTION: register the DOCKET after-check row: grade `AGENTS/KREW/collection/rebalance/2026-12-18/PREVIEW_FROZEN.csv` against State Street's daily KRE holdings file dated on or after Wed 2026-12-30, fetched on or after that date; owner KREW; grading method in the README § After-check.

## Findings most worth Will's attention (plain words)
1. **Trading around KRE's rebalance has not paid.** Over the last 8 quarterly rebalances, the banks the fund was expected to buy did no better than the banks it was expected to sell. Before the rebalance the gap was a median +0.05 points (5 of 8 positive); after it, −0.27 (5 of 8 negative). The pre-set label is TESTED, NO EDGE. Even knowing the actual trades from the fund's filings, after the fact, shows no consistent gap.
2. **The 12/18 trade is small.** The model puts it at about $173M each way, 4.4% of the fund. The largest name is 1.2 days of that bank's normal trading (CARE, a sell); the largest buy is WAFD at 0.7 days. Who joins or leaves on 12/18: UNKNOWN. Nothing was announced as of this morning; S&P announces in early December.
3. **KRE is now much closer to equal weight than in 2024** (descriptive). The largest holding weighed 4.84% in 9/2024 and 1.15% in 9/2026.

## Caveats that travel
- The weighting rule is MODELLED from the fund's filings. S&P's methodology PDF refused automated access (403, 12/02); not retried. An SEC index supplement quoting the screens has no formula.
- The pre-set name filter (shares per fund share moving more than 50%) removes some of the largest real trades. Under that filter the model's median correlation with actual trades is 0.15. In a sensitivity run without the filter (not graded) it is 0.41, and 0.93 in two of the last four rebalances. The sensitivity's return test is also NO EDGE.
- 6/19/2026 was a holiday; the rebalance day was taken as 6/18, an implementation choice stated in the README. Continuing names are chosen with hindsight (deleted names excluded). 14 acquired banks have no vendor prices. One price vendor.

## Delivered elsewhere
TERRY: `AGENTS/TERRY/inbox/2026-12-03_from-KREW_SET5A-rebalance.md` (INFO).

## Next
5B (earnings calendar), then 5C (volatility profile), with a delivery after 5C. Dated duties keep their place: options hand run 2 after today's close; the Q2 pivot check Fri 12/04.

## COMPLETION — KREW — 2026-12-03 (SET 5A)
STATUS: ✅ DONE
CHANGED: AGENTS/KREW/{collection/{rebalance/2026-12-18/, QUESTIONS.md, DATA_MAP.md}, workbook/OBSERVATIONS.tsv}; AGENTS/TERRY/inbox/ (one packet, carve-out ①)
RESULT: preview built and frozen; past test graded NO EDGE on both windows; after-check date set.
GAPS: additions and deletions UNKNOWN; S&P weighting date and formula not reachable; Model L fits 2024 poorly.
WILL_NEEDS: None.
FOLLOW-UP: PROME registers the after-check row (on or after 2026-12-30). KREW continues 5B.
