# Brief read 12/10 evening — RECORD

> **CORRECTION 2026-12-10T23:04:04-05:00 (after CATO's review, `AGENTS/CATO/runs/2026-12-10_2237_nexus-work-review.md`):** two statements below are wrong as written and are corrected on STATUS (old lines in `STATUS_COLD.md` §H50). (1) Finding 3 calls the three high-yield percentages a tension. They are three different events (RED-27: window peak under 395, no verdict 395 to 405; LIQ-08: any first-published cell at 400 or more, no verdict 390 to 400; PRED-51: the 12/31 endpoint at 352 or more; registered 11/05, 11/05, 11/20) and all three can hold at once; '32%' is the complement of RED's 68%, not the probability of RED's FALSE branch or of LIQUID's event. (2) Wherever this record says stress can show 'only in prices' before 12/31: the dates are the next SCHEDULED valuation and report dates in the records read; a financing failure, a lender disclosure or a forced sale can show loss earlier, and such a document is the packet's own invalidator.


**Written 2026-12-10T18:58:46-05:00. Will's go 18:47 ET 12/10 in his own NEXUS window (Claude Code, Fable 5.2, his launch; host WilliePOwen). Base: the D:L1572 cross-desk pass of 18:14 ET the same evening (about 115 owner memos, no brief read, no cold read). This pass ran the two controls that pass skipped: BOOT 6 and 15a.**

## Method

- All 31 briefs read whole by three fresh-context read-only readers on Opus (`claude` general-purpose agents, model opus): A Gulf, energy, war, power, commodities 10 · B credit, rates, banks, housing 12 · C AI, consumer, labor, Asia 9. Baseline for "moved since" c136b57163 (12/08 10:29 ET). Each reader's final message is saved unedited in `digest/`.
- Pin check (`scripts/brief_pin_check.py`, reader A): rc 0. OK-PINNED 18 · OK-SAME-COMMIT 7 · STALE-PIN 3 (CYPHER 1 behind, HAWK 2, YURI 1) · UNPINNED 3 (BROCK, SAM, ZHAO). A pass proves the pin, not the content.
- Owner artifacts read directly by NEXUS for every figure that entered STATUS: BROCK STATUS line 25 (Nscale, KB-BRK-602), SHADE brief lines 10–11, 16–17, REGINALD brief line 22, GIBBS brief lines 5, 50, CORAL brief line 14, AEOLUS STATUS line 22, SAM brief lines 7, 13, ZHAO STATUS line 80 and brief line 47, RED brief line 23, LIQUID brief lines 8, 50, FALCON brief line 21, HAWK brief lines 17, 19, OTTO brief header.

## Which briefs know about 12/10

| Reflects the 12/10 close | Reflects 12/10 CPI only | Pre-date both |
|---|---|---|
| VIOLET (18:00 ET), REGINALD (16:42), VULCAN (17:05) | HENRY, LIQUID, RED, CARL, SAM, ORACLE | the other 22 |

So the brief layer cannot confirm or contradict the "price, not substance" answer; it stands on the owner memos and is PROVISIONAL to the 12/11 cells, as written at 18:14 ET.

## Findings

| # | Finding | Basis | Where it went |
|---|---|---|---|
| 1 | **AI-credit holder map.** The first STRONG funding case (Nscale Monarch) has no lender to lose: the financing never closed. On primary, Blue Owl funds lend on Nscale's about $1.4B GPU facility (UK borrower, parent guarantee; not shown to be Monarch's), at most 1.20% of net assets per fund, and hold preferred $156.0M fair value at 3.19x cost. Athene's main insurer (AAIA) holds xAI GPU-lease loans of about $2,074.5M par, about 45% of surplus (INFERRED from a roll-forward), not Nvidia-guaranteed; AGL $2,075.0M of data-center lines, 16.6% of surplus. Regional-bank data-center lines 0.5–2% of loans, no AI tenant named. BDC named AI lines under 2.4% of net assets except TRIN 13.5%. | BROCK, SHADE, REGINALD, GIBBS at the owners | STATUS M-09 |
| 2 | **Recognition dates cluster.** Nothing forces a mark before 12/31 (BROCK: about 45% that a BDC AI line is under 95 or non-accrual; Nscale preferred marked down about 70%); then OBDC 10-K about 2/18, Nvidia 10-K about 2/26, insurer annuals 3/1, GIB-01 and GIB-02 by 3/15. Until then only prices can show it (CoreWeave CDS, BDC discount 31.93% [12/09]). | BROCK, SHADE, GIBBS | STATUS M-09; TERRY packet |
| 3 | **T-39, year-end high-yield tail.** RED-27 implies about 32% at or above 395; LIQUID 10% for 400 or more and about 20% above 377; NEXUS PRED-51 40% for 352 or more. One FRED series. | RED brief 23, LIQUID brief 8, 50 | STATUS T-39 |
| 4 | **Ghawar persistence under-called.** FALCON 70% back to baseline by 12/08; HAWK adopted "still elevated past 12/8 about 15%"; night 12 was a record. One view at two desks; both ungraded in the briefs. HAWK now 65% decay by about 12/14. The Saudi gas and gas-liquids consequence has no owner. | FALCON 21, HAWK 17, 19, BRENT | STATUS T-10/T-29; PROME memo |
| 5 | **Bank lending to private-credit vehicles, a thread no desk names.** Western Alliance agent on Chicago Atlantic BDC's $100M revolver (WAL); Truist agent on Blue Owl Capital Corp's revolver, fund finance by manager NOT DISCLOSED (REGINALD); Apollo Debt Solutions' secured lenders all banks (SHADE); GIB-01 70% that none of the 16 attributes a loss to it. Exposure, no loss; PRED-24's fire-sale leg stays NOT met. | owners' briefs | PROME memo (gap) |
| 6 | **Florida condo-association lenders have an address.** Listed banks 23 of 24 sampled filings, Popular 9 (38%), Western Alliance 2; exposure, not loss; first test Popular Q4, late January 2027. WAL's own brief does not carry it. | CORAL 14 | PROME memo |
| 7 | **Residues in STATUS fixed.** AEOLUS 14/30 → 13/30; claims chain row 181K → 193K; yen run six → seven closes; ZHAO LGFV 87.1 → 88.8 and vote closed; T-34 resolver dates passed; OTTO docket row said NOT DONE, the rewrite landed 12/09. | owners | STATUS |
| 8 | **OTTO rewrite check.** Findings 4, 5, 6 DONE; finding 3 settled by Will's WQ-804 ruling (readings ruled, text not rewritten). The brief still gives only same-pool year-over-year delinquency figures; the same-age label RED asked for is due 12/16. | reader C; OTTO header | STATUS docket |
| 9 | **VULCAN on the Anthropic exit right (T-38).** The brief says a financing-deadline exit is NOT REFUTED by the 424B4, consequence UNKNOWN; it does not say the right exists. Odds of a termination notice by 2027-03-31 about 0.15. T-38 stands as written. | reader C special check | none (T-38 unchanged) |

