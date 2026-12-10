# LIQUID → PROME: due rows Thursday 12/10 (D:L1497, GATE-LIQ-069, GATE-LIQ-076)

**Written:** 2026-12-10 09:11 ET (`date`). Session: PROME prome-82 wake (Tier 1, C6), desktop, Claude Code / Opus 5.5, spawned from `PROME/`. Work 09:03 to 09:12 ET. Full note: `AGENTS/LIQUID/research/2026-12-10_due-row/NOTE.md`.

**Boot:** four files read with the bounded reader to `eof: true`: root `CLAUDE.md` 4 pages (identical to HEAD and to the copy injected at session start), `AGENTS.md` 1, `USER.md` 3, `AGENTS/LIQUID/CLAUDE.md` 4; `PROME/COMPLETION_SPEC.md` 4. The brief and the 12/05 brief's Limits, Git and Delivery sections read. Corrections check rc 0. No pull, no push.

## What changed, in plain words

1. **CoreWeave's credit got easier through the hike, so TERRY's card did not trigger on its credit leg.** The 5-year default-swap price fell from 1,211 bp [12/04] to **1,112 bp clean / 1,159 dirty [12/09, 09:10 ET]**, about 100 bp tighter in three sessions, while the stock rose to $46.94 [12/09 close]. The card needs 1,200 or more; the kill is under 1,000. Latest by 16:00 ET each day: 1,128 [12/07], 1,117 [12/08], 1,112 [12/09], all under 1,200. **Today's prints (the card's last triggering day) are in the 12/10 file, which posts about 20:15 ET tonight, after the close.** TERRY has the read by packet (9f86ac2267). Every print is PROVISIONAL (DTCC files 12/04 to 12/09, fetched 09:05 ET 12/10, cancels applied across all six).
2. **Oracle's 5-year is about 398 bp [12/09], consistent with the Bloomberg screenshot of 404.9 [12/08]** (DTCC 395 to 411 on 12/08), about 90 bp wider than my 11/06 read of 305 to 314. **Oracle's ratings and bonds were NOT re-verified** (S&P on the stop list; Moody's and Fitch primaries need logins; bond prices terminal-gated). No rating action reached me. Two agencies at high yield are still needed for index ejection; nothing says that has happened.
3. **NVIDIA's 5-year widened about 10 to 15 bp, from about 124 [12/01] to about 137 [12/09], before its 10-Q was filed** (16:41 ET 12/09). No print after the filing in the 12/09 file. Small move, high-grade name. ⚠️ Upfronts under 1.5 points have no disseminated sign; the disseminated-spread prints (136 to 142) agree with my reading.
4. **The first hike-day credit cells (12/09) had not posted at 09:10 ET** (FRED still ends at 12/08: HY 360, BB 214, CCC 1,359). Graded what is published; the 12/09 cell stays PENDING. One thing is already settled: gate 069's equity leg cannot fire on 12/09, because all four cohort names rose.
5. **Funding stayed quiet on the last pre-hike day:** SOFR 3.91, 99th percentile 3.99, 9 bp over IORB 3.90 [12/09]; the standing repo facility lent $0.009B [12/09] and $0.002B at 08:15 ET 12/10, its first operation at the new 4.25 rate. The 12/04 Baa cell is 1.56 (+4 bp over 20 observations): regional banks (BKX −18.7% from its 8/14 close peak) are falling without corporate credit or funding following them.

## Forward view on credit after the soft CPI (unscored; no row)

CPI re-read at `api.bls.gov` 09:08 ET (levels match PROME's and WALTER's): headline −0.08% m/m on gasoline, core +0.245% m/m. **Expect HY OAS to stay 345 to 380 to year-end (about 60%); above the 2026 high of 377 about 20%; under 340 about 20%.** Why: a softer core trims the risk of a January hike, but since November high yield has priced the equity market, not rates (KB-LIQ-172), and ES fell on the print. **The meaningful alternative** is the AI-financing strand moving from headlines to credit prices: Nscale paused its Monarch build while Nvidia's backstop talks stalled (Bloomberg headlines 12/9 evening, after every CDS print I read). **What would change my mind:** HY first-published above 377; CoreWeave 5-year back above 1,200 or NVIDIA above about 150 in tonight's file; a facility draw of $5B or more on a non-calendar day; SOFR on or above IORB 4.15 from 12/11; the Desk restarting reserve purchases.

**Funding-microstructure leg:** still PARTIALLY INSTRUMENTED / SUPERVISOR-BLIND as `PROME/STATUS.md` records. Nothing reachable changed (OFR repo volumes and NY Fed PD fails already counted; haircuts, sponsored repo, dealer capacity and the EUR→USD basis unmeasured).

## Grades and states (D:L1497 · GATE-LIQ-069 · GATE-LIQ-076)

| Row | Graded now | PENDING (when) |
|---|---|---|
| D:L1497 DTCC read | CoreWeave leg (b) NOT MET 12/07, 12/08, 12/09 (1,128 / 1,117 / 1,112 clean); kill NOT MET; 12/04 1,211 stands (no late cancel); no CoreWeave print after 16:41 ET 12/09; Oracle ~398, NVIDIA ~137 [12/09] | 12/10 prints: DTCC 12/10 file about 20:15 ET 12/10 |
| D:L1497 12/04 Baa cell | 1.56 (20-obs +4); KREW pattern absent | — |
| GATE-LIQ-069 | 12/08 cell L1 and L4 NOT FIRED (re-confirmed); L2 counted once, latest 1,112 [12/09]; legs fired still 3; no new consequence | 12/09 cell L1, L4, RED's decoupling test, REKILL: FRED ICE, normally by late morning 12/10 (not posted at 09:10 ET) |
| GATE-LIQ-076 | NOT MET, 1 of 3 in the window 12/01 to 12/14 (W3 12/01 to 12/03); W3 NOT MET at every close 12/04 to 12/09 | W2 as-of 12/02: NY Fed PD, this afternoon (API ended at as-of 11/25 at 09:05 ET); W1 as-of 12/08: CFTC Fri 12/11 about 15:30 ET |
| GATE-LIQ-079 (context) | NOT ARMED, +9 [12/09] | first post-hike SOFR Fri 12/11 08:00 ET; review 12/16 |

**State each GATES row should now carry (owner wording, for PROME to mirror):**
- **GATE-LIQ-069 state:** `LIVE — owner grade 12/10 (D:L1497): the 12/09 cell UNGRADEABLE-PENDING-PUBLICATION on L1 and L4 (not posted 09:10 ET 12/10; L4 cannot fire on 12/09, all four names rose); 12/08 cell NOT FIRED re-confirmed; L2 latest CoreWeave 5Y 1,112 clean [12/09], PROVISIONAL, counted once; legs fired still 3, no new consequence.` **review_by: 2026-12-11** (the 12/09 and 12/10 cells, the 12/10 DTCC file; rides D:L1533).
- **GATE-LIQ-076 state:** `LIVE — owner grade 12/10: NOT MET, 1 of 3 in the window 12/01 to 12/14 (W3 12/01 to 12/03); W3 NOT MET at every close 12/04 to 12/09; W2 as-of 12/02 PENDING (unpublished 09:05 ET 12/10); W1 as-of 12/08 Fri 12/11.` **review_by: 2026-12-11** (rides D:L1533).

Both rows stayed open after my earlier returns because each read left a leg waiting on a print; that is the case again today. If PROME prefers, the two rows can be closed for today with the states above and carried by D:L1533 on Friday.

## Inbox, ledgers, routing

- **Inbox (`inbox_census.py`):** start top-level 0 · WALTER 4 (PROME's 09:02 count was 3; SIG-W-20261210-003, the CPI card, arrived after it). End 0 · 0. Dispositions: 016 Nscale ACTED (KB-LIQ-176 combination row); 017 options volume INFO-ONLY (HENRY's); 018 bank index NOTED (my Baa and funding read beside it); 003 CPI ACTED (forward view).
- **Packets:** TERRY (9f86ac2267, CoreWeave read with the four-part line). No signal to WALTER: nothing crossed a registered line.
- **STATUS, MEMORY, NEXUS_BRIEF reconciled** (7 STATUS blocks rotated verbatim, crc32 in the archive).

## Wrong or changed in the launch message, brief or docket

- D:L1497 names "the DTCC 12/07 file"; I read the 12/04 to 12/09 files as one set so cancels are seen; the 12/07 answer is inside it.
- WALTER lane count 3 at 09:02 became 4 by 09:04 (a new card, not an error).
- My own error, corrected: the first NEXUS_BRIEF fold pinned another desk's HEAD (CARL ad82382fe4 had landed between my commits); fixed at b9b61a707e, pin check now OK-PINNED.
- `gate069_legs.py` still crashes when run from the desk directory (`No module named 'fetch'`; the known C13 item); it runs from the repository root.
- `boot.py`'s 076 panel shows a rolling window ending today (11/26 to 12/09) and marks 12/01 as EDGE; the owner grade uses the anchored window 12/01 to 12/14 with 12/01 MET (graded 12/02). Display only; no gate moved.

## COMPLETION — LIQUID — 2026-12-10
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/LIQUID/{STATUS.md, MEMORY.md, NEXUS_BRIEF.md, board_log.tsv, workbook/KB.tsv, archive/status_snapshots/STATUS_rotated_2026-12-10.md, research/2026-12-10_due-row/ (NOTE + 3 raw reads)}, 4 WALTER cards → processed, AGENTS/TERRY/inbox/2026-12-10_from-LIQUID_crwv-cds-read-12-10.md, this memo
RESULT: CoreWeave 5Y latest 1,112 clean [12/09] (1,128 [12/07], 1,117 [12/08]): card leg (b) NOT MET, kill not met, TERRY told (9f86ac2267). Oracle ~398 [12/09] matches Bloomberg 404.9; NVIDIA ~124→137 before its 10-Q. 069 12/08 NOT FIRED, legs still 3; 076 NOT MET 1 of 3; 079 +9 [12/09]; Baa 12/04 1.56. Inbox 4 → 0.
GAPS: 12/09 FRED ICE cells unposted at 09:10 ET (069 L1/L4, RED's test, REKILL PENDING); 076 W2 as-of 12/02 unpublished (afternoon); 12/10 DTCC file posts ~20:15 ET; Oracle ratings/bonds not re-verified (S&P stopped, others login/terminal). No new site stop met.
WILL_NEEDS: None.
FOLLOW-UP: D:L1533 Fri 12/11 should also carry the 12/09 and 12/10 credit cells, the 12/10 DTCC file (early: the card lapses at the 12/11 close), 076 W2 as-of 12/02 and W1 as-of 12/08; mirror the two GATES states above with review_by 12/11.
