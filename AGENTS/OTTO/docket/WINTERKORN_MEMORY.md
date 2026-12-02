# WINTERKORN — Memory (state)

State file for `WINTERKORN.md` (OTTO docket steward). Read this right after the spec.

> ⛔ **VERITA IS BLOCKED (OTTO, 2026-12-01): no automated request of any kind to veritaglobal.net, no retry, no change of client.** It returned HTTP 403 (Cloudflare) to OTTO's automated client on 2026-12-01 (ML-OTTO-408). The Tricolor Ch.7 docket comes ONLY from Will's hand exports in `AGENTS/OTTO/research/2026-12-01_sweep/manual/` (WQ-801 A). **Every Verita recipe, retry hint or POST instruction anywhere below is history and must not be followed.** If a run needs a Tricolor PDF that is not in that folder, return its docket number to OTTO; OTTO asks Will.

State lives in the sections below; this header carries none. *(It read "Inaugural state — no prior runs" through three runs.)* Older run entries, cleared PENDING blocks and superseded hints → `WINTERKORN_MEMORY_ARCHIVE.md` (verbatim; OTTO moved them 2026-10-14, s029).

---

## STANDING MONITORS

> **Owner-consumed overlay October25 (s039/OTS-06), not a WINTERKORN run:** current evidence supersedes active carry-forward hints below. EART2026-4 closedAugust31, not the8/28 filing date (s037 primary8-K); BLAST2026-4 closedOctober22. First Brands October20 hearing held perclerk3956, substantive disposition missing; October21 hearing continued,dateTBD perclerk3973, nextcheckOctober27. Verita recipe verifiedTLS thenHTTP403 onOctober25; a working recipe is not guaranteed present access. Ally/VRM/shelf/T-7 bounded attempts completed lateOctober25, not at old scheduled dates. Current canonical dates/questions → CATALYSTS/STATUS; old next-nodes/next-run hints below are October14 history. Full WINTERKORN last-run date remainsOctober14; full future-date sweep remains incomplete. No source gap or order outcome closed by this overlay.


Recurring watches WINTERKORN should re-verify every run regardless of pre-fire window. These are the rows where source-of-truth is known to drift / be blocked.

*(Rewritten by OTTO 2026-10-14, s029 — the July text is in `WINTERKORN_MEMORY_ARCHIVE.md` only where it was moved; the lines replaced here were stale facts, not history.)*

> **WINTERKORN 2026-10-28 run, read this first.** Changes to the source recipes: **(1) the CourtListener SEARCH API now 401s anonymously.** Use the per-docket RSS feed `https://www.courtlistener.com/docket/<id>/feed/` (30 newest entries with full text; ids FB 71483359, Chu 72046760/72046761/72046805, James 72203330, Brumbergs 72208928). Use RECAP storage PDFs for the documents themselves; HEAD-probe and positive-control first. **(2) Verita POST works again 10/28** (TLS verify 0 with the G2-augmented bundle). One 403 came on a quick second POST and cleared on retry, so space the calls. **(3) Kroll:** the page loads 200, but `Home-LoadDocketData` returns an empty body, so it is not usable. **Dates as of 10/28:** First Brands §721 + Evolution motions **11/17 1:00 PM CT** · FB status conference (McHenry sale, Dkt 3933) **11/02 1:00 PM CT** · FB §341 **held 10/27** · Tricolor BlackRock 2004 **resolved, Dkt 1472**.

