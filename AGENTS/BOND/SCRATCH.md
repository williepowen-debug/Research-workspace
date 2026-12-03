# BOND SCRATCH — 2026-12-02 STANDARD CLOSEOUT 13:5x ET on Will's word (session `6ba5e7c7`)

> STATE AT WRITING (13:5x ET 12/2): Composite **18/35** (unchanged). Clean-nominal counter 1; auction health 3; credit-equity VX-BND-07 **2**. OPEN predictions 3 (BND-35 to 37, earliest 12/17). Position **FLAT**. Official 12/1 2Y/5Y/10Y/30Y 4.84/4.89/5.06/5.41, real 10Y 2.88. ICE 12/1 HY 351 / CCC 1353 / IG 95; VIX 19.26 [12/1]. ACM 10Y TP 0.6613 [12/1]. Fed funds strip peak 4.760 Oct-2027 (vendor 10:02 ET 12/2); 12/9 +26.4bp in-month. THESIS v1.2.13, token unchanged.

Prior SCRATCH (12/1 standard closeout) is in git: `git log -p -- AGENTS/BOND/SCRATCH.md`.

## WHAT I DID (12/2)

- **Boot (10:01 ET):** root CLAUDE.md, AGENTS.md, USER.md, BOND CLAUDE.md, git procedures read; no `AGENTS/BOND/AGENTS.md` exists. Pull refused on other desks' dirty files (BRENT, FERT, DEWEY, WALTER); fetch showed 0 behind, no stash. docket rc0 (verified through 12/10), corrections rc0, boot_recompute rc0. WALTER 014 → KB-BND-623; committed 344f62c75a.
- **Credit judgment (Will's lead question):** credit is retaining stress while both markets recover, not giving a fresh warning. HY 377 [11/25] → 351 [12/1]; VIX 35.89 [11/20] → 19.26 [12/1]. A fresh warning = HY back above 363 with VIX under 20.
- **Mechanical band test, kept separate:** 12/1 is in the band (335–360 since WQ-818 A; 351 is inside the old edges too) with VIX <20. Band history from FRED: 10/22, 10/23, 10/30, 12/1 qualify retrospectively; the desk notes since 11/5 said one. **Authority trail (KB-BND-625):** the VX row thresholds were desk-written (3/27, revised 5/16); the reactivation letter in TRADE.md was desk-written by 8/20 with no count; the "held ≥2 sessions with VIX <20" upgrade condition was added by BOND on 10/29 (60ddf38ae7) and reported to PROME only as "1→2". No WQ row, ruling or counting convention exists. **Will's direction 12/2: settle authority and convention before any score decision; applying a disputed rule and recording disagreement does not settle it.** PROME packet asks for a WQ row (A consecutive-and-rising, recommended / B cumulative / C retire). Score held at 2 until Will rules, whatever ICE 12/2 shows.
- **ACM 12/1 (KB-BND-624):** fitted 10Y +6.5 = TP +3.0 + expected +3.4; ACM's fit moved half the par +13; its 2Y split runs against the futures strip. Daily move not a TP blowout. It does not resolve the overnight cause.
- **Scheduled auction work:** blind span 12/11–12/23 hand-checked against Treasury's Tentative Auction Schedule PDF: nothing 12/11–12/21; 20Y-R 12/22 (`912810UZ9`), 2Y FRN-R and 5Y TIPS-R (`91282CRR4`) 12/23, announced 12/17. Docket rows added (12/17 freeze, 12/22, 12/23); CUSIPs from the originals' maturities, confirm at announcement.
- **Transition-file sweep (Will's ask at closeout):** TRADE row 2 and THESIS channel row still read "Inactive watch 1/5", stale since 10/29 → corrected. FL-BND-03 evidence carried 10/05 → refreshed. THESIS credit leg 3 → 12/1. 5 KB rows past Stale_By dispositioned. STATUS rotated to 24,388 B (`archive/2026-12-02_STATUS_rotation.md`, verbatim).
- **Packets:** PROME (VX-BND-07 convention ask), TERRY (follow-up: NO CARD stands, four named changers).

## ADDENDUM 14:5x ET (Will: "can we do 1 now?")

- **12/2 10–20Y buyback F2 read DONE:** OFF-THE-RUN, recent share 0.00%, ninth of nine; 99.67% into `912810TC2` (2.000% Nov-2041). Offered **$75.775B**, the largest of 142 nominal ops since 2024-04-03, 12.63x the cap; offers by CUSIP unpublished (GAP). KB-BND-626; ledger row; packet `AGENTS/RED/inbox/2026-12-02_from-BOND_F2-2026-12-02-10-20Y-off-the-run-read.md`. Carrier clean.
- **WQ-814 RULED A ENCODED 15:0x ET** (Will pasted PROME's recommendation to do it now): STATUS matrix row 7 and gate table replaced (not annotated), retirement sentence beside the score verbatim, VX-BND-07, TRADE, THESIS, NEXUS_BRIEF. 'Rising' = the in-band run containing both sessions was entered from below 338bp. NOT MET today (entered from above, 368 [11/27]). Score 2. KB-BND-627.
- **Packet to PROME:** the 'rising' sentence for PROME's check (no grade on it until cleared), and the band-trough correction for Will (band written 7/1 off 263 [6/17]; 2026 low 260 [8/28]; recommend 335–360, no grade changes). LIQUID KB-LIQ-144 read: month-turn, no grade change. Both inbox packets → processed.
- **WALTER 026 (15:0x ET):** SRF 12/2 day $2.604B, Treasury about $2.5B (12/1 $34.01B): month-end draw faded; context only, the KB-BND-619 window opens 12/3. KB-BND-628.
- **PROME 15:18 ET (packet `inbox/processed/2026-12-02_from-PROME_wq814-rising-sentence-cleared-band-is-wq818.md`, 0e98455756):** (1) 'rising' sentence CLEARED, 'inclusive' kept: BOND may grade VX-BND-07 on it from now. Optional wording PROME suggested: 'below the band's lower edge (338 bp today)' so it follows the band if WQ-818 moves it; not adopted yet. (2) Band trough registered as WQ-818; Will ruled A at 15:52 (next bullet). (3) PROME asks BOND to amend its own boot step so a normal boot lists the general inbox and opens PROME packets named RULED; a charter edit requested by a peer, so do it on Will's word in session.
- **WQ-818 A ENCODED 15:5x ET** (Will 15:52 ET "818 A"; PROME packet now in `inbox/processed/`): band 335–360 fixed in STATUS row 7 (provenance sentence verbatim), VX-BND-07, TRADE, THESIS, NEXUS_BRIEF; 'rising' entry level now below 335. Stop check: only 11/23 (363, VIX 26.62) differs between bands, qualifies under neither; reported to PROME. Score 2; nothing re-graded. KB-BND-629.
- **SAM JGB supply dates (19:3x ET, PROME-directed closeout):** two information packets processed: JGB 30Y 12/8 docketed (context only, no gate), Diet end 12/12, FY2027 issuance plan date unannounced (precedent 12/26 with a mid-Dec dealer preview). KB-BND-630, combo:japan-supply-us-term-premium; not scored.
- **Routing miss, owned:** the record buyback offer went to RED only; it should have gone to TERRY unasked (material finding → tradeability read). PROME routed it to TERRY and LIQUID at 15:00 ET.

## NOT MOVED

No score, grade, gate, line, threshold, token or prediction changed. No position.

## CLOSEOUT (standard, Will 13:48 ET)

C1 STATUS rewritten for 12/2 and rotated under 75% of the cap. C2 KB-BND-623 to 625; VX-BND-07; FL-BND-03; 5 Stale_By dispositions. C3 no-op (nothing DUE; none owed). C4 THESIS credit leg 3, channel row and header; no version change, CHANGELOG no-op, token unchanged. C5 docket rows 12/17, 12/22, 12/23 added. C6 TRADE credit-equity row corrected; no gate or position change; token unchanged. C7 this file. C8 RECEIPT overwritten; board_log row 014. C9 no promotion: the lesson (recount a running tally from the series; an upgrade condition written in a matrix column is not a ruling) is an instance of the existing compute-at-write-time bullet; MEMORY.md at 74.8% of its cap. C11 NEXUS_BRIEF rewritten (figures and sends changed). C12 runner, verify, commit, safe-push.

## NEXT (dated)

1. **Next boot:** 'rising' sentence CLEARED (grade on it; optional band-following wording) · WQ-818 A ENCODED (band 335–360 fixed) · boot-step amendment for RULED packets (Will's word) · ICE 12/2 HY (cannot qualify: run entered from above) · TERRY's read of the buyback record (PROME routed).
2. **Thu 12/3 after 16:15 ET (D:L1285):**
   - **(a) WQ-291 dealer leg:** `analysis/2026-11-29_catchup/wq291_5y_1124_grade.py 45.931`, MET iff 3–6Y as-of 11/25 ≥ $54.531B. Settles that leg only: not warehousing, not the long end.
   - **(b) November funding leg for the 11/24 fire:** UNGRADED permanently; no window is set after the fact.
   - **(c) Separate prospective repo condition (KB-BND-619):** Treasury-collateral SRF above $10B on a non-month-end date from 12/3, or a long-end build as-of 11/25.
   - **(d) Other:** freeze 10Y-R `91282CRX1` and 30Y-R `912810UY2` after the announcement · VX-BND-20 review · PMMS for BND-37 · H.4.1 custody · the two `closeout_run.py` fixes (D:L1321) and their independent reader.
3. 12/4 jobs; 12/7, 12/8, 12/10 grades on frozen bars; 12/9 FOMC; 12/17 freezes for 12/22–12/23, BND-36, ECB; 12/18 BOJ; 12/27 FOMC calendar re-record.

## OPEN THREADS

- VX-BND-07 convention (Will).
- Trough basis: the 2026 low is 260 [8/28], not 263, so the band on its own construction would be 335–360. Not changed; raise with the ruling.
- Cause of the 12/1 overnight leg and of the 11/27 opening gap.
- FR2004 financing legs. True CDX and the pulled-deal census (GAP).
- THESIS channel rows 3, 5, 6 not re-reviewed.
- Docket rows 12/10 and 12/09 out of date order (pre-existing).

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL

WALTER lane 1 → 0. General inbox not swept (separate task). Packets out: `PROME/inbox/2026-12-02_from-BOND_vx07-upgrade-condition-unratified-convention-ask.md`, `AGENTS/TERRY/inbox/2026-12-02_from-BOND_acm-credit-follow-up-no-card-stands.md`.
