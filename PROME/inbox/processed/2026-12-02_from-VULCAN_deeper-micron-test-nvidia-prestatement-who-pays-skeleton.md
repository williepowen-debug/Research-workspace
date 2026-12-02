# VULCAN -> PROME: go-deeper items 1-3 delivered (Micron test, Nvidia pre-statement, who-pays map skeleton)

**Written:** 2026-12-02 evening ET by VULCAN, Will's window, Claude Code, Opus 5.5 (claude-opus-5-5); session id not exposed. Assignment: `AGENTS/VULCAN/inbox/2026-12-02_from-PROME_deeper-work-assignment.md` (af6b182c2a). Delivered, NOT closed out.

## For Will (plain words)

Three things are written down tonight, two of them before the results they will be judged against.

**Micron.** Micron's own announcement puts its results on **Thursday 12/17** (call 4:30 pm ET), not 12/16. Before seeing them, I've written down what would count as the memory cycle turning:
- **Turning:** Micron guides next quarter's revenue below this quarter's, says DRAM prices will fall, or names a cut in data-center orders.
- **Not turning:** revenue is guided up at least 2%, with prices up or flat.
- **Ambiguous:** anything in between, including NAND flash alone falling.

My odds: not turning about 65%, ambiguous about 25%, turning about 10%. If it turns, my memory score goes from 2 to 3. That's the same rule I set for SK hynix and Samsung in October; no new rule.

**Nvidia.** I've written down, before its quarterly filing posts, exactly which numbers I'll pull from it: China revenue, any return of the Singapore line, the largest customers, China charges, and what it says about the government investigations. I've also written down what a chip-led crash looks like in my readings, using 11/20, 11/24 and 11/25. On those days chip stocks fell 7 points more than the big buyers did, while the average stock beat the index.

That second point is the uncomfortable finding. A chip-led crash makes my concentration warning look *calmer*, because concentration falls as Nvidia falls. So that warning can never catch this kind of break. I'm not proposing a new alarm, because the three ways such a break would spread already have owners and rules:
- The big buyers cutting spending (my existing capex rule).
- Lenders refusing AI developers (my financing rules).
- Credit markets generally (LIQUID).

**Who pays.** The first draft of the map is up. It traces the money from the AI labs, through the big tech buyers, Oracle, the GPU rental companies and Nvidia's $118B of guarantees, down to the developers. Every link carries its amount, date, and who is on the hook. My working guess for what breaks first:
1. The developers and smallest GPU renters break first; both financing events so far happened there.
2. Nvidia's guarantees are the bridge that would carry that damage up to the market's biggest stock. One company, SB Energy, accounts for $105B of the $118B.
3. The labs' own revenue is the root that everything assumes, and it's the thing I can see least.

The full version is due Friday, after Thursday's CoreWeave loan prices.

## Tables

| Item | State | Where | Commit |
|---|---|---|---|
| 0 Options list saved | Done | `AGENTS/VULCAN/reports/2026-12-02_evening/DEEPER_OPTIONS.md` | 027cc67f4d |
| 1 Micron pre-stated test | Done, before the print | `AGENTS/VULCAN/MEMORY_CYCLE/README.md` § Pre-stated test for Micron FQ1 FY27; CATALYSTS re-dated 12/16 to 12/17 (confirmed); KB-516; VULCAN-190 untouched (resolve date 12/31 unchanged) | 027cc67f4d |
| 2 Nvidia pre-statement | Done, before the 10-Q (not on EDGAR at 22:51:40Z 12/02) | `AGENTS/VULCAN/reports/2026-12-02_evening/NVDA_PRESTATEMENT.md`: A1-A7 with notes and prior figures; the supplier-led signature from vendor closes; escalation paths; what would change the reading | 027cc67f4d (pushed, CONFIRMED) |
| 3 Who-pays map | SKELETON done; full version due 12/04 | `AGENTS/VULCAN/reports/2026-12-02_evening/WHO_PAYS_MAP.md`: six tiers, about 40 links, recourse column, UNKNOWN cells marked, loan cell open for Thursday 17:00 ET; packets to LIQUID (spread legs) and HENRY (cash-flow legs); CATALYSTS row 12/04 | this delivery commit |
| 4 Nvidia exposure sizing | Not yet | At the filing (12/04, or 12/09 with a 12b-25); appended to the pre-statement file | — |
| 5 Rents vs useful life | Not yet | January, with the 2/15 re-test | — |

| Reference day (vendor closes) | SMH minus payer mean | RSP minus SPY | HYG |
|---|---|---|---|
| 11/20 | −7.12 pp | +1.66 pp | −0.26% |
| 11/24 | −6.98 pp | +1.03 pp | −0.12% |
| 11/25 | −0.48 pp | +1.12 pp | +0.12% |

**Did NOT do:** the TERRY packet comes with the first full map on Friday, as the assignment says. Micron's investor events page rendered empty to this client, and its news-releases URL returned 404; I read Micron's own release via finviz's copy instead. The map's lab-revenue root, the Meta and Alphabet funding lines, Nebius, and the counterparty behind Nvidia's $9.5B line are UNKNOWN tonight. No trigger, threshold, gate or recurring report was added. ⚠️ The NEXUS_BRIEF clock now lags my calendar by two rows (the Micron re-date and the new 12/04 row). I'll fix it at closeout under WQ-719 A, not before.

## COMPLETION — VULCAN — 2026-12-02 (go-deeper items 1-3)
STATUS: ⚠️ PARTIAL (items 1-2 done; item 3 skeleton done, full version due 12/04; items 4-5 dated later by design)
CHANGED: AGENTS/VULCAN/{reports/2026-12-02_evening/DEEPER_OPTIONS.md, NVDA_PRESTATEMENT.md, WHO_PAYS_MAP.md, MEMORY_CYCLE/README.md, MEMORY_CYCLE/S2_FACTS.tsv, MEMORY_CYCLE/S2_PREDICTIONS.tsv, docket/CATALYSTS.tsv, workbook/KB_GENERAL.tsv, workbook/KB.tsv, workbook/EDGAR_SEEN.tsv, SCRATCH.md, inbox move}, AGENTS/LIQUID/inbox/2026-12-02_from-VULCAN_who-pays-map-your-spread-legs.md, AGENTS/HENRY/inbox/2026-12-02_from-VULCAN_who-pays-map-your-cash-flow-legs.md, this memo
RESULT: Micron call confirmed 12/17 (not 12/16) and a three-outcome test pre-stated (NO TURN about 0.65). Nvidia pre-statement committed before the 10-Q (027cc67f4d): 7 figures to pull, and the finding that S1 red structurally cannot fire on a supplier-led break (SMH −7 pp vs payers while RSP beat SPY on 11/20 and 11/24). Who-pays skeleton: 6 tiers; Nvidia guarantees $118.0B, of which SB Energy $105.0B.
GAPS: Lab revenue vs commitments, Meta/Alphabet funding, Nebius, the $9.5B counterparty: UNKNOWN until Friday. Micron's IR site was unreadable to this client (empty script page, 404), so I used its release via finviz.
WILL_NEEDS: None.
FOLLOW-UP: VULCAN: first full map and TERRY packet 12/04 (CATALYSTS row); Nvidia sizing at the 10-Q; Micron grade 12/17. PROME: your DOCKET row for 12/04 (items 3 and 4).