> **WINTERKORN 2026-11-05 run, read this first.** **(1) Verita:** POST to `https://veritaglobal.net/tricolor/document/list/6384` (no `www`; the `www` host returns the global search form as a 200). Documents download at `/tricolor/document/<id>`, ids in the list HTML. TLS verify 0 with the G2-augmented bundle; no 403 tonight with 2–4 s spacing. **(2) CourtListener ids added:** Kollar 72048621 / 72048613 (pacer 654936/654937) · Seibold 72049071 / 72048976 (pacer 654944/654943) · SEC v. Chu 74663887 (pacer 670781) · James pacer 656996, also 72203326 (656995). The feed's `<link rel="enclosure">` gives the PDF path; the printed table does not, and newest James entries show event labels only, so read the PDF. **(3) PDFs:** image-only pages (redacted filings) need rendering: `.venv` `pypdfium2`, then Read the PNG; no poppler here. Never trust pdfminer alone on a redacted filing: ECF 160's ask sat on an image page. **(4) Dates as of 11/05:** FB hearings **11/16 1:00 PM CT** (McHenry), **11/17 1:00 PM CT** (Evolution; unconfirmed), **11/18 10:00 AM CT** (D&O, Kingsbridge), MOR **11/21** · James trial **2/9/27 before Caproni, adjournment to 6/21/27 pending** · NY Fed **11/10 11:00 ET** · Tricolor §341 **11/11 10:00 CT** · Ares response **11/30**. **(5) First Brands' feed rolls fast:** 30 entries covered only 11/02–11/05. Back-fill by HEAD-probing storage entry by entry, with a positive control.

> **WINTERKORN 2026-11-12 run, read this first.** **(1) Dates as of 11/12:** FB **11/16 1:00 PM CT** (content unconfirmed) · **11/17 1:00 PM CT, confirmed: DIP cash-sweep stipulation Dkt 3953 + Evolution motions** · **11/18 10:00 AM CT** (D&O 3669, Kingsbridge 3841) · MOR **11/21** · Ares **11/30** · Tricolor vehicle-sales deadline **11/30** · OTTO-36 **12/04** · Chu **12/4, 12/9, 1/25** · James **2/1, 2/9 (adjournment motion fully briefed by the government 11/10, no ruling)** · Tricolor §341 **3/17/27**. **(2) SEC v. Chu is stayed** pending the criminal case (ECF 20, 11/09): drop it to a once-a-month glance. **(3) Verita:** fetch the G2 cert over **HTTPS** (`https://certificates.godaddy.com/repository/gdig2.crt`); the HTTP URL returned an empty file today. **(4) CourtListener search** needs `COURTLISTENER_TOKEN` in the environment; it was not set today.

> **WINTERKORN 2026-11-19 run, read this first.** **(1) Dates as of 11/19:** Chu check **~11/20** · CRMT backstop #10 **11/20**, STD **Sun 11/22**, grade read **Mon 11/23** (BROCK) · FB MOR **11/21** · EART ~**11/25/11/27/11/30** · Ares, vehicle-sales **11/30** · Goodgame **12/04**, objections on Chu's D&O motion **12/04** · Manheim **12/07** · FB sale + Chu FPTC **12/09** · **FB D&O 12/15 3:00 PM CT** · **Tricolor Chu D&O 12/16 11:00 AM CT** · James 2/1, 2/9 (no ruling on ECF 160). **(2) GoDaddy G2 cert:** today the HTTPS URL failed on hostname; the HTTP URL served the DER. Either way the chain must verify to the system root (curl `ssl_verify_result`=0) before trusting a Verita read. **(3) FB feed rolls ~4 days:** 30 entries covered 11/16–11/18; minute entries before the window are not recoverable from storage (they have no PDF).

