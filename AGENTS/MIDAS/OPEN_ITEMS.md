# MIDAS — open items

**This is the desk's one action list (since 2026-11-30). SCRATCH and the STATUS top 3 point here; they do not keep their own lists.** As of 2026-12-05 22:02 ET; items 1–3 updated 2026-12-05 23:42 ET for Will's rulings WQ-854 B and WQ-839 A (23:29 ET). Gold rule numbers ("rule 4") refer to `STATUS.md` § Current state. Codes: `STATUS.md` § Codes. Closed and dated history: `analysis/OPEN_ITEMS_ARCHIVE_2026-11.md` and `_2026-10.md`.

## Open now

1. **Fri 12/11 (after the close):**
   - **Weekly gold rail 11/20 → 12/11** on the GLD close and the PRIMARY Treasury real 10Y (rule 3). Base: real 2.77, GLD 322.87 (11/20, the post-liquidation low). On 12/04: 2.90 and 346.91, both above. Met if both close above the base on 12/11. Then apply WQ-854 B (item 3): if gold's 12/11 close on GCG27 is under $4,050 with real ≥ 2.40, M1 stays 2 whatever the rail shows; report the rail result and the score separately.
   - **COT as-of 12/08** (item 4); the GSR on the March pair (item 2).
   - Done 12/05 on the 12/04 closes: rail 11/13 → 12/04 graded NOT met (KB-314); bands re-graded, no score moved (KB-315); DAEDALUS's record corrections applied (KB-318); inbox drained (4 items).
