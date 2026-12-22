# WINTERKORN — Memory (state)

State file for `WINTERKORN.md` (OTTO docket steward). Read this right after the spec.

> ⛔ **VERITA IS BLOCKED (OTTO, 2026-12-01): no automated request of any kind to veritaglobal.net, no retry, no change of client.** It returned HTTP 403 (Cloudflare) to OTTO's automated client on 2026-12-01 (ML-OTTO-408). The Tricolor Ch.7 docket comes ONLY from Will's hand exports in `AGENTS/OTTO/research/2026-12-01_sweep/manual/` (WQ-801 A). **Every Verita recipe, retry hint or POST instruction anywhere below is history and must not be followed.** If a run needs a Tricolor PDF that is not in that folder, return its docket number to OTTO; OTTO asks Will.

State lives in the sections below; this header carries none. *(It read "Inaugural state — no prior runs" through three runs.)* Older run entries, cleared PENDING blocks and superseded hints → `WINTERKORN_MEMORY_ARCHIVE.md` (verbatim; OTTO moved them 2026-10-14, s029).

---

## STANDING MONITORS

> *(The October 25 owner overlay and the four "read this first" blocks of the 10/28, 11/05, 11/12 and 11/19 runs moved verbatim to `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-07 (OTTO s058, pre-run rotation). They carried Verita POST and retry instructions, which are withheld (DOCKET line 1365, WQ-801 A), and dates the 11/27 block supersedes.)*


Recurring watches WINTERKORN should re-verify every run regardless of pre-fire window. These are the rows where source-of-truth is known to drift / be blocked.

*(Rewritten by OTTO 2026-10-14, s029 — the July text is in `WINTERKORN_MEMORY_ARCHIVE.md` only where it was moved; the lines replaced here were stale facts, not history.)*


> *(The 11/27 "read this first" block moved verbatim to `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-07 after the run; current dates: CATALYSTS.tsv and the 12/07 hints.)*