> **WINTERKORN 2026-11-27 run, read this first.** **(1) Dates as of 11/27:** EART ~**11/30** (last in-window day) · vehicle-sales **11/30** · Hertz ~12/01 · FB McHenry All Cash bids **11/30 11:59 PM CT**, auction and successful-bidder notice **12/01** · **CRMT rollover documents 12/03 (BROCK)** · FB sale objections **12/03 12:00 PM CT** (United States **12/07**) · FB sale hearing **12/04 11:00 AM CT if uncontested**, **12/09 1:00 PM CT if contested** · OTTO-36 **12/04** · Chu D&O objections **12/04** · James joint letter **12/04** · Patrick James asks D&O relief by **12/07** (Dkt 4152) · Manheim **12/07** · Chu FPTC **12/09** · **Tricolor mediation hearing 12/10 9:30 AM CT** · CRMT 10-Q ~**12/10** · **James status conference 12/11 10:00 AM** · FB D&O **12/15 3:00 PM CT** · CRMT bidding order **12/15** · Tricolor Chu D&O **12/16 11:00 AM CT** · FB MOR **12/21** · Ares **12/30** · Chu trial **1/25/27** · Goodgame **5/18/27**. **(2) Car-Mart's claims agent (Omni) is BLOCKED:** never retry it. **(3) Chu suppression is decided (ECF 204);** the Chu feeds go back to the five-item discovery scope with no pending-ruling row.

### Per-case dockets
- **Tricolor SDNY criminal (US v. Chu, 1:25-cr-00579, Judge Castel) — now the highest-activity case.** Full DISCOVERY scope (CALIBRATION 7/25 ruling — *not* "trial date + cooperator motions only", which this line wrongly said until 10/14). Dates: suppression ruling pending (ECF 108; ECF 171 set the evidentiary hearing for 10/7, continuing 10/8–9 as needed, with no further briefing expected; an unnumbered "Evidentiary Hearing" entry dated 10/13 is unexplained) · Goodgame sentencing control **2026-12-04** · FPTC **2026-12-09 2pm** · trial **2027-01-25 10am** (Chu only); all re-verified 10/14. Re-verify every run. Sources in order: **CourtListener SEARCH API** (`AGENTS/DEWEY/scripts/recap_pull.py search`, unauthenticated). Search by case number 1:25-cr-00579: CourtListener holds **three** dockets for it, ids 72046760 / 72046761 / **72046805** (the third was seen 10/14), so query `docket_id:(72046760 OR 72046761 OR 72046805)`. Then Inner City Press, then DOJ press / Law360. The docket PAGE and REST API return 403/401. **RECAP `description` is often EMPTY on recent entries** (only `short_description`); an empty description is not a missing entry.
- **Tricolor Ch.7 docket (Verita; Judge Michelle V. Larson, N.D. Tex.; Ch.7 trustee Anne Elizabeth Burns)**. *(This line said "Judge Burns" until 10/14; Burns is the trustee. The spec still says it; escalated.)* **⛔ CURRENT (OTTO 2026-12-01, s052): Verita returns HTTP 403, a Cloudflare block, to OTTO's automated client since 2026-12-01 (ML-OTTO-408; seen by OTTO's s051 session, machine not recorded; not re-tried tonight). Root rule: do not retry, change the client or work around it. Will reads the docket by hand from his own browser (WQ-801 A; full list export 12/01 in `research/2026-12-01_sweep/manual/`). The recipe below is history, as it worked through 11/27.** History: Verita worked by POST: `/document/list/6384`, form fields `DocketNumber`, `StartDate`/`EndDate` (mm/dd/yyyy), `DocumentName` (keywords joined by "or"), `PageSize`=2000, `CurrentPage`=1; parse the `Document Name:` / `Date Filed:` blocks. **TLS (10/14):** this box's system bundle no longer contains the G2 intermediate (curl `ssl_verify_result`=20). Fetch `http://certificates.godaddy.com/repository/gdig2.crt` (DER), convert it with `openssl x509 -inform DER`, `cat` it onto `/etc/ssl/certs/ca-certificates.crt` in the scratchpad, and pass `--cacert` (verify result 0). **Never `-k`.** §341 continued to **2026-11-11 10:00 AM CT**, re-verified 10/14 (the 6/2 notice is still the latest). The trustee projects the Final Report for 9/30/2030 (Dkt 1113). **New thread:** the trustee's Rule 2004 examination of BlackRock / the Senior Preferred Members (Dkt 1298, GRANTED 9/1), with the confer deadline 10/16 as a TSV row. Watch for an agreed order or competing orders.
- **First Brands (S.D. Tex., Judge Christopher M. Lopez, Courtroom 402) — Ch.7 since 2026-09-01 (Dkt 3748); trustee Eva S. Engelhart (docket-confirmed 10/14).** Trustee administration: §341 meetings, trustee reports, sale/settlement motions, adversary proceedings, PSEC Rule 2004. Source: CourtListener SEARCH API, `docket_id:71483359`; the hearing-setting search that worked was `description:"scheduled for 10" OR "set for 11"…`. Kroll 403s since 9/30. **Next nodes:** 10/20 D&O-insurers stay-relief hearing (Dkt 3669/3800; time unverified) · 10/21 09:00 §721 operate hearing (Dkt 3796) · 10/23 10:00 Kingsbridge admin-expense hearing (Dkt 3841; not docketed, routine) · 10/27 11:00 §341(a), reset.
- **First Brands criminal: US v. Patrick James & Edward James, 1:26-cr-00029 (SDNY, Judge Analisa Torres)**, CourtListener dockets 72203330 / 72203217 / 72203326. Trial **2027-02-09 9:00 AM** (ECF 59) · pretrial conference **2027-02-01 12:00 PM** (ECF 104) · Daubert motions 12/22/2026, oppositions 1/15/2027, replies 1/26/2027 (ECF 139) · motion to sever (ECF 108) and other defense motions pending, with rulings "in due course" (ECF 136). **Cooperators' case: US v. Brumbergs, 1:26-cr-00025 (Torres)**, dockets 72208928 / 72353885, covering Peter Andrew Brumbergs and Stephen Graham. Graham's sentencing is adjourned sine die, with a status update due **2027-04-16** (ECF 32). Same DISCOVERY scope as Tricolor.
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

