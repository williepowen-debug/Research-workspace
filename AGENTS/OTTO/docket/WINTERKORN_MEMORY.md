# WINTERKORN — Memory (state)

State file for `WINTERKORN.md` (OTTO docket steward). Read this right after the spec.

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
- **Tricolor Ch.7 docket (Verita; Judge Michelle V. Larson, N.D. Tex.; Ch.7 trustee Anne Elizabeth Burns)**. *(This line said "Judge Burns" until 10/14; Burns is the trustee. The spec still says it; escalated.)* **Verita works by POST**: `/document/list/6384`, form fields `DocketNumber`, `StartDate`/`EndDate` (mm/dd/yyyy), `DocumentName` (keywords joined by "or"), `PageSize`=2000, `CurrentPage`=1; parse the `Document Name:` / `Date Filed:` blocks. **TLS (10/14):** this box's system bundle no longer contains the G2 intermediate (curl `ssl_verify_result`=20). Fetch `http://certificates.godaddy.com/repository/gdig2.crt` (DER), convert it with `openssl x509 -inform DER`, `cat` it onto `/etc/ssl/certs/ca-certificates.crt` in the scratchpad, and pass `--cacert` (verify result 0). **Never `-k`.** §341 continued to **2026-11-11 10:00 AM CT**, re-verified 10/14 (the 6/2 notice is still the latest). The trustee projects the Final Report for 9/30/2030 (Dkt 1113). **New thread:** the trustee's Rule 2004 examination of BlackRock / the Senior Preferred Members (Dkt 1298, GRANTED 9/1), with the confer deadline 10/16 as a TSV row. Watch for an agreed order or competing orders.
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

### Accepted (Jun 9 inaugural baseline-audit deltas, for future-WINTERKORN pattern reference)