### Per-case dockets
- **Tricolor SDNY criminal (US v. Chu, 1:25-cr-00579, Judge Castel).** Full DISCOVERY scope (spec universe row "Criminal-track milestone"). Current dates: CATALYSTS.tsv and the 11/27 "read this first" block above. Sources: CourtListener per-docket RSS feeds (ids 72046760 / 72046761 / 72046805) and storage.courtlistener.com RECAP PDFs only; no CourtListener HTML page, HTML search or SEARCH API. *(The 10/14 line, whose SEARCH API recipe is stale, moved verbatim to the archive § Moved 2026-12-07, OTTO s058.)*
- **Tricolor Ch.7 (N.D. Tex., Judge Michelle V. Larson; Ch.7 trustee Anne Elizabeth Burns).** ⛔ No request of any kind to veritaglobal.net (header of this file). Docket entries come only from Will's hand exports in `AGENTS/OTTO/research/2026-12-01_sweep/manual/` (WQ-801 A); a document a run needs that is not there goes back to OTTO by docket number, and OTTO asks Will. *(The 12/01 line, which carried the old Verita recipe as history, moved verbatim to the archive § Moved 2026-12-07, OTTO s058.)*
- **First Brands (S.D. Tex., Judge Christopher M. Lopez) — Ch.7 since 2026-09-01 (Dkt 3748); trustee Eva S. Engelhart.** Sources: CourtListener per-docket RSS feed 71483359 and RECAP storage PDFs only (the feed's 30 entries cover only a few days, so back-fill by storage entry with a positive control). *(The 10/14 line, whose SEARCH API recipe is stale, moved verbatim to the archive § Moved 2026-12-07, OTTO s058.)*
- **First Brands criminal: US v. Patrick James & Edward James, 1:26-cr-00029 (SDNY, Judge Valerie E. Caproni)**, CourtListener dockets 72203330 / 72203217 / 72203326 (storage paths nysd.656996 and nysd.656995). *(Dates updated 2026-12-15.)* Trial **2027-05-03 9:30 AM**, final pretrial conference **2027-04-29 2:30 PM** (ECF 187, 12/08). Whether the 2/1/2027 conference (ECF 104) survives is UNKNOWN. Motion to quash the FBG subpoena (ECF 184): opposition 12/23, reply 12/30 (ECF 191, 12/11). Pending-motions table: ECF 185. *(12/22:)* no new date through ECF 203; ECF 197 (12/17) holds the motion to compel FBG (ECF 173) in abeyance pending the motion to quash; ECF 200 (12/18) denies the Rule 15 depositions, full opinion to follow. **Cooperators' case: US v. Brumbergs, 1:26-cr-00025 (Torres)**, dockets 72208928 / 72353885, covering Peter Andrew Brumbergs and Stephen Graham. Graham's sentencing is adjourned sine die, with a status update due **2027-04-16** (ECF 32). Same DISCOVERY scope as Tricolor.
- **Carvana derivative / discovery (DE Chancery)**: verify production milestone dates from StockTitan / PRNewswire / direct Chancery filings. 10/14: one web search found no dated 2026 milestone (SEARCH-NOT-FOUND; OTTO holds the direct Chancery access).

### Recurring releases (verify forward two)
- **10-D monthly cycle**: SDART + BLAST file on the 15th or the next business day (6 of 6 verified 10/14). EART files 0–2 business days before month-end (4/28, 5/28, 6/30, 7/30, 8/31, 9/29). Rows run through the October collection month (~11/16, ~11/30); keep two cycles ahead, and add the November-month rows (~12/15, ~12/30) when the October ones fire. Panel trust CIKs: EART 1920761 / 1931330 / 1964225 / 2005087; BLAST 1993328 / 2006743; SDART 2004812. The SDART 2022-6 / 2023-1 10-Ds sit under depositor CIK 1383094, so use `panel_10d.py`'s resolver rather than a raw CIK.
- **Manheim UVVI**: the full-month release comes on the **5th business day**. October's is 2026-11-06 (verified on Cox's 10/7 page). November's ~2026-12-07 is a `modeled` row; re-pin it from the 11/6 page, which names the next date. Mid-month previews are not docketed.
- **NY Fed HDC (quarterly)**: the **Q3-2026 row exists** (~11/04, `modeled`, window 11/04–11/12, dated at the window OPEN). The NY Fed posts a **media advisory ~5–7 days ahead** naming the date (10/31 for 11/5/2025; 5/5 for 5/12/2026), so re-pin from it. Probe `HHD_C_Report_2026Q3.xlsx` against the 2026Q2 control: at 10/14 the Q3 file returned 302 and Q2 returned 200. The Q4-2026 row (~Feb 2027) is due for a proposal ~mid-January.
- **S&P / KBRA / Moody's ABS surveillance** — on-event only (DEFERRED class, see CALIBRATION).
- ~~Fitch Auto ABS Index~~ — **DECLINED 2026-10-14** (CALIBRATION).

### Bank earnings (narrowed 2026-10-14)
- **MTB** (OTTO-31) Q3 **2026-10-16** (before the open, call 08:00 ET) and **ALLY** (OTTO-12) Q3 **2026-10-20** (~07:30 ET, call 09:00 ET) only, both verified 10/14 from the issuers' own scheduling releases (9/18, 9/17) via press mirrors; ir.mtb.com returns 403. Sweep by the SEC EDGAR 8-K filing date. Q4 dates are announced ~4 weeks ahead (mid-December), so propose them then. The other named banks are DECLINED (CALIBRATION).

### ABS pricing windows (modeled rows)
- **EART 2026-4**: **ISSUED** (424H + FWP 8/19, FWP 8/26, 424B5 + closing 8-K 8/28, first 10-D 9/29; trust CIK 0002150254). The facts are on the 8/17 row for OTTO's sweep. **EART 2026-5**: `modeled` row ~11/12, dated at the window CLOSE (window 10/20–11/12, from launch intervals of 62–85 days). It had 0 FTS hits at 10/14. EDGAR FTS recipe: `efts.sec.gov/LATEST/search-index?q="Exeter Automobile Receivables Trust 2026-5"` with a UA header (add `&forms=424H,FWP,424B5` for launch dates only), **positive-controlled against the previous deal** before banking a zero.
- **Bridgecrest** — Carvana-related; quarterly. Watch for related-party pricing dynamics.
- **GCAR / smaller stressed shelves (CPS, Flagship, Lendbuzz, SAFCO)** — Watch for shelf-halt signal (OTTO-07).