### Hints for the next run (written by WINTERKORN 2026-11-27, end of run; supersedes the 11/19 block below)

1. **Cadence:** due at the first OTTO session on or after **12/04**, and that run is the first of December, so the **monthly baseline audit fires** (window December–January). A T-3 run before the 12/09–12/11 cluster falls ~12/06–12/08 if OTTO is in session; if OTTO is in session 12/01–12/03, a short check of the 12/01 notice and the 12/04 uncontested-hearing status is worth it.
2. **Sweep targets:** EART October 10-Ds (11/30; if none by 12/04, OTTO-36's NO-VERDICT clause is OTTO's) · vehicle-sales deadline 11/30 (extension or end of sales; Holman's next application by 12/10) · FB: notice of successful bidder (12/01), whether 12/04 holds or the sale goes to 12/09, United States objection (by 12/07), written order on 3953, Evolution ruling, Kingsbridge, any MOR, any setting on Dkt 4152 · CRMT 12/03 (BROCK's grade; consume only) · Chu: FPTC papers and any trial-date entry · James: the 12/04 joint letter (lists every live deadline: read it whole) · Tricolor: objections to Chu's D&O motion (12/04) and to the mediation motion; order on Dkt 1510.
3. **Pre-fire next time (window ~12/04–12/15):** 12/04 FB uncontested hearing · 12/07 Manheim · 12/09 FB contested sale + Chu FPTC · 12/10 Tricolor mediation hearing + CRMT 10-Q · 12/11 James conference · 12/15 FB D&O, CRMT bidding order, SDART/BLAST November 10-Ds, OTTO-10 Equifax · 12/16 Tricolor D&O at T-3.
4. **Rolling rows to add when predecessors fire:** ~1/29/2027 EART December collections once the ~11/30 EART cycle fires · MTB/ALLY Q4 dates when announced (~mid-December) · NY Fed Q4-2026 (propose mid-January) · OTTO-35 resolve (~1/31/2027 horizon entry) · the next James dates from the 12/11 conference.
5. **Archive step:** next eligible rows: 10/28 ×2 (from 11/28), 10/29 (11/29), 10/30 (11/30), 11/01 (12/02), 11/02 (12/03), 11/05 (12/06), 11/06 (12/07); all carry an outcome word (SWEPT / FIRED). Word-match, case-insensitive, never the substring.
6. **Baseline audit (first December run):** carry Bridgecrest ~1/15, transcript-release dates, §365 1/29, the Tricolor Proceeds Bar Date 1/31/2027 (Dkt 1408, per Dkt 1510 ¶9; source block archived 12/01), and the CRMT ~12/29 sale-order proposal.
7. **Do NOT re-run:** omniagentsolutions.com (blocked; root rule) · Kroll data endpoint · Carvana Chancery web search · Cox mid-month PDF hunt · web search for a Car-Mart CourtListener docket (one null 11/27) · RECAP storage for FB 4090, Chu 202/205–207, James 168/173/174 until a feed shows a storage link · the GoDaddy HTTPS cert URL (use HTTP DER and verify the chain).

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

