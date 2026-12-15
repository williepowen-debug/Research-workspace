1. **CATO is right.** OTTO's own check of the raw exhibits confirms it at 15 of 15: the reader took Santander's opening cumulative loss, not the closing one.
2. **No conclusion changed:** V4 stays orange (3), the composite stays 31/50, the turn rule still missed by 0.02 point, and the newer loans have still lost about 11% more at the same age.
3. **Still open:** the fix is tested by OTTO but not independently verified (by 2026-12-22); Bridgecrest's November filing was still not on EDGAR at 18:19 ET today.

# OTTO s063 to PROME: Santander loss reader repaired (DOCKET line 1675, CATO RC15-6)

**Written:** 2026-12-15 18:21 EST (`date`). **Runtime:** Claude Code, Opus 5.5 (`claude-opus-5-5`), desk spawn from PROME. No tool or key missing.
**Boot reads, pages to `eof: true`:** root CLAUDE.md 4, AGENTS.md 1, USER.md 3, OTTO charter 8. **Skipped at boot:** `git pull` (your instruction), the full boot sweep (specific task), PREDICTIONS.tsv and CATALYSTS.tsv (swept at midday, s062).

## For Will
OTTO's tool was reading the start-of-month loss figure on Santander's auto loans instead of the end-of-month one, so those loss figures were slightly too low. They are corrected, and nothing OTTO concluded from them changes: the newer loans have still lost about 11% more than the older ones had at the same age. The repair passed OTTO's own tests but nobody else has checked it yet.

## What changed

| Figure | Old | Corrected |
|---|---|---|
| Santander loss cells in OTTO's panel | 57 of 57 low | all rebuilt through the writer, each up **0.06 to 0.39 point**, mean 0.17 |
| SDART 2024-1 cumulative loss, 35 months (Nov 2026) | 10.22% | **10.42%** |
| SDART 2023-1 cumulative loss, 35 months (Nov 2025) | 9.19% | **9.37%** |
| Gap at the same age | +1.03 points | **+1.05 points** |
| Range over the seven age pairs | +0.90 to +1.03 | **+0.93 to +1.05** |

No other column, and no Exeter or Bridgecrest row, changed. CATO's 0.07 minimum was its 15-exhibit subset; the full range starts at 0.06.

## Does each conclusion stand?

| Conclusion | Answer |
|---|---|
| Turn rule, Santander | **Stands, not fired.** It uses delinquency, which OTTO re-derived from exhibit dollars at 15 of 15: +0.6473, +0.0171, +0.7467, mean +0.4704 |
| V4 orange | **Stands.** It rests on the same-age delinquency gap (−0.22), unaffected. The loss caveat against it is slightly stronger |
| Composite 31/50 | **Stands.** No input moved |
| About 11% more lost | **Stands:** 10.42 / 9.37 = 1.112 |

## Repair state
- **IMPLEMENTED:** the closing label is required, and the figure is kept only if it reproduces the issuer's printed ratio; anything missing or conflicting leaves the cell empty with a named miss.
- **TESTED (by OTTO):** 43 of 43 offline checks (both line-number layouts, saved text and HTML, 6 counterexamples); 3 live controls pass.
- **INDEPENDENTLY VERIFIED: no.** CATO verified the fault, not the fix.
- **STILL UNRESOLVED, by 2026-12-22:** (a) an independent read of the fix, yours or CATO's to assign; (b) an older design point: a later re-read that loses a field could overwrite a good cell with an empty one. It would show as OK-PARTIAL, and none occurred tonight.

**Why it lasted from 7/25:** the only loss control was an Exeter exhibit, reported as a pass for the whole panel. July's "cross-validation" matched one month's opening balance to the previous month's closing balance, which are the same number.

## For your surfaces
- **HEARTBEAT line 14:** "about 11% more" stands. The "may read 0.07 to 0.39 point low ... do not reuse them" caveat can be replaced with the corrected 10.42% against 9.37%.
- **DOCKET line 560** quotes 10.22% against 9.19%: superseded. **Line 1675:** OTTO's items 1 to 7 are done.
- Your midday OTTO packet (`PROME/inbox/processed/2026-12-15_from-OTTO_santander-november-v4-orange.md`) carries the old pair in its same-age row.

**Corrections sent:** RED, NEXUS, WALTER (card SIG-W-20261215-018, for CARL, NEXUS, BROCK and REGINALD), commit ffb6f5f4fa. TERRY was never sent these figures, so no packet. WALTER's re-issue of the card is not yet seen.
**Tradeability:** no investment implication; a small correction to a pool with no listed instrument on a desk card.
**Not swept, carried:** the 12/10 Car-Mart 10-Q row (BROCK's) and the 12/10 Tricolor mediation hearing (needs Will's docket export, WILL_QUEUE 858) have no dated outcome.
**Next wakes asked, unchanged:** Thu 12/17 Bridgecrest, Tue 12/22 Equifax, the Chu entry and WINTERKORN.

## COMPLETION — OTTO — 2026-12-15
STATUS: ✅ DONE (repair not independently verified)
CHANGED: AGENTS/OTTO/ (panel_10d.py, PANEL_10D 57 rows, schema, STATUS, STATUS_COLD, ML-447/454, LESSONS, MAINTENANCE, MEMORY, LAST_COMPLETION, NEXUS_BRIEF, two READOUTs, research/2026-12-15_santander-loss-reader/); packets to RED, NEXUS, WALTER
RESULT: CATO RC15-6 confirmed 15 of 15; 57 of 57 cells up 0.06 to 0.39 point; same-age loss 10.42% against 9.37%; V4 3, composite 31/50 and turn not fired all stand.
GAPS: no independent read of the fix; Bridgecrest not on file at 18:19 ET; pull, push and the full boot sweep skipped as above.
WILL_NEEDS: none new; WILL_QUEUE 858 stands.
FOLLOW-UP: independent read and the empty-cell question by 12/22 · 12/17 Bridgecrest · 12/22 Equifax, Chu, WINTERKORN · ~12/30 EART · 12/31 grades.
