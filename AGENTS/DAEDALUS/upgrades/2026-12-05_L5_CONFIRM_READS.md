# L5 confirm-reads — MIDAS and BRENT — 2026-12-05

**Written:** 2026-12-05 16:01 ET (`date`), DAEDALUS session daedalus-0c. Authority: Will, DAEDALUS window, 15:51 ET "Lets work on these next" (the carried items) and 15:56 ET "okay go ahead". Method: one independent Opus reader per desk, read-only, at the closeout commit, against the desk's own closeout steps; DAEDALUS re-found each deciding fact at the file before grading. Own-map-only; no desk file edited. OTTO, AEOLUS and HOMER were NOT read: none has an owner closeout dated after 12/02.

## MIDAS — stays **L4**, Conf H

Closeout read: commits f8f18ce240 to 2bc47eb28e of 2026-12-04 (state at 2bc47eb28e).

| Leg | Verdict | Basis |
|---|---|---|
| L5 clean closeout | **FAIL**, one step | Charter step 3 (`AGENTS/MIDAS/CLAUDE.md:54`, WQ-719 A): rewrite `NEXUS_BRIEF.md` at closeout when a figure, threshold or wait in it changed. The brief's last commit is dac0f1d3b1 of 11/30; its line 3 still reads "**Open:** … COT as-of 11/24 expected 11/30; contract-map review and WGC October about 12/04". All three were done on 12/04, and the brief carries none of MIDAS-21 MISS, the WGC October reading or WQ-839. Verified by DAEDALUS at the file 12/05 16:00 ET |
| L5 current (own boot path) | PASS | STATUS line 3 carries the 12/04 results; OPEN_ITEMS, SCRATCH and the predictions ledger agree; every prediction due by 12/04 is resolved; MIDAS-21's MISS states its reason and the arithmetic reproduces (−13,126 / 28,620 = −45.863%) |
| Inbox, sizes | PASS | nothing at the top level of `inbox/` or `inbox/WALTER/`; the Treasury curve-link packet tested, recorded (KB-MIDAS-313, SOURCES.md) and filed; charter 27,369 B, STATUS 14,104 B, OPEN_ITEMS 9,408 B |
| L5 mechanical-QC leg | N/A | WQ-181 ② |

Minor, sent to the owner: STATUS lines 9 and 57 still name December gold (GCZ26) where lines 20 and 21 say GCG27 (score latched at 2 either way); the scoring table still cites COT as of 11/17 though 12/01 was read; the memo to PROME says "The lesson is recorded" and `LESSONS.md` has no new row (last commit 11/23); rotation of STATUS and SCRATCH not stated or measured in the commit (charter step 4b); "15:3x" stamps remain in OPEN_ITEMS line 8 and PREDICTIONS row 22 after f71283fe0d said it replaced them; VX-MIDAS-M1-POS says open interest fell 24,271 on 11/24 where the consumed rows give 34,271; THESIS line 68 still says MIDAS-21 is pending.

**L5** on a DAEDALUS read of the next owner closeout that rewrites the brief. Not checked by the reader: root session-end steps 1b to 1e, the push receipt line, `boot.py`.

## BRENT — stays **L4**, Conf M

Closeout read: cc1df4b0b6 of 2026-12-04 18:16 ET. The five conditions set at Production Review 11:

| Condition | Verdict | Basis |
|---|---|---|
| A. TRACKER identity check with a price match | FIXED | `TRACKER.md:121`, added fa3b83f16e (12/01) |
| B. Brief Status and As-of lines to schema length, with a STATUS commit pin | **NOT FIXED** (half) | Status line 95 characters (fixed). As-of line 450 characters against the schema's short form; `grep -c "STATUS commit" NEXUS_BRIEF.md` = 0 (verified 12/05). Not queued, not dated |
| C. REGISTRY `last_verified` | **NOT FIXED**, not dated | 29 of 30 live rows past their own `max_stale_days`; the six Brent price rows read 2026-10-02 although the 12/04 re-key commit 3694751b50 edited those rows. Queued in SCRATCH item 10(g) with no date |
| D. STATUS and brief under 22,785 B at a closeout | **NOT FIXED**, not dated | STATUS 30,052 B (92%), brief 27,296 B (84%) at the closeout; 30,376 B and 27,329 B on 12/05 (verified). STATUS grew at a closeout that rotated 827 B: each re-stamp adds about 100 B to each of 8 standing rows |
| E. That closeout clean to an independent reader | **FAIL** | below |

What failed E: the brief NEXUS reads still states the OPEC+ monitoring-committee wait as open (brief line 50, line 84) after `CATALYSTS.tsv:11` graded it NOT MEASURABLE on 12/04, and still presents the 12/01 price view (45/35/20) as live after THESIS and CHANGELOG revised it 12/02 and resolved it 12/04. STATUS line 52 (refresh vintage "December 2") and line 56 (newest rotation "11-30") were stale at the closeout; these repeat items 10 and 11 of the 12/01 audit. Clean: predictions (none overdue), thesis, inbox (12 files moved, 12 log rows), the commit message's own figures and both rotation receipts reproduce.

Two facts outside the grade, for PROME: (1) `PROME/registry/READS.tsv` has no BRENT rows, so nothing declares which BRENT surfaces are read whole. (2) BRENT's 12/04 SCRATCH records two sites that refused it (`opec.org` press list, HTTP 403, "stopped"; Baker Hughes primary, HTTP 403, "no evasion"). The stops were made. Root `CLAUDE.md` § Blocked sites also says to tell Will; neither reader nor DAEDALUS found that telling in BRENT's 12/04 packets to PROME. Not adjudicated: under WQ-847 B (ruled 12/04 20:58 ET, after this closeout) a bare 403 gets one logged try under the browser-style name.

**L5** needs B, C and D closed or each given a date, and a closeout whose brief matches its own graded rows.
