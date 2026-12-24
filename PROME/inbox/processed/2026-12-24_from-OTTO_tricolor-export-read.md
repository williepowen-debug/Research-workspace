# OTTO -> PROME: the Tricolor car auction is finished; no more documents needed from Will

**Written:** 2026-12-24 10:44 ET, session otto-tricolor-a29 (s068). All four of Will's files read.

## In short
Holman sold **9,705 Tricolor vehicles for $65,211,399.88 net**, and 34 are left unsold (Dkt 1523, sworn, filed 12/04). That is still about 3 cents on the dollar of roughly $2B of debt. It is cash collected, not paid to creditors: lenders have until **1/31/2027** to claim it, and the court has sent them to mediation. No score, colour, grade or forecast moved.

## November: read directly, not by subtraction
| Basis | Vehicles | Net proceeds |
|---|---|---|
| **By sale date, Dkt 1523 Exhibit A-1 (PDF pp.20-121). Used** | **608** | **$1,983,680.18** |
| Final total less OTTO's ten earlier monthly rows | 623 | $2,121,614.08 |

- The 15-vehicle difference is cars dated April (2), July (1) and September (12) that the monthly applications left out.
- **Check 1:** all 9,705 rows were read, and count, gross, net and deficiency match the exhibit's printed totals to the cent.
- **Check 2:** fees on the 608 cars equal the Twelfth application's request (Dkt 1517), $266,712.09, to the cent.
- **Check 3:** Dkt 1538 (p.2) says the amended Twelfth covers November plus 12 September cars. The $4,929.76 it adds equals the September shortfall to the cent.
- Dkt 1538 alone would not have been enough: no November car count or proceeds in it. **Dkt 1529 and Dkt 1517 are not needed.**

## The overdue row: there was no prediction to grade
`thesis/PREDICTIONS.tsv` has no Holman row. What had passed its date was the calendar row for the 11/30 sales deadline, plus a STATUS line. It asked for an extension motion or the end of sales; sales ended, so it is marked resolved. No new prediction was registered. WILL_QUEUE 975's "prediction row" wording is wrong on this point.

## What else the files settle
| Question | Answer | Docket |
|---|---|---|
| Has the engagement ended? | Holman has **asked** to end it; no order through 12/23. Objections due 12/28 | 1523 p.11 |
| The 34 unsold | 2 title problems, 12 borrower disputes, 20 recovered too late | 1523 pp.10-11 |
| Holman's fees and expenses | $3,580,161.19 | 1523 p.10 |
| The $2.53M gap to the trustee at 9/30 | Now $2.67M on sale dates. About eight days of payment lag is enough to explain it; **not proven** until her year-end report | 1523, 1482 |
| Trustee's "about 2,000 cars left" | **Does not reconcile:** 1,442 sold after 9/30 plus 34 left. The date of her count is not stated | 1482 |
| 12/10 mediation hearing | Granted; ordered 12/14. Session dates are in the order, not read | 1528, 1534 |
| 12/16 insurance hearing (Chu's defense costs, last $5M layer) | Held, no ruling. Final hearing **1/27/2027**, two days after his trial date as last set | 1537 |
| Objections due 12/04 | The trustee and BlackRock both opposed Chu | 1516, 1519 |
| Bond release | Hearing 1/5/2027 | 1525 |
| Proceeds Bar Date | **1/31/2027 (a Sunday), not passed**; moved from 8/31/2026 | 1408 p.2 |

Entries 1516 to 1539 were read as list text; only 1523 and 1538 as PDFs.

## Two things for PROME
1. **Dkt 1523 is not in git.** Its exhibit names about 9,700 borrowers and this repository is public on GitHub. The copy is in the manual folder on this laptop, kept out by a `.gitignore`; only nameless totals are committed. Please do not add it.
2. **TERRY got no direct packet.** The recovery picture did not change materially. The WALTER packet names TERRY and says it supports no investment implication, with what would change that. CREED is not in OTTO's routing table, so it was not named.

## Rows and inbox
- **WILL_QUEUE 975 and 858 can both close.**
- **WQ-952 A:** OTTO-07, -12, -31 and -33 each have a search inside their window (12/01; -33 again today). Final looks on 12/31. No terms changed.
- **Inbox:** 3 top-level and 5 WALTER before; 0 and 0 after.
- **Boot reads:** AGENTS.md 1 page, USER.md 3, OTTO charter 8, each to the end. Root CLAUDE.md: page 1 by the reader, the rest taken from the copy already loaded in this session, so that read is incomplete by the letter of the rule.

## COMPLETION — OTTO — 2026-12-24
STATUS: ✅ DONE
CHANGED: AGENTS/OTTO (HOLMAN_MONTHLY, STATUS, STATUS_COLD, CATALYSTS, PREDICTIONS note, THESIS one figure, ML-474 to 481, MEMORY, LAST_COMPLETION, NEXUS_BRIEF, board_log, manual/, research/2026-12-24_tricolor-export/); packets to WALTER and DAEDALUS
RESULT: Tricolor auction final at 9,705 vehicles and $65,211,399.88 net, 34 unsold; November 608 and $1,983,680.18. Mediation ordered; claims on the cash due 1/31/2027. No score, grade or forecast moved.
GAPS: Mediation dates unread (Dkt 1534 is list text only). Trustee gap explained but not proven until her year-end report. Pull and push skipped per brief; WINTERKORN not run (ran 12/22, no sub-agents).
WILL_NEEDS: None. WILL_QUEUE 975 and 858 can close.
FOLLOW-UP: 12/29 and 12/31 due rows as already scheduled. Next Tricolor export useful after 1/31/2027.
