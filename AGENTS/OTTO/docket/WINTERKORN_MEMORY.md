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
- **First Brands criminal: US v. Patrick James & Edward James, 1:26-cr-00029 (SDNY, Judge Valerie E. Caproni since the 11/03 reassignment; was Judge Analisa Torres; corrected 12/07)**, CourtListener dockets 72203330 / 72203217 / 72203326 (storage path nysd.656996). Trial **2027-02-09 9:00 AM** (ECF 59) · pretrial conference **2027-02-01 12:00 PM** (ECF 104) · **status conference Tue 2026-12-08 10:30 AM, Courtroom 20C (ECF 180, moved from 12/11)** · Daubert motions 12/22/2026, oppositions 1/15/2027, replies 1/26/2027 (ECF 139; the parties propose later dates in ECF 177, not ordered) · 14 motions pending per the joint letter ECF 177 (12/01), incl. adjournment (ECF 160), severance (hearing requested, ECF 154), Rule 15 depositions, motion to compel FBG. **Cooperators' case: US v. Brumbergs, 1:26-cr-00025 (Torres)**, dockets 72208928 / 72353885, covering Peter Andrew Brumbergs and Stephen Graham. Graham's sentencing is adjourned sine die, with a status update due **2027-04-16** (ECF 32). Same DISCOVERY scope as Tricolor.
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

### Hints for the next run (written by WINTERKORN 2026-12-07, end of run; supersedes the 11/27 block below where they differ)

1. **Cadence:** first OTTO session on or after **12/14**, or T-3 before 12/15–12/16. The 12/07 terms (no Verita, no EDGAR, CourtListener feeds and storage only) bind unless OTTO lifts them.
2. **Sweep targets:** 12/07 ×2 · 12/08 James (minutes; adjournment, severance, ECF 177 proposals) and EART 2026-5 · 12/09 FB slot and Chu FPTC · 12/10 ×2 · 12/11 FB admin claims (order on Dkt 4162?).
3. **Pre-fire next (~12/14–12/22):** 12/15 ×4 · 12/16 Tricolor (hand export only) · 12/21 FB MOR · BROCK's CRMT 12/17 bids, 12/21 DIP (consume only).
4. **Rolling rows:** SDART/BLAST ~2/16/2027 · Manheim ~2/5/2027 (re-pin 1/08 from Cox's November page) · MTB/ALLY Q4 when announced · NY Fed Q4 mid-January · SDT ~2/15/2027 and OTTO-35 (6/30/2027) at the 150-day horizon.
5. **Archive next:** 11/09 ×2 (from 12/10), 11/10 ×2, 11/11, 11/12 ×2, 11/13, 11/15. Match words.
6. **Storage paths** include the case directory: `gov.uscourts.txsb.487046/gov.uscourts.txsb.487046.<n>.0.pdf` (FB; recap_pull says UNVERIFIED on bankruptcy headers, read page 1 text); Chu `nysd.654892`, James `nysd.656996`.
7. **Do NOT re-run:** Chu ECF 199/200, 205–207, 209–214 until a feed shows a storage link · ECF 208/182 for the NPA witness · FB Dkt 4163–4165, 4192.

*(The 11/27 hints block moved verbatim to `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-07 after the run.)*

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

*(2026-12-07 09:34 ET, WINTERKORN run start (OTTO s058 spawn, T-3 run): what moved between the 11/27 run and today, 10 days)*

- **OTTO s051–s057 (12/01–12/05):** CHANGELOG 12/01 (recovery 🟠 → 🔴, OTTO-36 FALSIFIED); swept 11/21–12/04 rows; added 12/07 FB and 12/08 EART rows; OTTO-34 reading RULED (WQ-804 A); no resolve date moved.
- **Verita BLOCKED 12/01** (ML-OTTO-408); Tricolor Ch.7 only via Will's hand export (through Dkt 1515, 12/01). **EDGAR held this run** (contact string open with PROME). OTTO rotated this file 12/07 before the run.
- **Diff I ran against:** 59 hot + 51 archive = 110 at start (CATALYSTS read to line 60).

*(The 11/27 CHANGES block moved verbatim to `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-07 after the run.)*

*(The 11/19, 11/12, 11/05, 10/28 and both 10/14 blocks → `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-01 (PENDING disposition pass), verbatim.)*

*(Older CHANGES block → `WINTERKORN_MEMORY_ARCHIVE.md`, moved verbatim 2026-10-14.)*

---

## LAST RUN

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

## PENDING

OTTO-side decisions / actions queued from prior runs. WINTERKORN adds new items; OTTO clears resolved-by-OTTO ones. WINTERKORN never removes its own entries — that's OTTO's job.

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

**2026-12-01 disposition pass (OTTO s052): PENDING is empty.** All 29 blocks dated 2026-08-14 to 2026-11-27 were consumed by OTTO sessions s029 to s049 and moved verbatim to `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-01 (PENDING disposition pass), each with its disposition. Nothing in them is open for WINTERKORN. Forward items are in NEXT RUN HINTS (11/27); the 8/14 observability rule is under Standing context.

*(The cleared 2026-07-25 and 2026-06-09 PENDING blocks, dispositions inline → `WINTERKORN_MEMORY_ARCHIVE.md`, moved verbatim 2026-10-14.)*


---