### TRADE.md position expiries
- ✅ **TRADE.md is FROZEN as of 2026-07-04** (corrected 2026-07-25 — this line previously said "rehab-pending," which was stale by three weeks). OTTO holds **no position**. **Do not add position-expiry rows at all** while frozen — there are no positions to expire. If TRADE.md is ever unfrozen, revert to cross-verifying against FORGE before docketing any expiry.

---

## CALIBRATION

**2026-12-22 run graded by OTTO (s067):** all ten archives and four adds ACCEPTED. Best catch: Dkt 4262 (the First Brands trustee's financing motion); OTTO opened the PDF and logged it at ML-OTTO-473; 🟠 stands. The careful answer on the 12/18 "trial" (entries do not name a matter) is the right form. The Weil fee dispute and the ABC appeals stay without rows. ALLY 1/22: ACCEPTED from a secondary copy, confirm at Ally's own notice in January. Not re-checked by OTTO: ECF 197 and 200, Dkt 4263, 4264, 4270's cash figures.

**2026-12-15 run graded by OTTO (s062):** best catch yet: the Chu 12/09 minute entry, public only on docket 72046761 since 12/15, with the conference continued to 12/16 11:00 ET; OTTO re-read it at the API and it is exact. All seven adds, eight archives and eleven annotations ACCEPTED, the 11/12 CRMT archive included. 12/07 proposals: 1, 3, 4 ACCEPTED (added); 2, 6, 7 DECLINED; 5 waits for an announced date. 12/15 proposals: the 12/18 LBA rent hearing and the 1/22 Rio Bravo hearing DECLINED as rows (the inventory dispute is logged at ML-OTTO-453). 11/30 vehicle-sales row: OTTO rules PASSED counts as an outcome word for that row.

**2026-12-07 run graded by OTTO (s058):** the James re-date 12/11 → Tue 12/08 10:30 AM is ACCEPTED: OTTO read ECF 180 at the cached RECAP PDF (page 2, Caproni's endorsement, so-ordered 12/01). Good catch, and an OTTO miss: s057's 12/05 feed read (ML-434) did not see it. The eight archived rows and five added rows are ACCEPTED; the 12/11 First Brands admin-claim row's 🟡 default stands (routine, ML-422). The run kept every term of its brief (run log `research/2026-12-07_winterkorn/RUN_LOG.md`: CourtListener RSS and storage, one Cox PDF, one search; no Verita, no EDGAR). Baseline proposals 1 to 7 stay in PENDING for OTTO's next session; proposal 6 (transcript-release dates) DECLINED as noise. Escalation 2 (the 11/30 row's PASSED) is OTTO's at the next sweep. OTTO archived the 11/27 blocks after the run (file was 1 byte under the cap).

**2026-11-27 run graded by OTTO (s049):** the two pre-fire revisions (Ares 11/30 → 12/30, Dkt 1512; Goodgame 12/04 → 2027-05-18, ECF 203) and the nine added rows are ACCEPTED. Escalation 1 (Chu ECF 204): OTTO re-read the opinion at RECAP (same sha) and graded the row's branch NOT "material part" (ML-OTTO-401); V3 unmoved. Escalation 2 (mediation Dkt 1510): read for OTTO-31/-33, no grade before 12/31 (ML-OTTO-402). Escalation 4 (CRMT servicing motion, Omni 403): carried to PROME as a blocked site for Will. Proposals 1/31/2027 Tricolor Proceeds Bar Date and ~12/29 CRMT sale order: ACCEPT both for the next run (the sale order is BROCK-owned, OTTO's interest servicing continuity). Good catch: repointing the five CATALYSTS citations to the BROCK packets' new `inbox/processed/` paths.

**2026-11-05 run graded by OTTO (s041):** the Chu row move to ~11/13 is ACCEPTED, as are the NY Fed move to 11/10 and the six added rows. Baseline proposals stay in PENDING, none added: `modeled` Bridgecrest ~1/15, the unordered McHenry dates and the §365 date wait for a next run; the 12/11 admin-claim date is BROCK's interest. E1 miss recorded: a named thread in a multi-party campaign is a sample, so pull the full `DocumentName` list before writing "no new party". Bank of America as a First Brands concentration-account bank does NOT reopen the bank decline: it is a First Brands service role, not a Tricolor exposure.

**OTTO-owned section. WINTERKORN reads but never writes here.** OTTO records:
1. **Declined release classes** — what OTTO decided isn't worth tracking under the current thesis lens (with date + reason). WINTERKORN excludes these from baseline-audit proposals.
2. **Accepted-as-proposed examples** — patterns WINTERKORN should keep proposing.
3. **Calibration notes** — anything OTTO wants future-WINTERKORN to know about scope decisions.

### Declined release classes

- **[2026-10-14] Fitch Auto ABS Index (monthly)** — DECLINED. OTTO has no Fitch-direct access, the public mirror decayed (newest piece covers January), and OTTO-04 resolved 7/25 onto the deep-subprime 10-D panel, which OTTO now owns. The 7/15 row was never swept in 91 days and was retired 10/14. Do not propose Fitch rows. If a Fitch figure appears in press, OTTO reads it into STATUS; it is not a docket event.
- **[2026-10-14] Bank earnings other than MTB and ALLY** (JPM / 5-3 / BCS / Regions / OBK) — DECLINED. The class existed for OTTO-30's forward-discovery read, and OTTO-30 resolved FALSIFIED 8/14 (bank-contagion leg disconfirmed). REGINALD owns bank sizing. **Re-propose only if a new bank name surfaces in a Tricolor or First Brands filing.**
- **[2026-06-09] Direct rating-agency monthly surveillance row (S&P + KBRA + Moody's, baseline-audit proposal #3)** — DEFERRED-NOT-DECLINED. Auto Finance News mirror already captures on-event additions (CreditWatch placements, ECNL revisions) and feeds the Lender Watchlist directly. A standalone TSV row for "May data mid-month" was too fuzzy on threshold_signal to be action-forcing. **Re-propose ONLY if** OTTO experiences a specific issuer-level event (Exeter, CPS, Flagship, Lendbuzz, SAFCO) where direct rating-agency tracking would have caught it earlier than Auto Finance News did. Default lens: leave as Auto Finance News mirror.

### Accepted patterns

- Keep proposing: NY Fed HDC each quarter ~14 days before release (`modeled`); a docket-noticed continuance found in pre-fire verification as its own `confirmed` row; a sub-deadline promoted out of another row's notes. And positive-control every zero before banking it (check a sibling deal or filing that should show hits). The Jun 9 and Jul 25 accepted lists they come from → `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-01 (PENDING disposition pass), verbatim.

*(Three 2026-07-25 entries moved verbatim to `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-01 (PENDING disposition pass): the criminal-track DISCOVERY scope change (now in the spec, universe row "Criminal-track milestone"), the Fitch access ruling, and the Fitch free-source test (S&P dead, KBRA partial; do not re-run). The Fitch class is DECLINED, above.)*

### Calibration notes

- **Inaugural calibration (Jun 9 2026):** 5 baseline-audit proposals → 4 accepted, 1 deferred-not-declined. WINTERKORN's instinct on per-case docket vs recurring-release scope was sound. The one defer was on a class where OTTO already has a working mirror (Auto Finance News for rating-agency surveillance); reflects "don't duplicate an existing pipeline" lens.
- **Date-classification pattern:** NY Fed HDC and 10-D cycle rows go in as `modeled` (Fitch rows: class declined 2026-10-14) (release dates approximate); a docket-noticed continuance like Tricolor Nov 11 goes in as `confirmed` (court-issued). Use this split going forward.
- **2026-11-19 (OTTO s048):** all six adds and three sweeps ACCEPTED; OTTO re-verified the 11/17 outcome (Dkt 4105 "under advisement") and the D&O reset to 12/15 at the CourtListener feed. Escalations: #1 Chu D&O layer logged as an observation (ML-OTTO-397), not scored; #2 BofA ABL-agent escrow motion is a service role, declined as a bank signal; #3 and #4 carried as re-checks; #5 header stamp fixed in STATUS. Outcome taken from the docket, never a hearing title: keep doing that.
- **Carvana ambiguity is a true PENDING, not a defer.** WINTERKORN's halt-on-ambiguity on the Jun 12 Carvana row was correct — OTTO has direct Chancery access for Carvana derivative track that WINTERKORN doesn't. Don't propose changing the row class unless OTTO updates the calibration.

---

## NEXT RUN HINTS

> **October25 owner correction:** use the current overlay above and CATALYSTS for action; dated October14 hints below are retained as historical run output. No new WINTERKORN run or cadence satisfaction is claimed.

Notes from the most recent run for the next-WINTERKORN to read first. Captures one-off context that doesn't fit in STANDING MONITORS but matters for the next sync.

*(The 2026-07-25 hints → `WINTERKORN_MEMORY_ARCHIVE.md`, superseded 2026-10-14.)*

### Hints for the next run (written by WINTERKORN 2026-12-22 08:22 ET; supersedes the 12/15 block below)

1. **Cadence:** first OTTO session on or after **12/29**. **Monthly baseline audit is due at the first run of January 2027.**
2. **Sweep targets:** 12/28 FB admin-claim hearing (Dkt 4162) · 12/29 CRMT bids (BROCK) · 12/30 Ares (export) · 12/15 FB D&O (Dkt 3669, 4152), still no outcome · 1/04 and 1/07 CRMT (BROCK) · 1/07 FB objections to Dkt 4262, and its hearing notice.
3. **First Brands text route that worked:** the REST endpoint `docket-entries/?docket=71483359&date_filed__gte=<date>&order_by=-date_filed` (token, 20 per page) lists entries and PDF paths past the feed's 30. `recap_pull.py doc` returned UNVERIFIED on every bankruptcy PDF tried 12/22 although pdfminer reads the header; check the header by text or image.
4. **Dkt 4272** is absent from CourtListener's list and storage; re-check once. The 12/18 transcript (Dkt 4276) is restricted through 3/22/2027.
5. **Rolling:** MTB Q4 date not announced at a 12/22 search (last year 1/16) · re-pin Manheim 2/05 from the 1/08 page · NY Fed Q4 proposal mid-January · EART January collections ~2/26/2027 after the 12/30 cycle · OTTO-35 row from ~1/31/2027.
6. **Archive next (dated more than 30 days back):** 11/22 from 12/23 · 11/30 x3 from 12/31 (vehicle sales: OTTO ruled PASSED counts) · 12/01 x2 from 1/01.
7. **Do NOT re-run:** FB Dkt 4249, 4250, 4253, 4255, 4256, 4258, 4262 to 4271, 4273 to 4275, 4277 · James ECF 195, 197, 200.

### Hints for the next run (written by WINTERKORN 2026-12-15; supersedes the 12/07 block below)

1. **Cadence:** first OTTO session on or after **12/22**. Monthly baseline audit: first run of January 2027.
2. **CourtListener entries arrive LATE, on one docket id only.** The 12/09 Chu minute entry reached docket 72046761 on 12/15; 72046760 shows labels only. Read all three ids and re-read the last week's dates, not only newer entries.
3. **Sweep targets:** 12/15 FB D&O (Dkt 3669) and CRMT order · 12/16 Chu FPTC continuation · 12/16 Tricolor D&O and 12/10 mediation (Will's export from Dkt 1516) · 12/10 CRMT 10-Q (BROCK reads 12/16) · 12/21 FB MOR.
4. **Pre-fire next (~12/22 to 1/05):** 12/28 FB · 12/29 CRMT (BROCK) · 12/30 Ares (export) · EART and grade rows are OTTO's.
5. **Rolling:** MTB / ALLY Q4 when announced (ALLY's notice came 12/17 last year) · re-pin Manheim 2/05 from the 1/08 page · EART January collections ~2/26/2027 after the 12/30 cycle · NY Fed Q4 proposal mid-January · OTTO-35 row from ~1/31/2027 (150 days).
6. **Archive next (dated 30+ days back):** 11/15, 11/16 x3, 11/17, 11/18 x2, 11/20 x2, 11/21, 11/22. 11/30 vehicle sales from 12/31 only if OTTO adds an outcome word.
7. **Do NOT re-run:** FB Dkt 4214, 4221, 4228, 4229, 4231, 4236, 4237, 4241 · James ECF 185, 186, 191 · SPV docket 71450164 (stale since 11/02).

### Standing context (durable)

- **Pre-fire date verification is the load-bearing job step.** OTTO's Jun-8 catch (First Brands Jun-17 → Jun-12) is the canonical failure mode this sub-agent exists to prevent.
- **Verita: BLOCKED to OTTO's automated client since 2026-12-01 (HTTP 403, Cloudflare; ML-OTTO-408); do not retry or work around it.** Docket entries now come from Will's hand export (WQ-801 A); if a run needs a PDF not in that folder, it returns the docket number to OTTO, and OTTO asks Will. History: it worked by POST (`/document/list/6384`, Go Daddy G2 intermediate) through 11/27. Halt condition, CHANGED 2026-12-01 because Verita is blocked: halt on ambiguity if the hand export does not cover the date in question and the secondary mirrors also fail (was: if Verita POST and the mirrors both fail).
- **The Tricolor SDNY criminal case is the highest-activity case** (First Brands is in Ch.7 trustee administration since 9/1).
- **TRADE.md is FROZEN (2026-07-04), OTTO holds no position.** Skip position-expiry additions entirely.
- **Spawn cadence:** every OTTO session with ≥7 days since your last run, plus T-3 before a tracked hearing (spec CALIBRATION HINTS, re-written 10/14).
- **Do not docket unobservable obligations (OTTO rule, 2026-08-14):** before adding a deadline, ask what artifact the obligation produces and whether it lands in a channel you can read. If it is a private exchange (serving a Rule 17 subpoena, a privilege log, a mediation brief), key the row to the first docketed artifact downstream instead. **Grading half: on rows of this class, absence of a docket entry is NOT evidence of absence; never report one as a negative finding** (restored s054 from the archive, PROME reader item 6). Full text: archive § Moved 2026-12-01 (PENDING disposition pass).
Future format for new PENDING items:
```
### YYYY-MM-DD — [category: SCOPE / DATE-ESCALATION / STATUS-SYNC / PREDICTIONS-SYNC / CALENDAR-AMBIGUITY]
- [one-line description + source + suggested resolution]
```

## CHANGES SINCE LAST RUN

*(2026-12-22 08:22 ET, WINTERKORN run, OTTO spawn: what moved since 12/15)*

- **OTTO s062 to s066:** V4 to 🟠; 12/15 and 12/16 rows swept; BLAST November carried to a 12/22 row; no forecast moved.
- **BROCK 12/21:** CRMT schedule slipped (KB-BRK-646). **First Brands 12/15 to 12/21:** Dkt 4242 to 4277.
- **Start count:** 58 hot + 67 archive = 125.

*(2026-12-15, WINTERKORN run, OTTO spawn, T-1 before 12/16: what moved since 12/07)*

- **OTTO s059 to s061:** James trial 2/9 → 5/3/2027 (ECF 187) · McHenry bidder JessCo, $27.0M (Dkt 4217, 4222) · OTTO-33 to 15%, OTTO-10 to 1% · EART 2026-5 priced · Manheim November read · THESIS v1.7.
- **Spec change:** baseline universe split into `WINTERKORN_BASELINE_AUDIT.md` (12/11).
- **Start count:** 58 hot + 59 archive = 117.

*(The 11/19, 11/12, 11/05, 10/28 and both 10/14 blocks → `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-01 (PENDING disposition pass), verbatim.)*

*(Older CHANGES block → `WINTERKORN_MEMORY_ARCHIVE.md`, moved verbatim 2026-10-14.)*

---

## LAST RUN

### 2026-12-22 08:22 ET (stamp from `date`; run began 08:17 ET): trigger = 7-day cadence. No Verita, Omni or EDGAR
- **Archive: 10 moved** (11/15, 11/16 x3, 11/17, 11/18 x2, 11/20 x2, 11/21), verbatim, word-matched. **Conserved:** 58 + 67 = 125 → 52 hot + 77 archive = 129 = 125 + 4 added.
- **Added (4):** 1/04 CRMT auction, conditional (`modeled`) · 1/07 CRMT sale and plan hearing · 1/07 FB objections to Dkt 4262 (date is 21-day arithmetic) · 1/22 ALLY Q4.
- **Re-scoped:** 12/29 CRMT (hearing out to 1/07; now bids and objections). **Framing:** 2/01 James check and signal. **Annotated:** 12/09, 12/11, 12/15 FB, 12/21, 12/28, 12/30 Ares, 5/03. OTTO's six reserved rows untouched. No modeled date revised.
- **Pre-fire (12/22 to 12/31):** 12/28 HOLDS · 12/29 CRMT per BROCK, secondary · 12/30 Ares NOT RE-VERIFIABLE · the rest are OTTO's.
- **Sources:** OTTO's saved feeds; 3 CourtListener REST requests (2 FB, 1 James); RECAP storage PDFs; 2 web searches, 1 page read (finviz). Storage returned AccessDenied for Dkt 4272 and ECF 192 (objects not there); no retry.
- **Baseline audit:** no trigger (monthly ran 12/07).

### 2026-12-15 (11:51 to 11:55 ET, stamps from `date`): trigger = 7-day cadence and T-1 before 12/16. No Verita, no EDGAR
- **OTTO's dispositions APPLIED:** 12/07 proposals 1 (365(d)(1), 1/29), 3 (Vervent, 5/20) and 4 (Bridgecrest, ~1/15) added; 2 (Holman) and 7 (James in limine) DECLINED, no rows; 5 (MTB / ALLY Q4) not added: one search each found no announced date.
- **Archive: 8 moved** (11/09 x2, 11/10 x2, 11/11, 11/12 x2, 11/13), verbatim, word-matched. **Conserved:** 58 + 59 = 117 → 57 hot + 67 archive = 124 = 117 + 7 added.
- **Added (7):** **12/16 Chu final pretrial conference, continued** (found in pre-fire) · 1/15 Bridgecrest · 1/29 FB 365(d)(1) · 2/05 Manheim · 2/15 SDT · 2/16 SDART/BLAST · 5/20 Vervent.
- **Annotated (11):** 12/09 x2, 12/10 x2, 12/11, 12/15 FB, 12/15 CRMT, 12/16 Tricolor, 12/21, 12/28, 1/25. Existing dates changed: none. OTTO's four working rows untouched.
- **Pre-fire (12/15 to 12/24):** FB 12/15 HOLDS and MOR 12/21 unchanged (through Dkt 4241). Not re-verifiable: Tricolor 12/16. BROCK's: CRMT 12/15. OTTO's: 10-D, OTTO-10.
- **Sources:** CourtListener feeds x8 (FB, SPV 71450164, Chu x3, James x3), REST API, RECAP PDFs; 4 web searches. No refusal.
- **Baseline audit:** no trigger (monthly ran 12/07).

## PENDING

OTTO-side decisions / actions queued from prior runs. WINTERKORN adds new items; OTTO clears resolved-by-OTTO ones. WINTERKORN never removes its own entries — that's OTTO's job.

### 2026-12-22 — STATUS-SYNC / SCOPE
- **STATUS timeline:** CRMT hearing 12/29 → 1/07; add 1/07 FB Dkt 4262 objections; 12/21 MOR filed 12/18 (Dkt 4270); McHenry sale approved 12/18 (Dkt 4269). Suggested: OTTO syncs at closeout.
- **FB Dkt 4262 (financing up to $200M, Rule 9019 settlement, new waterfall):** recovery read is OTTO's, marks BROCK's; row priority 🟠 is an applied default.
- **FB D&O (Dkt 3669):** no 12/15 outcome through Dkt 4277. Suggested: next feed read.

**2026-12-15 disposition pass (OTTO s062): PENDING is empty.** The 12/07 and 12/15 blocks moved verbatim to `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-15, with their dispositions in CALIBRATION.

**2026-12-01 disposition pass (OTTO s052): PENDING is empty.** All 29 blocks dated 2026-08-14 to 2026-11-27 were consumed by OTTO sessions s029 to s049 and moved verbatim to `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-01 (PENDING disposition pass), each with its disposition. Nothing in them is open for WINTERKORN. Forward items are in NEXT RUN HINTS (11/27); the 8/14 observability rule is under Standing context.

*(The cleared 2026-07-25 and 2026-06-09 PENDING blocks, dispositions inline → `WINTERKORN_MEMORY_ARCHIVE.md`, moved verbatim 2026-10-14.)*


---

