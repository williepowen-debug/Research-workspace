# WINTERKORN — Memory archive (verbatim, not a read for a normal run)

Moved out of `WINTERKORN_MEMORY.md` by OTTO on 2026-10-14 (s029) to cut the spawn brief (review C M8: ~141 KB of required reads). Text is byte-for-byte as it stood; read it only when reconstructing how a docket decision was made.

---

## Older CHANGES SINCE LAST RUN block (diffed at the start of the 2026-07-25 run)

*(older block below: diffed vs the 2026-07-04 LAST RUN baseline, at the start of the 2026-07-25 run)*

- **OTTO has been dark 21 days** (last session 2026-07-04). Nothing in the docket was swept in that window.
- **Six rows fired unswept** between Jul 4 and Jul 25: Jul 14 banks, Jul 15 Fitch, Jul 15 MTB, Jul 20 First Brands vote, Jul 21 Ally — **plus a Jul 24 First Brands status conference that was never in the TSV at all** (docket gap; see LAST RUN).
- **The single biggest change: the Tricolor criminal track moved without us.** The Jul 29 hearing that the whole Oct 19 row was gated on became moot on ~Jul 7 — Castel ruled early. The TSV carried a stale Oct 19 2026 trial date for 18 days.
- **First Brands went from "scheduled" to "contested and multiday"** — a privilege fight plus a creditor motion to compel litigation-claim disclosure landed Jul 20, and a status conference was added Jul 24. The Jul 28 date itself never moved.
- CATALYSTS.tsv forward window had thinned to 8 rows with a docket gap at CVNA (no Q2 earnings row) and no EART 2026-4 row despite the NEXT RUN HINTS flag.

---

## LAST RUN entries 2026-07-04 and 2026-06-09

### 2026-07-04 — trigger: off-cadence forward-docket verification (OTTO-spawned; T-24 pre-Jul-28; after 25-day gap + OTTO's Jul-4 catch-up sweep)
- **Pre-fire verified (web tools loaded):** Jul 28 First Brands confirmation HOLDS (9am CT Lopez, no adjournment; combined w/ final DS; voting deadline Jul 20 6pm ET; ballot-cert/briefs Jul 27) `[Octus/TT/Kroll]`. Ally Jul 21 7:30am ET HOLDS `[Ally PR/8-K]`.
- **Two date corrections found + applied by OTTO:** (a) bank-earnings season-open Jul 15 → **Jul 14** (JPM+WFC+C all Jul 14 `[SEC 8-K/StockTitan]`); (b) MTB Jul 16 → **Jul 15**, `modeled`→`confirmed` `[ir.mtb.com]`. TSV re-sorted.
- **Two new rows added by OTTO:** Jul 20 First Brands creditor-vote deadline (🟡); Jul 29 Tricolor trial-scheduling hearing (🟠 — Castel decides Oct 19 vs Feb 2027).
- **Factual correction flagged + verified by OTTO:** Oct 19 Tricolor trial judge = **Castel**, not Liman (Liman took Dec-2025 cooperator pleas). Propagated across CATALYSTS/STATUS/MEMORY/WINTERKORN spec+memory.
- **PENDING cleared:** all 3 Jun-9 blocks resolved (see PENDING section).
- **Fitch cadence caveat:** index runs ~2mo data lag; a mid-Jul release likely carries ~May data — TSV note softened.
- **Baseline audit:** not triggered (off-cadence pre-fire run, not first-of-month, no post-miss).

### 2026-06-09 — trigger: T-3 pre-hearing (Jun 12 First Brands UST hearing) + inaugural-month baseline audit
- **Pruned:** none (no past-date rows in TSV — Jun 8 refresh already swept the May 13/20/25/29 First Brands rows).
- **Added:** none to TSV directly (baseline-audit deltas are propose-only → see PENDING).
- **Refreshed:** Jun 17 Tricolor row — framing updated from "creditor meeting / trustee distribution plan ETA" to "§341 creditor meeting (continued) / trustee distribution-plan watch"; notes now record Verita-confirmed Jun 17 10am CT AND already-noticed continuation to Nov 11 2026; resolution-at-risk-past-Sep-30 escalated from "modeled likely-slip" to concrete based on Nov 11 continuance.
- **Modeled-date revisions:** Jun 17 Tricolor row `date_class` flipped `modeled → confirmed` — the Jun 17 meeting itself is now docket-locked (Verita); the OTTO-29 resolution-slip risk stays in the notes but the meeting date is no longer a projection. (Old → new: modeled → confirmed; reason: Verita §341 continuance notice published.)
- **Pre-fire verification (load-bearing — 4 rows in 7-trading-day window):**
  - **Jun 12 First Brands UST §1112(b) hearing**: ✅ VERIFIED via Bloomberg (Jun 8 "second chance" article), TT News, Trucks-Parts-Service, Octus. 10am CT, Judge Lopez, multi-source convergence. Lopez explicitly warned he may rule that day. Jun 12 will simultaneously hear the second-chance vote-on-disclosure-statement request — adds upside-resolution path (deny conversion + approve DS = Jun 17 confirmation reopens).
  - **Jun 12 Carvana Discovery Production 2**: ⚠ UNVERIFIED via independent source. STATUS shows "on track"; STATUS is the operative read. Public searches (Delaware Chancery / StockTitan / PRNewswire derivative-litigation feed) did not surface a Jun 12 production-2 docket entry. Halt-on-ambiguity: row left as-is (no date change). Surfaced as ESCALATION below for OTTO awareness.
  - **Jun 17 First Brands plan-confirmation hearing**: ✅ VERIFIED via Kroll cases / Charles M. Moore Decl. — Jun 17 confirmation subject to court availability; voting + objection deadlines Jun 10 (tomorrow). Contingent framing intact (depends on Jun 12 UST denial + DS reset).
  - **Jun 17 Tricolor §341 (continued)**: ✅ VERIFIED via Verita — 10am CT, continued §341, already noticed CONTINUED to Nov 11 2026. Refresh applied (see above).
- **Baseline audit:** **fired** (inaugural run = treat-as-monthly-trigger per spawn brief). Light scope per default convention. Checked recurring-release universe against forward TSV window. **Proposed delta (5 gaps) → mirrored to PENDING for OTTO to accept/decline.**
- **Notes:** Inaugural run uncovered 2 second-order findings worth carrying — (a) Jun 12 hearing also addresses the disclosure-statement second-chance vote, creating a 2-headed outcome that the threshold_signal cell already half-captures ("deny+reset = Jun 17 confirmation path survives") but could be sharpened; (b) Tricolor continuance to Nov 11 implies STATUS CRITICAL TIMELINE may want a Nov 11 row added once the spawn brief's "STATUS sync" propagation runs.

---

## PENDING blocks 2026-07-25 and 2026-06-09 — all CLEARED by OTTO (dispositions inline)

### 2026-07-25 — PREDICTIONS-SYNC: Tricolor trial adjournment may move an OTTO-NN resolver
- Oct 19 2026 → **Jan 25 2027** (verified; see LAST RUN). Any OPEN prediction whose resolver leans on the Tricolor criminal trial as a fraud-surface-expansion catalyst now resolves **~3 months later, and outside 2026**. WINTERKORN does not edit PREDICTIONS. **Suggested resolution:** OTTO re-check the PREDICTIONS ledger for rows gated on the trial and re-date / re-arm-with-reason. Also check the Dec 31 year-end cluster (OTTO-07/-11/-12/-31) — if any of those leaned on trial-driven disclosure, the mechanism just slipped past the resolve date.
- **✅ OTTO DISPOSITION 2026-07-25 — checked, no re-dating required, but the check found something better.** Audited all 10 then-OPEN rows incl. the Dec-31 cluster: **none is gated on the Tricolor criminal trial.** The only `trial`/`criminal` string in the ledger is in OTTO-32's notes and refers to the *James* criminal case staying the *First Brands* civil suits — a different case. So the adjournment moves no resolver. **The real finding is the absence:** OTTO's prediction book had **zero exposure to the criminal track**, which this same session produced the strongest thesis validation of the year from (superseding §225 indictment charging both OTTO mechanisms + cooperating COO). **Action taken: created OTTO-33** (new corporate counterparty publicly implicated by Dec 31, 60%), with its discovery instrument named in-row. **Good escalation — it was right to raise even though the literal answer was "nothing to re-date."**

### 2026-07-25 — STATUS-SYNC: five propagations to CRITICAL TIMELINE
- Per TRUTH MODEL §3 these all fall inside the curated load-bearing subset. **Suggested resolution:** OTTO propagates at closeout. (a) **Tricolor trial Oct 19 2026 → Jan 25 2027** — a 🟠 tracked-case date change that leaves 2026 entirely; STATUS almost certainly still shows Oct 19. (b) **Dec 9 2026 Tricolor FPTC** — new tracked-case hearing. (c) **Jul 29 CVNA Q2 earnings** — new row on a tracked cockroach name. (d) **Jul 24 FB status conference + Jul 27 ballot certification** — new First Brands cluster rows. (e) **Jul 28 FB hearing re-framed** multiday/contested. Note (a) is the highest-risk divergence: a stale Oct 19 in STATUS is exactly the silent-drift class.
- **✅ OTTO DISPOSITION 2026-07-25 — all 5 propagated to STATUS CRITICAL TIMELINE.** (a) Oct 19 row struck through → Jan 25 2027, Chu-only, with the "catalyst has left 2026" consequence stated (you were right that STATUS still showed Oct 19 — 18 days stale); (b) Dec 9 FPTC row added; (c) Jul 29 CVNA row added + ACTIVE VECTORS Carvana section rewritten around the earnings/short-seller window; (d) Jul 24 + Jul 27 rows added, Jul 24 carrying your single-source caveat verbatim; (e) Jul 28 row re-framed to "hearing OPENS… MULTIDAY + CONTESTED… expect process, not resolution," and OTTO-32's PREDICTIONS notes given a matching resolution-mechanics reframe so the ledger and the timeline agree.

### 2026-07-25 — SCOPE: First Brands examiner report — fired interim report + a stalled investigation
- De Luca filed an **interim** Examiner's Report **2026-04-27** finding receivables "fabricated, repeatedly pledged, or never transferred as represented," naming CFO Stephen Graham and VP Finance Peter Andrew Brumbergs. Investigation is **paused — $7M budget exhausted**; ~90 days more work offered *if* funded. **No docketed report deadline exists**, so no TSV row was added (halt-on-ambiguity + no-fixed-date scope rule). **Suggested resolution:** OTTO decides (i) whether the Apr 27 interim report is already integrated into the thesis/fraud surface — if not, this is a live unintegrated primary; (ii) whether to add a standing monitor for a budget-increase motion, which is what would create a dockable follow-on report date.
- **✅ OTTO DISPOSITION 2026-07-25 — (i) NOT integrated; now integrated. (ii) standing monitor: YES.** OTTO's records had only "appointed Nov 19 2025, $7M budget, work plan approved Jan 2026, no public report-deadline yet" — the Apr 27 interim report was a genuine 3-month-old unintegrated primary. Added to STATUS CRITICAL TIMELINE with the corroborated finding (James ran the entities *"not as a for-profit business, but as a liquidity generating and value extracting enterprise"*). **Your judgment not to add a TSV row was correct** — no docketed deadline exists, so there is nothing to count down to; a standing monitor on the budget-increase motion is the right instrument and is now added.
- **⚠ ONE CLAIM NOT PROPAGATED — corroboration failed.** You reported the interim report as *"naming CFO Stephen Graham and VP Finance Peter Andrew Brumbergs."* Independent search confirmed the report, the Apr 27 date, the budget exhaustion, the ~90-day offer, and the "value extracting enterprise" language — **but returned nothing on either individual.** Naming individuals is a high-consequence claim, so OTTO applied its own `[ALLEG]`/corroboration bar and **left both names out of every OTTO surface.** Not a ding on the run — everything else you reported corroborated cleanly, and the report itself was a real find. **Convention going forward: when a report names natural persons, cite the specific document/paragraph, or flag the names separately as single-source so OTTO can gate them.**

### 2026-07-25 — CALENDAR-AMBIGUITY: three items I could not independently confirm (rows left unrevised)
- (a) **Jul 15 Fitch Auto ABS Index release** — no dated Jul-2026 release findable; newest public mirror (2026-05-21) still covers the January index. Row left `modeled` at Jul 15. OTTO may have Fitch direct access WINTERKORN lacks. (b) **Jul 24 First Brands status conference** — added as a row but **single-source (Kroll case calendar via search mirror; direct fetch 403)**; two independent search calls returned identical detail (1:30pm CT, Ct 401, 515 Rusk St), but that is one underlying source, not two. OTTO to confirm it occurred and what came of it. (c) **Whether a Jul 29 Castel conference still exists** — pre-adjournment reporting referenced Jul 29 (and an Aug 6) conference; the Jul 7 order supersedes the Jul 29 *purpose* but I could not confirm cancellation. Row kept and marked SUPERSEDED rather than deleted.
- **✅ OTTO DISPOSITION 2026-07-25 — 1 of 3 resolved, 2 correctly left alone.** (a) **Fitch — RESOLVED, and you were right.** OTTO has no Fitch-direct access either; an independent sweep confirms the newest available data is still **March 2026** (60+ DQ 6.11% / ANL 8.80% / recovery 37.48%). The Jul 15 row fired and produced **no new data**. Swept in STATUS as "FIRED — NO NEW DATA," and the consequence recorded: **OTTO-04's key input is now 4 months stale by data-month and the summer re-deterioration remains unobserved.** Your confirmation of the index-month/collection-month mechanism is a genuine upgrade — the lag is now sourced, not assumed. (b) **Jul 24 status conference — left as you filed it**, single-source caveat carried verbatim into STATUS rather than laundered into a clean row. Outcome still unknown. (c) **Jul 29 Castel conference — left SUPERSEDED, not deleted.** Correct call: independent reporting confirms Castel granted the adjournment ~Jul 7 to **Jan 25 2027** while the Jul 29 date's *purpose* evaporated, and separately shows Jul 29 referenced as where the date "may be confirmed" — so the hearing plausibly survives with a changed purpose. **Deleting it would have destroyed a live node; halting was right.**

### 2026-06-09 — CALENDAR-AMBIGUITY: Jun 12 Carvana Discovery Production 2 unverifiable from public sources
- WINTERKORN searches (Delaware Chancery / StockTitan / PRNewswire / general derivative-litigation press) did not return a confirming source for a Jun 12 production-2 docket entry. STATUS still shows "T-4, on track" — STATUS is the operative read. **Halt-on-ambiguity:** row left at Jun 12, not revised. **Suggested resolution:** OTTO confirm via direct Chancery docket access or the derivative-action coordinator before Jun 12; if undated, re-class as `modeled` with a target window. No action required if STATUS is correct.

### 2026-06-09 — STATUS-SYNC: Tricolor Nov 11 continuance + Jun 17 framing refresh propagation
- Verita-confirmed §341 continuance to Nov 11 2026 (after Jun 17). STATUS CRITICAL TIMELINE row currently reads "Jun 17 Tricolor creditor meeting — trustee distribution plan ETA / ⚠️ AT RISK / likely SLIP." **Suggested resolution:** OTTO at closeout: (a) update the Jun 17 STATUS row framing to match the refreshed TSV (continued §341, distribution-plan watch); (b) add a Nov 11 row to STATUS CRITICAL TIMELINE (and to CATALYSTS.tsv if OTTO judges it load-bearing). OTTO-29 substance unchanged — resolution-slip risk past Sep 30 now concrete rather than modeled.

### 2026-06-09 — BASELINE AUDIT (inaugural-month): 5 proposed delta rows for OTTO accept/decline
Light scope per default convention. Per-case dockets get full forward; rolling monthly releases get next-2.

1. **2026-06-15 (approx) — Fitch Auto ABS Index, May 2026 print** — 🟠 — OTTO,CARL — `confirmed` — Monthly Fitch ABS Index (60+ DQ / recovery / ANL). Most recent cited in MEMORY-STANDING-MONITORS is Jan 2026; Feb/Mar/Apr/May prints have been releasing on a monthly cadence and should be tracked given OTTO-04 trajectory. Suggested rationale: missing this means OTTO-04 monthly-burn tracking can drift. **Source:** Fitch direct + Auto Finance News.
2. **2026-07-15 (approx) — Fitch Auto ABS Index, Jun 2026 print** — 🟠 — OTTO,CARL — `confirmed` — Next-2 rolling monthly per default convention. Same rationale.
3. **2026-06-?? (mid-month) — S&P + KBRA + Moody's ABS surveillance May data** — 🟠 — OTTO,REGINALD — `modeled` — Rating-agency monthly surveillance is on-event + monthly; the on-event additions (CreditWatch placements / ECNL revisions) feed OTTO-04 and the Lender Watchlist directly. Suggested rationale: ratings-agency framing is currently inferred via secondary sources (Auto Finance News); a direct row keeps the cadence honest.
4. ✅ **CLOSED 2026-08-14 — NY Fed Q2 2026 Household Debt & Credit PUBLISHED Tue Aug 11 and swept by OTTO.** Row pinned 08-06-modeled → **08-11-actual**. **Q2: auto $1.713T (+1.66% QoQ, ATH) / transition-to-90+ 3.0028%** — supersedes the Q1 figures this item carried ($1.685T / 2.97%, published May 12). **Calibration for the next cadence call: the 08-04..08-11 WINDOW was correct and the 08-06 midpoint PIN was 5 days early — keep this row's date_class as a window, do not collapse it to a midpoint.** Method note for future runs: the data workbook is reachable at the standard media-library path (`HHD_C_Report_2026Q2.xlsx`) independent of any news page, so probe the file directly rather than waiting for a press release to be indexed.
5. **2026-11-11 — Tricolor §341 (continued) further continuance** — 🔴 — OTTO,REGINALD — `confirmed` — Already known per Verita continuance notice; Tricolor distribution-plan resolution slipping past Sep 30 OTTO-29 resolve makes this the next-canonical observation point. Suggested rationale: this date NOW exists in the docket — adding it keeps the case-tracking forward-window correct.

Plus 1 NOT proposed (per scope convention): **ABS new-issue pricing windows (EART Q3 / Bridgecrest / GCAR modeled rows)** — Standing Monitor flags EART Q3 typically Sep; close enough to Sep 30 OTTO-04 resolve that the modeled-pricing row would be informative, but ABS pricing dates are projectable + revise on SEC EDGAR FWP within ~7d. WINTERKORN defers proposing until ~T-30 of the pricing window per standard convention. No action needed.

**Bank earnings (Tricolor-named subset: JPM, 5-3, BCS, Regions, MTB, OBK):** TSV already carries the Jul 15 cycle-open row + Jul 16 MTB row. No bank-earnings additions proposed this audit — current TSV coverage adequate for OTTO-30 forward-discovery scope. Next bank-earnings additions would be Q3 cycle (Oct-Nov), too far forward this audit.

---

## NEXT RUN HINTS carried from 2026-07-25 — superseded 2026-10-14

### Hints for next run (carried from 2026-07-25)

**🔴 Sweep the Jul 28 First Brands confirmation outcome first — it is the operative OTTO-32 resolver.** Verified HOLDS as of 7/25 with no adjournment. But it is **multiday and contested**, so "what happened on the 28th" may not be the whole answer — check whether the hearing ran into Jul 29/30 and whether Lopez ruled from the bench or took it under advisement. Sequence to read in order: **Jul 27 ballot certification** (first public read on the Jul 20 vote — impaired-class rejection ⇒ cramdown fight) → **Jul 28+ hearing**. Plan confirmed = OTTO-32 CONFIRMED well inside Sep 30. Sources: Law360, Octus, Trucks-Parts-Service, Kroll-via-mirror.

**🔴 Do NOT re-verify the Tricolor Jul 29 hearing as a decision gate — it is dead.** Castel granted the adjournment ~Jul 7. Trial is **2027-01-25**, FPTC **2026-12-09**. The Jul 29 TSV row is marked SUPERSEDED and is awaiting OTTO's prune-or-repurpose call — **if OTTO hasn't cleared it, propose deleting it.** Next real Tricolor criminal checkpoint is the Dec 9 FPTC; re-verify monthly, weekly from ~Nov 9.

**🟠 Jul 29 CVNA Q2 earnings — the first sweep target of the next run.** After close, call 5:30pm ET. **Short-seller protocol is live** (root CLAUDE.md § Short-Seller Report Monitoring): Gotham has covered CVNA before and dropped its report *on earnings day* — the Feb 18 2026 lesson. If OTTO has any CVNA position, the T-7 scan was due 7/22 and is now late.

**Jul 24 First Brands status conference — outcome unknown.** Added as a row from a single Kroll-mirror source; confirm it occurred and what came of the privilege/discovery fight.

**Fitch Auto ABS Index — the public mirror has gone stale and this is now a recurring problem.** Auto Remarketing's newest indexed piece (2026-05-21) still covers the *January* index. Two runs in a row the Fitch row has been unverifiable from public sources. **Consider escalating to OTTO whether this row should be `modeled` indefinitely or whether OTTO has Fitch-direct access.** Cadence confirmed and unchanged: index month = collection month + 1, release lags further ⇒ a mid-month release carries ~2-month-old data. Don't over-read print freshness.

**EART 2026-4 — check EDGAR first thing.** `modeled` at 2026-08-17; zero filings as of 7/25 (positive-controlled). Cadence says mid-to-late Aug, **earlier than the old "typically Sep" note** — that note is now corrected in STANDING MONITORS. Revise the row on FWP appearance.

**First Brands examiner — the interesting thread is the *budget*, not a report date.** De Luca's interim report landed 2026-04-27; investigation then **paused for lack of funds**. There is no deadline to dock. What *would* create one is a motion to increase the $7M budget — watch for that, and it produces a ~90-day report clock if granted.

