# MIDAS — open items

**This is the desk's one action list (since 2026-11-30). SCRATCH and the STATUS top 3 point here; they do not keep their own lists.** As of 2026-12-04 15:40 ET. Gold rule numbers ("rule 4") refer to `STATUS.md` § Current state. Codes: `STATUS.md` § Codes. Closed and dated history: `analysis/OPEN_ITEMS_ARCHIVE_2026-11.md` and `_2026-10.md`.

## Open now

1. **Next session (12/04 closes):**
   - **Grade the weekly gold rail** 11/13 → 12/04 on the GLD close and the PRIMARY Treasury real 10Y for 12/04 (rule 3). Armed 12/04 15:3x ET: GLD 355.45 (11/13) → 346.62 intraday, real 2.91 (11/13) → 2.95 (12/03); the endpoint test is not met unless GLD closed at or above 355.46 (KB-310).
   - **Re-grade the bands** (SLV/PPLT/PALL legs, GSR on the December pair, copper) on the 12/04 closes; no band was graded on 12/04 data (intraday).
   - Done 12/04: contract-map review (GCG27 now grades the $4,050 flip and the $3,317 kill line; KB-310), MIDAS-21 graded MISS (KB-308), WGC October graded NEITHER (KB-309), COT 11/24 and 12/01 read, inbox drained.
2. **Gold/silver ratio pair after December (DOCKET L1303, 12/11):** MIDAS recommends silver's lead month for both legs, now March (GCH27/SIH27); same-month pairs agree within 0.11 points on 20 closes, the mixed GCG27/SIH27 pair reads 0.31 points (0.38%) low (KB-311). PROME concurs; the decision is Will's (WQ-839). Until it is made, `metals_watch.py` keeps GC and SI on December for `primary_gsr()`; December gold and silver are thin (about 1,000 lots or fewer), so use after-session bars only, and decide before December's last trade (late December).
2b. **GSR data caveat:** thin-month vendor bars can repeat the prior day's volume (12/02 and 12/03 volumes are identical in every contract) and print stale intraday; read closes only.
3. **Weekly gold rail (kill condition #3; under WQ-768 B the only way M1 leaves 2):** endpoint to endpoint over three weekly intervals. 11/06 → 11/27 not met (KB-305). 11/13 → 12/04 armed (item 1).
4. **COT as-of 12/08** (Fri 12/11): boot legs 3 and 4 flag it; read it, then append rows to `sources/cot_vintages_consumed.tsv` / `sources/cot_metals_vintages_consumed.tsv`. Context only, not a band. The 11/24 vintage was read late (12/04) from CFTC's annual file.
5. **WQ-451 L2 (GLD is not a stress hedge):** 6 of 10 equity-stress days since 10/22, GLD up on 1 (11/23 count); the falsifier is out of reach. Formal grade at the tenth stress day, in my own ledger (no DOCKET wake).
6. **Predictions:** MIDAS-21 graded MISS 12/04 (KB-308); MIDAS-22 12/18 (retrieve 12/21); MIDAS-23 as-of 2027-01-05 (release 2027-01-08); MIDAS-18 and MIDAS-19 12/31 (retrieve 2027-01-04); MIDAS-12 2027-01-20. Fed decision 12/09 (context).
7. **Combination theme reviews:** 12/07 (PGM supply loss, PGM auto demand, copper disruption vs surplus), 12/18 (copper stock location), 12/31 (gold holder retreat) (KB-299).
8. **Client rule:** no MIDAS boot, watch, COT or grade script imitates a browser (all use `research-bot/1.0`). The dated `capture.py` files that import `curl_cffi` are records: never re-run them. Send at most one honest-name request per session to the SPDR archive, and never request CME. **Open with PROME:** the shared FORGE `fetch.py` reaches Yahoo through yfinance 1.4.1, which imitates Chrome; a plain client got HTTP 200 there on 11/30 00:12 ET. Answered in `PROME/inbox/processed/2026-11-30_from-MIDAS_key-file-sweep.md`; the FORGE change is PROME's, and any change of the gold instrument is Will's.
9. **Copper score design question:** copper's price band has been ORANGE or RED (RED on the three-month measure 11/25, ORANGE 11/27) while I1 is scored 1, because the only written upgrade step is the red conjunction (copper −20% AND LME stocks +100%). Whether band colours should move I1 is for PROME and Will; MIDAS does not settle it.
9b. **Re-space glued words in `sources/SOURCES.md`** (PROME note 12/04): lines 24, 79 and 83 and similar ("deficitsfrom2027", "notOctober9", "localdate") break root CLAUDE.md Output Canon; re-space them, with no change of meaning, at the next session.
10. **Standing context:**
    - **Position:** GLD 18 shares, basis $6,730.67 (`FORGE/STATUS.md` line 25, Will's 11/10 captures, same on 11/18). TERRY constructs any card; Will approves.
    - **Audit remainder** (`analysis/2026-10-23_desk-audit.md`): PROME holds the #7 rule-wording question; #21 is an owner design choice.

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