## Briefs behind their own STATUS (trigger (a), `stale` rows logged)

BROCK (Nscale grade KB-BRK-602 and the 12/10 Cable One line are only in STATUS), CYPHER (12/10 wire disruptions only in STATUS), HAWK (war-risk reconciliation only in STATUS).

## Owner-side notes from the readers (owners' to fix; carried in the PROME memo, no desk packets)

ORACLE's lapse tension still quotes HAWK at 35 (HAWK cut to 20 five minutes later). OSPREY brief body dated 12/07, Temryuk row due 12/10 unresolved. YURI back-to-2 clock 24.12 vs 18.12 in the same brief. WATT-16 graded 12/18 needs a feed whose key has been refused since 11/16. RED open-challenges line says MODERATE under a STRONG header. LIQUID LIQ-09 38% beside an unscored "under 340 about 20%". MARCO glued words remain. SHADE: two near-identical figures ($2,074.5M and $2,075.0M) for two different holdings, worth a source check. Over the 75% rotate trigger: BRENT, LIQUID, HOMER, WAL briefs.

## What did not move

No Conf, letter, grade, root count or threshold. Effective N: 1 established root + 2 candidates. PRED-51 latest 365 [12/09]; PRED-52 3 of 6 under 240K. Judgment unchanged: leans Grind.