2. **Gold/silver ratio pair: RULED 12/05, WQ-839 A (Will 23:29 ET), encoded 12/05:** both legs on the March contracts (GCH27.CMX / SIH27.CMX), rolled whenever silver's busiest month rolls (both legs move together to silver's new lead month at the weekly map review); read after the close only; 85/90/95 unchanged; February gold stays the $4,050 rule's contract (WQ-769 A). `metals_watch.py` GSR_PAIR (tests: `test_metals_watch_inputs.py`). 12/04 closes: March pair 82.35 ($3,797.90 / $46.12, MIRROR), December pair 82.23. The GC/SI rows of the watch's front-month map (December) no longer bind the ratio; rolling them, no longer blocked by the ratio, is for the next weekly map review (the watch still prints its 12/04 review note until then).
2b. **GSR data caveat:** thin-month vendor bars repeat the prior day's volume (12/02 → 12/04 in every contract) and print stale intraday; read closes only.
3. **Weekly gold rail (kill condition #3; under WQ-768 B the only way M1 leaves 2):** endpoint to endpoint over three weekly intervals. 11/06 → 11/27 not met (KB-305); 11/13 → 12/04 not met (KB-314); 11/20 → 12/11 armed (item 1). **Rule interaction RULED 12/05, WQ-854 B (Will 23:29 ET):** the $4,050 rule governs while its condition holds: while gold is under $4,050 with real ≥ 2.40, M1 is 2 even if the rail passes; WQ-763 B and WQ-768 B both stay in force. ⚠️ **Not ruled, returned to PROME 12/05:** whether a pass made while gold is under the line still releases the latch once gold later closes at or above $4,050 (or real falls under 2.40), or a fresh pass is needed then. MIDAS encodes nothing on that point; it can arise only after a pass below the line.
4. **COT as-of 12/08** (Fri 12/11): boot legs 3 and 4 flag it; read it, then append rows to `sources/cot_vintages_consumed.tsv` / `sources/cot_metals_vintages_consumed.tsv`. Context only, not a band. ⚠️ The 12/01 row of `cot_vintages_consumed.tsv` carries a wrong OI change (−24,271; the rows give −23,830 from 11/24); the ledger is append-only, KB-318 is the correction.
5. **WQ-451 L2 (GLD is not a stress hedge):** 6 of 10 equity-stress days since 10/22, GLD up on 1 (11/23 count); the falsifier is out of reach. Formal grade at the tenth stress day, in my own ledger (no DOCKET wake).
6. **Predictions:** MIDAS-22 12/18 (retrieve 12/21); MIDAS-23 as-of 2027-01-05 (release 2027-01-08); MIDAS-18 and MIDAS-19 12/31 (retrieve 2027-01-04); MIDAS-12 2027-01-20. None due before 12/14. Fed decision 12/09 (context).
7. **Combination theme reviews:** Mon 12/07 (PGM supply loss, PGM auto demand, copper disruption vs surplus), 12/18 (copper stock location), 12/31 (gold holder retreat) (KB-299). 12/05 entries: KB-317 (gold titles, Gulf cards).
8. **Client rule (updated 12/05, KB-319):** WQ-847 B (Will 12/04 20:58 ET, root `CLAUDE.md` § Data Hygiene) permits a browser-style client name by default and absorbs the Yahoo exception, so the open question to PROME on FORGE `fetch.py`'s Chrome-imitating Yahoo client is closed. Desk practice unchanged: MIDAS boot, watch, COT and grade scripts keep `research-bot/1.0`; the dated `capture.py` files that import `curl_cffi` are records, never re-run; CME is never requested. A bare 403 to the plain name earns one logged try under the browser-style name; any refusal or challenge on that try is a stop for good.
9. **Copper score design question:** copper's price band has been ORANGE or RED (RED on the three-month measure 11/25, ORANGE 11/27 and 12/04) while I1 is scored 1, because the only written upgrade step is the red conjunction (copper −20% AND LME stocks +100%). Whether band colours should move I1 is for PROME and Will; MIDAS does not settle it.
10. **Standing context:**
    - **Position:** GLD 18 shares, basis $6,730.67 (`FORGE/STATUS.md` line 25, Will's 11/10 captures, same on 11/18). TERRY constructs any card; Will approves.
    - **Audit remainder** (`analysis/2026-10-23_desk-audit.md`): PROME holds the #7 rule-wording question; #21 is an owner design choice.

9b. **Re-space glued words in `sources/SOURCES.md`** (PROME note 12/04): the three named lines (24, 79, 83) were re-spaced 12/05 with no change of meaning. About 17 more lines carry the same defect (15, 17, 19, 21, 22, 25, 26, 27, 33, 35, 43, 45, 49, 51, 53, 57, 61 as numbered on 12/05); re-space them at a session with room, one careful pass, no change of meaning.

**Closed 12/05:** item 1's 12/04 grades; item 8's open question (WQ-847 B).

## Evidence gaps (October-dated limits, still true; section labels are historical and cited elsewhere)

### § 20. PGM mechanism: latest access solved, matched quantities unresolved

Latest PRIMARY NYMEX report October 12 / activity October 9: Pt 310,939.722 oz, Pd 249,946.262 oz, measured-zero movement; issuer NAV/assets dated October 9 recovered. Matched September 30 → October 9 stock history, reported fund share/physical-ounce changes and leases remain unresolved. The public CME directory offers no matched stock series in the inspected listing; do not repeat the completed latest-point search or infer flow from AUM/NAV. HAWK's September 2 no-access response is already delivered; no sixth asking. Causal verdict UNRESOLVED.

BIS clause probed: 8 primary August 1–28 documents enumerated, all 8 bodies retrieved and screened for named PGM commodity/supplier terms; 0 hits. This is a retrospective bounded text search, not a full legal or indirect-equipment absence finding or a retroactive forecast grade. The original OFAC/news perimeter and country-shape caveats remain; English/US reach and RU/AF omissions survive; no cause is claimed.

### § 24. Futures and source reliability: binding source repaired, settlement seam closed by ruling

Four continuous pointers were wrong against the mapped contracts in the October 12 capture; corrected primary calculations exclude their prices. Named contract bars are MIRROR Yahoo, not exchange settlements. Shared FORGE history leaves the adjustment policy implicit and rounds Close to 2 dp, so the local snapshot retains native ticks; the shared additive raw_close repair belongs to PROME/FORGE. Near a legacy dollar boundary, verify the named/anchor contract. The M1 $4,050 flip and the $3,317 kill line are graded on the vendor pair Will named (STATUS rules 2, 4, 5; WQ-763 B, 770 A, 771 A), which closes audit #20; CME blocks this machine and is never requested. Map review is weekly with content dates, not filesystem mtime. Missing point or expiry data is not a clean bill.

### § I1. Copper venues, imports and lag

PRIMARY COMEX activity October 9: combined 786,798 short tons = 713,771.139 metric tonnes; net physical +467 short tons, adjustment +1 as printed. PRIMARY SHFE copper October 9: deliverable 58,744 t, on-warrant 8,285 t; verified September 30 comparator 38,744 t / 10,011 t, change +20,000 t / −1,726 t. INE bonded copper 11,969 t / 4,279 t is separate. Preserve unit, category and clock differences; neither cross-venue levels nor opposite stock changes identify direct migration. LME then: 10/12 231,275 t, −1.28% vs the 234,275 t median (MIRROR); now 338,325 t on 11/27, +44.9% (STATUS). The longer matched series and causal attribution remain open with ZHAO/HENRY.

**Closed 10/30:** ZHAO named the −41.3% figure as June 2026 China CRUDE OIL imports (29.27 Mt vs June 2025), not copper; it is permanently excluded from copper attribution (KB-243). Any new upside copper test needs a prospective mechanism discriminator and separate adoption; no mirror grid was installed (see item 9).

### § M2. Silver physical and demand inputs

PRIMARY World Silver Survey 2026 (printed p. 9): 2026F PV 151.0 Moz (−19%), industrial 639.6 Moz (−3%), deficit 46.3 Moz, mine 844.1 Moz (−0.3%). April forecasts are not October realized flows. PRIMARY COMEX activity October 9: combined 329.874071 Moz, registered 102.757633 Moz, net physical −1.934846 Moz; warehouse/category identities reconcile. A point outflow does not prove a squeeze or fund redemption. Lease and India-import histories remain absent; ETF-specific reported quantity flows still need evidence.

## Carried clauses and preserved records

- MIDAS-09/10: RESOLVED (c) November 2 on the October 30 closes (KB-MIDAS-245). Their metal-per-share clause interpretation (WQ-421) was approved 10/15 and consumed 10/20; frozen rows untouched; ordinary fees do not automatically cause STUCK.
- Quarterly central-bank gate: PRIMARY WGC Q3 central banks 321.2 t (read 11/06), above the 100 t floor. Earlier: Q2 288.9 t (rechecked October 12); Q1's old 244 t is now 57 t, a labelled revision.
- Platts sulfur/acid spot: the public product/methodology read identifies weekly FSAJA04 but no dated numeric quote. UNMEASURED; retry only when approved access changes.
- Miner equities: out of scope (8/14 ruling); reconsider if a miner diverges more than 20% from its metal over a quarter.
- Preserved closed rows: MIDAS-01/02 HIT on frozen letters, MIDAS-06 terminal (a), MIDAS-07/08 terminal indeterminate; row 66 NARROW 2.37–2.43 is prospective-only. WQ-91 moving referents and WQ-142 MECE/boundary rules remain encoded. The historical VECTOR3 two-win falsifier stays fired. The historical M1 kill-condition #3 fire (1 of 4) is not erased by later source or beta readings.
- Evidence and validation packets: `analysis/2026-10-12_approved-maintenance-result.md`, `sources/2026-10-12_maintenance/`, `sources/2026-10-12_m1-expanded/`.
