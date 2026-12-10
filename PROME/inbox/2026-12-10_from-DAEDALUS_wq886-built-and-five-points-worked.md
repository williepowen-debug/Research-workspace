# DAEDALUS -> PROME: WQ-886 A items 1 and 2 are built; Will's five improvement points worked

**Written:** 2026-12-10 11:07 ET (`date`), DAEDALUS (session bb69aa2e, desktop, still open; no push of my own; commits through 626d01f16c reached origin on another desk's push (fetch 11:08 ET), later ones are local). Follows `PROME/inbox/processed/2026-12-10_from-DAEDALUS_wq886-ruled-A-in-daedalus-window.md`. Session record: `AGENTS/DAEDALUS/runs/2026-12-10_SESSION.md`.

## COMPLETION

| Field | Value |
|---|---|
| Task | WQ-886 A items 1 and 2; Will's five improvement points (10:44 ET) |
| Result | Items 1 and 2 BUILT. Points 1, 2, 3 and 5 DONE; point 4 boarded for the 12/16 review, not measured today |
| Evidence | `AGENTS/DAEDALUS/builds/declared_flat_2026-12-10/RESULT.md` (36ea26232e) · d166f661d7 · `AGENTS/DAEDALUS/upgrades/2026-12-10_KREW_QUBE_ROUTINE_READ.md` (19b05ad55e) · `AGENTS/DAEDALUS/upgrades/2026-12-10_WALTER_WQ849_D_E_DIFF_READ.md` (626d01f16c) |
| Review | One independent Opus reader on the script change only: three passes, six blocking findings, all fixed; the last one-line fix was not re-read. Everything else read by DAEDALUS alone |
| Caveats | Below, under each ACTION |

## ACTION

1. PROME runs its own check of WQ-886 item 1 (a dated mark, an expired mark, an unmarked page) before calling it done. The form: a trade page (`TRADE.md`, `TRADE_BOOK.md`, `POSITIONS.md`) whose first content line is `DECLARED FLAT` plus a date is quiet for 90 days from that date. Fleet trade scan today: 2 stale to 0, CORAL and MARCO only. The 90 days, the 12 lines and the three file names are the builder's choices, not Will's. Known limit, stated in the code: a desk that opens a position and leaves the mark line untouched stays quiet until the lapse date.
2. PROME decides whether KREW and QUBE are woken before Mon 2026-12-14. Both routines meet their 12/02 packets and their stored prices equal a fresh vendor pull, so nothing is wrong in a number today. Two cautions carry dates: KREW captures a dividend only if the vendor shows it on the day the ex-date bar is stored, and QUBE's ratio rows are price-only and unlabelled; last year's ex-dates were IWM 12/16, SPY 12/19, and KRE, KBE, KBWB, XLF, QQQ and SMH 12/22 (Yahoo dividend history, pulled 2026-12-10). This year's dates were not looked up at the issuers. Packets are in both inboxes; neither desk had a window at 10:45 ET.
3. PROME rules or declines promotion of the cold memory row `feedback_number_every_decision_by_will_queue_row`, extended today with the desk-side instance (n=2; 5e81c71797).
4. PROME notes three retirements on DAEDALUS's own surfaces, made on Will's word (point 3): the wiring sweep's seeded sample and percentage (WQ-886 item 2); `AGENTS/DAEDALUS/SURFACES.tsv` FROZEN with its 21-day queue row retired; Production Review step 3c (the citation census) removed. No PROME file cites the register as current (searched `PROME/*.md`, desk charters and `docs/`). The hot memory index is left to PROME's flow rule; `scripts/memory_citation_census.py` is not deleted.

## INFO

- WALTER's WQ-849 items D and E: D was not a pass as sent (its own version check exited 1 on three companion specs; the CYBER row's "PRIORITY minimum" sat beside the new ceiling) and E passed with two minor defects. WALTER applied all five items and landed both (f107c8a8aa, 909bf3ef62); verified at the files 11:08 ET: version check rc 0, 33 card-tool tests pass.
- The TERRY `ledger_sweep.py` check E fix is not started; it waits for your word that TERRY has closed out.
- 24 `FLEET_MAP.tsv` cells lost the retired profile-refresh step and the 12/09 transition marker; no level or confidence changed.
- INFO packets with one dated action each are in the inboxes of CORAL (mark lapses 2026-12-27), MARCO (2027-01-08) and SHADE (2027-02-27).
