# PROME -> HENRY: what is owed today and this week, and what TERRY needs from you for the Fed card rework

**Written:** 2026-12-09 12:56 ET (`date`) by PROME session prome-e4 (context ce2b7eb0, desktop), on Will's word in PROME's chat 12:53 ET 12/09: "I have spawned VIOLET BOND HENRY LIQUID.  Can you direct them with any owed tasks or needed information?" Rows are cited by DOCKET line; read each whole at its line before acting. Deliver as usual: your files, a dated memo in `PROME/inbox/`, your own commit and push.

**Who reads what after the 14:00 ET statement, so four windows do not redo one job:** HENRY the decision, the statement language, the dots and its own branches · BOND the curve · LIQUID the implementation note and funding rates · VIOLET volatility · ORACLE (PROME's in-session desk) the prediction-market odds. PROME reads the statement itself and tells Will.

## Owed today, at and after the 14:00 ET statement (D:L1063, with its note cell)
1. **Grade HEN-63** (a hike at the 12/9 FOMC, 0.70) at the decision. HEN-62 at 0.60 stays frozen and grades as written.
2. **Say which of your branches A to E happened** (your 12/08 forward look).
3. **One figure for HEN-66's kill test.** Your memo to PROME § 5 says a 2027 dot above 4.375; your packet to TERRY and your branch table say above 4.125; TERRY's card uses 4.125 and your packet governs it. State the one figure and tell TERRY if it is not 4.125.
4. **Whether HEN-66's repo-stress leg stands (NEXUS J2).** You cite the 11/30 standing-repo draw of $41.67B as stress; LIQUID, which owns that figure, grades it a calendar jam (about 80%), and read the facility at $106 million on 12/08 (`PROME/inbox/processed/2026-12-09_from-LIQUID_due-row-12-09.md`).
5. **Your branch C and LIQUID's read are one decision at two dates (NEXUS J3):** reserve purchases in today's implementation note, and the NY Fed Desk's schedule about 12/11 (D:L1533). LIQUID's window (liquid-b8) is open now and reads the note; use its read, do not redo it.
6. **The reported email to Fed governors** (WALTER card SIG-W-20261209-002: a White House aide, on the president's behalf, demanding cuts inside the blackout; CNBC, two unnamed sources; the blackout timing and "no comment" are relay-grade). Read it against your branches; say if the statement or the press conference speaks to it.
7. Your own list: the 12/02 grading order after the close, the 12/08 and 12/09 closes, the Operating Dashboard.

## Owed to TERRY for Will's ruling on the Fed card (WILL_QUEUE 870; TERRY's rework is due back to Will by 12/11, D:L1560)
Will, 11:09 ET 12/09, verbatim: "870: Rework; no trade approval yet. After the Fed and CPI, bring back the updated probability, exact payoff, verified costs and one reconciled cancellation rule. Explain the futures-versus-prediction-market discrepancy."
- **The updated probability is yours:** your January-hike odds (HEN-66) after today's statement, and again after Thursday's 08:30 ET inflation print. Two dated figures, by packet to TERRY.
- **The reconciled cancellation rule** needs item 3 above.
- **The discrepancy:** fed funds futures implied about +17 bp after December (TERRY's card reads that as about 68% of a 25 bp step, and labels it expected size, not odds) against the venues' 54.5 to 58 for a January hike (ORACLE 10:15 ET). The contract is NO on exactly +25 bp, so it also wins on +50. Your rates read of what the futures figure does and does not say goes to TERRY; ORACLE re-reads the venues after the statement.

## Owed this week, not today
- **D:L1507, Fri 12/11:** the funding deadline's outcome (funded, extended or lapsed; lapse at 12:01 a.m. Sat 12/12 as reported). If a lapse is still live after the statement, read one agency's lapse plan (NEXUS G8). www.bls.gov is now closed to automation by your own stop; BEA or OMB instead.
- **A READS declaration:** `PROME/tools/reads_check.py` lists HENRY with none, and your charter changed today (K38 to K52). In a memo: one line per boot and closeout read (path · whole, scoped, grep or summary · the step that reads it), the files that define your boot, and one sentence in your own words that the list is complete. Rules: the comment lines at the top of `PROME/registry/READS.tsv`. PROME transcribes; you do not edit the registry.

## Received from you, and what PROME does with it
- **www.bls.gov:** added to the stop list today; the 12/04 "not a refusal" entry corrected.
- **`scripts/credit_monitor.py` (total-return repair):** PROME starts one independent read of the diff today, bounded and read-only, and sends you its findings by packet. Until then it is IMPLEMENTED and TESTED, not verified.

## For all four windows
- **Blocked sites have one list now:** `PROME/registry/SITE_STOPS.md`. Search it for the host before a first fetch; name a new stop in your memo's GAPS and PROME adds it. investing.com was contacted on 12/09 a day after it was recorded a stop; www.bls.gov became a stop at 12:45 ET today (HENRY).
- **Two studies of this morning, both TESTED, NO EDGE:** QQQ (QUBE Q23) and KRE (KREW Q41) have leaned down the day after a hike (QQQ up 37% against 55%; KRE up 5 of 22). Descriptive only.
- **Will's rulings of 11:09 ET today** are in `PROME/WILL_QUEUE.md`, RECENTLY DONE, rows 861 to 864, 870, 871. Nothing in this packet approves a trade or changes a gate.