**Baseline audit is DUE next run if it's the first run of August.** Read CALIBRATION first: rating-agency direct surveillance stays DEFERRED (Auto Finance News mirror covers it). NY Fed Q2 HDC (Aug 12-15) is already docketed.

**4 open PENDING blocks from this run** (PREDICTIONS-SYNC on the trial re-date, STATUS-SYNC ×5 propagations, SCOPE on the examiner, CALENDAR-AMBIGUITY ×3). Do not remove them — OTTO clears.

**Method note worth keeping: primary beat trade press by a full news cycle twice this run.** SEC EDGAR 8-K filing dates settled all four earnings rows instantly and unambiguously; Inner City Press carried the Tricolor adjournment while natlawreview (Jul 6) and the Green Street/AFN mirrors were still printing "Oct 19 holds, Jul 29 hearing pending." When a trade-press date and a docket/filing date disagree, the filing wins — and check the *year and day* on the article before believing it.

---

## LAST RUN entry 2026-07-25 (moved 2026-10-14 after the 10/14 run)

### 2026-07-25 — trigger: on-demand T-3 pre-hearing (Jul 28 First Brands confirmation), after 21-day OTTO dark period

- **🔴 Jul 28 First Brands confirmation — VERIFIED HOLDS.** No adjournment/continuance in any mirror as of 7/25. 9am CT, Judge Lopez, SDTX Courtroom 401, combined with final DS approval `[Law360 2026-07-20; Trucks-Parts-Service; witzamfm 2026-07-01; Octus]`. **New framing captured:** the hearing is **MULTIDAY and CONTESTED** — creditors moved 7/20 to compel more disclosure on the litigation claims anchoring the plan, and Lopez was weighing a privilege question `[Law360 2026-07-20]`.
- **🔴 DATE CORRECTION — Tricolor trial 2026-10-19 → 2027-01-25.** Castel did **not** wait for the Jul 29 hearing: he **granted** Chu's adjournment on/about **2026-07-07**, setting trial **Jan 25 2027 10am** and a **Final Pre-Trial Conference Dec 9 2026 2pm** `[Inner City Press 2026-07-07 contemporaneous SDNY report; corroborated by CourtListener docket 1:25-cr-00579 carrying the Jan 25 2027 date]`. Note the granted date is Jan 25 2027, **not** the Feb 1 2027 placeholder Castel floated 6/29 — a hallucination would have echoed the placeholder. **Stale-vintage trap avoided:** natlawreview (2026-07-06) and Green Street/AFN mirrors still describe "Oct 19 holds, Jul 29 hearing pending" — they pre-date the ruling by one day. Year+day verified on every source.
- **Jul 29 Tricolor row re-framed to SUPERSEDED** (premise resolved early). Row retained, not pruned — whether a Jul 29 conference still sits on Castel's calendar is UNVERIFIED. OTTO to prune or re-purpose.
- **4 fired rows swept for docket facts (all HOLD as docketed, verified against SEC EDGAR 8-K filing dates — primary, not trade press):** JPM/WFC/C all 8-K **2026-07-14**; MTB 8-K **2026-07-15**; ALLY 8-K **2026-07-21**. Zero date drift. Analytical read left to OTTO.
- **Jul 15 Fitch ABS Index — RELEASE UNCONFIRMED, halt-on-ambiguity.** No dated Jul-2026 index release findable in public mirrors (Auto Remarketing's newest indexed piece is 2026-05-21 and *still covers the January index*). Row left unrevised. **Cadence mechanism now confirmed rather than assumed:** index month = collection month + 1 ("January index reading, which covers the December 2025 collection period"), with release lagging further — so the standing "mid-Jul release carries ~May data" note is **correct** and now has a source.
- **Jul 20 First Brands vote — fired, outcome NOT public.** Tallies are not disclosed until the **Jul 27 ballot certification**; no result in any mirror. This is expected, not a gap.
- **5 rows ADDED** (see ROWS ADDED in return block): Jul 24 FB status conference (docket gap — fired unswept, never in TSV), Jul 27 FB ballot certification (promoted out of the Jul 20 row's notes), Jul 29 **CVNA Q2 earnings** (docket gap closed), Aug 17 **EART 2026-4** FWP window (`modeled`), Dec 9 Tricolor FPTC.
- **CVNA Q2 = 2026-07-29 after close, call 5:30pm ET** `[CONF Carvana IR press release via StockTitan + Yahoo Finance]`. Closes the gap OTTO flagged. **Jul 29 is now a triple-event day** (CVNA + the superseded Tricolor row + day 2 of a multiday FB hearing).
- **EART 2026-4: true zero on EDGAR.** SEC full-text search returns **0** filings — and I **positive-controlled** it (2026-2 → 98 hits, 2026-3 → 35 hits incl. FWP 2026-06-10) before banking the gap, per `[[finding_discovery_tool_wrong_slice_false_zero]]`. Added as `modeled` 2026-08-17 from issuer cadence (~2mo spacing), which is **earlier than the standing-monitor "typically Sep"** note.
- **First Brands examiner: no dockable date, but a fired event OTTO may not have.** De Luca filed an **interim** Examiner's Report **2026-04-27** and then **paused the investigation — the $7M budget was exhausted**; he stated ~90 days of further work *if* additional funding is approved. Conditional, no docketed deadline → not added as a row; escalated to OTTO.
- **Baseline audit:** not triggered (on-demand T-3 pre-hearing run; not first-of-month; no OTTO-flagged post-miss).
- **Sources blocked this run:** Kroll direct (403, known auth-gate), CourtListener direct fetch (403 — but its docket content was indexed and readable via search), Green Street News (403).

---

## OTTO hints for the 2026-10-14 run — consumed by that run (moved 2026-10-14)

### Hints for the next run (written by OTTO 2026-10-14, s029 — you have not run since 2026-07-25)

*(Consumed by the 2026-10-14 WINTERKORN run. Dispositions: 1 → s028 rows verified (LAST RUN); 2 → 13 rows checked, 0 revisions; 3 → 0 archived, the 9/15 row is eligible 10/16; 4 → NY Fed row ADDED as an accepted class, PENDING audit #1; 5 → §341 11/11 re-verified; 6 → EART 2026-4 ISSUED, PENDING SWEEP-FACTS; 7 → audit run, delta in PENDING. OTTO may archive this block.)*

1. **Read § CHANGES SINCE LAST RUN first.** Every row marked "NEW s028" in CATALYSTS is an **OTTO hand entry, not your output.** Verify each date at its source before presenting it as verified.
2. **Pre-fire window is crowded.** Rows inside 7 trading days of 10/14: 10/15 CRMT bridge-6 STD (**BROCK owns the grade**; you verify the date only, by the EDGAR index-page acceptance time) · ~10/15 SDART/BLAST 10-D · 10/16 MTB Q3 · 10/20 ALLY Q3 · 10/21 CRMT backstop #4 (BROCK) · ~10/21 Tricolor suppression ruling (modeled; check CourtListener for ECF entries after the 10/7 hearing). 10/19 NEXUS, the 10/20 WINTERKORN-run row, 10/21 Carvana T-7 and OTTO-07 re-run are OTTO-internal: nothing to verify.
3. **The docket was restructured by OTTO on 10/14:** 28 swept rows dated ≤ 9/14 moved verbatim to `CATALYSTS_ARCHIVE.tsv`; the file was date-sorted; the 7/15 Fitch row was RETIRED; four stale notes annotated (review C M3/M4). Job step 1 is now ARCHIVE, never delete. The 2026-09-15 RETIRED row becomes archive-eligible from 10/16.
4. **Propose the NY Fed Q3-2026 HDC row** (accepted class, none exists) as a WINDOW.
5. **Re-verify the 2026-11-11 Tricolor §341 row** at Verita (last verified 6/09, 127 days).
6. **EART 2026-4** (8/17 row, FIRED-UNSWEPT): run the EDGAR FTS check with a positive control and report; OTTO sweeps it with the 10/21 shelf re-run.
7. **Baseline audit:** due (first run of October). Read CALIBRATION first — Fitch and the non-MTB/ALLY banks are now DECLINED.

---

## Moved 2026-12-01 (OTTO s052, DAEDALUS changelist item 1): verbatim, byte-for-byte; not a read for a normal run

### Older LAST RUN entries (2026-11-12, 11-05, 10-28, 10-14)

### 2026-11-12 (16:44–16:55 ET, stamps from `date`): trigger = OTTO cadence spawn (s045, PROME wake prome-e8), 7 days after the last run, and the T-3/T-4 pre-hearing check for First Brands 11/16–11/18
- **Archive: 0 moved.** Cutoff 10/13; oldest hot row 10/16. **Count conserved:** 42 hot + 47 archive = 89 → 43 hot (42 kept + 1 added) + 47 archive = 90. CATALYSTS_ARCHIVE.tsv untouched. Every past row carries an outcome word except 11/06 Manheim, whose OTTO note says "swept" in lower case (not eligible until 12/06 anyway).
- **Not touched (owner instruction):** 11/12 EART 2026-5 · 11/12 CRMT · 11/13 Chu; byte-identical, asserted in the edit script. Findings on them are in the return block and PENDING 2026-11-12.
- **Pre-fire (7 trading days, 11/12–11/20, plus 11/21): 9 rows scanned, 0 date revisions.** SDART/BLAST 11/16 verified at EDGAR (three trusts, 15th-or-next-business-day, 7 of 7) · FB 11/16 date holds, content unconfirmed (no auction, sale or procedures entry) · **FB 11/17 CONFIRMED and widened: DIP cash-sweep stipulation Dkt 3953 set there 11/10** (minute entry; Dkt 4070 read) · FB 11/18 holds; Kingsbridge order Dkt 4065 docketed in error · FB 11/21 MOR holds, none filed · SDT ~11/15 is OTTO's check date · three held rows reported, not edited.
- **Added (1):** 12/04 OTTO-36 resolve deadline (PREDICTIONS Resolve_Date missing from the TSV).
- **Refreshed:** 11/17 event/check/signal rewritten for the sweep stipulation · 11/30 EART row names OTTO-36 · 11/30 Tricolor vehicle-sales threshold_signal: live readings stripped (TRUTH MODEL 2) · notes appended on 11/16 ×2, 11/18, 11/21, 12/04, 12/09, 1/25, 2/1, 2/9.
- **Modeled-date revisions: none.** EART ~11/30 window noted as 11/25, 11/27 or 11/30 (Thanksgiving 11/26).
- **Discovery:** PENDING 2026-11-12 (SEC v. Chu stayed; James opposition and Rule 15 motion; Chu pretrial filings and sealed entries; FB sweep hearing; Rule 2004 list unchanged).
- **Sources OK:** CourtListener feeds ×10 (FB, James ×2, Chu ×3, SEC v. Chu, Kollar, Seibold, Brumbergs) · RECAP storage (FB 4021/4023/4046–4050/4065/4070; James 163/165–167; all HEAD 200, read) · Verita POST ×2 (11/05–11/12 all entries; 1/1–11/12 '2004 or Ares') · EDGAR submissions (SDART/BLAST ×3, EFCAR, CRMT) + FTS (EART 2026-5 vs 2026-4). **Not available:** CourtListener SEARCH (no token in this shell).
- **Baseline audit:** no audit trigger this run (11/05 was November's first run; no post-miss flagged).

### 2026-11-05 (18:09–18:24 ET, stamps from `date`): trigger = OTTO cadence spawn, 8 days after the last run; first run of November, so the monthly baseline audit fired. Priority: court rows fired since 10/28
- **Archive: 0 moved.** Cutoff 10/06; the oldest hot row is 10/16. **Count conserved:** 32 hot + 47 archive = 79 → 38 hot (32 kept + 6 added) + 47 archive = 85. CATALYSTS_ARCHIVE.tsv untouched.
- **Fired rows, fact at source, all in the row notes:**
  - **10/20 FB D&O (Dkt 3669): FIRED, held, no order; reset to 11/18 10:00 AM CT** (clerk minute entry 11/02, with Kingsbridge Dkt 3841; an 11/13 setting was cancelled). ECF 160 pp.7-8 in the criminal case gives one party's account, including *"the Bankruptcy Court has indicated that it will not take further action on the ABC Insurers' Motion while the Appeal is pending"* (Hr'g Tr. 7:5-19, not read).
  - **10/21 FB §721 (Dkt 3796): RESOLVED, GRANTED 11/02, Dkt 4022** (PDF read): FBG Debtors, 9/1/2026 through 3/31/2027, limited wind-down basis. MORs monthly; September's by 11/21.
  - **Chu suppression (ECF 108): ACKNOWLEDGED-PENDING.** No ruling in any feed. Newest entries ECF 189 'Preclude' and 190 'Letter' (10/29), labels only, PDFs not in storage. ECF 188 absent. 10/26 sealed entry unchanged.
  - **10/27 FB §341: §702 answered, no election** (Dkt 4027 ¶9, 4009, 4029 n.13).
  - **11/02 FB status conference: FIRED, held, no sale ruling; hearing 11/16 1:00 PM CT** (Dkt 4021). Dkt 4020: new JessCo stalking-horse bid $14.5M and a PROPOSED auction 11/06. No bidding-procedures order seen; Dkt 4023 is missing from feed and storage.
  - **11/05 M&T: FIRED, 10-Q filed** 0000036270-26-000060 (18:21:11Z). Not read.
  - **Kollar/Seibold allocutions: NOT POSTED** at any channel I can reach, 98 days after the 7/30 unsealing order. Feeds 72048621/72048613/72049071/72048976 end 12/23/2025; RECAP storage entries 9-20 on all four case ids 404 (entry 8 200 on the two Seibold ids, control entry 1 200). A transcript can be released without a docket entry, so this is NOT a negative.
- **Swept by pointer, BROCK-owned, not re-judged:** 10/28 backstop #5 · 11/01 bridge-8 (KB-BRK-415 ninth bridge, KB-BRK-419 tenth).
- **Added (6):** 11/09 CRMT STD (BROCK) · 11/10 CRMT backstop #7 (BROCK) · 11/16 FB hearing · 11/18 FB D&O + Kingsbridge · 11/21 FB first MOR (a Saturday; the order names the date) · 11/30 Tricolor Ares response deadline.
- **Refreshed:** 11/17 row rewritten (§721 off the setting; Evolution motions remain, setting UNCONFIRMED after a textless 11/02 clerk entry) · 2/1 and 2/9 James rows: judge Torres → Caproni, courtroom UNVERIFIED, adjournment fight recorded, dates unchanged.
- **Modeled-date revisions (2):** NY Fed ~11/04 → **11/10 11:00 ET**, now `confirmed` (advisory dated 11/04) · Chu check row ~10/21 → ~11/13 (ESCALATION-LOG: at the old date it had fallen out of boot's 11-day list with no outcome; not a court date).
- **Not touched (owner instruction):** 10/28 Carvana · 10/29 EART · 10/30 THESIS; byte-identical, asserted in the edit script.
- **Pre-fire (7 trading days, 11/05–11/16): 11 rows scanned, 1 date revision (NY Fed).** Manheim 11/06 holds (10/14 receipt + 5th-business-day rule; not re-read at Cox) · Tricolor §341 11/11 re-verified at Verita · EART 2026-5 still 0 FTS hits, positive-controlled · CRMT 11/09 and 11/10 BROCK-sourced only · SDART/BLAST ~11/16 cadence (11/15 is a Sunday) · SDT and Chu are check dates. **Beyond the window:** Chu 12/4, 12/9, 1/25 no change seen through the 10/29 feed entries.
- **Discovery:** PENDING 2026-11-05. **The largest item is my own miss:** see the Rule 2004 block.
- **Self-correction during the run:** I first stamped Dkt 1486 with Dkt 1297's hash (glob order misread) and caught it before writing memory; the TSV carries the right one.
- **Sources OK:** CourtListener feeds (FB, Chu ×3, James ×2, Brumbergs, Kollar ×2, Seibold ×2, SEC v. Chu) · RECAP storage (23 FB + 7 James PDFs fetched; headers or text read, not every page) · Verita POST ×4, no 403 · EDGAR submissions and FTS · NY Fed advisory · web search (Weil, null on Chu and on Caproni). **Failed:** Patterson 25-90392 (no docket id on this box) · James ECF 160 Ex. 1 (not in storage) · Chu ECF 189/190 and SEC ECF 16/18/19 (not in storage).
- **Baseline audit:** fired (monthly). 25 forward rows checked; delta in PENDING.

### 2026-10-28 (~22:10–22:23 ET): trigger = OTTO cadence spawn, 14 days after the last run. Priority: the fired court rows carried unverified since 10/25
- **Archive: 0 moved.** No hot row is older than 30 days; the oldest is 10/16 and the cutoff is 9/28. **Count conserved:** 28 hot + 47 archive = 75 → 32 hot (28 kept + 4 added) + 47 archive = 79.
- **Fired court rows: the fact at source for each, all written into the row notes:**
  - **10/16 Tricolor BlackRock 2004: FIRED, resolved by court order.** There was no agreed order: letter briefs and discovery protocols went to Chambers. Verita **Dkt 1472** (signed 10/22, entered 10/23; PDF read, sha256 `03bbb6429dd82e9e19071f7f773826cac35caee94c3744e994d0c6d7eec50fe4`): Motion GRANTED, and BlackRock applies the **Trustee's** responsiveness criteria. BlackRock keeps protective-order rights over commercially sensitive information, non-Debtor investments and third-party client confidential information. Disputes go to in camera sampling with categorical rulings. The order names no new party.
  - **10/20 First Brands D&O (Dkt 3669): ACKNOWLEDGED-PENDING.** Held (clerk 3956). Transcript Dkt 3990 is restricted to 1/25/2027. Edward James (3985) and Patrick James (3991) ordered daily transcripts. **No order on 3669** in CourtListener's index through Dkt 4003 (RSS feed + RECAP storage + the 10/25 cached search). Scoped to that index; not a negative.
  - **10/21 First Brands §721 (Dkt 3796): FIRED, CONTINUED to 2026-11-17 1:00 PM CT** (hybrid). Sources: Dkt 3997, filed 10/27 by Sommers's counsel, PDF read, sha256 `258a0111961d6a9cdcf7cc92dcc9dc909aebc8e18dd86fe8d9a82545b5995ac9`, plus the 10/27 clerk minute entry. On 10/21 itself there was a status conference: witness Daniel Jerneycic, exhibits admitted (clerk 3973).
  - **~10/21 Chu suppression (ECF 108): ACKNOWLEDGED-PENDING.** The hearing **closed 10/9**: *"Government rests. Defense rests. Court reserves decision."* Post-hearing letters ECF 185 (10/16, Chu), 186 (10/21, USA) and 187 (10/22, Chu, motion to strike 186 or for leave to reply). **No ruling in CourtListener's index.** The newest item is a **SEALED minute entry dated 10/26**, content unknown. The 10/13 unnumbered "Evidentiary Hearing" entry is still textless. The 10/9 entry shows the hearing ended that day, so 10/13 is not shown to be a hearing day.
  - **10/27 First Brands §341(a): FIRED, HELD and concluded** (minute entry 10/27 filed by Engelhart: *"Debtor appeared by zoom, potential assets"*). A §702 permanent-trustee election was possible at this meeting (Onset, Dkt 3989). The minute entry is silent on whether one was requested. No UST election report seen through Dkt 4003.
  - **10/28 Carvana Q3: FIRED.** Accessions -000066 (8-K 2.02/9.01, 20:05:55Z) and -000067 (10-Q, 20:11:03Z) confirmed at the EDGAR submissions JSON. Content is OTTO's.
- **Added (4):** 11/02 First Brands hybrid status conference 1:00 PM CT on Dkt 3933, the McHenry wind-down sale (Dkt 3996 + clerk minute entry) · 11/17 First Brands continued §721 + Evolution turnover hearing 1:00 PM CT (Dkt 3997) · ~12/15 SDART+BLAST November-collection 10-D (`modeled`) · ~12/30 EART November-collection 10-D (`modeled`; window 12/29–12/31; the "December 2026 10-D" that OTTO-34 names).
- **Not touched (owner instruction):** 10/28 CRMT backstop #5 and 11/01 CRMT bridge-8 (BROCK) · 10/29 EART September 10-D (OTTO reading it) · 10/30 THESIS target (internal).
- **Pre-fire (7 trading days, 10/29–11/06): 7 rows scanned, 0 date revisions.** 11/02 new at source · 11/04 NY Fed: no advisory yet (URL probes 10/20–10/28; web search), Q3 xlsx 302 vs Q2 control 200 · 11/05 M&T: Q3 10-Q not filed at 10/28 (EDGAR) · 11/06 Manheim: not re-read at Cox (old URL 404), but the 10/14 receipt and the 5th-business-day rule agree. 10/29 / 10/30 / 11/01 owner-held.
- **Re-verified beyond the window:** Tricolor §341 11/11 10:00 CT (Verita: the 6/2 Dkt 1213 notice is still the only continuance notice through 10/28).
- **Modeled-date revisions: none.** The ~10/21 Chu row stays as OTTO's check date, with next-check 11/04 in its notes.
- **Discovery (in PENDING 2026-10-28):** the First Brands DIP-agent cash-sweep stipulation fight and the "broader settlement and financing" with the Ad Hoc Group · Chu MILs (ECF 178: exclude the government's expert Prof. Christopher Palmer; ECF 184: government MIL with exhibits "Amended Petition", "Chu Declaration", "Radford Letter") · Tricolor trustee interim reports 10/28 (final report still projected 9/30/2030) · Tricolor vehicle-sale deadline extended again (Dkt 1467, 10/16) · James 1:26-cr-00029 ECF 141–143 (an unidentified motion and its opposition).
- **Sources:** CourtListener RSS feeds (6 dockets) OK · RECAP storage (HEAD probes, positive-controlled on Chu 176 and FB 3973; 28 FB PDFs read) · Verita POST OK (the 2nd POST 403'd once, the 3rd OK) · EDGAR OK · Inner City Press OK (pointer only). **Failed:** CL search API 401 · Kroll `Home-LoadDocketData` empty body · NY Fed news page 302 · Cox category page 404.
- **Baseline audit:** no audit trigger this run. Monthly: the first November run. Post-miss: none flagged.

### 2026-10-14 (~22:36–22:58 ET) — trigger: OTTO spawn after an 81-day lapse; first run of October, so the monthly baseline audit fired

- **Archive: 0 moved.** The only row older than 30 days (8/17 EART 2026-4) has no outcome, so it is ESCALATED as passed-but-unswept (folded into the 10/21 row). **Count conserved:** 33 hot + 28 archive = 61 → 42 hot (33 kept + 9 added) + 28 archive.
- **Pre-fire: 13 rows in the 10/15–10/23 window (10 existing + 3 added tonight at source); 0 date revisions.** Verified: CRMT 10/15 STD (DATE ONLY, at the 8-K text + index page; feed shows nothing after 10/8) · CRMT 10/21 backstop arithmetic · SDART/BLAST ~10/15 cadence (6 of 6 on the 15th or the next business day; none filed yet) · MTB 10/16 + ALLY 10/20 (issuer scheduling releases, press mirrors) · CVNA 10/28 → T-7 10/21 · Chu suppression ~10/21 (ECF 171; an unexplained 10/13 entry, see PENDING). Internal rows (10/19, 10/20, 10/21 OTTO-07) need no check. Receipts sit in each row's notes.
- **Re-verified beyond the window:** Tricolor §341 11/11 10:00 CT (Verita) · Chu 12/4, 12/9, 1/25/27 (no adjournment entries 8/15–10/13) · Manheim 11/6 (Cox) · EART ~10/29 (window 10/28–10/30).
- **Added (9):** 10/16 Tricolor BlackRock 2004 confer deadline · 10/20 First Brands D&O-insurers hearing · 10/21 First Brands §721 hearing · 10/27 First Brands §341(a) · ~11/04 NY Fed Q3 window (`modeled`) · ~11/12 EART 2026-5 window close (`modeled`) · ~12/07 Manheim Nov (`modeled`) · 2027-02-01 First Brands criminal PTC · 2027-02-09 First Brands criminal trial.
- **Refreshed / stripped (TRUTH MODEL rule 2):** live prints removed from the 10/15, 10/29 and 11/06 rows. Prediction confidences removed from 10/16 and 10/21. 10/20 WINTERKORN row → DONE EARLY. The 10/21 suppression event text, the 11/11 time and the 12/31 what_to_check (added OTTO-33/-34) were corrected.
- **Modeled-date revisions: none.** All modeled rows match STATUS.
- **EART 2026-4 ISSUED** (8/19 → 8/28; first 10-D 9/29). Facts are on the 8/17 row for OTTO's sweep.
- **Discovery:** three items, all in PENDING 2026-10-14: the First Brands criminal trial 2/9/27 with cooperators docket-confirmed; the Tricolor trustee's Rule 2004 examination of BlackRock; the First Brands trustee Engelhart docket-confirmed.
- **Sources:** EDGAR (submissions, index, FTS) OK · CourtListener SEARCH ~10 calls + 1 RECAP PDF (1:26-cr-00029 ECF 139, VERIFIED, sha256 8bf642a9…) · Verita POST OK after a rebuilt CA bundle · Cox and NY Fed OK. Blocked: ir.mtb.com, truckpartsandservice.com (403).
- **Baseline audit:** fired (monthly). Delta in PENDING.

*(The 2026-07-25 run entry → `WINTERKORN_MEMORY_ARCHIVE.md`, moved verbatim 2026-10-14.)*

*(The 2026-07-04 and 2026-06-09 run entries → `WINTERKORN_MEMORY_ARCHIVE.md`, moved verbatim 2026-10-14.)*

---


### Cleared PENDING banners (10/14 dispositions, Jun-9, Jul-25)

> **✅ OTTO dispositions of the 2026-10-14 PENDING blocks (s029, same night):**
> - **First Brands criminal track** — assessed, **not** a cooperating-witness trigger firing: the cooperators' case (US v. Brumbergs, 1:26-cr-00025, Torres) was filed early 2026, so this is OTTO's discovery latency, not new cooperation (the OTTO-30 trap); OTTO re-checked the case number at CourtListener 10/14. The dates (pretrial 2/1/27, trial 2/9/27) go to STATUS and to WALTER for BROCK. The Brumbergs / Graham names are now docket-sourced; their cooperation still rests on one press article.
> - **BlackRock Rule 2004** — an OTTO-33 *lead*, recorded in the ledger note; not an implication. OTTO did not re-read Dkt 1298.
> - **STATUS-SYNC** — applied: six rows added; Dec 9 and Dec 31 priorities follow the TSV (TRUTH MODEL rule 1).
> - **SWEEP-FACTS (EART 2026-4)** — swept (ISSUED; OTTO re-checked at EDGAR) and archived.
> - **SPEC ERRATA** — all four fixed in `WINTERKORN.md` (judge, bank list, RETURN template, docket ids).
> - **BASELINE AUDIT delta** — NY Fed Q3 row accepted as added · Kingsbridge 10/23 admin-expense hearing DECLINED (routine, no OTTO action gate) · OTTO-35 resolve row: propose ~150 days out · Bridgecrest window: deferred as proposed.
> - **CALENDAR-AMBIGUITY** — open; left to the next run.

> **✅ ALL 3 JUN-9 PENDING BLOCKS CLEARED 2026-07-04** (OTTO): (1) Carvana Jun-12 prod-2 CALENDAR-AMBIGUITY → confirmed PHANTOM, catalyst retired (WINTERKORN's halt-on-ambiguity was correct); (2) Tricolor Nov-11 + Jun-17 STATUS-SYNC → applied (Nov 11 in TSV+STATUS, Jun 17 swept); (3) 5-delta BASELINE AUDIT → all applied/superseded (Fitch prints, NY Fed Q2, Tricolor Nov 11 all docketed; rating-agency #3 stays DEFERRED in CALIBRATION). **No open PENDING as of Jul 4.** Historical blocks retained below for audit trail.

> **✅ ALL 4 JUL-25 PENDING BLOCKS CLEARED SAME-SESSION 2026-07-25 (OTTO s016).** Dispositions inline under each block below. Summary: (1) PREDICTIONS-SYNC → **no re-dating needed**, no OPEN prediction was gated on the Tricolor trial — but the *absence* was itself the finding, and **OTTO-33 was created** to give the book criminal-track exposure. (2) STATUS-SYNC → **all 5 propagated**. (3) SCOPE/examiner → **was NOT integrated; now integrated**, standing monitor added. (4) CALENDAR-AMBIGUITY → 1 of 3 resolved independently, 2 left unresolved and correctly unrevised. **No open PENDING as of 2026-07-25 close.**


### Dispositioned 2026-10-14 PENDING blocks (CALENDAR-AMBIGUITY block kept in place, still open)

### 2026-10-14 — DISCOVERY / SCOPE: First Brands criminal track: trial 2/9/2027, cooperators docket-confirmed (OTTO assesses; WINTERKORN did not act)
- **Case:** US v. Patrick James & Edward James, **1:26-cr-00029** (SDNY, Judge **Analisa Torres**). CourtListener dockets 72203330 / 72203217 / 72203326. `[CONF ECF 59, 5/8/2026: "Trial in this matter is set for February 9, 2027, at 9:00 a.m."]` Speedy Trial time is excluded to 2/9/2027 (ECF 76). The pretrial conference is **2/1/2027 12:00 PM** (ECF 104). ECF 139 (10/6, read at primary) moved only the expert and Daubert dates: Daubert motions are now due 12/22/2026. The 10/5 status conference was adjourned sine die; *"The Court shall issue rulings on the pending motions in due course"* (ECF 136). Pending motions include **Patrick James's 9/4 motion to sever trials** (ECF 108, with "Exhibit 42 - Onset Complaint"). Both dates are now TSV rows. **Neither was on any OTTO surface**: OTTO's files carry only the early-press "trial scheduled June 2026" (ML-OTTO-006).
- **Cooperators, named persons with sourcing given per the 7/25 convention:** **US v. Brumbergs, 1:26-cr-00025** (Torres; dockets 72208928 / 72353885) is the case of **Peter Andrew Brumbergs** (the caption) and **Stephen Graham**. ECF 32 (7/27) reads *"the Court ADJOURNS sine die the sentencing of Mr. Graham currently set for August 3, 2026"* until after the James trial, with a status update due 4/16/2027 `[CONF docket text]`. That he pleaded guilty and is cooperating, under a cooperation agreement dated 2/25 and a plea dated 3/2, rests on press only `[PRESS TT News 2026-03-06]`. That article quotes his allocution: *"I knew that the financial statements issued to First Brands' lenders contained false and misleading information"*, conduct period 2018–2025, and names Point Bonita (Jefferies), Raistone and Evolution. **This is the corroboration OTTO's 7/25 gate asked for** before carrying the two names from the examiner report: Graham's name now comes from a court order, Brumbergs's from a case caption.
- **OTTO decides:** whether this fires the standing outbound trigger *"Cooperating witness reveals new fraud/participants"* (→ CARL, REGINALD via WALTER), or whether it predates the trigger and only needs integrating into THESIS / STATUS.

### 2026-10-14 — DISCOVERY: Tricolor Ch.7: trustee's Rule 2004 examination of BlackRock (OTTO-33 relevance is OTTO's call)
- `[CONF Verita docket titles]` **Dkt 1298** (filed 7/8/2026, Trustee Burns): Rule 2004 motion against **BlackRock, Inc., BlackRock Financial Management, Inc., and the Senior Preferred Members**. The BlackRock entities objected 7/29 (Ropes & Gray; Dkt 1350). On **9/1** the court ruled *"Objection overruled. Motion GRANTED. Parties to confer on topics and upload order."* At the **10/7** status conference the parties were told to keep conferring **until 10/16**, and to file competing forms of order if they do not agree. Transcripts of 9/1 and 10/7 are under the 90-day restriction until 12/9/2026 and 1/11/2027. **No OTTO surface mentions it.** A Rule 2004 examination is discovery, **not** a public implication of fraud. Whether it matters for OTTO-33 (*"a counterparty NOT on OTTO's named list publicly implicated"*) is OTTO's judgment, not mine. TSV row added for 10/16.
- Same window, also on Verita: the trustee's **second emergency motion to extend the vehicle-sales deadline** (Dkt 1455, with an expedited motion 1457) was heard **10/14 at 2:30 PM**; outcome not posted at run time. Vervent objection deadlines 10/21 and 10/23. A Navarro Towing 9019 settlement motion, with objections due 11/2. Holman's Sept auctioneer fee of $280,935, with objections due 10/16. Adversary 26-03102 (Lopez v. Tricolor). All are routine; **none docketed**.

### 2026-10-14 — STATUS-SYNC: 6 tracked-case rows to propagate + 2 priority mismatches
- **Tracked-case hearings added to the TSV (spec STATUS inclusion rule):** 10/16 Tricolor BlackRock 2004 confer deadline · 10/20 First Brands D&O-insurers hearing (Dkt 3669; time UNVERIFIED) · 10/21 First Brands §721 operate hearing 09:00 CT · 10/27 First Brands §341(a) 11:00 CT · 2027-02-01 First Brands criminal pretrial conference · 2027-02-09 First Brands criminal trial. **Optional** (recurring or modeled rows, STATUS's call): the ~11/04 NY Fed window, the ~11/12 EART 2026-5 window and the ~12/07 Manheim release.
- **Priority mismatches between TSV and STATUS (event SET aligned, all 22 old forward rows present in STATUS):** Dec 9 FPTC is 🟠 in the TSV and 🟡 in STATUS. Dec 31 year-end cluster is 🟡 in the TSV and 🟠 in STATUS. Which side moves is OTTO's choice.
- **STATUS content upgrade candidate:** the First Brands row says *"trustee name (Engelhart) snippet-only"*. The name is now docket-confirmed: "Trustee Eva S Engelhart" is the filer of Dkt 3796, 3861, 3873 and 3875 and the 9/29 §341 notice `[CONF CourtListener RECAP descriptions]`.

### 2026-10-14 — SWEEP-FACTS: EART 2026-4 issued (8/17 row; OTTO sweeps with the 10/21 OTTO-07 run)
- `[CONF EDGAR FTS, trust CIK 0002150254]` ABS-15G 8/18 · 424H + FWP 8/19 · FWP 8/26 · 424B5 + closing 8-K 8/28 · first 10-D 9/29. Controls: 2026-3 = 130 hits, 2026-5 = 0. The 10/21 row's line *"EART 2026-4 absent = the first candidate"* no longer applies. I left it in place with a note, because the wording is OTTO's. The Exeter cadence test moves to EART 2026-5 (new row, window 10/20–11/12).

### 2026-10-14 — SCOPE / SPEC ERRATA (ESCALATION-LOG: applied in my own sections; the spec is OTTO's to fix)
- `WINTERKORN.md` gives the Tricolor Ch.7 judge as **"Judge Burns"** (BASELINE AUDIT recurring-release universe table, L133). **Anne Elizabeth Burns is the Ch.7 trustee; the judge is Michelle V. Larson (N.D. Tex.)** `[CONF Verita docket titles]`. Corrected in STANDING MONITORS here; the spec needs OTTO's edit.
- `WINTERKORN.md` CALIBRATION HINTS still says *"Don't propose bank earnings outside the JPM/5-3/BCS/Regions/MTB/OBK set"*. That conflicts with the 10/14 narrowing to MTB + ALLY, and ALLY is not in that old set. The RETURN template's *"Pruned: [resolved events removed (past + >1wk old)]"* also predates the archive rule. I followed CALIBRATION and the archive rule.
- The spec says CourtListener holds **two** per-defendant dockets for US v. Chu. There are now **three**: 72046760, 72046761 and **72046805**.
- **TSV size:** `CATALYSTS.tsv` is **46,501 B** after this run (32,437 B at start; 9 rows with receipt-length notes). `read_cap_check.py --agent OTTO` does not count it as a boot whole-read (the boot uses `catalyst_countdown.py`), so no rule is breached. WINTERKORN's read-set does read it whole, though. Nine swept rows (9/15–10/07) become archive-eligible between 10/16 and 11/07. If OTTO wants a byte cap or a shorter-notes rule for the TSV, it would go in the spec.

### 2026-10-14 — BASELINE AUDIT delta (propose-only; monthly trigger; window 10/14–11/30)
| # | Date | Event | Suggested priority / who_cares / date_class | Rationale | Status |
|---|---|---|---|---|---|
| 1 | ~2026-11-04 (window 11/04–11/12) | NY Fed Q3-2026 HDC | 🟠 / OTTO,CARL,REGINALD / modeled | Accepted class, no row existed (hint 4) | **ADDED as an accepted class (ESCALATION-LOG, veto by deleting the row)** |
| 2 | 2026-10-23 10:00 AM CT | First Brands: Kingsbridge Holdings administrative-expense application hearing (Dkt 3841) | 🟡 / OTTO,BROCK / confirmed | A dated First Brands hearing, but a single creditor's admin claim, i.e. routine | **Proposed, NOT added** |
| 3 | 2027-06-30 | OTTO-35 resolve date | 🟢→🟠 / OTTO / confirmed | Prediction resolve date absent from the TSV; outside the 150-day horizon until ~2027-01-31 | Proposed for a later run |
| 4 | ~Oct–Nov 2026 | Bridgecrest (BLAST) next deal launch window | 🟠 / OTTO,REGINALD / modeled | ABS-pricing class; not modeled this run (cost note: lowest yield) | Deferred to next run |
- **Excluded per CALIBRATION:** the Fitch Auto ABS Index (DECLINED). Q3 earnings for JPM / 5-3 / BCS / Regions / OBK (DECLINED: 5 events). S&P / KBRA / Moody's monthly surveillance (DEFERRED).
- **Checked, no gap:** Manheim (11/06 in the TSV, verified) · 10-D cycles (4 rows) · MTB / ALLY · Tricolor §341 11/11 · Tricolor criminal 12/4, 12/9, 1/25 · SDT ~11/15 · Carvana Q3 10/28. **Carvana Chancery:** no dated milestone found in a web search (SEARCH-NOT-FOUND, not a negative; OTTO has the direct Chancery access).
- **Filled under job step 2 rather than proposed (per-case full forward expansion, the 7/25 accepted pattern):** the three First Brands Ch.7 hearings, the two First Brands criminal dates, the Tricolor BlackRock deadline, the EART 2026-5 window and the 12/07 Manheim row.


### Consumed NEXT RUN HINTS (written 11/19, 11/12, 11/05, 10/28, 10/14; each 'kept as history')

### Hints written by WINTERKORN 2026-11-19, end of run (consumed by the 11/27 run; kept as history)

1. **Cadence:** due at the first OTTO session on or after **11/26** (Thanksgiving); the first run of December triggers the monthly baseline audit, so if OTTO is next in session 12/01 or later, run both. T-3 before 12/09 (FB sale + Chu FPTC) falls ~12/04–12/06.
2. **Sweep targets:** FB: orders on Dkt 3953 and 3144/3792 (under advisement since 11/17); Kingsbridge 3841 (find what happened); first MOR (11/21; Mon 11/23 not late); notice of successful bidder for McHenry; §365(d)(1) order (4027) · James: Caproni ruling on ECF 160; what ECF 168 (11/16 letter) was · Chu: ECF 108; whose counsel withdrew (ECF 199/200); unsealing of 188/191–193 · Tricolor: Ares by 11/30; objections to Chu's D&O motion by 12/04; vehicle-sales extension or end of sales by 11/30 · CRMT rows 11/20 and 11/22 are BROCK's grades, consume only.
3. **Pre-fire next time (window ~11/26–12/09):** EART October 10-Ds · Ares, vehicle-sales 11/30 · Hertz ~12/01 · Goodgame + OTTO-36 12/04 · Manheim 12/07 · FB sale 12/09 · Chu FPTC 12/09 · then 12/15 FB D&O and 12/16 Tricolor D&O at T-3.
4. **Rolling rows to add when predecessors fire:** December-collection 10-Ds (~1/15 SDART+BLAST, ~1/29 EART) (~1/15 SDART+BLAST ADDED 11/19; add ~1/29 EART once the ~11/30 EART cycle fires) · MTB/ALLY Q4 when announced (~mid-December) · NY Fed Q4-2026 (propose mid-January) · OTTO-35 resolve (~1/31/2027 horizon entry).
5. **Archive step:** next eligible rows are 10/20 and 10/21 (from 11/20/11/21), 10/27, 10/28 ×2, 10/29, 10/30 (11/27–11/30), 11/01–11/06 (12/02–12/07). Word-match, case-insensitive, never the substring.
6. **Baseline audit (first December run):** carry Bridgecrest ~1/15, transcript-release dates (Tricolor 10/14 hearing transcript releases 1/31/2027, Dkt 1489), §365 1/29, the Vervent 5/20/27 hearing only if OTTO wants routine Tricolor admin dates (probably not).
7. **Do NOT re-run:** Kroll data endpoint · Carvana Chancery web search · Cox mid-month PDF hunt · web search for Chu/Caproni news · full 'Rule 2004' re-diff unless the newest entry moves past Dkt 1486 · RECAP storage probes for entries already 404 today (James 168, Chu 199/200) before a feed shows a PDF link.

### Hints written by WINTERKORN 2026-11-12, end of run (consumed by the 11/19 run; kept as history)

1. **Cadence:** due at the first OTTO session on or after **11/19**. If OTTO is in session 11/13–11/15, nothing here needs a T-3 rerun: 11/16–11/18 were checked today. If OTTO stays dark past 11/23, sweep the 11/16, 11/17, 11/18 and 11/21 outcomes first.
2. **Sweep targets:** FB: minutes/orders from 11/16, 11/17 (Dkt 3953 sweep; Evolution 3144), 11/18 (Dkt 3669; Kingsbridge 3841 re-entered?); the McHenry auction result, which no entry shows yet; first MOR (due 11/21; Monday 11/23 is not late); §365(d)(1) order (Dkt 4027); Sommers allocation objection (4047) outcome · James: Caproni's ruling on ECF 160 (this decides 2/1 and 2/9), any order on the Rule 15 motion (ECF 163) · Chu: ruling on ECF 108; any unsealing of 188/191–193 · Tricolor: Ares response or stipulation by 11/30; Holman October application order; any vehicle-sales extension motion.
3. **Pre-fire next time (window ~11/19–12/01):** 11/21 MOR · ~11/30 EART October 10-Ds (window 11/25, 11/27, 11/30; EDGAR closed 11/26) · 11/30 Ares · 11/30 vehicle-sales deadline · 11/30 year-end follow-up (internal) · ~12/01 Hertz (OTTO's watch; EDGAR CIK 1657853 / 47129) · 12/04 Goodgame + OTTO-36.
4. **Rolling rows to add when predecessors fire:** December-collection 10-Ds (~1/15 SDART+BLAST, ~1/29 EART) once the 11/16 and ~11/30 cycles fire · MTB/ALLY Q4 dates when announced (~mid-December) · NY Fed Q4-2026 window (propose mid-January) · OTTO-35 resolve (2027-06-30) when it enters the 150-day horizon (~1/31/2027).
5. **Archive step:** rows dated 10/16–10/28 become eligible 11/15–11/27; all now carry an outcome word (FIRED / RESOLVED / SWEPT / GRADED). The 11/06 Manheim row says "swept" in lower case: a case-sensitive word match will miss it at 12/06; match case-insensitively on the word, never the substring (UNSWEPT ≠ SWEPT).
6. **Baseline audit:** the first run of December triggers the monthly audit (window December–January). Carry the 11/05 delta items still open (Bridgecrest ~1/15, transcript-release dates, §365 1/29).
7. **Do NOT re-run:** Kroll data endpoint · Carvana Chancery web search · Cox mid-month PDF hunt · web search for Chu / Caproni news · the HTTP GoDaddy cert URL (use HTTPS) · a full 'Rule 2004' re-diff unless the newest entry number moves past Dkt 1486.

### Hints written by WINTERKORN 2026-11-05, end of run (consumed by the 11/12 run; kept as history)

1. **Cadence:** due at the first OTTO session on or after **11/12**, which also serves as the T-3 for the 11/16–11/18 First Brands hearings. If OTTO stays dark past 11/18, sweep facts first.
2. **Sweep targets:** James: any ruling on ECF 160, a response, or a Caproni scheduling order (read the feed entry, then the PDF; this decides whether 2/1 and 2/9 move and is the first thing to check) · Chu: ruling on ECF 108, ECF 189/190 once in storage, what 188 was · FB: textless 11/02 'Hearing Cont' entry, Dkt 4023, DIP-sweep order, §365(d)(1) order, bidding-procedures order, McHenry auction result and notice of successful bidder, any continuance of 11/17 · Tricolor: Ares stipulation status, BlackRock post-1472, §341 outcome after 11/11 · SEC v. Chu stay ruling · Kollar/Seibold transcripts (HEAD entries 9–20; feeds first).
3. **Pre-fire next time:** 11/16 FB (is it the sale hearing?) · 11/17 FB · 11/18 FB · 11/21 MOR · 11/16 SDART/BLAST · 11/30 EART · 11/30 Ares · 12/07 Manheim from Cox's 11/06 release, which names the next date.
4. **Re-pin / swap:** when 11/12 closes, the EART 2026-5 row becomes a sweep, and OTTO grades it. When the Chu check row (~11/13) comes up with no ruling, re-date it again rather than let it fall out of boot's window. Add December-month 10-D rows (~1/15, ~1/29) when the November ones fire.
5. **Archive step:** rows dated 10/16–10/28 become eligible 11/15–11/27. Only with an outcome word; **10/29 and 10/30 carry none yet**, OTTO sweeps those. Word-match, never substring.
6. **Rule 2004 list:** read the full list each run from now on (`DocumentName='2004 or Ares'`), not one thread. New movants, withdrawals and agreed orders are the discovery signal. If OTTO wants the other motions read, that is a commissioned pass, not a docket run.
7. **Do NOT re-run:** `recap_pull.py search` · Kroll data endpoint · Carvana Chancery web search · Cox mid-month PDF hunt · web search for Chu or Caproni news (null tonight; primaries lead the press here) · the Dkt 4010/4011 'transcript notices', which are BNC mailing certificates, not transcripts.

### Hints written by WINTERKORN 2026-10-28, end of run (consumed by the 11/05 run; kept as history)

1. **Cadence:** due at the first OTTO session on or after **11/04**. A **T-3 run before the 11/17 First Brands hearing** (~11/12–11/14) is also due if OTTO is in session then. If OTTO stays dark past 11/10, the 11/02, 11/04 and 11/06 rows will have fired: sweep facts first.
2. **First run of November = monthly BASELINE AUDIT** (window November–December). Carry the deferred Bridgecrest next-deal window (10/14 audit row #4). Propose the MTB/ALLY Q4 dates only once the issuers announce (~mid-December).
3. **Sweep targets:** an order on FB Dkt 3669 (D&O insurers; transcript 3990 restricted to 1/25/2027) · the outcome of the 11/02 McHenry-sale status conference (Dkt 3933) · any UST §702 election report from the 10/27 §341 · an order on the DIP cash-sweep stipulation (3952/3953) · **the Chu suppression ruling** (RSS feeds of all three Chu docket ids; also read what the 10/26 SEALED minute entry becomes if unsealed) · Tricolor post-1472 BlackRock protective-order motion or in camera dispute (Verita, search `BlackRock or 2004`).
4. **Pre-fire next time:** 11/11 Tricolor §341 (Verita `DocumentName=meeting`) · 11/12 EART 2026-5 window (EDGAR FTS, positive-controlled against 2026-4) · ~11/15 SDT and ~11/16 SDART/BLAST · 11/17 FB hearing (look for a further continuance notice by Sommers's counsel, Jones Murray, as with 3997).
5. **Re-pin:** NY Fed Q3 HDC from the media advisory (probe `newsevents/mediaadvisory/2026/MMDD-2026` in the 10/29–11/06 range; the Q3 xlsx was still 302 on 10/28) · Manheim 12/07 from Cox's 11/06 release page (the category URL used before now 404s; search for the November release text).
6. **Archive step:** the 10/16–10/28 rows become eligible from 11/15 to 11/27. **Only rows with an outcome word go.** Tonight's rows marked ACKNOWLEDGED-PENDING (10/20 D&O, 10/21 Chu) have NO outcome and must NOT be archived. FIRED-with-outcome rows (10/16, 10/21 §721, 10/27, 10/28 CVNA) are eligible once OTTO has swept them. Word-match, never substring.
7. **Do NOT re-run:** `recap_pull.py search` anonymously (401; DEWEY decides on a token) · the Kroll data endpoint · the Carvana Chancery web search · the Cox mid-month PDF hunt for a next-release date (it carries none).

### Hints written by WINTERKORN 2026-10-14, end of run (consumed by the 10/28 run; kept as history)

1. **Cadence:** the next run is due at the first OTTO session on or after **10/21** (7 days). If OTTO is in session on 10/17–10/19, a **T-3 run** is also due before the 10/20 and 10/21 First Brands hearings (spec cadence). If OTTO stays dark past 10/27, the 10/15–10/27 window will hold ~17 fired rows: sweep facts first, then add rows.
2. **Pre-fire sweep targets next time:** the First Brands 10/20 hearing TIME (look for an agenda or witness and exhibit list notice on docket 71483359) · whether the 10/21 §721 hearing went forward · the 10/27 §341, held or reset · the Chu suppression ruling (query all three docket ids, and resolve the 10/13 "Evidentiary Hearing" entry) · the Tricolor BlackRock agreed order or competing orders after 10/16 · the result of the 10/14 Tricolor vehicle-sales-deadline hearing.
3. **Archive step:** rows dated 9/15, 9/18, 9/20, 9/30, the four 10/01 rows and 10/07 become eligible over 10/16–11/07. All carry explicit outcomes (RETIRED / SWEPT / RESOLVED). Run the word-match, never the substring (UNSWEPT ≠ SWEPT).
4. **Rolling next-two to add when their predecessors fire:** 10-D November-month rows (~12/15 SDART/BLAST; ~12/30 EART, which is also OTTO-34's Dec-2026 resolving filing; confirm with OTTO which filing counts) · NY Fed Q4-2026 (~Feb 2027 window) in mid-January · MTB/ALLY Q4 when the issuers announce (~mid-December) · OTTO-35 resolve (2027-06-30) once it enters the 150-day horizon (~2027-01-31).
5. **Baseline audit:** the next monthly trigger is the first run of November (audit window November–December). Bridgecrest's next-deal window was deferred this run (PENDING audit row #4).
6. **Re-pin from announcements:** NY Fed's media advisory for the ~11/04 window; Cox's 11/6 page for the 12/07 Manheim date; an EART 2026-5 424H (if it lands, the 11/12 row becomes a sweep).
7. **Do NOT re-run:** the Carvana Chancery web search (no milestone found 10/14; OTTO has direct access) or the NY Fed Q4-2025 date hunt (the window needs no more than three anchors).

*(OTTO's 10/14 hints, consumed by the 10/14 run → `WINTERKORN_MEMORY_ARCHIVE.md`.)*



## Moved 2026-12-01 (PENDING disposition pass): OTTO s052; verbatim, byte-for-byte; not a read for a normal run

| Block (PENDING, by date and topic) | Disposition (OTTO s052, 2026-12-01) |
|---|---|
| 08-14 SCOPE, unobservable obligations | APPLIED by OTTO 8/14; the standing rule carried to hot Standing context |
| 10-14 CALENDAR-AMBIGUITY (Chu 10/13 entry; FB 10/20 time) | MOOT: both dates passed; FB D&O reset to 11/18, then 12/15 |
| 10-28 BlackRock Rule 2004 order | APPLIED: OTTO-33 Notes (s040); widened 11/05 (next rows) |
| 10-28 FB Ch.7 administration | SUPERSEDED by the 11/05 to 11/27 FB blocks |
| 10-28 Chu report-every-run | SUPERSEDED: suppression ruled 11/20, ECF 204 (ML-OTTO-401) |
| 10-28 CourtListener auth | APPLIED: spec universe rows 132-135 put the feed first; OTTO MEMORY tooling line |
| 11-05 Rule 2004 campaign | APPLIED: OTTO-33 Notes 11/05, ML-OTTO-362, WALTER drop SIG-OTTO-WALTER-20261105-tricolor-rule-2004-names-and-first-brands-trial, LESSONS row |
| 11-05 FB criminal (Caproni; adjournment) | APPLIED: same WALTER drop, ML-OTTO-359, STATUS 2/9 row |
| 11-05 FB Ch.7 | APPLIED: ML-OTTO-360 |
| 11-05 Tricolor criminal + SEC | APPLIED: ML-OTTO-361; SEC case stayed 11/09 (ML-OTTO-387) |
| 11-05 Weil wind-down | NO-OP: a law firm's wind-down meets no OTTO trigger row; checked 12/01, WALTER holds no Weil record. Handed to WALTER for routing 12/01 at PROME's request (`AGENTS/WALTER/inbox/SIG-OTTO-WALTER-20261201-weil-wind-down-handoff.md`, 94d02c2c29); NO-OP for OTTO only |
| 11-05 STATUS-SYNC | APPLIED s041 (CALIBRATION 11/05 grade) |
| 11-05 BASELINE AUDIT delta | CARRIED: NEXT RUN HINTS item 6, December audit; graded in CALIBRATION 11/05 |
| 11-05 SPEC ERRATA | APPLIED to the spec universe table; the Verita recipe is moot (blocked 12/01); CATALYSTS size: this line first said it "stays on STALE_PUNCHLIST", which was false (no row existed); row added 12/01 21:17 ET (STALE_PUNCHLIST #24) |
| 11-12, six blocks | CONSUMED s045 (ML-OTTO-387); EART 2026-5 resolved 12/01 (ABS-15G 11/25) |
| 11-19, three blocks | CONSUMED s048 (ML-OTTO-397; CALIBRATION notes 11/19) |
| 11-27, six blocks | GRADED s049 (CALIBRATION 11/27; ML-OTTO-401/402); the Omni block was told to Will 12/01 |

### From PENDING (29 blocks)

### 2026-08-14 — SCOPE (OTTO-authored, OTTO-executed; recorded here so WINTERKORN inherits the rule) — **do not docket unobservable obligations**

**Finding.** Four rows WINTERKORN inherited from OTTO's s017 close (`2026-08-05` Rule 17 subpoena deadline, `2026-08-07` defense privilege log, plus the 8/14 gov't-exemplar and 8/21 defense-submission steps carried inside that row's notes) were keyed to **party-to-party discovery obligations that structurally cannot produce a docket entry.** All swept **empty** on 2026-08-14 — `[CONF CourtListener docket_id 72046761: ZERO entries 2026-08-01..08-14, latest is Dkt 116 (7/30)]`.

**Why they can never fire usefully.** Rule 17 subpoena applications are routinely **ex parte and/or sealed**, and *serving* a subpoena requires no docket entry at all. Privilege logs are **exchanged between counsel and are never filed**. So the row's "what_to_check" was unanswerable through the only channel OTTO has.

**Executed by OTTO this session (no WINTERKORN action required):** the chain was collapsed into **one row at a modeled `2026-09-04`** keyed to the *first DOCKETED output* — an in camera submission, motion to compel, privilege dispute, or an order resolving one. The `2026-08-05` row is annotated and **deliberately NOT re-armed on a date.**

**STANDING RULE FOR FUTURE RUNS — apply at row-creation time, not at fire time:** before docketing any deadline, ask *"what artifact does this obligation produce, and does it land in a channel WINTERKORN can read?"* If the answer is a private exchange, **key the row to the first observable downstream artifact instead.** This is the same halt-on-ambiguity instinct WINTERKORN already applies to dates, extended from *"is the date right?"* to *"is the EVENT visible?"*. ⚠ **Corollary, and it matters for grading:** on rows of this class, **absence of a docket entry is NOT evidence of absence** — never report one as a negative finding.

### 2026-10-14 — CALENDAR-AMBIGUITY: two unverified items (rows NOT revised)
- (a) **US v. Chu, unnumbered "Evidentiary Hearing" entry dated 2026-10-13** on CourtListener docket 72046760 (no description in the RECAP index; no press). ECF 171 said the hearing would run 10/7, then 10/8–9 as needed. Whether it ran on 10/13 or something else was entered that day is UNKNOWN. The ~10/21 row is an OTTO check date and stays.
- (b) **First Brands 10/20 hearing time.** Dkt 3800 is the *"Amended Notice of Hearing for October 20, 2026"*; the original 3669 setting was 10:00 AM. Time UNVERIFIED. Remote-testimony notices filed 10/13 show the setting is live.

### 2026-10-28 — DISCOVERY: Tricolor Ch.7 BlackRock Rule 2004 resolved by order (OTTO-33 relevance is OTTO's call)
- `[CONF Verita Dkt 1472, signed 10/22, entered 10/23, PDF read]`: the court granted the trustee's motion over BlackRock's positions. BlackRock applies **the Trustee's** responsiveness criteria. A protective-order carve-out is reserved for commercially sensitive information, non-Debtor investments and third-party client information. Disputes are resolved by in camera sampling. The examination topics sit in a protocol sent to Chambers, not on the docket. **No new party named.** This is discovery authorized, **not** a public implication. Whether BlackRock / the Senior Preferred Members count as "outside the named list" for OTTO-33 is OTTO's judgment; the order does not say anyone participated in, financed, or was defrauded by the scheme.

### 2026-10-28 — DISCOVERY: First Brands Ch.7 trustee administration (OTTO / BROCK assess; WINTERKORN did not act)
- **DIP-agent cash sweep:** a proposed stipulation and agreed order (Dkt 3952/3953, filed 10/19 by the Ad Hoc Group with the FBG trustee) would modify the stay so the DIP Agent can *"sweep and apply cash collateral of the FBG Converting Debtors"*. Objections: Evolution + SPV trustee Sommers (Dkt 3988; as quoted in Onset's 3989, it argues the proposed stipulation's ¶2 would be an impermissible non-consensual third-party release of the DIP Agent, the Ad Hoc Group and the DIP Secured Parties) and Onset (Dkt 3989, 10/25). Onset's characterization (an objector's, `[ALLEG]`-grade): the interim trustee *"proposes to turn over nearly all of the FBG Estates' cash to the DIP Agent"*, linked to a *"not-yet-finalized but apparently forthcoming settlement and financing arrangement with the Ad Hoc Group"*. No order seen through Dkt 4003.
- **Fee-allocation fight:** Onset (3975), Aequum (3982) and UMB (3983) object to allocating the final Ch.11 fee applications to SPV estates. Guidepost (the examiner's forensic accountant) final fee application Dkt 3994: fees $1,276,730, expenses $5,521,714 (per the RECAP description).
- **§702 election:** possible at the 10/27 §341 meeting; the outcome is not on the docket as indexed. Next WINTERKORN run checks for a UST election report.
- **11/02 status conference on the McHenry wind-down sale (Dkt 3933; 3934 sealed)** and **11/17 continued §721 hearing**: both docketed as rows.

### 2026-10-28 — DISCOVERY: Tricolor criminal (US v. Chu), report-every-run items
- Charging documents / pleas: **none new** in the indexed docket (ECF 165–187 + minute entries, 9/22–10/26).
- New since 10/14: ECF 178–180 (10/8) is Chu's MIL to exclude the government's proposed expert, **Prof. Christopher Palmer**. ECF 182–183 (10/15) are the government's voir dire and jury instructions. **ECF 184 (10/15)** is the government's MIL, with exhibits *"Amended Petition"*, *"Chu Declaration"* and *"Radford Letter"*; the document was not read, so "Radford" is single-source, a docket-description name only. ECF 177 (10/7) is a letter from the Tricolor Ch.7 trustee on a privilege assertion in response to Chu's Rule 17 subpoena. A SEALED minute entry is dated 10/26.
- Suppression: the hearing closed 10/9 with decision reserved. Letters 185–187 followed. No ruling indexed. **The V3 trigger ("suppression granted in material part") has NOT been observed fired, and has not been observed failing.**

### 2026-10-28 — SCOPE / TOOLING: CourtListener search API now requires auth (ESCALATION-LOG)
- `recap_pull.py search` → HTTP 401 *"Authentication credentials were not provided"* on v4, and 403 on v3. It worked anonymously through 10/25 (`~/.cache/dewey_recap/requests.log`). The workaround applied this run: the **per-docket RSS feed** (`https://www.courtlistener.com/docket/<docket_id>/feed/`) is anonymous and returns the latest 30 entries with full descriptions. RECAP storage PDFs remain public (`storage.courtlistener.com/recap/gov.uscourts.<court>.<pacer_case_id>/…<entry>.0.pdf`; case ids: FB txsb.487046, Chu nysd.654892/654891/654893, James nysd.656996, Tricolor Ch.7 txnb.532333). **Limits:** the feed holds 30 items (about 5–7 days on First Brands), and storage holds only purchased PDFs. A storage miss is never a negative. **DEWEY owns `recap_pull.py`.** Whether to get a `COURTLISTENER_TOKEN` or to add a feed mode is a DEWEY/OTTO call, routed via OTTO. WINTERKORN edits nothing outside docket/.

### 2026-11-05 — DISCOVERY / SCOPE: Tricolor trustee's Rule 2004 campaign is far wider than the one thread I reported (OTTO-33 scoring is OTTO's; WINTERKORN did not act)
- **My miss, stated plainly.** On 10/14 and 10/28 I reported the BlackRock motion (Dkt 1298) as *the* Rule 2004 thread. The Ares motion is Dkt **1297**, filed the same day, one docket number away. I never pulled the full list. The 10/28 line "no new party named" was true of Dkt 1472 and of nothing wider, and s040 carried it into OTTO-33's Notes.
- **Full list at Verita titles (`DocumentName='2004 or Ares'`, 1/1–11/5/2026; 163 entries):** Trustee as movant: Box (966), Crowe Horwath (967, **withdrawn 9/18**, Dkt 1441), Grant Thornton (968, **withdrawn 6/15/2026**, Dkt 1253), TBK Bank (999), Origin Bank (1000), Fifth Third (1001, **withdrawn 6/25/2026**, Dkt 1278), Deloitte (1046), CBIZ (1047), Berkeley Research Group (1068, withdrawn 5/1/2026, Dkt 1125/1133), ACV Capital (1096), Mauricio Delgado (1097), Tekzenit (1138), JPMorgan Chase Bank (1139), DealerSocket (1142, withdrawn 6/11, Dkt 1237), Huron (1235), J.P. Morgan Securities (1254), former officers Reed Crowe, Katie Kollar, Andrew Mata, Nicholas Pizzola, Alexander Velasquez, Margaret Shoop, Janette Valdivia, Brandi Wells (1264, granted, Dkt 1337), Wilmington Trust (1287, stipulated scope Dkt 1432), **Ares (1297)**, BlackRock (1298), Barclays (1315, **withdrawn 9/25**, Dkt 1447), FTI Consulting (1353, resolved Dkt 1451), M&T Bank (1355, **withdrawn 8/19/2026**, Dkt 1394; OTTO-31's name), **AllianceBernstein Securitized Assets Master Fund (1356)**. Against the trustee: Origin (949), JPMorgan (989), Fifth Third (1110). Before the trustee, the Ad Hoc Activist Recovery Group of noteholders had its own Rule 2004 motion, withdrawn 1/13/2026 (Dkt 657). Withdrawal reasons are not on the titles, and a withdrawal can mean voluntary production as easily as a dropped inquiry (Wilmington's scope stipulation is the visible example), so do not read them as clearing anyone. Only the three filings below were read; the rest are titles.
- **Ares, verbatim** `[CONF Verita Dkt 1297, filed 7/8/2026, PDF read, sha256 85a266af...e527]`: *"Ares Agent Services, L.P. served as the administrative agent and collateral agent for certain Tricolor-related warehouse lending facilities."* *"Ares Management LLC managed certain Ares-affiliated entities that served as lenders to certain Tricolor-related warehouse lending facilities."* *"Ares played a significant role in the Debtors' prepetition business activities, including the Debtors' financial affairs."* Facility: Credit Agreement dated 8/6/2020, Tricolor Funding SPV 3 LLC. **Dkt 1486 (10/30, sha256 4c15b78c...eba1):** *"Ares has agreed in principle to make voluntary productions"*, a production was made 8/18, response date now 11/30, Ares *"preserves all its rights"*.
- **AllianceBernstein, verbatim** `[CONF Verita Dkt 1356, filed 7/31/2026, PDF read, sha256 4f067068...ad7b]`: *"AllianceBernstein Securitized Assets Master Fund, L.P. was one of Tricolor's lenders."* Same "played a significant role" boilerplate, which the trustee uses in both motions, so it is not a finding about either party. Response time extended by stipulation Dkt 1410 (8/25); current status not read.
- **Why this reaches OTTO-33, without grading it.** Facts only: neither Ares nor AllianceBernstein is on the ledger's named list, and neither appears on STATUS, THESIS, PREDICTIONS or ML. The ledger test is *"named in a court filing ... as having participated in, financed, or been defrauded via the double-pledging scheme"*; window from 7/25. Ares's motion (7/8) **predates** the window; AllianceBernstein's (7/31) is **inside** it. Both Requests ask about *"alleged double pledging of collateral"* as a topic. Against scoring: Rule 2004 is discovery, not an accusation; the filings say *lender*, not defrauded. The ledger's own Notes hold that discovery authorized is not public implication. **Whether "was one of Tricolor's lenders" meets "financed ... via" is OTTO's call**, and the answer also bears on the "no new party named" sentence in the 10/28 Note.
- **Also from Dkt 1297 Ex. B, a facility map OTTO may want:** SPV 4 (11/13/2020; JPMorgan agent, Vervent backup servicer, Wilmington custodian) · SPV 5 (9/23/2021; Barclays agent, **Sheffield Receivables Company LLC** conduit, Wilmington; *"paid off on November 21, 2023, with Barclays thereafter joining the SPV 4 facility"*) · SPV 6 (8/31/2022; Fifth Third agent).
- **Cross-case name, unverified link:** ECF 155 in US v. James calls **AB CarVal** an alleged First Brands victim. Whether it relates to the AllianceBernstein fund is not established.

### 2026-11-05 — DISCOVERY: First Brands criminal: reassigned to Judge Caproni; Patrick James moved to adjourn 2/9/27 → 6/21/27 (OTTO assesses; WINTERKORN did not act)
- **Reassignment:** 11/03, Torres → **Valerie E. Caproni**, *"before those motions were decided"* (ECF 160 p.3). The reason is not stated in anything read. All pending motions go with it: bills of particulars, severance, dismissal, Rule 16 and Brady, preclusion, suppression. Briefing closed 11/02.
- **ECF 160 (11/05, Burck, Quinn Emanuel, 12pp, redacted):** asks for 6/21/2027 *"or as soon thereafter"*. Government opposes; Edward James does not oppose. ECF 158 (11/05, USAO): asks the Court to so-order the 2/9 date; government expert disclosures held in abeyance since 10/30. **No ruling. Dates unchanged in the TSV.** The lead ground is redacted (p.1, Part II.A, p.4), with n.2 attributing the redactions to *"Sensitive personal health information and information that is subject to the governing protective order"*.
- **New facts in the filing, all a defense filing's word:** *"the Government ... has recently opened new investigative fronts"* (p.2, the detail redacted p.5) · *"the Government's investigation is apparently ongoing"* (p.11) · discovery *"nearly 19 million pages"*, *"more than 130 producing parties"*, *"More than one hundred financial institutions appear in the discovery"*, more than 6.4 million invoices · new grand jury subpoenas issued after April · Government case-in-chief 4 weeks, confirmed 11/3 · nine productions since 9/4 · Brumbergs called *"its key cooperator"* · FBG Rule 17(c) subpoena: *"no substantive productions to date"* from the trustee · advice-of-counsel notice deadline 1/11/2027 · adversary 25-03803 discovery stayed (Order, 4/17/2026, ECF 181 there). Edward James intends a Rule 15 deposition motion. **Named: Lisa Ruth,** *"a known member of Mr. James's defense team"*, in a passage about a redacted 8/19 government step (single source; not a fraud party on this text).
- **Defense conduct language, ECF 155 (11/02, Edward James, 48pp, Bracewell; advocacy):** *"Ed intends to establish that Patrick, together with Graham and Brumbergs acting at Patrick's behest, was responsible for the charged schemes."* Patrick intends to show *"Ed alone orchestrated the alleged scheme"* and that Ed made lender deals that *"crippled the company but allowed Ed to line his own pockets"*. Victims as characterized: *"'Off-Sheet Lenders' like Onset Financial and AB CarVal; factors like Jefferies and Katsumi; and supply-chain financers like Raistone"*. Government's charge language, ECF 158: *"orchestrating a years-long scheme to mislead lenders about First Brands' financial condition through false reporting, inflated or duplicated collateral, and concealment of liabilities"*.
- **OTTO decides:** whether "new investigative fronts" or the 2/9 trial risk warrants a WALTER signal (the outbound table has no row for an adjournment; a cooperator-trigger read is OTTO's), and what STATUS says about 2/9. Cooperators' case: Graham status update 4/16/2027 is keyed to the trial; Brumbergs ECF 33 (8/10, USA status letter) not read.

### 2026-11-05 — DISCOVERY: First Brands Ch.7 (OTTO / BROCK assess)
- **§721 granted** (Dkt 4022) through 3/31/2027, wind-down scope. **Engelhart is permanent by default:** no §702 election; the Ad Hoc Group says so, n.13, though Dkt 4022 itself says "interim".
- **DIP cash sweep (Dkt 3952/3953): still no order through Dkt 4045.** Ad Hoc Group + DIP Agent reply Dkt 4029 (11/02): the sweep reaches *"approximately $23.93 million of cash"* in FBG deposit and concentration accounts as of 10/15 (concentration account at **Bank of America, N.A.**, ending 6975); says it excludes Segregated Accounts and the $21.2M Evolution dispute until ruled. New objector: Carnaby trustee Catherine Stone Curtis (Dkt 4006). Language, advocate's: *"delays justice for those defrauded by First Brands' prepetition management and their enablers"*; estate claims *"identified in the Kirschner Declaration, including against Onset and Evolution"* (Dkt 3190 ¶30, not read). Its footnote records the Court found 7/29 that a DIP payment default occurred and *"cause exists to modify or lift the stay"*.
- **Sales, buyers not fraud parties:** McHenry (Illinois): JessCo Brakes Inc., *"an affiliate of Friction One Brake Technology (Xiantao) Co., Ltd."*, $14.5M stalking horse, an unnamed rival offer pushed the bid up (Dkt 4020). Eagle Machining assets: Ventures in Space Fayette, Ltd., an affiliate of Rupp Enterprises (Dkt 4015; a 11/06 4:00 PM date appears, unread in context).
- **Interest signals on the 11/02 transcript, ordered daily:** Ad Hoc Group (4028), Bank of America (4030), JessCo (4032), Jefferies (4040). Patrick James ordered the 10/21 transcript (4037). Ordering a transcript implies nothing about the party. **BofA note:** CALIBRATION reopens the bank-earnings decline only if *"a new bank name surfaces in a Tricolor or First Brands filing"*. Here it is an account bank and a transcript orderer. I have not proposed it; OTTO's call, REGINALD's sizing.
- **Trustee's deadlines:** §365(d)(1) extension to 1/29/2027 sought (Dkt 4027, no order seen). Ch.11 admin-expense objection deadline 12/11/2026 (Dkt 4009). Fee-objection extensions to 11/30 (Dkt 4007, 4013, 4014).
- **Not observed:** Patterson 25-90392 Dkt 93 and 99, no CourtListener id on this box. Dkt 4023. The textless 11/02 'Hearing Cont AND Hearing Cont' entry.

### 2026-11-05 — DISCOVERY: Tricolor criminal + SEC, report-every-run items
- **US v. Chu:** charging documents / pleas: none new in the feeds. New entries since 10/28: ECF 189 'Preclude' and 190 'Letter' (10/29), unread. Suppression: no ruling observed; V3 neither fired nor failed. Kollar/Seibold: see the LAST RUN 2026-11-05 entry, now in `WINTERKORN_MEMORY_ARCHIVE.md` (§ Moved 2026-12-01, Older LAST RUN entries; 'Kollar/Seibold allocutions: NOT POSTED').
- **SEC v. Chu, Kollar and Seibold, 1:26-cv-07041 (Kaplan; docket 74663887), not previously on this file:** Consent judgments vs Kollar and Seibold 8/28 (ECF 6, 7). USA's motion to intervene and stay, 10/9 (ECF 10); Chu's opposition 10/23 (ECF 16); USA reply 10/30 (ECF 18); **Chu's Answer with jury demand 10/30 (ECF 19).** No stay ruling in the feed (window 8/18+). PDFs not in storage. A stay ruling is undated, so no row.
- **Tricolor Ch.7 (Verita, entries 10/20–11/5):** nothing after Dkt 1472 on BlackRock (no protective-order motion, no in camera dispute visible). Navarro Towing 9019 approved (order 11/4). Twelfth Amended Vervent stipulation order (10/29). Routine admin-claim stipulations, including Cabot Properties. Holman fees $379,753.38 (Dkt 1473). Notice of No-Title Vehicles (10/29), not read.

### 2026-11-05 — WEIL: First Brands' former Ch.11 counsel is winding down (context; OTTO routes if it matters)
- ECF 160 p.7: *"on October 28, 2026, FBG's former chapter 11 counsel, Weil, announced that it would wind down its operations"*, and that this delays the FBG subpoena. Corroborated `[PRESS Bloomberg Law, Fox Business, City AM, MLex, 10/28-29]`: management recommended a wind-down, partner vote to follow. Not a First Brands event as such. Weil is a fleet-wide name, so whether WALTER has it is worth a check.

### 2026-11-05 — STATUS-SYNC (OTTO owns; rows as they should read)
- **Date or class changes:** NY Fed row → 11/10 confirmed · Chu check row ~10/21 → ~11/13.
- **Tracked-case rows to add:** 11/16 FB hearing · 11/18 FB D&O + Kingsbridge · 11/21 FB first MOR · 11/30 Tricolor Ares deadline · 11/09 🔴 and 11/10 CRMT (BROCK).
- **Rows to amend:** 11/17 (§721 gone, Evolution only, setting unconfirmed) · 2/1 and 2/9 (Judge Caproni; adjournment to 6/21/2027 requested, opposed, undecided) · 10/20 D&O (reset to 11/18) · M&T (filed).
- **Body of STATUS:** the case table's First Brands line (*"criminal trial 2/9/27"*) and the 10/14 "Torres" references. The STATUS timeline row for 11/17 still says §721.
- **PREDICTIONS-SYNC:** no resolver date moved. OTTO-33's 10/28 Note is the open item (first block above).

### 2026-11-05 — BASELINE AUDIT delta (propose-only; monthly trigger; window 11/05–12/31; 25 forward rows checked)
| # | Date | Event | Suggested priority / who_cares / date_class | Rationale | Status |
|---|---|---|---|---|---|
| 1 | ~2027-01-15 (window 12/09–1/30) | Bridgecrest BLAST 2027-1 launch | 🟠 / OTTO,REGINALD / modeled | The 10/14 deferred item. 424H history at EDGAR FTS: 1/15, 5/12, 7/16, 10/8/2025; 1/14, 4/13, 7/15, 10/5/2026. Intervals 65–117 days, and January both years | Proposed |
| 2 | 2026-12-11 | First Brands Ch.11 admin-expense claim objection deadline (Dkt 4009) | 🟡 / OTTO,BROCK / confirmed | Dated, trustee-noticed, extendable. Routine by the 10/23 Kingsbridge precedent, so probably declined | Proposed, NOT added |
| 3 | 12/9, 1/11/27, 1/25/27, 2/2/27 | Transcript releases: Tricolor 9/1 and 10/7 BlackRock hearings; FB 10/20 and 11/2 | 🟡 / OTTO / confirmed | A dated public artifact, which fits the 8/14 observability rule; the 10/7 and 10/20 ones settle disputed accounts | Proposed, NOT added |
| 4 | 11/06, 11/09, 11/25 | McHenry auction, bidder notice, expense-reimbursement trigger | 🟡 / OTTO,BROCK / modeled | PROPOSED dates only, no order seen; held in the 11/16 row's notes | NOT added on purpose |
| 5 | 2027-01-29 | Trustee's §365(d)(1) extended deadline | 🟡 / OTTO / confirmed | Only if Dkt 4027 is granted | Hold |
| 6 | 2027-06-30 | OTTO-35 resolve | 🟠 / OTTO / confirmed | Enters the 150-day horizon ~1/31/2027 | Carried from 10/14 |
- **Excluded per CALIBRATION:** Fitch (DECLINED) · JPM / 5-3 / BCS / Regions / OBK earnings (DECLINED) · S&P / KBRA / Moody's monthly surveillance (DEFERRED).
- **Checked, no gap:** Manheim 11/06 and 12/07 · NY Fed Q3 · 10-D four rows · Tricolor §341, 12/4, 12/9, 1/25 · SDT · year-end cluster · OTTO-10 re-check · Hertz. **Not yet announced:** MTB and ALLY Q4 dates (~mid-December) · NY Fed Q4 (propose mid-January).
- **Filled under job step 2, not proposed:** the First Brands 11/16, 11/18, 11/21 rows and the Tricolor 11/30 row (per-case full forward expansion), plus OTTO's two BROCK rows.

### 2026-11-05 — SPEC ERRATA (ESCALATION-LOG; the spec is OTTO's to fix)
- `WINTERKORN.md` job step 5 and the universe table still say *"CourtListener SEARCH API first"*. That 401s; `recap_pull.py feed` plus RECAP storage is the working path.
- The Verita recipe gives only the path `/document/list/6384`. On `www.veritaglobal.net` that returns the global search page with HTTP 200, which reads like an empty result. Use `https://veritaglobal.net/tricolor/document/list/6384`, and confirm the page has `Court Docket:` blocks before banking any zero.
- Row-check wording in the older rows still names the search API. Left in place on past rows.
- **TSV size:** `CATALYSTS.tsv` is ~52,400 B (36,889 B at start). No cap applies (boot uses `catalyst_countdown.py`), but my receipt-length notes are the cause. The 10/16–10/28 rows go from 11/15 if OTTO has swept them.

### 2026-11-12 — HELD-ROW FACTS (OTTO is sweeping these three rows itself; WINTERKORN did not edit them)
- **EART 2026-5 (11/12 window close):** EDGAR FTS '"Exeter Automobile Receivables Trust 2026-5"', 8/1–11/12 = **0 hits**; control 2026-4 = 69 (newest 10-D/ABS-EE 10/29). Depositor EFCAR (CIK 1654238) newest filings are two 8-Ks 10/19; last 424B5 9/24 (ESART 2026-2, a different shelf). FTS indexes with a lag, so a same-day filing could be missing. Read 11/12 ~16:50 ET. Grade is OTTO's.
- **CRMT eleventh bridge (11/12):** EDGAR submissions CIK 799850 at 16:50 ET: newest 8-K 0001171843-26-007312 (11/10, Item 1.01, accepted 08:00 ET). Nothing filed 11/12. Prior bridges posted at 08:00 ET the morning after agreement, so a twelfth would most likely show 11/13. BROCK grades.
- **Chu suppression (~11/13):** **no ruling on ECF 108** through 11/10 in any of the three feeds. **ECF 188 is now identified: 'SEALED DOCUMENT placed in vault' (10/26).** ECF 191, 192, 193: sealed, placed in vault 11/06 (with the 11/06 sealed minute entry). ECF 189 = USA motion to preclude the defendants' experts (Ex. A 'Dubinsky Disclosure'). ECF 190 = Chu's reply to the government's 10/21 letter (ECF 186). Pretrial papers 194–198 (11/09–11/10): detail in `research/2026-11-12_wake/READOUT.md` §3 (194 proposed voir dire; 195 letter on the government's voir dire, RECAP PDF read, no suppression reference; 196 request to charge; 197 opposition to proposed jury instructions; 198 defence motion in limine and opposition to the government's (ECF 184); the readout records a PDF read only for 195). Row's what_to_check still names the CourtListener search API; the feeds are the working path (OTTO's row, OTTO's edit).

### 2026-11-12 — DISCOVERY: Tricolor criminal + SEC (report-every-run items)
- **SEC v. Chu, 1:26-cv-07041: STAYED.** ECF 20, Kaplan, signed 11/09: *"the United States of America's motion to intervene (Dkt 10) is GRANTED. It is further ORDERED that this action is stayed in its entirety until the completion of the Criminal Case."* No new dated event.
- **US v. Chu:** charging documents / pleas: none new. Newly named parties: none in titles. Expert fight: government seeks to preclude Chu's experts (ECF 189; the disclosure is Dubinsky's), Chu earlier moved against Prof. Christopher Palmer (ECF 178). Kollar / Seibold feeds unchanged since 12/23/2025. Brumbergs feed unchanged since 8/10.
- **Tricolor Ch.7 (Verita, 11/05–11/12):** only Dkt 1491–1496: §341 continuance (1496, OTTO swept), Holman eleventh interim application (1492/1494, October, $315,899.92, objections 11/13). **Rule 2004 list (1/1–11/12, '2004 or Ares'): newest entry still Dkt 1486 (Ares, 10/30). No new movant, withdrawal or order.** My parser counted 160 entries; the 11/05 run reported 163 for 1/1–11/05. The newest entry is the same, so this is a count-method difference, not a removal; not re-diffed.

### 2026-11-12 — DISCOVERY: First Brands criminal (OTTO assesses; WINTERKORN did not act)
- **Government opposition to adjournment:** ECF 166 (11/09) and redacted public ECF 167 (11/10), same text. Quoted: *"More than a year ago, the defendants' fraudulent scheme drove First Brands into bankruptcy, inflicting billions of dollars in losses on victims, imperiling the jobs of 26,000 people"*; discovery is *"4.6 million documents"* (the defense said nearly 19 million pages); *"There is nothing unusual or improper about the Government continuing to investigate and collect documents in the lead-up to trial"*; Patrick James's *"$200 million defense fund"* = $100M Side A + $100M Side ABC; bankruptcy court authorized Side ABC defense costs 5/29/2026. Government counsel have trials July–September 2027. **No ruling through 11/10.**
- **ECF 163 (11/09, Edward James): Rule 15 depositions of witnesses in Romania and Mexico.** Quotes the Indictment ¶12: *"First Brands employees routinely submitted fake invoices, fraudulently inflated invoices, and double-pledged invoices for the purpose of selling and pledging them to factoring counterparties"*; ¶25 off-sheet inventory *"already subject to liens by, or otherwise pledged to, First Brands' senior lenders"*; scheme period *"approximately 2018 through 2025"*. ECF 164 attaches the examiner's proposed work plan and **the Examiner's Report** (Exs. C–D, not read here). Defense characterization: the four schemes are AR factoring, AP (supply-chain) financing, off-balance-sheet SPV inventory financing, false financial statements.

### 2026-11-12 — DISCOVERY: First Brands Ch.7 (OTTO / BROCK assess)
- **DIP cash sweep (Dkt 3953) goes to hearing 11/17 1:00 PM CT** with objections by Evolution + Sommers (3988), Onset (3989), Carnaby trustee (4006); notice Dkt 4070 by the Ad Hoc Group. Still no order.
- **SPV trustee Sommers objects to allocating Ch.11 fees and admin expenses to the SPV estates** (Dkt 4047, 11/06; Carnaby Secured Lenders join, Dkt 4048). Not read beyond page 1.
- **McHenry sale:** no auction result, procedures order or sale order through Dkt 4079. JessCo's counsel appeared 11/06 (Dkt 4049). Eagle Machining sale order entered 11/12 (Dkt 4077).
- **Other:** Kingsbridge allowance order Dkt 4065 docketed in error · trustee's first lease-rejection notice (Dkt 4062) · LBA RV-Company XVII motion to compel post-conversion rent (4053/4055) · IA Mechanical secured-claim deadline extended again (4051, 4078) · supplemental agreed protective order among the three Ch.7 trustees (4068, 4079) · Primerevenues motion to strike or seal granted (4064) · transcripts of 10/21 and 11/02 ordered by Charmaine Thomas (4075, 4076).

### 2026-11-12 — STATUS-SYNC (OTTO owns; rows as they should read)
- **11/17:** date confirmed (minute entry 11/10, Dkt 4070); add the DIP cash-sweep stipulation (Dkt 3953) to the line; "date unconfirmed" no longer true.
- **11/18:** Kingsbridge not decided (Dkt 4065 docketed in error), so "may resolve on papers" stays open.
- **12/04:** new TSV row, OTTO-36 resolve deadline; STATUS carries OTTO-36 on its 11/30 line only.
- **PREDICTIONS-SYNC:** no resolver moved.

### 2026-11-12 — TOOLING (ESCALATION-LOG)
- `COURTLISTENER_TOKEN` is unset in the shell OTTO spawned me in, so DEWEY's restored SEARCH (11/11) was unavailable. Feeds plus storage covered the window (FB feed reached back to 11/06; storage filled 4046–4050). If OTTO wants search in WINTERKORN runs, the token must be in the spawning shell's environment; never in the repo.

### 2026-11-19 — DISCOVERY: Tricolor Ch.7 + criminal: Chu's D&O tower is on its last layer (OTTO assesses; WINTERKORN did not act)
- `[CONF Verita Dkt 1500, filed 11/17 by Okin Adams for Daniel Chu, PDF read pp.1–10, sha256 cce4f637a9e135db...]`: motion for stay relief to use the **Old Republic** excess D&O policy ($5M, follow-form) for defense costs. *"Travelers exhausted its limits in June 2026"* (primary, $5M + $1M supplemental). CNA's 10/30 letter: payments of $5,000,000 as of 10/28 that *"fully exhaust the CNA Policy's limit of liability"*. Chu calls himself *"the only Insured before the Court who is preparing for a federal criminal trial"*; *"The superseding indictment added new bank-fraud, wire-fraud, and securities-fraud counts, injected an additional securities-fraud theory and additional alleged victims"* (advocate's words). Objections due 12/4; preliminary hearing **12/16 11:00 AM CT** (Dkt 1501, row added). The Trustee objected to Chu's original D&O motion in 12/2025 (Dkt 521).
- Parallel: First Brands' D&O fight (Dkt 3669) was reset the same week to 12/15. Two cockroach-case executives are each litigating access to their D&O towers a month before trial; whether that matters is OTTO's call.
- **Chu criminal docket:** ECF 199 'Withdraw as Attorney' (11/17) and ECF 200 'Order on Motion to Withdraw as Attorney' (11/18), labels only, not in storage; whose counsel withdrew is unknown. No ruling on ECF 108. No charging-document, plea or new-party entry in any feed.
- **Tricolor Ch.7 other:** Vervent twelfth amended stipulation order GRANTED at the 11/17 hearing, next hearing **5/20/2027 1:30 PM** (Dkt 1503; routine, not docketed). Rule 2004 list: newest entry still Dkt 1486.

### 2026-11-19 — DISCOVERY: First Brands Ch.7 (OTTO / BROCK assess)
- **11/17 hearing heard, not decided** (Dkt 4105). Witnesses Daniel Jerneycic and Rene Canezin (whose witnesses not established; witness lists 4081 Trustee, 4083 Onset, 4084 Ad Hoc Group, 4085/4089 Evolution + Sommers, page 1 only read). Appearances include Bank of America as ABL Agent (Norton Rose), Aequum Capital Financial II, KITKAT (IL) LLC, Onset (Milbank), Reid Collins as special litigation counsel for the Ch.7 SPV trustees. Daily transcripts ordered by Jefferies, Bank of America, Katsumi Servicing, JessCo and others.
- **Bank of America, N.A., as ABL Agent**: agreed motion for stay relief to release funds held in escrow under the TMD Sale Order (Dkt 4111, 11/18; notice of service 4121); the TMD order ¶43 required Ford and FCA US to pay postpetition receivables. Amount not read. Not proposed as a bank-earnings reopen (CALIBRATION 11/05: a First Brands service role).
- **Kingsbridge (3841):** not in the 12/15 reset; status NOT OBSERVED (see the 11/18 row).
- **Fee fights:** Carnaby Secured Lenders object to the Weil and A&M final fee applications (Dkt 4093); A&M objection-deadline extension granted to the SPV trustees (Dkt 4100) over A&M's objection (4087).
- **Other:** trustee personnel services agreement (4119, relief by 11/24) · Murphy Ball Stratton as special counsel (4082) · second lease-rejection notice (4086) · Rio Bravo admin-expense hearing adjourned (4101) · IA Mechanical deadline stipulation revised (4120) · Patrick and Edward James sealed-exhibit motions granted (4098, 4099).

### 2026-11-19 — STATUS-SYNC (OTTO owns; rows as they should read)
- **11/17:** fired, held, under advisement, no order (Dkt 4105).
- **11/18 FB:** D&O not held, reset to **12/15 3:00 PM CT**; Kingsbridge unobserved. STATUS's "Dkt 3841 is still open" stays true as far as I can see.
- **11/16 CRMT:** fired, graded thirteenth bridge; **new rows** 11/18 CRMT (fired, graded fourteenth), 11/20 backstop #10, **11/22 CRMT 🔴** (grade read 11/23).
- **New tracked-case rows:** **12/15 FB D&O** · **12/16 Tricolor Chu D&O preliminary hearing**.
- **PREDICTIONS-SYNC:** no resolver date moved.

### 2026-11-27 — DISCOVERY: Tricolor criminal: suppression ruled, Goodgame adjourned (OTTO assesses; WINTERKORN did not act)
- `[CONF ECF 204, Opinion and Order, Castel, 11/20, 23 pp, header verified, sha256 3ee6b8b58222d496...]` *"Chu's motion to suppress is GRANTED in part and DENIED in part."* Blanket suppression denied: *"the responsiveness review was conducted subjectively in good faith"*; *"no finding of 'flagrant disregard'"*. Suppressed: *"in its entirety the text chains that were received at the hearing as DX 1, DX 2, DX 61 and DX 66"*, plus *"any other material that was obtained by the warrants but exceeded their terms"* (supervisory powers). Spousal privilege not reached. Which branch of the 11/20 row's signal this is, and the V3 trigger, are OTTO's.
- `[CONF ECF 201/203, so-ordered 11/20]` Goodgame sentencing 12/04 → **5/18/2027 2:00 PM**, on a joint request of Goodgame and the government *"until after the trial"*. No plea, charging-document or new-party entry in any Chu feed through ECF 208 (11/24).
- `[CONF ECF 208, USA, 11/24]` The government asks the Court to use its voir dire question *"concerning cooperating and non-prosecution witnesses"*: the government expects at least one witness testifying under a non-prosecution agreement (my reading of the phrase; who is not stated). ECF 205/206 (11/24, opposition memorandum and declaration) and 202 (11/19) not in storage.

### 2026-11-27 — DISCOVERY: Tricolor Ch.7: global mediation among the trustee, the lenders, the ABS noteholders, Wilmington Trust and Vervent (OTTO-29/-31/-33 relevance is OTTO's; WINTERKORN did not act)
- `[CONF Verita Dkt 1510, joint motion filed 11/24, PDF read, sha256 2e0ce28136c85568...]` Mediation Parties: Trustee Burns, TBK Bank (agent), Fifth Third, J.P. Morgan, Barclays, Origin Bank, Manheim, the Quinn Emanuel Ad Hoc Group of ABS Noteholders (OWS/One William Street, Clear Haven, Ellington, Janus Henderson ETFs, Sagicor, Frost and others), **Wilmington Trust, N.A. in its individual capacity**, Wilmington Trust as Indenture Trustee for seven TASTs (2022-1 through 2025-2), and Vervent. *"Every Mediation Party joins in this Motion."* Mediation Issues include *"the treatment of competing interests arising from duplicate pledges and fictitious receivables"*, *"whether transfers of RICs to the SPVs were true sales"*, substantive consolidation, chapter 5 avoidance claims, equitable subordination, and *"the ownership and control of claims against third parties"*. Background ¶8 (the parties' words, *"not binding on any party"*): *"it is alleged that RICs were pledged to more than one financing facility and that certain RICs did not correspond to genuine loans."*
- **Related litigation named in ¶10:** noteholder actions against *"among others, Wilmington Trust, Vervent, J.P. Morgan, Barclays, and Fifth Third"*: One William Street Capital Master Fund Ltd. v. Wilmington Trust, N.A., Index No. 650228/2026 (N.Y. Sup. Ct.); One William Street v. JPMorgan Chase Bank, No. 1:26-cv-01622-JSR (S.D.N.Y.), which *"Judge Rakoff dismissed"*. Neither case is on any OTTO surface I read. Whether a counterparty here meets OTTO-33's *"publicly implicated"* or touches OTTO-31's Wilmington leg is OTTO's call.
- **Dates:** hearing on the motion **12/10 9:30 AM CT** (row added); claim descriptions exchanged by 11/30; opening briefs 12/11; responsive briefs 1/13/2027; sessions 1/21–22/2027 New York and 2/9–10/2027 Dallas. Briefs and sessions are not filed (not docketed; 8/14 SCOPE rule). Fees up to $1,000,000.
- **Proceeds Bar Date 1/31/2027** (Dkt 1408, per Dkt 1510 ¶9): the last date to assert an interest in escrowed vehicle-sale proceeds. **Proposed row (propose-only):** 2027-01-31, 🟡, OTTO,REGINALD, `confirmed`, a docket-noticed date; decline if routine.
- **Other Verita 11/19–11/27:** Barclays Bank PLC / Barclays Capital Inc. notices of appearance (11/20, Dkt 1507/1508; new to this docket's appearance list as far as my runs saw) · Ares deadline 11/30 → **12/30** (Dkt 1512; row re-dated) · Joint objection to Chu's Old Republic D&O motion by Reed Crow, Jerry Kollar, Andy Mata and Mauricio Delgado (11/19; label read, PDF not) · Holman eleventh application granted (Dkt 1513) · Vervent thirteenth amended order (Dkt 1505), next hearing 5/20/2027 (routine, not docketed) · a borrower's letter (Dkt 1509). No vehicle-sales extension motion.

### 2026-11-27 — DISCOVERY: First Brands Ch.7 and criminal (OTTO / BROCK assess)
- **Dkt 3953 APPROVED** by oral ruling 11/24 (minutes Dkt 4137); written order not yet entered. Evolution's turnover motions (3144, 3792/3799) not ruled.
- **D&O fight:** appeals in H-26-513 dismissed without prejudice for Edward James and Zurich (Dkt 4149, 4148, signed 11/18) and, per Patrick James, QBE; the orders reserve costs until *"the remaining appeal is dismissed or resolved"* (which appellant remains: not read). Patrick James filed an **Emergency Renewed Motion** to clarify the May 29 Order or lift the stay for the excess ABC insurers (Dkt 4152, 11/27; sealed companion 4151); emergency relief asked *"not later than December 7, 2026"*. A setting before the 12/15 row is possible; none seen.
- **McHenry sale:** two bid structures under Dkt 4129: *"Tariff Assumption Bids"* (assuming potential tariff liabilities) and *"All Cash Bids"*; U.S. Customs and Border Protection is a party to the objection-deadline extension (Dkt 4150). Dates on the 12/01, 12/04, 12/09 rows.
- **Other:** A&M transition-services notice (Dkt 4136) · First-Citizens Bank & Trust appearances (4144, 4146, 4147) · U.S. Bank withdrawal of appearance (4140) · §365(d)(1) CNO (4142; order not yet seen) · ENGIE admin-expense application (4131) · Rio Bravo witness list (4143) · third lease-rejection notice (4153) · Ad Hoc Group objection to a motion to compel (4154, re 4055).
- **James criminal:** ECF 169 (USA, 11/20) on Patrick James's 11/16 letter (ECF 168): FBG *"has claimed privilege"* over documents sought by his Rule 17 subpoena; header data for *"1.2 million documents"* produced; *"a putative advice-of-counsel defense"*. ECF 170: status conference 12/11, joint letter 12/04. ECF 172: government opposes Edward James's Rule 15 depositions (witness names redacted). No ruling on ECF 160.

### 2026-11-27 — CRMT ABS / SCOPE (ESCALATION-LOG: applied as OTTO instructed)
- Three BROCK-owned rows added (12/03, ~12/10, 12/15), each labelled BROCK-OWNED with its source path and OTTO's servicing-continuity interest. None added for 12/02 Nasdaq suspension, the 11/27–11/30 escrow window, ~12/29 sale order or the 2/21/2027 outside date; those stay in BROCK's CATALYSTS only (12/02 and the escrow are named in the 12/03 row's notes). **Proposed, not added:** ~12/29 CRMT sale-order deadline, since the sale order is where the buyer's assumption of the securitization liabilities and the servicing platform becomes effective; add it if OTTO wants the servicing-continuity read carried past 12/15.
- **UNOBSERVED:** the company's motion to keep servicing and remitting collections for the ACMAT trusts (named in Ex 99.1) and any first-day order on it. The docket sits at the claims agent (Omni, BLOCKED 403, not retried); one web search found no CourtListener docket for the case; without a token CourtListener search is closed. A paid route (PACER) is ask-first. Next free try: a CourtListener docket id surfacing in a feed, press or BROCK packet.

### 2026-11-27 — STATUS-SYNC (OTTO owns; rows as they should read)
- **11/17 FB:** 3953 approved by oral ruling 11/24 (Dkt 4137); Evolution not ruled.
- **~11/20 Chu check:** RESOLVED: ECF 204, granted in part, denied in part (four text chains suppressed; no blanket suppression).
- **11/20 backstop #10 / 11/22 CRMT:** FINAL EMPTY / not graded 11/23, then Chapter 11 filed 11/24 (BROCK D:L1232, BRK-33 TRUE).
- **11/21 FB MOR:** none on the docket through Dkt 4154; new row 12/21.
- **11/30 Ares → 12/30** (Dkt 1512). **12/04 Goodgame → 5/18/2027** (ECF 203).
- **12/09 FB sale:** contested branch; uncontested hearing **12/04 11:00 AM CT**; bids and notice **12/01**.
- **New tracked-case rows:** 12/01 FB McHenry notice · 12/04 FB uncontested sale hearing · **12/03 CRMT 🔴** (BROCK-owned) · 12/10 Tricolor mediation hearing · 12/11 James status conference · 12/15 CRMT bidding procedures · 12/21 FB MOR. STATUS's header line on 11/19 pre-fire also goes stale.
- **PREDICTIONS-SYNC:** no resolver date moved. Ares now 12/30, one day before OTTO-33's 12/31 resolve; noted, not a resolver change.

### 2026-11-27 — TOOLING / BLOCKED (ESCALATION-LOG)
- omniagentsolutions.com/ACM: 403 to OTTO 11/27; per the root blocked-site rule, not retried and not worked around. Will should be told by OTTO (the rule says "tell Will"). ✅ **OTTO 2026-12-01 (s052): done. OTTO's boot report to Will on 12/01 (s052, this session's first report) listed the Car-Mart claims agent as blocking automated access.** Nothing left for WINTERKORN to act on.
- GoDaddy G2 HTTPS URL failed again; HTTP DER chained to the system root (verify 0). Same as 11/19.

### From CHANGES SINCE LAST RUN

*(2026-11-19 09:35 ET, WINTERKORN run start: what moved in the read-set between the 11/12 run and today, 7 days)*

- **OTTO:** s046 (11/13 CRMT twelfth bridge graded) and s047 (11/16: SDART/BLAST October 10-Ds read, SDT second run NO VERDICT, First Brands 11/16 swept: status conference only, sale hearing 12/09, row added). OTTO swept 11/09–11/16 except the 11/16 CRMT row. STATUS last committed 11/16 21:05 ET (747b2e9b4c).
- **Facts OTTO verified this session and relayed in my spawn prompt (applied, not re-researched):** CRMT thirteenth bridge (8-K 0001171843-26-007505, 11/16 → 11/18; BROCK D:L1139, KB-BRK-501/502; backstop #8 EMPTY) and fourteenth bridge (8-K 0001171843-26-007588, 11/18 → Sun 11/22; BROCK D:L1175, KB-BRK-519; backstop #9 FINAL EMPTY). Successors: backstop #10 Fri 11/20; STD Sun 11/22, grade read Mon 11/23.
- **Fired since 11/12 and unswept at start:** 11/16 CRMT · 11/17 FB sweep stipulation + Evolution · 11/18 FB D&O + Kingsbridge.
- **Tooling:** laptop box: no `COURTLISTENER_TOKEN`, no gh token. The HTTPS GoDaddy cert URL failed today (hostname mismatch on `certificates.godaddy.com`); the HTTP URL served the G2 DER (1,236 B), which only works as an intermediate if it chains to the system root, and it did (verify 0).
- **Diff I ran against:** 46 hot rows + 47 archive rows = 93 at start.

*(2026-11-12 16:44 ET, WINTERKORN run start: what moved in the read-set between the 11/05 run and today, 7 days; T-4 before the 11/16 First Brands hearing)*

- **OTTO:** s042–s044 (11/06 Manheim, Hertz, James ECF 161; 11/11 PROME catch-up D:L133). OTTO swept 11/06 Manheim, 11/09 CRMT and James, 11/10 NY Fed and CRMT #7, 11/11 Tricolor §341 (continued to 3/17/27, Dkt 1496), and hand-added rows 11/09 James response, 11/12 CRMT eleventh bridge, 11/30 Tricolor vehicle-sales deadline, 3/17/27 §341. OTTO-36 registered 11/05 (resolve 12/04), not in the TSV until today. THESIS v1.6 landed 11/05.
- **Held by OTTO this session (not edited):** 11/12 EART 2026-5, 11/12 CRMT eleventh bridge, 11/13 Chu check.
- **Tooling:** DEWEY (11/11) reports authenticated CourtListener SEARCH works with PROME's desktop token. `COURTLISTENER_TOKEN` is NOT set in this shell, so search stayed unavailable to me; feeds used. Verita POST worked first try (G2 bundle rebuilt in scratchpad; the plain-HTTP cert URL returned an empty body, HTTPS worked).
- **Diff I ran against:** 42 hot rows + 47 archive rows = 89 at start.

*(2026-11-05 ~18:09 ET, WINTERKORN run start: what moved in the read-set between the 10/28 run and tonight, 8 days)*

- **OTTO:** STATUS last written 10/28 (s040). THESIS.md shows an uncommitted edit (OTTO rewriting v1.6), so treated as read-only. OTTO kept the 10/28 Carvana, 10/29 EART and 10/30 THESIS rows for itself tonight.
- **Fired since 10/28:** 10/28 CRMT backstop #5 · 11/01 CRMT bridge-8 · 11/02 First Brands status conference · 11/04 NY Fed window open · 11/05 M&T 10-Q check. CRMT is on its tenth bridge per BROCK (STD Mon 11/09).
- **Tooling:** `recap_pull.py feed <id>` is the working CourtListener instrument (DEWEY, 10/29). First Brands' 30-entry feed tonight reached back only to 11/02, so RECAP storage had to cover Dkt 4004-4016. Verita POST works at `veritaglobal.net/tricolor/document/list/6384` (host matters, see STANDING MONITORS). No poppler on this box: `pypdfium2` in `.venv` renders pages; pdfminer for text.
- **Diff I ran against:** 32 hot rows + 47 archive rows = 79 at start.

*(2026-10-28 ~22:10 ET, WINTERKORN run start: what moved in the read-set between the 10/14 run and tonight, 14 days)*

- **OTTO sessions in between:** s030–s036 (10/19 bounded closeouts; 10/25 owner overlay, which was not a WINTERKORN run). OTTO hand-added rows: 10/28 CRMT backstop #5 (BROCK), 10/30 THESIS v1.6 target, 11/01 CRMT bridge-8 expiry (BROCK, 🔴), 11/05 M&T 10-Q check (`modeled`), 11/30 year-end readiness follow-up, ~12/01 Hertz watch (`modeled`). OTTO archived the swept 9/15–10/15 rows (archive 28 → 47 rows).
- **Fired since 10/14, carried unverified from 10/25:** 10/16 BlackRock confer deadline · 10/20 First Brands D&O hearing · 10/21 §721 hearing · ~10/21 Chu suppression check · 10/27 First Brands §341. Carvana Q3 fired tonight; OTTO read it and STATUS already shows it FIRED.
- **Tooling moved:** the CourtListener SEARCH API answers 401 to anonymous calls tonight (it worked through 10/25; DEWEY's `recap_pull.py search` fails). The per-docket RSS feed `courtlistener.com/docket/<id>/feed/` works anonymously and is now the first instrument. Verita's POST works again (it was 403 on 10/25). The Kroll page loads, but its docket-data endpoint returns an empty body.
- **Diff I ran against:** 28 hot rows + 47 archive rows = 75 at start.

*(2026-10-14 ~22:40 ET, WINTERKORN run start — what moved in the read-set between the 7/25 run and tonight, 81 days)*

- **Cases:** First Brands plan confirmation DENIED 8/24 and every debtor converted to Ch.7 (order ENTERED 9/1, Dkt 3748): the Ch.11 hearing cycle is over and the track is trustee administration. Tricolor: ECF 149 Bill of Particulars (filed 8/28, read by OTTO 10/14) charges 11 TAST deals back to 2018; suppression motion argued 9/24, evidentiary hearing 10/7. CRMT (BROCK-owned) bridged six times, STD now 10/15.
- **Predictions:** OTTO-30 FALSIFIED 8/14 (bank-contagion leg down); OTTO-06/-29/-32 resolved 9/30, OTTO-10 → NEEDS_VERIFY (re-check row 12/15). OPEN: OTTO-07/-11/-12/-31/-33/-34 (12/31), OTTO-35 (2027-06-30).
- **Docket structure (OTTO 10/14):** 28 swept rows archived; job step 1 is now ARCHIVE (30-day rule), never delete. Fitch class and the non-MTB/ALLY banks DECLINED; Manheim and the 10-D cycle added as classes. STATUS gained a CONVERGENCE MATRIX (s029) and rotated its swept timeline rows to `STATUS_COLD.md`.
- **Diff I ran against:** 33 hot rows + 28 archive rows = 61 at start.

*(2026-10-14, OTTO s028 — written by OTTO for the next run to diff against; WINTERKORN has NOT run since 2026-07-25, 81 days)*

- **Rows OTTO added BY HAND in s028 — not WINTERKORN output; verify each date at its source:** 2026-10-15 CRMT bridge-6 STD (8-K read at primary) · 10-16 M&T Q3 (BROCK's issuer-verified calendar) · 10-20 Ally Q3 [PRESS] · 10-21 CRMT backstop #4 · 10-21 Carvana T-7 short-seller check · ~10-21 Tricolor suppression-ruling check (modeled) · 10-28 Carvana Q3 [PRESS] · 11-06 Manheim October release (Cox page).
- **Swept by OTTO in s028:** 10/1 CRMT STD, 10/7 backstop, 10/1 10-D cycle, 10/1 seasoning deliverable, 10/1 Tricolor Counts 7-8 (RESOLVED: ECF 149 filed 8/28).
- **Tooling fact for the Tricolor SDNY track:** the CourtListener SEARCH API reaches *US v. Chu* (docket 72046760) unauthenticated via `AGENTS/DEWEY/scripts/recap_pull.py search`. Use it before any press search.

### From LAST RUN

### 2026-11-19 (09:35–09:45 ET, stamps from `date`): trigger = OTTO spawn, 7 days after the last run; sweep of 11/16–11/18 fired rows plus pre-fire through 12/09
- **Archive: 1 moved** (10/16 Tricolor BlackRock confer deadline; FIRED with outcome, Dkt 1472). Cutoff 10/20 (strictly more than 30 days). **Count conserved:** 46 hot + 47 archive = 93 → 51 hot (45 kept + 6 added) + 48 archive = 99 = 93 + 6 added.
- **Swept (fired, outcome at source):** 11/17 FB: **HELD, UNDER ADVISEMENT, no order** (Dkt 4105 minutes: 3144, 3792, 3799, 3953 heard; witnesses Jerneycic, Canezin) · 11/18 FB: **D&O (3669) NOT HELD, reset to 12/15 3:00 PM CT** (minute entry 11/17); **Kingsbridge (3841) outcome NOT OBSERVED** · 11/16 CRMT: **GRADED by BROCK, thirteenth bridge** (OTTO-relayed facts).
- **Annotated, already swept by OTTO:** 11/09 James (no Caproni ruling on ECF 160 through ECF 168, 11/16, a letter, contents unread).
- **Added (6):** 11/18 CRMT thirteenth-bridge expiry (past, FIRED/GRADED: fourteenth bridge) · 11/20 CRMT backstop #10 · 11/22 CRMT STD + 11/23 grade read (🔴) · 12/15 FB D&O hearing (reset) · 12/16 Tricolor Ch.7 preliminary hearing on Chu's Old Republic D&O motion (Dkt 1500/1501) · ~1/15/2027 SDART + BLAST December-collection 10-Ds (`modeled`, rolling next-two after 11/16 fired).
- **Refreshed / modeled-date revisions: none.**
- **Pre-fire (7 trading days, 11/19–12/01; extended through 12/09 at OTTO's ask): 12 rows scanned, 0 date revisions.** Chu ~11/20 (no ruling through ECF 200) · CRMT 11/20 and 11/22 (BROCK-sourced only) · FB MOR 11/21 (none filed through Dkt 4124) · EART ~11/30 (cadence holds; last 10-Ds 10/29) · Ares 11/30 and vehicle-sales 11/30 (Verita 11/12–11/19: nothing) · year-end 11/30 (internal) · Hertz ~12/01 (no 8-K since 11/05) · Goodgame 12/04, FPTC 12/09 (no date entry) · OTTO-36 12/04 (internal) · Manheim 12/07 (confirmed 11/06 by OTTO, not re-read) · FB sale 12/09 (Dkt 4097; no successful-bidder notice yet).
- **Discovery:** PENDING 2026-11-19 (Chu's D&O tower down to its last layer; BofA ABL agent TMD escrow motion; FB 11/17 hearing parties).
- **Sources OK:** CourtListener feeds ×7 (FB 71483359; James 72203330/72203326/72203217; Chu 72046760/72046761/72046805) · RECAP storage (FB 4080–4094 except 4090, 4101, 4105, 4111, 4119–4121, all read at page 1; 4091 rendered) · Verita POST ×1 + 2 PDFs (Dkt 1500, 1501) · EDGAR submissions (Hertz ×2, EART 2022-2, 2024-1, EFCAR). **Not available:** CourtListener SEARCH (no token on this box) · RECAP storage for James ECF 168 and Chu ECF 199/200 (404) · FB minute entries dated 11/12–11/15 (outside the 30-entry feed window).
- **Baseline audit:** no audit trigger this run (11/05 was November's first run; no post-miss flagged).

### From CALIBRATION

### ⚠ SCOPE CHANGE — criminal track is a DISCOVERY channel, not a date-keeping row (OTTO ruling, 2026-07-25)

**This is the most important calibration entry to date. Read it before any run.**

The spec scoped the Tricolor SDNY criminal case as *"Selective scope: trial date Oct 19 2026 + cooperator motions only… re-verify monthly until ~T-30, then weekly."* Under that scoping, **four material events were missed for up to a month**, and OTTO missed them too:

| Date | Event | Why the narrow scope missed it |
|---|---|---|
| Jun 24 | **Superseding 8-count indictment** vs Chu invoking §225 "financial kingpin" (10yr-life min) | Not a trial date, not a cooperator motion |
| Jun 24 | **COO Goodgame pleads GUILTY + cooperates** (flip from Jan not-guilty) | Arguably in scope, but framed as "motions," not pleas |
| Jun 30 | Chu arraigned, pleads not guilty | Not a trial date |
| Jul 7 | Trial adjourned Oct 19 → **Jan 25 2027** | ✅ *This* one was in scope and you caught it |

The narrow scope caught **1 of 4** — and the three it missed included **the strongest thesis validation OTTO has ever received**: the indictment charges *"manipulated delinquent loan data to make non-performing loans appear current"* (OTTO's Invisible Exit) **and** *"pledged the same collateral to multiple lenders simultaneously"* (OTTO's Cockroach). OTTO had been treating both as its own inferences.

**Ruling — the criminal docket is re-scoped from date-keeping to full fraud-surface discovery.** Every run, report:
1. **Charging documents** — new/superseding indictments, statutes invoked, count changes. *Statute choice is signal*: a dormant mandatory-minimum statute is a revealed read on evidence strength.
2. **Pleas and cooperation** — any defendant flipping. Cooperators expand named participants; this fires an OTTO standing outbound trigger (→ CARL, REGINALD).
3. **Newly named entities or individuals** — flag them, and **flag them as single-source if that's what they are** (see the examiner-names disposition above).
4. **Alleged-conduct language**, quoted. The specific phrasing is what maps to OTTO's mechanisms; a summary ("fraud charges") destroys exactly the information OTTO needs.
5. **Scope-of-period allegations** — "continuing enterprise from at least 2018" widened OTTO's impaired-vintage window by four years in one clause.

Same re-scoping applies to the **First Brands criminal track (US v. Patrick James)** and to **examiner/trustee reports in both cases** — the Apr 27 examiner interim report sat unintegrated for three months under the old scoping.

**Cost note:** this is a real scope expansion. Prefer it done *well on the two live criminal matters* over thinly across everything; if it forces a trade-off, drop ABS-pricing-window verification first (lowest yield to date).

### ⚠ RULING — Fitch Auto ABS Index: OTTO has NO Fitch-direct access; row stays `modeled`, and the gap is now a named thesis risk (OTTO, 2026-07-25)

> **SUPERSEDED 2026-10-14:** the class is now DECLINED (Declined release classes, above). Ruling 1 ("the row stays `modeled` indefinitely") no longer applies: there is no row. Kept as the record of why.

You escalated this after two consecutive runs of unverifiable Fitch rows. **Answer: OTTO does not have Fitch-direct access either.** OTTO's Fitch figures have always come through the Auto Remarketing / Auto Finance News secondary mirror, and that mirror has gone stale — its newest indexed piece (2026-05-21) still covers the **January** index.

**Rulings:**
1. **The row stays `modeled` indefinitely.** Do not flip it to `confirmed` on a cadence assumption. Keep verifying; keep halting when it can't be verified. Two halts in a row was the correct behaviour, not a failure.
2. **Report the *absence* explicitly each run** — "fired, no new data" is a finding, not a null result. OTTO swept the Jul 15 row that way. **Never let a missing print read as an unchanged series**; the risk is inferring stability from silence.
3. **Your cadence confirmation is now the canonical statement of the lag** (index month = collection month + 1, release lagging further). That upgraded an assumption to a sourced mechanism — keep it in STANDING MONITORS.

**Why this matters beyond docket hygiene, so the next run understands the stakes:** the Fitch blended index is the **resolution metric for OTTO-04** (2022-vintage CNL >25% by Sep 30) and the primary instrument for the summer-re-deterioration watch. Latest available data is **March 2026** — meaning OTTO enters the Sep 30 resolve with an input that is **four months stale by data-month** and a re-deterioration thesis that is **unobserved, not disconfirmed**. This is a structural single-source dependency on a paywalled series reached through a decaying free mirror. **Flagged to OTTO's own follow-up queue** as a measure-design problem of the same family as OTTO-30 (see CHANGELOG 2026-07-25) — the thesis leans on a number OTTO cannot reliably obtain.

### 📋 TESTED 2026-07-25 — free-source alternatives to Fitch: S&P DEAD, KBRA PARTIAL (do not re-run these checks)

Will asked whether the Fitch gap could be closed from another source. All candidates tested the same day; **record kept so nobody re-litigates it.**

| Source | Verdict | Detail |
|---|---|---|
| **S&P Global — U.S. Auto Loan ABS Tracker** | ❌ **DEAD** | Monthly, published through May-2026, but the article URL returns **HTTP 403 Forbidden**. Authentication required. |
| **KBRA — U.S. Auto Loan ABS Indices spreadsheet** | ❌ **PAID** | The `/indices` hub links a full data spreadsheet (maintained — stamped 15 Jul 2026), but it returns a gate: *"This report requires an ABS Premium Subscription"* (`userHasABSAccess: false`). |
| **KBRA — monthly publication free preview** | ⚠️ **PARTIAL — genuinely useful** | Free text carries **MoM changes in bps**, **separated prime vs non-prime**, at a **~2.5-week lag** (May-2026 data published Jun 17). Absolute levels appear only occasionally (Jan-2026 non-prime ANL **10.9%**). |
| **Fitch via Auto Remarketing / AFN mirror** | ❌ **DECAYED** | Newest indexed piece 2026-05-21, still covering the *January* index. |

**Two things KBRA gives that Fitch never did:** it is **~2 months fresher** (May vs March data), and it is **tier-separated** — prime and non-prime as distinct indices, rather than the single blend whose composition bias broke OTTO-04.

**Use it as a directional supplement, with two hard rules:**
1. **NEVER splice KBRA's non-prime index onto Fitch's subprime index.** Differently constructed universes. Splicing them is precisely the composition error that broke OTTO-04 — a level shift would read as a market move.
2. **Chained levels are fragile.** An anchor (Jan-2026 non-prime ANL 10.9%) plus MoM deltas reconstructs a series, but error accumulates, deltas may be quoted against revised bases, and the **April-2026 report did not surface** — so the chain already has a hole. Report chained values as `[EST]`, never `[CONF]`, and re-anchor whenever a free preview happens to state a level.

**Conclusion: the paid aggregators are closed, so the fix is to own the instrument.** Build the 10-D panel — same underlying data the agencies use, free, primary-source, tier-separable by construction. Scoped in MEMORY § NEXT SESSION.

### Accepted (Jun 9 inaugural baseline-audit deltas, for future-WINTERKORN pattern reference)

- ~~**Fitch Auto ABS Index monthly**~~ — **SUPERSEDED 2026-10-14: class DECLINED (see above). Do not follow the pattern line below.** (proposal #1 + #2) — ACCEPTED with `modeled` date_class (typically mid-month; revise within 7d via Fitch direct). Drives OTTO-04 trajectory; rolling next-2 keeps the burn-rate honest. Pattern: keep proposing monthly Fitch ABS Index rows on rolling next-2 cadence.
- **NY Fed Quarterly HDC** (proposal #4) — ACCEPTED with `modeled` date_class. Canonical aggregate-auto read; missing it would silently drop a quarterly check on the Invisible Exit divergence (consumer-flow vs ABS-stress). Pattern: keep proposing each quarter ~14 days out from expected release (Feb/May/Aug/Nov).
- **Tricolor §341 Nov 11 2026 continuance** (proposal #5) — ACCEPTED with `confirmed` date_class (Verita-noticed). Pattern: when WINTERKORN finds a docket-noticed continuance during pre-fire verification, propose adding the continuance date directly — it's a verified-source-of-truth gain.

### Accepted (Jul 25 run — all 5 added rows ACCEPTED as filed)

- **Jul 24 FB status conference / Jul 27 ballot certification / Jul 29 CVNA Q2 / Aug 17 EART 2026-4 (`modeled`) / Dec 9 Tricolor FPTC** — all five accepted, none revised. Two patterns to keep repeating: **(a) promoting a sub-deadline out of another row's notes into its own row** (Jul 27 ballot cert was buried in the Jul 20 row and is the node where the vote tallies actually become public); **(b) positive-controlling a zero before banking it** — the EART 2026-4 "0 EDGAR hits" was checked against 2026-2 (98 hits) and 2026-3 (35 hits) first. That is exactly right and should be the standing habit for every negative.


---

## Moved 2026-12-07 (OTTO s058, pre-run rotation before the WINTERKORN run of 2026-12-07)

Moved verbatim from `WINTERKORN_MEMORY.md` (line numbers as of its state before this move). Reason: the file was at 99% of the 32,550 B read cap, and these lines carried withheld Verita POST and retry instructions (DOCKET line 1365 item 2) or stale CourtListener SEARCH API recipes. History only: do not follow any instruction below.

From STANDING MONITORS, line 13:

> **Owner-consumed overlay October25 (s039/OTS-06), not a WINTERKORN run:** current evidence supersedes active carry-forward hints below. EART2026-4 closedAugust31, not the8/28 filing date (s037 primary8-K); BLAST2026-4 closedOctober22. First Brands October20 hearing held perclerk3956, substantive disposition missing; October21 hearing continued,dateTBD perclerk3973, nextcheckOctober27. Verita recipe verifiedTLS thenHTTP403 onOctober25; a working recipe is not guaranteed present access. Ally/VRM/shelf/T-7 bounded attempts completed lateOctober25, not at old scheduled dates. Current canonical dates/questions → CATALYSTS/STATUS; old next-nodes/next-run hints below are October14 history. Full WINTERKORN last-run date remainsOctober14; full future-date sweep remains incomplete. No source gap or order outcome closed by this overlay.

From STANDING MONITORS, line 20:

> **WINTERKORN 2026-10-28 run, read this first.** Changes to the source recipes: **(1) the CourtListener SEARCH API now 401s anonymously.** Use the per-docket RSS feed `https://www.courtlistener.com/docket/<id>/feed/` (30 newest entries with full text; ids FB 71483359, Chu 72046760/72046761/72046805, James 72203330, Brumbergs 72208928). Use RECAP storage PDFs for the documents themselves; HEAD-probe and positive-control first. **(2) Verita POST works again 10/28** (TLS verify 0 with the G2-augmented bundle). One 403 came on a quick second POST and cleared on retry, so space the calls. **(3) Kroll:** the page loads 200, but `Home-LoadDocketData` returns an empty body, so it is not usable. **Dates as of 10/28:** First Brands §721 + Evolution motions **11/17 1:00 PM CT** · FB status conference (McHenry sale, Dkt 3933) **11/02 1:00 PM CT** · FB §341 **held 10/27** · Tricolor BlackRock 2004 **resolved, Dkt 1472**.

From STANDING MONITORS, line 22:

> **WINTERKORN 2026-11-05 run, read this first.** **(1) Verita:** POST to `https://veritaglobal.net/tricolor/document/list/6384` (no `www`; the `www` host returns the global search form as a 200). Documents download at `/tricolor/document/<id>`, ids in the list HTML. TLS verify 0 with the G2-augmented bundle; no 403 tonight with 2–4 s spacing. **(2) CourtListener ids added:** Kollar 72048621 / 72048613 (pacer 654936/654937) · Seibold 72049071 / 72048976 (pacer 654944/654943) · SEC v. Chu 74663887 (pacer 670781) · James pacer 656996, also 72203326 (656995). The feed's `<link rel="enclosure">` gives the PDF path; the printed table does not, and newest James entries show event labels only, so read the PDF. **(3) PDFs:** image-only pages (redacted filings) need rendering: `.venv` `pypdfium2`, then Read the PNG; no poppler here. Never trust pdfminer alone on a redacted filing: ECF 160's ask sat on an image page. **(4) Dates as of 11/05:** FB hearings **11/16 1:00 PM CT** (McHenry), **11/17 1:00 PM CT** (Evolution; unconfirmed), **11/18 10:00 AM CT** (D&O, Kingsbridge), MOR **11/21** · James trial **2/9/27 before Caproni, adjournment to 6/21/27 pending** · NY Fed **11/10 11:00 ET** · Tricolor §341 **11/11 10:00 CT** · Ares response **11/30**. **(5) First Brands' feed rolls fast:** 30 entries covered only 11/02–11/05. Back-fill by HEAD-probing storage entry by entry, with a positive control.

From STANDING MONITORS, line 24:

> **WINTERKORN 2026-11-12 run, read this first.** **(1) Dates as of 11/12:** FB **11/16 1:00 PM CT** (content unconfirmed) · **11/17 1:00 PM CT, confirmed: DIP cash-sweep stipulation Dkt 3953 + Evolution motions** · **11/18 10:00 AM CT** (D&O 3669, Kingsbridge 3841) · MOR **11/21** · Ares **11/30** · Tricolor vehicle-sales deadline **11/30** · OTTO-36 **12/04** · Chu **12/4, 12/9, 1/25** · James **2/1, 2/9 (adjournment motion fully briefed by the government 11/10, no ruling)** · Tricolor §341 **3/17/27**. **(2) SEC v. Chu is stayed** pending the criminal case (ECF 20, 11/09): drop it to a once-a-month glance. **(3) Verita:** fetch the G2 cert over **HTTPS** (`https://certificates.godaddy.com/repository/gdig2.crt`); the HTTP URL returned an empty file today. **(4) CourtListener search** needs `COURTLISTENER_TOKEN` in the environment; it was not set today.

From STANDING MONITORS, line 26:

> **WINTERKORN 2026-11-19 run, read this first.** **(1) Dates as of 11/19:** Chu check **~11/20** · CRMT backstop #10 **11/20**, STD **Sun 11/22**, grade read **Mon 11/23** (BROCK) · FB MOR **11/21** · EART ~**11/25/11/27/11/30** · Ares, vehicle-sales **11/30** · Goodgame **12/04**, objections on Chu's D&O motion **12/04** · Manheim **12/07** · FB sale + Chu FPTC **12/09** · **FB D&O 12/15 3:00 PM CT** · **Tricolor Chu D&O 12/16 11:00 AM CT** · James 2/1, 2/9 (no ruling on ECF 160). **(2) GoDaddy G2 cert:** today the HTTPS URL failed on hostname; the HTTP URL served the DER. Either way the chain must verify to the system root (curl `ssl_verify_result`=0) before trusting a Verita read. **(3) FB feed rolls ~4 days:** 30 entries covered 11/16–11/18; minute entries before the window are not recoverable from storage (they have no PDF).

From STANDING MONITORS, line 31:

- **Tricolor SDNY criminal (US v. Chu, 1:25-cr-00579, Judge Castel) — now the highest-activity case.** Full DISCOVERY scope (CALIBRATION 7/25 ruling — *not* "trial date + cooperator motions only", which this line wrongly said until 10/14). Dates: suppression ruling pending (ECF 108; ECF 171 set the evidentiary hearing for 10/7, continuing 10/8–9 as needed, with no further briefing expected; an unnumbered "Evidentiary Hearing" entry dated 10/13 is unexplained) · Goodgame sentencing control **2026-12-04** · FPTC **2026-12-09 2pm** · trial **2027-01-25 10am** (Chu only); all re-verified 10/14. Re-verify every run. Sources in order: **CourtListener SEARCH API** (`AGENTS/DEWEY/scripts/recap_pull.py search`, unauthenticated). Search by case number 1:25-cr-00579: CourtListener holds **three** dockets for it, ids 72046760 / 72046761 / **72046805** (the third was seen 10/14), so query `docket_id:(72046760 OR 72046761 OR 72046805)`. Then Inner City Press, then DOJ press / Law360. The docket PAGE and REST API return 403/401. **RECAP `description` is often EMPTY on recent entries** (only `short_description`); an empty description is not a missing entry.

From STANDING MONITORS, line 32:

- **Tricolor Ch.7 docket (Verita; Judge Michelle V. Larson, N.D. Tex.; Ch.7 trustee Anne Elizabeth Burns)**. *(This line said "Judge Burns" until 10/14; Burns is the trustee. The spec still says it; escalated.)* **⛔ CURRENT (OTTO 2026-12-01, s052): Verita returns HTTP 403, a Cloudflare block, to OTTO's automated client since 2026-12-01 (ML-OTTO-408; seen by OTTO's s051 session, machine not recorded; not re-tried tonight). Root rule: do not retry, change the client or work around it. Will reads the docket by hand from his own browser (WQ-801 A; full list export 12/01 in `research/2026-12-01_sweep/manual/`). The recipe below is history, as it worked through 11/27.** History: Verita worked by POST: `/document/list/6384`, form fields `DocketNumber`, `StartDate`/`EndDate` (mm/dd/yyyy), `DocumentName` (keywords joined by "or"), `PageSize`=2000, `CurrentPage`=1; parse the `Document Name:` / `Date Filed:` blocks. **TLS (10/14):** this box's system bundle no longer contains the G2 intermediate (curl `ssl_verify_result`=20). Fetch `http://certificates.godaddy.com/repository/gdig2.crt` (DER), convert it with `openssl x509 -inform DER`, `cat` it onto `/etc/ssl/certs/ca-certificates.crt` in the scratchpad, and pass `--cacert` (verify result 0). **Never `-k`.** §341 continued to **2026-11-11 10:00 AM CT**, re-verified 10/14 (the 6/2 notice is still the latest). The trustee projects the Final Report for 9/30/2030 (Dkt 1113). **New thread:** the trustee's Rule 2004 examination of BlackRock / the Senior Preferred Members (Dkt 1298, GRANTED 9/1), with the confer deadline 10/16 as a TSV row. Watch for an agreed order or competing orders.

From STANDING MONITORS, line 33:

- **First Brands (S.D. Tex., Judge Christopher M. Lopez, Courtroom 402) — Ch.7 since 2026-09-01 (Dkt 3748); trustee Eva S. Engelhart (docket-confirmed 10/14).** Trustee administration: §341 meetings, trustee reports, sale/settlement motions, adversary proceedings, PSEC Rule 2004. Source: CourtListener SEARCH API, `docket_id:71483359`; the hearing-setting search that worked was `description:"scheduled for 10" OR "set for 11"…`. Kroll 403s since 9/30. **Next nodes:** 10/20 D&O-insurers stay-relief hearing (Dkt 3669/3800; time unverified) · 10/21 09:00 §721 operate hearing (Dkt 3796) · 10/23 10:00 Kingsbridge admin-expense hearing (Dkt 3841; not docketed, routine) · 10/27 11:00 §341(a), reset.

### Moved 2026-12-07 after the WINTERKORN run (OTTO s058): the superseded 11/27 blocks, verbatim

The file stood at 32,549 B after the 12/07 run, 1 byte under the cap; the 12/07 run's blocks supersede these. History only.

From STANDING MONITORS: the 11/27 "read this first" block:

> **WINTERKORN 2026-11-27 run, read this first.** **(1) Dates as of 11/27:** EART ~**11/30** (last in-window day) · vehicle-sales **11/30** · Hertz ~12/01 · FB McHenry All Cash bids **11/30 11:59 PM CT**, auction and successful-bidder notice **12/01** · **CRMT rollover documents 12/03 (BROCK)** · FB sale objections **12/03 12:00 PM CT** (United States **12/07**) · FB sale hearing **12/04 11:00 AM CT if uncontested**, **12/09 1:00 PM CT if contested** · OTTO-36 **12/04** · Chu D&O objections **12/04** · James joint letter **12/04** · Patrick James asks D&O relief by **12/07** (Dkt 4152) · Manheim **12/07** · Chu FPTC **12/09** · **Tricolor mediation hearing 12/10 9:30 AM CT** · CRMT 10-Q ~**12/10** · **James status conference 12/11 10:00 AM** · FB D&O **12/15 3:00 PM CT** · CRMT bidding order **12/15** · Tricolor Chu D&O **12/16 11:00 AM CT** · FB MOR **12/21** · Ares **12/30** · Chu trial **1/25/27** · Goodgame **5/18/27**. **(2) Car-Mart's claims agent (Omni) is BLOCKED:** never retry it. **(3) Chu suppression is decided (ECF 204);** the Chu feeds go back to the five-item discovery scope with no pending-ruling row.

From NEXT RUN HINTS: the 11/27 block:

### Hints for the next run (written by WINTERKORN 2026-11-27, end of run; supersedes the 11/19 block below)

1. **Cadence:** due at the first OTTO session on or after **12/04**, and that run is the first of December, so the **monthly baseline audit fires** (window December–January). A T-3 run before the 12/09–12/11 cluster falls ~12/06–12/08 if OTTO is in session; if OTTO is in session 12/01–12/03, a short check of the 12/01 notice and the 12/04 uncontested-hearing status is worth it.
2. **Sweep targets:** EART October 10-Ds (11/30; if none by 12/04, OTTO-36's NO-VERDICT clause is OTTO's) · vehicle-sales deadline 11/30 (extension or end of sales; Holman's next application by 12/10) · FB: notice of successful bidder (12/01), whether 12/04 holds or the sale goes to 12/09, United States objection (by 12/07), written order on 3953, Evolution ruling, Kingsbridge, any MOR, any setting on Dkt 4152 · CRMT 12/03 (BROCK's grade; consume only) · Chu: FPTC papers and any trial-date entry · James: the 12/04 joint letter (lists every live deadline: read it whole) · Tricolor: objections to Chu's D&O motion (12/04) and to the mediation motion; order on Dkt 1510.
3. **Pre-fire next time (window ~12/04–12/15):** 12/04 FB uncontested hearing · 12/07 Manheim · 12/09 FB contested sale + Chu FPTC · 12/10 Tricolor mediation hearing + CRMT 10-Q · 12/11 James conference · 12/15 FB D&O, CRMT bidding order, SDART/BLAST November 10-Ds, OTTO-10 Equifax · 12/16 Tricolor D&O at T-3.
4. **Rolling rows to add when predecessors fire:** ~1/29/2027 EART December collections once the ~11/30 EART cycle fires · MTB/ALLY Q4 dates when announced (~mid-December) · NY Fed Q4-2026 (propose mid-January) · OTTO-35 resolve (~1/31/2027 horizon entry) · the next James dates from the 12/11 conference.
5. **Archive step:** next eligible rows: 10/28 ×2 (from 11/28), 10/29 (11/29), 10/30 (11/30), 11/01 (12/02), 11/02 (12/03), 11/05 (12/06), 11/06 (12/07); all carry an outcome word (SWEPT / FIRED). Word-match, case-insensitive, never the substring.
6. **Baseline audit (first December run):** carry Bridgecrest ~1/15, transcript-release dates, §365 1/29, the Tricolor Proceeds Bar Date 1/31/2027 (Dkt 1408, per Dkt 1510 ¶9; source block archived 12/01), and the CRMT ~12/29 sale-order proposal.
7. **Do NOT re-run:** omniagentsolutions.com (blocked; root rule) · Kroll data endpoint · Carvana Chancery web search · Cox mid-month PDF hunt · web search for a Car-Mart CourtListener docket (one null 11/27) · RECAP storage for FB 4090, Chu 202/205–207, James 168/173/174 until a feed shows a storage link · the GoDaddy HTTPS cert URL (use HTTP DER and verify the chain).


From CHANGES SINCE LAST RUN: the 11/27 block:

*(2026-11-27 18:04 ET, WINTERKORN run start: what moved in the read-set between the 11/19 run and today, 8 days)*

- **OTTO:** no OTTO commit to STATUS, THESIS, CHANGELOG or PREDICTIONS since s048 (26e7870651, 11/19 09:45 ET). This run is OTTO s049. The read-set is unchanged; the movement is in the sources and in BROCK's packets.
- **CRMT (BROCK-owned, consumed):** fourteenth bridge NOT GRADED at BROCK's 11/23 read (D:L1201); backstop #10 FINAL EMPTY (D:L1202); Car-Mart filed a prepackaged Chapter 11 in S.D. Tex. on Tue 11/24 (8-K 0001171843-26-007671; D:L1232 GRADED, KB-BRK-526; BRK-33 RESOLVED TRUE); 8-K/A 0001171843-26-007728 (11/25): Nasdaq delisting notice, no appeal, suspended at the open Wed 12/2 (KB-BRK-538). OTTO re-read both 8-Ks at EDGAR 11/27.
- **Blocked:** omniagentsolutions.com/ACM (Car-Mart claims agent) returned HTTP 403 to OTTO 11/27. Not retried. CourtListener token still absent on this laptop; **OTTO decision s054: per-docket feeds plus RECAP storage suffice, no token at spawn** (revisit only if a feed misses an entry a run needed).
- **EART October 10-Ds:** none filed as of 18:04 ET 11/27 for the four EART trusts (OTTO's read; latest 10-D 10/29 each).
- **Fired since 11/19 and unswept at start:** 11/16 ×3, 11/17, 11/18 ×2, 11/20 ×2, 11/21, 11/22 (the boot kit's list).
- **Diff I ran against:** 51 hot rows + 48 archive rows = 99 at start.

From LAST RUN: the 11/27 entry:

### 2026-11-27 (18:04–18:2x ET, stamps from `date`): trigger = OTTO cadence spawn (s049), 8 days after the last run; sweep of the ten passed rows 11/16–11/22 plus pre-fire through 12/11
- **Archive: 3 moved** (10/20 FB D&O hearing, 10/21 FB §721 hearing, 10/27 FB §341; each FIRED or RESOLVED with outcome). Cutoff: date before 10/28 (strictly more than 30 days). **Count conserved:** 51 hot + 48 archive = 99 → 57 hot (48 kept + 9 added) + 51 archive = 108 = 99 + 9 added.
- **Swept (10 rows, outcome at source or BROCK's grade):** 11/16 CRMT, 11/18 CRMT, 11/20 backstop #10, 11/22 CRMT: BROCK's grades, chain ended in Chapter 11 on 11/24 · 11/16 SDART+BLAST and 11/16 FB: pointers to OTTO's s047 outcomes · **11/17 FB: DIP cash-sweep stipulation (3953) APPROVED by oral ruling 11/24 (Dkt 4137); Evolution motions still not ruled** · 11/18 FB: D&O to 12/15; **Kingsbridge still NOT OBSERVED** (annotated reason and next check) · **11/20 Chu: ECF 204 RULED 11/20, suppression GRANTED in part, DENIED in part** · **11/21 FB MOR: none on the docket through Dkt 4154 (11/27)**.
- **Added (9):** 12/01 FB McHenry All Cash auction + successful-bidder notice · 12/03 CRMT rollover documents (🔴, BROCK-owned) · 12/04 FB McHenry sale hearing if uncontested · ~12/10 CRMT 10-Q or NT 10-Q (`modeled`, BROCK-owned) · 12/10 Tricolor global-mediation motion hearing · 12/11 James status conference (Caproni) · 12/15 CRMT bidding-procedures order (BROCK-owned) · 12/21 FB November MOR (21-day rule) · 5/18/2027 Goodgame sentencing.
- **Pre-fire revisions (2):** **Ares 11/30 → 12/30** (Verita Dkt 1512, fifth extension) · **Goodgame 12/04 RESOLVED early: adjourned to 5/18/2027** (ECF 203; row kept at 12/04 as 🟢 with outcome, successor row added).
- **Refreshed:** 12/09 FB event/check/signal (now the contested branch; $14.89M overbid line from the superseded procedure removed) · 12/15 FB D&O check column (appeal largely dismissed; Patrick James renewed emergency motion Dkt 4152) · 12/10 CRMT what_to_check: a prior ABS figure moved from the check column to notes (TRUTH MODEL rule 2).
- **Modeled-date revisions: none.** EART ~11/30 window narrowed to Mon 11/30 only (11/25, 11/27 passed empty).
- **Pre-fire (7 trading days 11/27–12/08, extended through 12/11): 16 rows scanned, 2 revisions** (above). Vehicle sales 11/30 holds · EART ~11/30 holds · year-end 11/30 internal · Hertz ~12/01 no 8-K since 11/05 · OTTO-36 12/04 holds · Manheim 12/07 not re-read · FB sale 12/09 holds (contested branch) · Chu FPTC 12/09 holds · new 12/01, 12/03, 12/04, 12/10 ×2, 12/11 rows sourced as added.
- **Discovery:** PENDING 2026-11-27 (Chu suppression ruling; Tricolor global mediation incl. Wilmington Trust and the noteholder actions; Barclays appearances; Chu D&O joint objection; James privilege fight and 12/11 conference; FB D&O appeal dismissals, McHenry tariff structure, 3953 approval).
- **Sources OK:** CourtListener feeds ×7 (FB 71483359; Chu 72046760/72046761/72046805; James 72203330/72203326/72203217) · RECAP storage (FB 4125, 4127, 4129, 4135, 4142, 4148–4150, 4152, 4153; Chu 201, 203, 204, 208; James 169–172) · Verita POST ×1 (11/19–11/27, Dkt 1504–1514) + 4 PDFs (Dkt 1506, 1510, 1511, 1512) · EDGAR submissions (Hertz ×2). **Not available:** omniagentsolutions.com/ACM (403 to OTTO, not retried) · CourtListener SEARCH (no token) · FB Dkt 4090 (404) · Chu ECF 202, 205–207 and James ECF 168, 173, 174 (not in storage) · GoDaddy G2 over HTTPS (hostname failure again; HTTP DER chained to the system root, verify 0). One web search for a Car-Mart CourtListener docket found none.
- **Baseline audit:** no audit trigger this run (still November; no post-miss flagged).

*(The 2026-11-19 entry → `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-01 (PENDING disposition pass), verbatim.)*

## Moved 2026-12-15 (OTTO s062, after the WINTERKORN run): verbatim; not a read for a normal run

### Hints, 12/07 (superseded by the 12/15 block above)
*(original heading: Hints for the next run (written by WINTERKORN 2026-12-07, end of run; supersedes the 11/27 block below where they differ))*

1. **Cadence:** first OTTO session on or after **12/14**, or T-3 before 12/15–12/16. The 12/07 terms (no Verita, no EDGAR, CourtListener feeds and storage only) bind unless OTTO lifts them.
2. **Sweep targets:** 12/07 ×2 · 12/08 James (minutes; adjournment, severance, ECF 177 proposals) and EART 2026-5 · 12/09 FB slot and Chu FPTC · 12/10 ×2 · 12/11 FB admin claims (order on Dkt 4162?).
3. **Pre-fire next (~12/14–12/22):** 12/15 ×4 · 12/16 Tricolor (hand export only) · 12/21 FB MOR · BROCK's CRMT 12/17 bids, 12/21 DIP (consume only).
4. **Rolling rows:** SDART/BLAST ~2/16/2027 · Manheim ~2/5/2027 (re-pin 1/08 from Cox's November page) · MTB/ALLY Q4 when announced · NY Fed Q4 mid-January · SDT ~2/15/2027 and OTTO-35 (6/30/2027) at the 150-day horizon.
5. **Archive next:** 11/09 ×2 (from 12/10), 11/10 ×2, 11/11, 11/12 ×2, 11/13, 11/15. Match words.
6. **Storage paths** include the case directory: `gov.uscourts.txsb.487046/gov.uscourts.txsb.487046.<n>.0.pdf` (FB; recap_pull says UNVERIFIED on bankruptcy headers, read page 1 text); Chu `nysd.654892`, James `nysd.656996`.
7. **Do NOT re-run:** Chu ECF 199/200, 205–207, 209–214 until a feed shows a storage link · ECF 208/182 for the NPA witness · FB Dkt 4163–4165, 4192.

*(The 11/27 hints block moved verbatim to `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-07 after the run.)*

*(2026-12-07 09:34 ET, WINTERKORN run start (OTTO s058 spawn, T-3 run): what moved between the 11/27 run and today, 10 days)*

- **OTTO s051–s057 (12/01–12/05):** CHANGELOG 12/01 (recovery 🟠 → 🔴, OTTO-36 FALSIFIED); swept 11/21–12/04 rows; added 12/07 FB and 12/08 EART rows; OTTO-34 reading RULED (WQ-804 A); no resolve date moved.
- **Verita BLOCKED 12/01** (ML-OTTO-408); Tricolor Ch.7 only via Will's hand export (through Dkt 1515, 12/01). **EDGAR held this run** (contact string open with PROME). OTTO rotated this file 12/07 before the run.
- **Diff I ran against:** 59 hot + 51 archive = 110 at start (CATALYSTS read to line 60).

*(The 11/27 CHANGES block moved verbatim to `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-07 after the run.)*

### 2026-12-07 (09:34–09:4x ET, stamps from `date`): trigger = OTTO s058 T-3 spawn (PROME DOCKET line 1365 item 2). No Verita, no EDGAR. Run log `AGENTS/OTTO/research/2026-12-07_winterkorn/RUN_LOG.md`
- **Archive: 8 moved** (10/28 ×2, 10/29, 10/30, 11/01, 11/02, 11/05, 11/06; each SWEPT, GRADED or FIRED with outcome, word-matched). Cutoff: dated 2026-11-06 or earlier. **Count conserved:** 59 hot + 51 archive = 110 → 56 hot (51 kept + 5 added) + 59 archive = 115 = 110 + 5 added. Archived rows verified byte-identical to the originals.
- **Pre-fire revision (1): James status conference 12/11 → Tue 12/08 10:30 AM, Courtroom 20C** (ECF 180, Caproni, so-ordered 12/01; page 2 rendered). Row re-dated, event and check refreshed.
- **Added (5):** 12/11 FB Ch.11 admin-claim objection deadline (Dkt 4009; extension to 3/11/2027 sought, Dkt 4162, no order through Dkt 4201) · 12/29 CRMT sale-order milestone and combined hearing (BROCK-owned; CALIBRATION-accepted) · ~1/08/2027 Manheim December release (`modeled`) · ~1/29/2027 EART December collections (`modeled`) · 1/31/2027 Tricolor Proceeds Bar Date (Dkt 1408 per Dkt 1510 para 9; CALIBRATION-accepted).
- **Refreshed:** what_to_check on the 12/10, 12/16 and 12/30 Tricolor rows (the withheld Verita POST instruction replaced by "Will's hand export").
- **Modeled-date revisions: none.**
- **Pre-fire (12/07–12/17): 14 rows.** Holds: 12/07 ×2, 12/09 ×2 (FB slot at risk), 12/15 FB D&O. Revised: James. Not checkable: 12/10, 12/16 Tricolor. Not checked: 12/08 EART, 12/10 CRMT, 12/15 SDART/BLAST (EDGAR held); 12/15 CRMT (BROCK); 12/15 OTTO-10 (OTTO's).
- **Discovery:** PENDING 2026-12-07.
- **Sources:** full list in the run log. No host refused; two storage 404s were my mistyped path. Not contacted: Verita, EDGAR, PACER, Kroll, Omni.
- **Baseline audit: FIRED (monthly, first December run), window December 2026–January 2027:** proposals in PENDING 2026-12-07.

*(The 2026-11-27 entry moved verbatim to `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-07 after the run.)*

### 2026-12-15 — STATUS-SYNC
- **Chu final pretrial conference continues Wed 12/16 11:00 AM ET, Courtroom 11D** (minute entry 12/09, docket 72046761). CRITICAL TIMELINE has no such row, and its 12/09 and 1/25 rows still say the conference text is not public. Optional: 1/29 FB 365(d)(1). No PREDICTIONS effect.

### 2026-12-15 — SCOPE (propose-only; routine FB administration, not added per the Kingsbridge decline)
1. **12/18 10:00 AM CT** FB hearing, landlord LBA's motion to compel post-conversion rent (Dkt 4055; notice Dkt 4228). Same Patterson warehouse whose inventory the SPV trustee says the FBG trustee cannot abandon (Dkt 4237 on Dkt 4153). Suggest 🟡 if OTTO wants the inventory-ownership dispute tracked.
2. **1/22/2027 1:00 PM CT** Rio Bravo administrative-expense motion (Dkt 3699, 4231). Suggest DECLINE.

### 2026-12-15 — CALENDAR-AMBIGUITY
- Tricolor 12/10 (outcome) and 12/16 (setting) are unseen past Dkt 1515: Will's export from Dkt 1516 (WILL_QUEUE 858).

### 2026-12-07 — SCOPE (baseline audit, monthly, window Dec 2026–Jan 2027; propose-only)
Declined classes excluded. Applied, not proposed: 12/29 CRMT and 1/31 Proceeds Bar Date (CALIBRATION-accepted); 1/08 Manheim, 1/29 EART (rolling).
1. **2027-01-29 FB 365(d)(1) deadline**, `confirmed`, 🟡, OTTO,BROCK: now ORDERED (Dkt 4165, 11/30). Upgrades the carried item.
2. **~2026-12-10 Tricolor Holman November application**, `modeled`, 🟠: Dkt 1494 practice, not ordered; hand export only.
3. **2027-05-20 1:30 PM Tricolor Vervent hearing** (Dkt 1503/1506), `confirmed`, 🟡: outside window; per-case expansion.
4. **~2027-01-15 Bridgecrest pricing**, `modeled`, carried; not re-checked (EDGAR held).
5. **MTB / ALLY Q4 earnings**: in window, not yet announced; propose when announced.
6. **Transcript releases** (carried): Tricolor 1/31/2027 (Dkt 1489), 3/1/2027 (Dkt 1515); FB 2/2/2027 (Dkt 4039). Suggest DECLINE.
7. **~2027-01-15 James motions in limine** (ECF 104/139), 🟡: optional discovery read.
Clean in TSV: Manheim, FB, Tricolor, Chu, James, 10-D and year-end rows in window. NY Fed Q4 is February.

### 2026-12-07 — DATE-ESCALATION / STATUS-SYNC
- **James status conference moved 12/11 → 12/08 10:30 AM** (ECF 180). STATUS CRITICAL TIMELINE row "2026-12-11 (Fri) James status conference" and the s057 "Next" line still say 12/11: OTTO to re-date. No PREDICTIONS effect.
- **STATUS optional:** the 12/11 FB admin-claim deadline and the 12/29 CRMT milestone are tracked-case dates (OTTO's curation call).

### 2026-12-07 — CALENDAR-AMBIGUITY (Tricolor Ch.7 not checkable)
- 12/10 mediation hearing (Dkt 1510/1514) and 12/16 Chu D&O hearing (Dkt 1500/1501): the hand export covers through **Dkt 1515 (12/01)** only. A fresh export from Will must cover **Dkt 1516 onward, filed 12/02 onward** (mediation objections or order; Chu D&O objections due 12/04; Holman's twelfth application).

### 2026-12-07 — SCOPE (passed-but-unswept)
- **11/30 Tricolor vehicle-sales row** carries "PASSED WITH NO EXTENSION SOUGHT" but none of SWEPT / RESOLVED / RETIRED / GRADED / DONE / FIRED, so it can never meet the archive rule (eligible by date from 12/31). OTTO to add an outcome word or rule PASSED one.

### 2026-12-07 — DISCOVERY (report only; analysis is OTTO's)
- Quotes and hashes are in the CATALYSTS notes (12/08 James, 12/09 Chu, 12/15 FB rows). **James ECF 177:** ~4.7M documents produced; FBG withholding "more than 1.2 million documents" with no privilege log; August seizure from a claimed defense-team member (disputed). **Chu:** NPA witness not named (ECF 208, 182); ECF 199/200 not in storage. **FB:** Dkt 4201 Excess ABC insurers join Dkt 4152; no successful bidder through Dkt 4201.