*(2026-11-27 18:04 ET, WINTERKORN run start: what moved in the read-set between the 11/19 run and today, 8 days)*

- **OTTO:** no OTTO commit to STATUS, THESIS, CHANGELOG or PREDICTIONS since s048 (26e7870651, 11/19 09:45 ET). This run is OTTO s049. The read-set is unchanged; the movement is in the sources and in BROCK's packets.
- **CRMT (BROCK-owned, consumed):** fourteenth bridge NOT GRADED at BROCK's 11/23 read (D:L1201); backstop #10 FINAL EMPTY (D:L1202); Car-Mart filed a prepackaged Chapter 11 in S.D. Tex. on Tue 11/24 (8-K 0001171843-26-007671; D:L1232 GRADED, KB-BRK-526; BRK-33 RESOLVED TRUE); 8-K/A 0001171843-26-007728 (11/25): Nasdaq delisting notice, no appeal, suspended at the open Wed 12/2 (KB-BRK-538). OTTO re-read both 8-Ks at EDGAR 11/27.
- **Blocked:** omniagentsolutions.com/ACM (Car-Mart claims agent) returned HTTP 403 to OTTO 11/27. Not retried. CourtListener token still absent on this laptop; **OTTO decision s054: per-docket feeds plus RECAP storage suffice, no token at spawn** (revisit only if a feed misses an entry a run needed).
- **EART October 10-Ds:** none filed as of 18:04 ET 11/27 for the four EART trusts (OTTO's read; latest 10-D 10/29 each).
- **Fired since 11/19 and unswept at start:** 11/16 ×3, 11/17, 11/18 ×2, 11/20 ×2, 11/21, 11/22 (the boot kit's list).
- **Diff I ran against:** 51 hot rows + 48 archive rows = 99 at start.

*(The 11/19, 11/12, 11/05, 10/28 and both 10/14 blocks → `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-01 (PENDING disposition pass), verbatim.)*

*(Older CHANGES block → `WINTERKORN_MEMORY_ARCHIVE.md`, moved verbatim 2026-10-14.)*

---

## LAST RUN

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

## PENDING

OTTO-side decisions / actions queued from prior runs. WINTERKORN adds new items; OTTO clears resolved-by-OTTO ones. WINTERKORN never removes its own entries — that's OTTO's job.

**2026-12-01 disposition pass (OTTO s052): PENDING is empty.** All 29 blocks dated 2026-08-14 to 2026-11-27 were consumed by OTTO sessions s029 to s049 and moved verbatim to `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-01 (PENDING disposition pass), each with its disposition. Nothing in them is open for WINTERKORN. Forward items are in NEXT RUN HINTS (11/27); the 8/14 observability rule is under Standing context.

*(The cleared 2026-07-25 and 2026-06-09 PENDING blocks, dispositions inline → `WINTERKORN_MEMORY_ARCHIVE.md`, moved verbatim 2026-10-14.)*


---