- ~~**Fitch Auto ABS Index monthly**~~ — **SUPERSEDED 2026-10-14: class DECLINED (see above). Do not follow the pattern line below.** (proposal #1 + #2) — ACCEPTED with `modeled` date_class (typically mid-month; revise within 7d via Fitch direct). Drives OTTO-04 trajectory; rolling next-2 keeps the burn-rate honest. Pattern: keep proposing monthly Fitch ABS Index rows on rolling next-2 cadence.
- **NY Fed Quarterly HDC** (proposal #4) — ACCEPTED with `modeled` date_class. Canonical aggregate-auto read; missing it would silently drop a quarterly check on the Invisible Exit divergence (consumer-flow vs ABS-stress). Pattern: keep proposing each quarter ~14 days out from expected release (Feb/May/Aug/Nov).
- **Tricolor §341 Nov 11 2026 continuance** (proposal #5) — ACCEPTED with `confirmed` date_class (Verita-noticed). Pattern: when WINTERKORN finds a docket-noticed continuance during pre-fire verification, propose adding the continuance date directly — it's a verified-source-of-truth gain.

### Accepted (Jul 25 run — all 5 added rows ACCEPTED as filed)

- **Jul 24 FB status conference / Jul 27 ballot certification / Jul 29 CVNA Q2 / Aug 17 EART 2026-4 (`modeled`) / Dec 9 Tricolor FPTC** — all five accepted, none revised. Two patterns to keep repeating: **(a) promoting a sub-deadline out of another row's notes into its own row** (Jul 27 ballot cert was buried in the Jul 20 row and is the node where the vote tallies actually become public); **(b) positive-controlling a zero before banking it** — the EART 2026-4 "0 EDGAR hits" was checked against 2026-2 (98 hits) and 2026-3 (35 hits) first. That is exactly right and should be the standing habit for every negative.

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
6. **Baseline audit (first December run):** carry Bridgecrest ~1/15, transcript-release dates, §365 1/29, the Tricolor Proceeds Bar Date 1/31/2027 (PENDING 11/27), and the CRMT ~12/29 sale-order proposal.
7. **Do NOT re-run:** omniagentsolutions.com (blocked; root rule) · Kroll data endpoint · Carvana Chancery web search · Cox mid-month PDF hunt · web search for a Car-Mart CourtListener docket (one null 11/27) · RECAP storage for FB 4090, Chu 202/205–207, James 168/173/174 until a feed shows a storage link · the GoDaddy HTTPS cert URL (use HTTP DER and verify the chain).

### Standing context (durable)

- **Pre-fire date verification is the load-bearing job step.** OTTO's Jun-8 catch (First Brands Jun-17 → Jun-12) is the canonical failure mode this sub-agent exists to prevent.
- **Verita works by POST** (`/document/list/6384`, Go Daddy G2 intermediate). Halt-on-ambiguity only if that and the secondary mirrors both fail.
- **The Tricolor SDNY criminal case is the highest-activity case** (First Brands is in Ch.7 trustee administration since 9/1).
- **TRADE.md is FROZEN (2026-07-04), OTTO holds no position.** Skip position-expiry additions entirely.
- **Spawn cadence:** every OTTO session with ≥7 days since your last run, plus T-3 before a tracked hearing (spec CALIBRATION HINTS, re-written 10/14).
Future format for new PENDING items:
```
### YYYY-MM-DD — [category: SCOPE / DATE-ESCALATION / STATUS-SYNC / PREDICTIONS-SYNC / CALENDAR-AMBIGUITY]
- [one-line description + source + suggested resolution]
```

## CHANGES SINCE LAST RUN

*(2026-11-27 18:04 ET, WINTERKORN run start: what moved in the read-set between the 11/19 run and today, 8 days)*

- **OTTO:** no OTTO commit to STATUS, THESIS, CHANGELOG or PREDICTIONS since s048 (26e7870651, 11/19 09:45 ET). This run is OTTO s049. The read-set is unchanged; the movement is in the sources and in BROCK's packets.
- **CRMT (BROCK-owned, consumed):** fourteenth bridge NOT GRADED at BROCK's 11/23 read (D:L1201); backstop #10 FINAL EMPTY (D:L1202); Car-Mart filed a prepackaged Chapter 11 in S.D. Tex. on Tue 11/24 (8-K 0001171843-26-007671; D:L1232 GRADED, KB-BRK-526; BRK-33 RESOLVED TRUE); 8-K/A 0001171843-26-007728 (11/25): Nasdaq delisting notice, no appeal, suspended at the open Wed 12/2 (KB-BRK-538). OTTO re-read both 8-Ks at EDGAR 11/27.
- **Blocked:** omniagentsolutions.com/ACM (Car-Mart claims agent) returned HTTP 403 to OTTO 11/27. Not retried. CourtListener token still absent on this laptop.
- **EART October 10-Ds:** none filed as of 18:04 ET 11/27 for the four EART trusts (OTTO's read; latest 10-D 10/29 each).
- **Fired since 11/19 and unswept at start:** 11/16 ×3, 11/17, 11/18 ×2, 11/20 ×2, 11/21, 11/22 (the boot kit's list).
- **Diff I ran against:** 51 hot rows + 48 archive rows = 99 at start.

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

## PENDING

OTTO-side decisions / actions queued from prior runs. WINTERKORN adds new items; OTTO clears resolved-by-OTTO ones. WINTERKORN never removes its own entries — that's OTTO's job.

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
- **Chu suppression (~11/13):** **no ruling on ECF 108** through 11/10 in any of the three feeds. **ECF 188 is now identified: 'SEALED DOCUMENT placed in vault' (10/26).** ECF 191, 192, 193: sealed, placed in vault 11/06 (with the 11/06 sealed minute entry). ECF 189 = USA motion to preclude the defendants' experts (Ex. A 'Dubinsky Disclosure'). ECF 190 = Chu's reply to the government's 10/21 letter (ECF 186). Pretrial papers 194–198 (11/09–11/10): detail in `research/2026-11-12_wake/READOUT.md` §3 (194 proposed voir dire; 195 letter on the government's voir dire, RECAP PDF read, no suppression reference; 196 request to charge; 197 opposition to proposed jury instructions; 198 defence motion in limine and opposition to the government's (ECF 184); the PDFs of 194, 196, 197 and 198 were not read). Row's what_to_check still names the CourtListener search API; the feeds are the working path (OTTO's row, OTTO's edit).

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
- omniagentsolutions.com/ACM: 403 to OTTO 11/27; per the root blocked-site rule, not retried and not worked around. Will should be told by OTTO (the rule says "tell Will"). ✅ **OTTO 2026-12-01 (s052): done, Will told in OTTO's boot report 12/01 ~20:2x ET** ("Blocked sites: Verita (Tricolor) and the Car-Mart claims agent both block this computer"); nothing left for WINTERKORN to act on.
- GoDaddy G2 HTTPS URL failed again; HTTP DER chained to the system root (verify 0). Same as 11/19.

*(The cleared 2026-07-25 and 2026-06-09 PENDING blocks, dispositions inline → `WINTERKORN_MEMORY_ARCHIVE.md`, moved verbatim 2026-10-14.)*


---

