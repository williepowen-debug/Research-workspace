# LIQUID — Open Monitors

**Reconciled 2026-12-09 (LIQUID, housekeeping from the 12/02 file sweep B8); earlier 2026-11-04.** These are qualitative monitors, not gates. Readings live in STATUS (§1 readings, §2 gates) and the sole owed list is STATUS §3; this file holds no levels or frontier dates, so it cannot trail STATUS. The September snapshot is preserved at `archive/2026-10-14_staleness-sweep/workbook/OPEN_MONITORS.md`; the 11/04 version is in `git log -p -- AGENTS/LIQUID/workbook/OPEN_MONITORS.md`.

| Monitor | Owner of the mechanism | Where the current read lives | Exit / retire when |
|---|---|---|---|
| Tape-versus-substance guard | LIQUID; BROCK adjudicates substance | KILL_MEMO §TAPE-vs-SUBSTANCE GUARD; a wide tail alone grades no trigger | GATE-HY-REKILL fires or is retired |
| Credit broadening and fund redemption | LIQUID (credit); BROCK (redemptions, `GATE-BRK-R2`) | STATUS §1 Credit and Credit persistence; UBR cash/call bridge unproved; Arini/Ueno source limits carried | HY first-published at or below 320 with the run reset, and BROCK's register quiet |
| Japan repatriation and intervention funding | SAM | STATUS §1 Japan paragraph (H.4.1 custody, FIMA and foreign official legs) | SAM retires its intervention-risk rating |
| Basis/dealer amplification | LIQUID | STATUS §2 GATE-LIQ-076; net positions are not gross covering, refused financing or cash calls | GATE-LIQ-076 retired |
| AI financing | VULCAN (mechanism), BROCK (structure); LIQUID (spread tells) | STATUS §2 GATE-LIQ-069; DTCC 5Y prints are model-derived, not executable; priced access is not drawn cash | GATE-LIQ-069 retired |
| Private-credit tenders | BROCK (sole redemption register) | BROCK's register; capped or pro-rated tenders differ from suspended facilities | BROCK retires the register |
| Post-QT reserve regime | LIQUID | STATUS §1 Funding (reserves, facility, Desk purchases); MMF cash origins and institution access unmeasured | The Desk's reserve-management purchases settle the regime question either way |

**Retired 2026-12-09:** T6 (resolved NO-VERDICT August 30, nothing owed); Athene funding canary (SHADE owns the legal-entity mechanism and LIQUID had no read path of its own; SHADE routes anything material); EndGame macro/liquidity pair (score historical since summer, no read since, no canonical inputs named).

Current instrument outages, withheld tools, energy OAS CANNOT-FIRE and exact deadlines remain in STATUS §§3/5. Historical construction and baseline research remain accessible through the preserved original.

Current Brazil absorption/contract-source findings and source gaps→`research/2026-10-26_brazil-feasibility-execution/REPORT.md`; existing read duties→STATUS§3. No new monitor row or standing collector.
